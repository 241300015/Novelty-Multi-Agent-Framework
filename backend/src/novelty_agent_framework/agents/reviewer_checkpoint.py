"""Explicit Reviewer summary recovery from immutable, source-verified card results."""
from __future__ import annotations

import asyncio
import hashlib
import json
import re
import time
import uuid
from dataclasses import asdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Literal

from pydantic import Field

from ..persistence import ReferenceStore, _atomic_write_json, paper_workspace, reference_store_for_artifact_namespace
from ..schemas import NoveltyPointReview, NoveltyPointReviewRequest, StrictModel
from ..schemas.domain import parse_card_review
from ..schemas.failures import FailureCode, FailureEvent, FailureScope, make_failure
from ..core.integrity_gates import validate_card_integrity
from ..core.runtime_artifacts import current_runtime_artifacts


def canonical(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":"))


def digest(value):
    return hashlib.sha256(canonical(value).encode()).hexdigest()


class ReviewSummaryAttempt(StrictModel):
    checkpoint_id: str | None = None
    attempt_id: str
    status: Literal['completed', 'failed', 'checkpoint_unavailable']
    durable: bool = False
    review: NoveltyPointReview
    partial_card_results: list[dict[str, Any]] = Field(default_factory=list)
    execution_issues: list[FailureEvent] = Field(default_factory=list)


def _rows(request, rows):
    from .evidence_reviewer import _compact_summary_rows
    rows = json.loads(canonical(rows))
    cards = [card.card_id for card in request.cards]
    indexed = [row.get('card_id') for row in rows]
    if len(indexed) != len(set(indexed)) or set(indexed) != set(cards):
        raise ValueError('summary checkpoint requires exactly one row for every request Card')
    if any(row.get('status') not in {'completed', 'failed'} for row in rows):
        raise ValueError('summary checkpoint contains unfinished Card rows')
    _compact_summary_rows(request, rows)  # Original binding/reference checks.
    return rows


def _source_snapshot(request, rows, output_root):
    """No network or agent Reader call; verify local files and exact historical reads."""
    gate = validate_card_integrity(request.cards, evidence=request.evidence,
        tasks=request.tasks, novelty_points=[request.novelty_point],
        paper_id=request.subject_paper_id, reference_store=ReferenceStore(output_root))
    if gate.rejected:
        raise ValueError('summary checkpoint original Evidence failed synthesis provenance gate')
    snapshot = {}

    def source(namespace, artifact_id, work_id):
        store = reference_store_for_artifact_namespace(namespace, output_root=output_root)
        artifact, _, raw = store.verify_artifact_file(request.subject_paper_id, artifact_id)
        if artifact.work_id != work_id:
            raise ValueError('summary checkpoint Artifact Work changed')
        manifest = store.load_manifest(request.subject_paper_id)
        work = next(item for item in manifest.works if item.work_id == work_id)
        record = next((item for item in manifest.source_records if item.source_record_id == artifact.source_record_id), None)
        snapshot[f'{namespace}:{artifact_id}'] = {
            'artifact': artifact.model_dump(mode='json'), 'work': work.model_dump(mode='json'),
            'source_record': record.model_dump(mode='json') if record else None,
        }
        return store, artifact, raw.decode('utf-8')

    for evidence in request.evidence:
        provenance = evidence.provenance
        namespace = provenance.get('artifact_namespace', 'research_reference')
        store, artifact, text = source(namespace, evidence.artifact_id, evidence.work_id)
        start, end = provenance.get('read_char_start'), provenance.get('read_char_end')
        if not isinstance(start, int) or not isinstance(end, int) or not 0 <= start < end <= len(text):
            raise ValueError('summary checkpoint original Evidence lacks verifiable Reader range')
        read = store.read_document_slice(request.subject_paper_id, artifact_id=artifact.artifact_id,
                                         char_start=start, max_chars=end-start)
        if read.read_id != provenance.get('read_id'):
            raise ValueError('summary checkpoint original Evidence read_id mismatch')
        locator = evidence.locator
        if locator is None or locator.char_start is None or locator.char_end is None \
                or not start <= locator.char_start < locator.char_end <= end:
            raise ValueError('summary checkpoint original Evidence lacks a bound quote range')

    for row in rows:
        if row['status'] != 'completed':
            continue
        review = parse_card_review(row['review'])
        audits = {item.read_id: item for item in review.reader_observations}
        if len(audits) != len(review.reader_observations):
            raise ValueError('duplicate Reviewer Reader audit')
        # Revalidate all originally registered observations, including empty EOF.
        reads = {}
        for audit in audits.values():
            store, artifact, text = source(audit.namespace, audit.artifact_id, audit.work_id)
            current = store.read_document_slice(request.subject_paper_id, artifact_id=audit.artifact_id,
                char_start=audit.char_start, max_chars=max(1, audit.char_end-audit.char_start))
            if (current.read_id != audit.read_id or current.char_end != audit.char_end
                    or current.sha256 != audit.artifact_hash
                    or hashlib.sha256(current.text.encode()).hexdigest() != audit.text_sha256):
                raise ValueError('Reviewer Reader observation changed')
            reads[audit.read_id] = current
        for item in review.review_evidence:
            read = reads.get(item.read_id)
            if read is None:
                raise ValueError('incremental Evidence lacks original Reviewer Reader observation')
            if (item.artifact_id != read.artifact_id or item.namespace != read.namespace.value
                    or item.work_id != read.work_id or item.artifact_hash != read.sha256
                    or not read.char_start <= item.char_start < item.char_end <= read.char_end
                    or read.text[item.char_start-read.char_start:item.char_end-read.char_start] != item.exact_quote):
                raise ValueError('incremental Evidence differs from original Reader slice')
            expected = 'rev_ev_' + hashlib.sha256(
                f'{item.origin_card_id}\x1f{item.read_id}\x1f{item.char_start}\x1f{item.char_end}'.encode()).hexdigest()[:24]
            if expected != item.evidence_id:
                raise ValueError('incremental Evidence registration ID mismatch')
    return snapshot


def _configuration(reviewer):
    options = reviewer.model_options
    selected = {key: getattr(options, key, None) for key in
                ('temperature', 'max_tokens', 'timeout_seconds', 'response_format', 'tool_choice')} if options else {}
    profile = getattr(reviewer._client(), 'profile', None)
    identity = ({key:getattr(profile, key, None) for key in ('alias','provider','model','context_window')}
                if profile else {'client_type':type(reviewer._client()).__qualname__})
    if profile:
        identity['endpoint_sha256'] = hashlib.sha256(profile.base_url.encode()).hexdigest()
        identity['defaults_sha256'] = digest(profile.defaults)
    # New card-only controls do not affect recovery of already frozen card facts.
    # Outcome selection changes the summary wire even when prompts are frozen.
    summary_config = {key: value for key, value in asdict(reviewer.config).items()
                      if key not in {'controlled_reading', 'support_prompt_name', 'execution_mode', 'standard'}}
    if reviewer.config.execution_mode == 'standard':
        from .reviewer_standard import freeze_manifests
        manifests = freeze_manifests(reviewer)
        summary_config['standard'] = reviewer.config.standard.model_dump(mode='json')
        if options:
            selected['extra_body_sha256'] = digest(options.extra_body)
            selected['sampling_sha256'] = digest({'top_p': options.top_p, 'stop': options.stop})
        if profile:
            identity['supported_params'] = sorted(getattr(profile, 'supported_params', ()))
            identity['chat_sha256'] = digest(getattr(profile, 'chat', None))
            admission = getattr(profile, 'context_admission', None)
            identity['admission_sha256'] = digest(asdict(admission) if admission is not None else None)
        return {'reviewer': summary_config, 'model_options': selected, 'model_identity': identity,
                'summary_contract_version': 'standard_adoption_v1',
                'card_manifest': manifests['reviewer_card'], 'summary_manifest': manifests['reviewer_summary']}
    # Preserve the exact old key set for checkpoints written before execution_mode existed.
    return {'reviewer': summary_config, 'model_options': selected, 'model_identity':identity,
            'summary_contract_version': 'selected_outcome_v1',
            'summary_prompt_sha256': hashlib.sha256(reviewer._summary_checkpoint_prompt().encode()).hexdigest()}


def _budget_owner(runtime):
    # Reopening a different manager would silently replenish run-wide limits.
    if runtime is None:
        return None
    return {'paper_id': runtime.paper_id, 'run_id': runtime.run_id,
            'started_at': runtime.started_at.isoformat()}


class ReviewerSummaryCheckpoint:
    def __init__(self, request, *, output_root, run_id, checkpoint_id):
        if not run_id or not re.fullmatch('[0-9a-f]{32}', checkpoint_id):
            raise ValueError('explicit run_id and UUID checkpoint_id are required')
        self.request = NoveltyPointReviewRequest.model_validate(request).model_copy(deep=True)
        self.output_root, self.run_id, self.checkpoint_id = Path(output_root), run_id, checkpoint_id
        identity = {'request': self.request.model_dump(mode='json'), 'run_id': run_id}
        self.identity = identity
        self.directory = paper_workspace(request.subject_paper_id, output_root=output_root) / 'reviewer-checkpoints' / digest(identity) / checkpoint_id
        self.path = self.directory / 'checkpoint.json'

    @classmethod
    def create(cls, reviewer, request, rows, *, output_root, run_id):
        session = cls(request, output_root=output_root, run_id=run_id, checkpoint_id=uuid.uuid4().hex)
        rows = _rows(session.request, rows)
        sources = _source_snapshot(session.request, rows, output_root)
        standard = reviewer.config.execution_mode == 'standard'
        payload = {'schema_version': 2 if standard else 1, 'checkpoint_id': session.checkpoint_id,
            **session.identity, 'card_results': rows, 'source_snapshot': sources,
            'configuration': _configuration(reviewer),
            'summary_input_date': reviewer.config.summary_input_date or datetime.now(timezone.utc).date().isoformat(),
            'max_recovery_attempts': 1}
        if standard:
            runtime = current_runtime_artifacts()
            payload.update(permission_version='card_feature_evidence_v1',
                budget_owner=_budget_owner(runtime),
                expires_at=time.time() + reviewer.config.summary_timeout_seconds,
                recovery='summary_only', last_seq=runtime.trajectory_last_seq if runtime is not None else None)
        payload['content_sha256'] = digest(payload)
        session.directory.mkdir(parents=True, exist_ok=False)
        _atomic_write_json(session.path, payload)
        session.payload = payload
        return session

    @classmethod
    def load(cls, reviewer, request, *, output_root, run_id, checkpoint_id):
        session = cls(request, output_root=output_root, run_id=run_id, checkpoint_id=checkpoint_id)
        payload = json.loads(session.path.read_text(encoding='utf-8'))
        checksum = payload.pop('content_sha256', None)
        standard = reviewer.config.execution_mode == 'standard'
        if checksum != digest(payload) or payload.get('schema_version') != (2 if standard else 1):
            raise ValueError('summary checkpoint content hash/schema mismatch')
        if standard and (payload.get('permission_version') != 'card_feature_evidence_v1'
                         or payload.get('recovery') != 'summary_only'):
            raise ValueError('summary checkpoint permission or recovery contract mismatch')
        if payload.get('checkpoint_id') != checkpoint_id or any(payload.get(key) != value for key,value in session.identity.items()):
            raise ValueError('summary checkpoint request/run scope mismatch')
        if payload.get('configuration') != _configuration(reviewer):
            raise ValueError('summary checkpoint model/prompt/configuration changed; explicit new experiment required')
        rows = _rows(session.request, payload['card_results'])
        if _source_snapshot(session.request, rows, output_root) != payload['source_snapshot']:
            raise ValueError('summary checkpoint source metadata changed')
        payload['content_sha256'] = checksum
        session.payload = payload
        return session

    def _previous_budget(self, prior):
        """A recovery starts a fresh summary context under the remaining original limits."""
        if not prior.is_file() or not (prior.parent / 'state.json').is_file():
            raise ValueError('no reconciled initial summary result')
        state = json.loads((prior.parent / 'state.json').read_text(encoding='utf-8'))
        value = json.loads(prior.read_text(encoding='utf-8'))
        if (state.get('status') != 'failed' or state.get('attempt_id') != 'initial'
                or state.get('checkpoint_sha256') != self.payload['content_sha256']
                or state.get('result_sha256') != digest(value)):
            raise ValueError('unverified summary attempt or budget')
        previous = ReviewSummaryAttempt.model_validate(value)
        usage = previous.review.summary_harness_state
        if (previous.checkpoint_id != self.checkpoint_id or previous.attempt_id != 'initial' or not previous.durable
                or previous.partial_card_results != self.payload['card_results']
                or previous.status != 'failed' or usage.get('stage') != 'incomplete'
                or usage.get('execution_mode') != 'standard' or not usage.get('stop_reason')
                or usage.get('stop_reason') in {'record_failed', 'dispatch_unresolved'}):
            raise ValueError('no recoverable summary boundary')
        if not isinstance(usage.get('tool_counts'), dict):
            raise ValueError('missing summary tool budget')
        counts = [usage.get('model_calls_used'), usage.get('read_chars'), *usage['tool_counts'].values()]
        if any(type(n) is not int or n < 0 for n in counts):
            raise ValueError('invalid summary budget')
        return usage

    async def attempt(self, reviewer, *, recovery=False):
        # Exclusive directory reservation prevents concurrent retries and snapshot overwrite.
        attempt_id = 'recovery-1' if recovery else 'initial'
        prior = self.directory / 'initial' / 'result.json'
        if recovery and prior.exists() and json.loads(prior.read_text()).get('status') == 'completed':
            raise ValueError('summary already completed; recovery cannot resample a valid result')
        standard = self.payload['schema_version'] == 2
        if standard != (reviewer.config.execution_mode == 'standard'):
            raise ValueError('summary checkpoint execution mode changed')
        kwargs = {'_input_date': self.payload['summary_input_date']}
        if standard:
            runtime = current_runtime_artifacts()
            if self.payload.get('budget_owner', {}) != _budget_owner(runtime):
                raise ValueError('cannot verify the original run-wide summary budget')
            seq = self.payload['last_seq']
            if seq is not None and (runtime.trajectory_last_seq is None or runtime.trajectory_last_seq < seq):
                raise ValueError('original summary trajectory is unavailable')
            if self.payload['configuration'] != _configuration(reviewer):
                raise ValueError('summary checkpoint configuration changed')
            kwargs.update(_expected_manifest=self.payload['configuration']['summary_manifest'],
                          _source_snapshot=self.payload['source_snapshot'],
                          _source_root=self.output_root,
                          _expires_at=self.payload['expires_at'],
                          _prior=self._previous_budget(prior) if recovery else None)
        attempt_dir = self.directory / attempt_id
        attempt_dir.mkdir(exist_ok=False)
        rows = self.payload['card_results']
        _atomic_write_json(attempt_dir / 'state.json', {'status':'running',
            'checkpoint_sha256':self.payload['content_sha256'], 'attempt_id':attempt_id})
        try:
            review = await reviewer.summarize_reviews(self.request, rows, **kwargs)
        except BaseException as exc:
            # Cancellation must propagate; recording it cannot erase card results.
            try:
                _atomic_write_json(attempt_dir / 'state.json', {'status':'cancelled' if isinstance(exc, asyncio.CancelledError) else 'failed',
                    'error_type':type(exc).__name__, 'checkpoint_sha256':self.payload['content_sha256'],
                    'attempt_id':attempt_id})
            except OSError:
                pass
            raise
        failed = review.incomplete_reason in {'technical_error', 'budget_exhausted'}
        if standard and review.summary_harness_state.get('stage') == 'complete':
            # A valid disposition may still report limits inherited from an unfinished card.
            failed = False
        result = ReviewSummaryAttempt(checkpoint_id=self.checkpoint_id, attempt_id=attempt_id,
            status='failed' if failed else 'completed', durable=True, review=review,
            partial_card_results=rows, execution_issues=review.execution_issues)
        try:
            value = result.model_dump(mode='json')
            _atomic_write_json(attempt_dir / 'result.json', value)
            _atomic_write_json(attempt_dir / 'state.json', {'status':result.status,
                **({'result_sha256': digest(value)} if standard else {}),
                'checkpoint_sha256':self.payload['content_sha256'], 'attempt_id':attempt_id})
        except OSError:
            issue = make_failure(FailureCode.SUMMARY_RESULT_WRITE,
                scope=FailureScope(paper_id=self.request.subject_paper_id, run_id=self.run_id,
                                   point_id=self.request.novelty_point.point_id),
                message='Summary attempt result persistence failed; original checkpoint remains')
            result = result.model_copy(update={'durable':False,
                'execution_issues':[*result.execution_issues, issue]})
        return result
