"""Standard Reader contract at the existing registry and persisted-material boundary."""

import asyncio
import json

import pytest

from novelty_agent_framework.persistence import ReferenceStore
from novelty_agent_framework.schemas import ReferenceReadResult, ResearcherToolObservation
from novelty_agent_framework.schemas.research import TargetPaperIdentity
from novelty_agent_framework.tools.reference_reader import ReferenceArtifactReaderTool
from novelty_agent_framework.tools.researcher_registry import ResearcherToolRegistry
from novelty_agent_framework.tools.standard_reader import ReadAccess, StandardReaderTool
from test_full_text_record_reader import corpus
from test_reader_namespace_chain import PAPER_ID, _scope
from test_standard_read_access import database, materials, reference


ADDRESS = {"namespace": "research_reference", "artifact_id": "A1"}


def invoke(tool, **kwargs):
    registry = ResearcherToolRegistry([tool])
    args = registry.validate_arguments("reader", kwargs)
    observation = asyncio.run(registry.execute_validated(
        "reader", args, scope=tool.scope, before_dispatch=lambda: None,
    ))
    assert observation.payload["read_chars"] <= tool.requested_chars(args)
    return observation, registry.project_model_context("reader", observation)


def blocked(tool, **kwargs):
    registry = ResearcherToolRegistry([tool])
    args = registry.validate_arguments("reader", kwargs)
    problem = tool.preflight(args)
    assert problem and problem["code"] and problem["message"]
    with pytest.raises(PermissionError):
        asyncio.run(registry.execute_validated(
            "reader", args, scope=tool.scope, before_dispatch=lambda: pytest.fail("unauthorized dispatch"),
        ))
    return problem["allowed"]


def make_reader(materials, **kwargs):
    access = ReadAccess(materials, scope=_scope())
    for discovery in (database(materials), reference()):
        access.observe(discovery, scope=_scope())
    kwargs.setdefault("invocation_id", "fixture")
    return StandardReaderTool(materials, scope=_scope(), authorize=access, **kwargs)


def test_public_schema_exact_arguments_no_legacy_addresses(materials):
    reader = StandardReaderTool(ReferenceArtifactReaderTool(materials.reference_store, max_chars_per_read=12),
                                scope=_scope(), authorize=lambda *a: False, default_chars_per_read=8)
    schema = reader.args_schema.model_json_schema()
    assert schema["type"] == "object" and schema["additionalProperties"] is False
    assert not schema.keys() & {"oneOf", "anyOf", "allOf", "enum", "const", "not"}
    assert set(schema["properties"]) == {"namespace", "artifact_id", "char_start", "max_chars",
                                         "reads", "candidate", "next_ref"}
    assert schema["properties"]["max_chars"]["maximum"] == 12
    assert schema["properties"]["reads"]["maxItems"] == 4
    validate = reader.args_schema.model_validate
    odd = ' 中文\\\\n"é ' + "z" * 500
    assert validate({**ADDRESS, "artifact_id": odd}).artifact_id == odd
    assert reader.requested_chars(validate({"reads": [ADDRESS, {**ADDRESS, "max_chars": 12}]})) == 20
    for bad in (
        {}, {"artifact_id": "A1"}, {**ADDRESS, "raw_id": "x"}, {**ADDRESS, "next_ref": "x"},
        {**ADDRESS, "char_start": -1}, {**ADDRESS, "max_chars": True}, {**ADDRESS, "char_start": "1"},
        {**ADDRESS, "max_chars": 13}, {**ADDRESS, "candidate": None}, {"reads": []},
        {"reads": [ADDRESS] * 5}, {"reads": [ADDRESS], "max_chars": 1},
        {"next_ref": "x", "char_start": 0}, {"request": {}},
        {"candidate": {"source_record_id": "x", "part": "abstract", "raw_id": "a"}},
        {"candidate": {"source_record_id": "x", "part": "abstract", "continuation": {}}},
    ):
        with pytest.raises(ValueError):
            validate(bad)


def test_batch_order_same_bare_id_and_private_receipts(materials):
    seen = []
    def spans(read, *, source_record_id, candidate_page):
        seen.append((read, source_record_id, candidate_page))
        return [{"span_ref": "Q" + read.read_id, "start": 0, "end": len(read.text)}]

    reader = make_reader(materials, issue_spans=spans)
    observation, data = invoke(reader, reads=[
        {**ADDRESS, "max_chars": 3}, {**ADDRESS, "namespace": "subject_reference"},
        {**ADDRESS, "artifact_id": "other"},
    ])
    assert observation.succeeded and observation.payload["status"] == "partial"
    assert observation.payload["execution_issues"][0]["scope"]["artifact_id"] == "other"
    assert observation.payload["read_chars"] == 3 + len("reference")
    first, second, failed = data["items"]
    assert [first["text"], second["text"]] == ["res", "reference"]
    assert failed["error"]["code"] and "text" not in failed
    assert second["spans"][0]["span_ref"] == "Q" + second["read_id"]
    assert seen[0][1:] == ("src_W1", None)
    assert [r.text for r in reader.trusted_reads] == ["res", "reference"]
    assert [ReferenceReadResult.model_validate(r) for r in observation.payload["read_results"]] == list(reader.trusted_reads)
    assert "read_results" not in data
    _, continued = invoke(reader, next_ref=first["next_ref"])
    assert continued["text"] == "earch" and not continued["has_more"]
    assert continued["next_ref"] is None
    _, eof = invoke(reader, **ADDRESS, char_start=len("research"))
    assert eof["text"] == "" and eof["spans"] == []
    before = reader.snapshot()
    reader.revalidate_history()
    assert reader.snapshot() == before
    assert len(seen) == 3


def test_scope_revocation_and_changed_files_block_continuation_and_revalidation(materials):
    enabled = True
    reader = StandardReaderTool(materials, scope=_scope(), authorize=lambda *a: enabled)
    _, data = invoke(reader, **ADDRESS, max_chars=2)
    read, = reader.trusted_reads
    reader.revalidate(read)
    address = read.model_dump(mode="json", exclude={"text"})
    assert reader.reopen(address) == read
    with pytest.raises(ValueError):
        reader.reopen({**address, "read_id": "other"})
    next_ref = data["next_ref"]
    other = make_reader(materials)
    blocked(other, next_ref=next_ref)
    args = reader.args_schema.model_validate(ADDRESS)
    with pytest.raises(PermissionError):
        reader.check_target(args, scope=_scope().model_copy(update={"run_id": "other"}))
    enabled = False
    blocked(reader, next_ref=next_ref)
    with pytest.raises(PermissionError):
        reader.revalidate_history()
    with pytest.raises(PermissionError):
        reader.revalidate(read)
    with pytest.raises(PermissionError):
        reader.reopen(address)
    enabled = True
    _, path, _ = materials.reference_store.verify_artifact_file(PAPER_ID, "A1")
    path.write_text("changed")
    result, failure = invoke(reader, next_ref=next_ref)
    assert not result.succeeded and failure["reopen"] == ADDRESS
    with pytest.raises(ValueError):
        reader.revalidate(read)
    assert len(reader.trusted_reads) == 1


def test_target_denied_even_with_broad_callback(materials):
    scope = _scope().model_copy(update={"target_identity": TargetPaperIdentity(title="Prior work")})
    reader = StandardReaderTool(materials, scope=scope, authorize=lambda *a: True)
    blocked(reader, **ADDRESS)
    blocked(reader, candidate={"source_record_id": "src_W1", "part": "abstract"})


def test_abstract_pages_keep_exact_unicode_and_private_cursor(materials):
    store = materials.reference_store
    manifest = store.load_manifest(PAPER_ID)
    manifest.source_records[0].abstract = "中é\nend"
    store.persist_manifest(PAPER_ID, manifest)
    pages = []
    def spans(read, *, source_record_id, candidate_page):
        pages.append(candidate_page)
        return []

    reader = make_reader(materials, issue_spans=spans)
    candidate = {"source_record_id": "src_W1", "part": "abstract"}
    _, first = invoke(reader, candidate=candidate, max_chars=1)
    assert first["text"] == "中" and first["has_more"] and first["next_ref"]
    assert "continuation" not in first and pages[0]["continuation"]
    _, second = invoke(reader, next_ref=first["next_ref"])
    assert second["text"] == "é\nend"
    assert pages[1]["citations"][0]["locator"]["start"] == 1
    manifest = store.load_manifest(PAPER_ID)
    manifest.source_records[0].abstract = "changed"
    store.persist_manifest(PAPER_ID, manifest)
    blocked(reader, next_ref=first["next_ref"])


def test_multiple_full_text_materials_require_selection_and_preserve_locators(corpus, tmp_path):
    _, record, _ = corpus
    scope = _scope().model_copy(update={"subject_paper_id": "paper-1"})
    pages = []
    def spans(read, *, source_record_id, candidate_page):
        pages.append(candidate_page)
        return []

    base = ReferenceArtifactReaderTool(ReferenceStore(tmp_path))
    access = ReadAccess(base, scope=scope, invocation_id="full-pages")
    access.observe(database(base, scope=scope), scope=scope)
    reader = StandardReaderTool(base, scope=scope, authorize=access, issue_spans=spans)
    candidate = {"source_record_id": record.source_record_id, "part": "full_text"}
    options = blocked(reader, candidate=candidate)
    assert len(options["choices"]) == 2
    for choice in options["choices"]:
        _, first = invoke(reader, candidate=choice["candidate"], max_chars=3)
        assert first["has_more"] and first["next_ref"]
        _, rest = invoke(reader, next_ref=first["next_ref"])
        assert rest["char_start"] == first["char_end"]
        assert pages[-1]["handle"]["raw_id"] == choice["candidate"]["raw_id"]
        assert pages[-1]["citations"][0]["locator"]["origin"]["kind"] in {"html_xpath", "pdf_page"}
        reader.revalidate(reader.trusted_reads[-1])

    saved = json.loads(json.dumps(reader.snapshot()))
    reader.revalidate_history()
    assert reader.snapshot() == saved
    restored = ReadAccess(base, scope=scope, invocation_id="full-pages")
    restored.restore(saved["access"], expected_sha256=access.snapshot_sha256(saved["access"]))
    resumed = StandardReaderTool(base, scope=scope, authorize=restored)
    resumed.restore(saved, expected_sha256=reader.snapshot_sha256(saved))
    assert resumed.trusted_reads == reader.trusted_reads
    assert invoke(resumed, next_ref=first["next_ref"])[1]["text"] == rest["text"]


def test_checkpoint_requires_current_grants_and_atomic_reverification(materials):
    reader = make_reader(materials)
    candidate = {"source_record_id": "src_W1", "part": "abstract"}
    _, first = invoke(reader, candidate=candidate, max_chars=2)
    _, second = invoke(reader, next_ref=first["next_ref"], max_chars=1)
    invoke(reader, **ADDRESS, max_chars=1)
    snapshot = reader.snapshot()
    digest = reader.snapshot_sha256(snapshot)
    assert all("text" not in item["read"] for item in snapshot["pages"])
    fresh = make_reader(materials, issue_spans=lambda *a, **kw: pytest.fail("span reissue"))
    fresh.restore(snapshot, expected_sha256=digest)
    assert fresh.trusted_reads == reader.trusted_reads
    fresh.issue_spans = None
    assert invoke(fresh, next_ref=second["next_ref"])[1]["text"] == "earch"
    with pytest.raises(ValueError):
        fresh.restore(snapshot, expected_sha256=digest)
    no_grants = StandardReaderTool(materials, scope=_scope(), authorize=ReadAccess(materials, scope=_scope()),
                                   invocation_id="fixture")
    with pytest.raises(PermissionError):
        no_grants.restore(snapshot, expected_sha256=digest)
    changed = make_reader(materials, default_chars_per_read=2)
    with pytest.raises(ValueError):
        changed.restore(snapshot, expected_sha256=digest)
    with pytest.raises(ValueError):
        make_reader(materials, invocation_id="other").restore(snapshot, expected_sha256=digest)
    snapshot["pages"][1]["candidate_page"]["citations"][0]["block_id"] = "0" * 64
    failed = make_reader(materials)
    for expected in (digest, reader.snapshot_sha256(snapshot)):
        with pytest.raises(ValueError):
            failed.restore(snapshot, expected_sha256=expected)
        assert failed.trusted_reads == []
        blocked(failed, next_ref=first["next_ref"])


def test_browser_material_is_readable_without_evidence_rights(materials):
    scope = _scope()
    store = materials.reference_store
    manifest = store.load_manifest(PAPER_ID)
    artifact = manifest.artifacts[0]
    artifact.provenance["source_kind"] = "web_supplement"
    store.persist_manifest(PAPER_ID, manifest)
    access = ReadAccess(materials, scope=scope)
    access.observe(ResearcherToolObservation(
        tool_name="browser", succeeded=True, arguments={"source_record_id": "src_W1"},
        payload={"browser_result": {
            "source_record_id": "src_W1", "work_id": "W1",
            "artifacts": [artifact.model_dump(mode="json", include={
                "artifact_id", "role", "media_type", "content_extent",
            })],
        }},
    ), scope=scope)
    reader = StandardReaderTool(materials, scope=scope, authorize=access,
                                issue_spans=lambda *a, **kw: pytest.fail("web citation"))
    _, view = invoke(reader, **ADDRESS)
    assert view["text"] == "research" and view["spans"] == [] and view["limitation"]
    reader.revalidate_history()
    _, path, _ = store.verify_artifact_file(PAPER_ID, "A1")
    path.write_text("changed web lead")
    with pytest.raises(ValueError):
        reader.revalidate_history()


def test_native_loop_reserves_requested_chars_and_settles_only_actual_pages(materials):
    from novelty_agent_framework.core.standard_loop import (
        Completion, LoopLimits, Permit, Problem, Verified, run_standard,
    )
    from test_standard_loop import Client, DONE, call, reply

    reader = make_reader(materials, default_chars_per_read=10)
    def authorize(state, name, args):
        error = reader.preflight(args)
        return Problem(**error) if error else Permit(read_chars=reader.requested_chars(args))

    def verify(state, name, args, observation):
        return Verified(observation.payload["status"], read_chars=observation.payload["read_chars"])

    requests = [
        {**ADDRESS, "artifact_id": "unknown"}, ADDRESS, {**ADDRESS, "max_chars": 3},
        {"candidate": {"source_record_id": "src_W1", "part": "abstract"}, "max_chars": 2},
    ]
    batch = reply(*(call(str(i), json.dumps(args), "reader") for i, args in enumerate(requests)))
    result = asyncio.run(run_standard(
        client=Client(batch, DONE), registry=ResearcherToolRegistry([reader]), scope=reader.scope,
        messages=(), limits=LoopLimits(2, 4, max_read_chars=10), authorize=authorize, verify_result=verify,
        verify_completion=lambda state, draft: Completion(draft),
    ))
    assert result.status == "completed"
    assert [r.dispatched for r in result.state.records] == [False, True, False, True]
    assert result.state.read_chars == 10 and result.state.tool_counts == {"reader": 2}
    assert [r.text for r in reader.trusted_reads] == ["research", "re"]


def test_history_read_is_opt_in_scoped_and_cannot_issue_evidence(materials):
    from hashlib import sha256

    class Archive:
        enabled = True

        def check(self, ref):
            if not self.enabled or ref != "history":
                raise PermissionError

        def read(self, ref, *, char_start, max_chars):
            self.check(ref)
            source = "archived observation"
            text = source[char_start:char_start + max_chars]
            end = char_start + len(text)
            return {
                "text": text, "has_more": end < len(source), "total_chars": len(source),
                "next_char_start": end if end < len(source) else None,
                "sha256": sha256(source.encode()).hexdigest(), "trust": "external",
                "span_ref": "untrusted", "private": "not in projection",
            }

    args = {"archive_ref": "history", "max_chars": 4}
    with pytest.raises(ValueError):
        make_reader(materials).args_schema.model_validate(args)
    archive = Archive()
    reader = make_reader(materials, archive=archive, issue_spans=lambda *a, **kw: pytest.fail("history citation"))
    assert "archive_ref" in reader.args_schema.model_json_schema()["properties"]
    assert reader.args_schema.model_validate(args).model_dump(mode="json")["char_start"] == 0
    for mixed in ({**args, **ADDRESS}, {**args, "next_ref": "K"}, {**args, "reads": [ADDRESS]}):
        with pytest.raises(ValueError):
            reader.args_schema.model_validate(mixed)
    observation, first = invoke(reader, **args)
    assert first["text"] == "arch" and first["trust"] == "external"
    assert "private" not in first and "span_ref" not in first
    assert observation.payload["read_chars"] == 4
    reader.revalidate_archive(observation)
    assert not reader.trusted_reads and not reader.snapshot()["pages"]
    _, tail = invoke(reader, archive_ref="history", char_start=first["next_char_start"])
    assert tail["text"] == "ived observation" and not tail["has_more"]
    blocked(reader, archive_ref="other")
    validated = reader.args_schema.model_validate(args)
    archive.enabled = False
    with pytest.raises(PermissionError):
        reader.revalidate_archive(observation)
    blocked(reader, **args)
    revoked = asyncio.run(reader.ainvoke(validated, scope=reader.scope))
    assert not revoked.succeeded and revoked.payload["status"] == "denied"
    archive.enabled = True
    archive.read = lambda *a, **kw: {"text": "unverified"}
    invalid, view = invoke(reader, **args)
    assert not invalid.succeeded and invalid.payload["read_chars"] == 4
    assert "unverified" not in str(view)
