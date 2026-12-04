"""Invocation-local permissions derived from verified search and acquisition results."""

from __future__ import annotations

from copy import deepcopy
from hashlib import sha256

from ..core.target_paper_identity import match_target
from ..persistence import reference_store_for_artifact_namespace
from ..schemas import (
    ArtifactNamespace, BrowserResult, DatabaseSearchResult, ReferenceSearchResult,
    ResearchBundle, ResearcherToolObservation, SearchExecutionStatus, TaskResearchRequest,
)
from ..schemas.failures import RecoveryAction
from ..schemas.materials import canonical_material_json
from .reference_reader import ReferenceArtifactReaderTool


RESEARCH = ArtifactNamespace.RESEARCH_REFERENCE
SUBJECT = ArtifactNamespace.SUBJECT_REFERENCE


class Catalog:
    """A fresh manifest view. Resolve the namespace before inspecting any ID."""

    def __init__(self, reader, scope, namespace):
        self.store = reference_store_for_artifact_namespace(
            namespace, output_root=reader.reference_store.output_root,
        )
        self.manifest = self.store.load_manifest(scope.subject_paper_id)
        if self.manifest.subject_paper_id != scope.subject_paper_id:
            raise PermissionError("wrong paper")
        self.target = scope.target_identity
        self.artifacts = {a.artifact_id: a for a in self.manifest.artifacts}
        self.records = {r.source_record_id: r for r in self.manifest.source_records}
        self.works = {w.work_id: w for w in self.manifest.works}
        if (len(self.artifacts), len(self.records), len(self.works)) != (
            len(self.manifest.artifacts), len(self.manifest.source_records), len(self.manifest.works)
        ):
            raise PermissionError("ambiguous catalog")

    def check(self, work_id, record_id):
        work = self.works.get(work_id)
        record = self.records.get(record_id)
        if not work or (record_id is not None and (not record or record.work_id != work_id)):
            raise PermissionError("unknown or inconsistent material")
        if self.target and any(
            match_target(self.target, item.model_dump(mode="json"))
            for item in (work, record) if item is not None
        ):
            raise PermissionError("target paper is excluded")
        return record

    def artifact(self, artifact_id):
        artifact = self.artifacts.get(artifact_id)
        if artifact is None:
            raise PermissionError("unknown material")
        self.check(artifact.work_id, artifact.source_record_id)
        return artifact

    def version(self, artifact_id, record_id, work_id):
        record = self.check(work_id, record_id)
        source = (record.source_id, record.external_id) if record else None
        if artifact_id is None:
            if record is None:
                raise PermissionError("missing candidate")
            body = record.abstract or ""
        else:
            artifact = self.artifact(artifact_id)
            if (artifact.work_id, artifact.source_record_id) != (work_id, record_id):
                raise PermissionError("material belongs to a different source")
            body = artifact.model_dump(mode="json")
        return sha256(canonical_material_json([record_id, work_id, source, body])).hexdigest()


class ReadAccess:
    """Call observe only for verified outputs of the bound invocation's registry.

    An explicit recovery grant pins existing material at construction. New grants
    are staged together and take effect only after all their bindings check out.
    """

    def __init__(self, reader: ReferenceArtifactReaderTool, *, scope: TaskResearchRequest,
                 invocation_id: str | None = None):
        self.reader = reader
        self.scope = scope.model_copy(deep=True)
        self.invocation_id = invocation_id
        self._grants = {}
        self._fetch_targets = {}
        recovery = self.scope.recovery
        if recovery and recovery.action == RecoveryAction.FETCH_FULLTEXT:
            catalog = Catalog(reader, self.scope, RESEARCH)
            for rid in recovery.source_record_ids:
                record = catalog.records.get(rid)
                if record is None or record.source_id != recovery.source_id:
                    raise PermissionError("unbound acquisition recovery")
                catalog.check(record.work_id, rid)
                self._fetch_targets[rid] = (record.source_id, record.work_id, record.external_id)
        if recovery and recovery.action in (RecoveryAction.READ_ARTIFACT, RecoveryAction.FETCH_FULLTEXT):
            for ref in recovery.artifacts:
                ns = ArtifactNamespace(ref.namespace)
                catalog = Catalog(reader, self.scope, ns)
                artifact = catalog.artifact(ref.artifact_id)
                key = (ns, ref.artifact_id, artifact.source_record_id, artifact.work_id)
                self._grants[key] = (catalog.version(*key[1:]), "recovery")
        self._issued = self.snapshot_sha256(self.snapshot())

    @staticmethod
    def snapshot_sha256(snapshot: dict) -> str:
        return sha256(canonical_material_json(snapshot)).hexdigest()

    def snapshot(self) -> dict:
        """Pin authority for comparison with independently restored discovery records."""
        grants = [
            {"namespace": ns.value, "artifact_id": aid, "source_record_id": rid,
             "work_id": wid, "version": version, "origin": origin}
            for (ns, aid, rid, wid), (version, origin) in self._grants.items()
        ]
        return {
            "permission_version": 1, "invocation_id": self.invocation_id,
            "scope_sha256": self.snapshot_sha256(self.scope.model_dump(mode="json")),
            "grants": sorted(grants, key=canonical_material_json),
            "fetch_targets": {rid: list(binding) for rid, binding in self._fetch_targets.items()},
        }

    def verify_snapshot(self, snapshot: dict) -> None:
        if (snapshot != self.snapshot() or self.snapshot_sha256(snapshot) != self._issued
                or any(not self(*key) for key in self._grants)):
            raise PermissionError("Reader discovery grants or material versions changed")
        if any(not self.known_record(target[0], rid) for rid, target in self._fetch_targets.items()):
            raise PermissionError("Reader recovery target changed")

    def revalidate_history(self, observations, *, web_records):
        """Check discovery projections, including leads that never issued a Reader page.

        Do not replay observe(). A deleted grant must stay deleted. Acquisition
        may add artifacts, attach a Work to a web lead or improve access status.
        """
        catalogs = {}

        def catalog(ns):
            if ns not in catalogs:
                catalogs[ns] = Catalog(self.reader, self.scope, ns)
            return catalogs[ns]

        def require(key):
            if key not in self._grants:
                raise PermissionError("historical discovery grant revoked")

        self.verify_snapshot(self.snapshot())
        for key in self._grants:
            ns, aid, _, _ = key
            if aid is not None:
                catalog(ns).store.verify_artifact_file(self.scope.subject_paper_id, aid)

        for observation in observations:
            if not observation.succeeded:
                continue
            payload = observation.payload
            if observation.tool_name == "database_search":
                records = {row["source_record_id"]: row for row in payload["research_bundle"].get("source_records", ())}
                for row in payload["database_search_result"]["results"]:
                    rid, wid = row["source_record_id"], row["work_id"]
                    current = catalog(RESEARCH)
                    record = current.check(wid, rid)
                    _check_work(current.works[wid], row)
                    original = records[rid]
                    fields = ("source_id", "external_id", "source_kind", "title", "authors", "publication_year",
                              "identifiers", "abstract", "landing_url", "full_text_url")
                    values = record.model_dump(mode="json", include=set(fields))
                    if any(values[k] != original.get(k, [] if k in {"authors", "identifiers"} else None)
                           for k in fields):
                        raise PermissionError("database candidate changed")
                    if record.access_status not in (row["access_status"], "full_text_acquired"):
                        raise PermissionError("database candidate access changed")
                    if not self._fetch_targets:
                        require((RESEARCH, None, rid, wid))
                    for aid in (*row.get("artifact_ids", ()), *row.get("full_text_artifact_ids", ())):
                        require((RESEARCH, aid, rid, wid))
            elif observation.tool_name == "reference_search":
                for row in payload["reference_search_result"]["results"]:
                    current = catalog(SUBJECT)
                    wid = row["work_id"]
                    current.check(wid, None)
                    _check_work(current.works[wid], row)
                    # ReferenceSearchTool displays the last matching record's preview.
                    record = next((r for r in reversed(current.manifest.source_records) if r.work_id == wid), None)
                    preview = record.abstract[:500] if record and record.abstract else None
                    if "abstract_preview" in row and row["abstract_preview"] != preview:
                        raise PermissionError("reference preview changed")
                    for handle in row["artifact_handles"]:
                        aid = handle["artifact_id"]
                        require((SUBJECT, aid, current.artifact(aid).source_record_id, wid))
            elif observation.tool_name == "web_search":
                for row in payload.get("source_records", ()):
                    rid = row["source_record_id"]
                    record = catalog(RESEARCH).records.get(rid)
                    if (rid not in web_records or record is None
                            or any(getattr(record, k) != row.get(k) for k in (
                                "source_id", "source_kind", "external_id", "title", "landing_url", "full_text_url"))
                            or any(record.raw_metadata.get(k) != row.get("raw_metadata", {}).get(k)
                                   for k in ("search_snippet", "published_at", "source_name"))):
                        raise PermissionError("web lead changed")
            elif observation.tool_name == "browser":
                result = payload["browser_result"]
                rid = result["source_record_id"]
                if rid not in web_records:
                    raise PermissionError("web lead revoked")
                for artifact in result["artifacts"]:
                    require((RESEARCH, artifact["artifact_id"], rid, result["work_id"]))

    def restore(self, snapshot: dict, *, expected_sha256: str) -> None:
        """Restore only from an independently authenticated invocation checkpoint.

        The caller must bind the digest to the current permission configuration.
        This method is never an agent tool. The snapshot alone cannot authorize a read.
        """
        if not self.invocation_id or any(origin != "recovery" for _, origin in self._grants.values()):
            raise PermissionError("restore requires a fresh, named invocation")
        saved = deepcopy(snapshot)
        if self.snapshot_sha256(saved) != expected_sha256:
            raise PermissionError("Reader permission checkpoint digest mismatch")
        current = self.snapshot()
        if any(saved.get(k) != v for k, v in current.items() if k != "grants"):
            raise PermissionError("Reader checkpoint scope or permission version changed")
        grants = {}
        catalogs = {}
        try:
            for row in saved["grants"]:
                ns = ArtifactNamespace(row["namespace"])
                aid, rid, wid = row["artifact_id"], row["source_record_id"], row["work_id"]
                key = (ns, aid, rid, wid)
                origin = row["origin"]
                if ns not in catalogs:
                    catalogs[ns] = Catalog(self.reader, self.scope, ns)
                catalog = catalogs[ns]
                if key in grants or catalog.version(aid, rid, wid) != row["version"]:
                    raise PermissionError("duplicate grant or changed material")
                if origin == "recovery":
                    if key not in self._grants:
                        raise PermissionError("unbound recovery material")
                else:
                    source_id = catalog.records[rid].source_id if rid else None
                    self._check_discovery(origin, source_id)
                    if (ns != (SUBJECT if origin == "reference_search" else RESEARCH)
                            or (origin != "database_search" and aid is None)
                            or (origin != "reference_search" and rid is None)
                            or (self._fetch_targets and (aid is None or not self.known_record(source_id, rid)))):
                        raise PermissionError("grant outside discovery scope")
                if aid is not None:
                    catalog.store.verify_artifact_file(self.scope.subject_paper_id, aid)
                grants[key] = (row["version"], origin)
        except (KeyError, TypeError, OSError) as exc:
            raise PermissionError("invalid or unavailable Reader permission") from exc
        if not self._grants.items() <= grants.items():
            raise PermissionError("Reader checkpoint omits bound recovery material")
        if any(not self.known_record(target[0], rid) for rid, target in self._fetch_targets.items()):
            raise PermissionError("Reader recovery target changed")
        self._grants = grants
        self._issued = self.snapshot_sha256(self.snapshot())

    def __call__(self, namespace, artifact_id, source_record_id, work_id) -> bool:
        key = (namespace, artifact_id, source_record_id, work_id)
        if key not in self._grants:
            return False
        try:
            return Catalog(self.reader, self.scope, namespace).version(*key[1:]) == self._grants[key][0]
        except (OSError, ValueError):
            return False

    def known_record(self, source_id: str, source_record_id: str) -> bool:
        """Allow a database fetch only for a bound, same-provider candidate."""
        try:
            catalog = Catalog(self.reader, self.scope, RESEARCH)
            record = catalog.records.get(source_record_id)
            if record is None or record.source_id != source_id:
                return False
            catalog.check(record.work_id, source_record_id)
            recovery = self.scope.recovery
            if recovery and recovery.action == RecoveryAction.FETCH_FULLTEXT:
                return self._fetch_targets.get(source_record_id) == (
                    record.source_id, record.work_id, record.external_id,
                )
            return self(RESEARCH, None, source_record_id, record.work_id)
        except (OSError, ValueError):
            return False

    def _check_discovery(self, name, source_id):
        if name not in {"reference_search", "browser", "database_search"}:
            raise ValueError("tool cannot grant Reader access")
        recovery = self.scope.recovery
        if not recovery or recovery.action in (RecoveryAction.RESEARCH_GAP, RecoveryAction.REPLAN_QUERY):
            return
        if name != "database_search" or recovery.action not in (
            RecoveryAction.FETCH_FULLTEXT, RecoveryAction.CHANGE_PROVIDER, RecoveryAction.RETRY_REQUEST,
        ) or source_id != recovery.source_id:
            raise PermissionError("discovery outside recovery permission")

    def _check_bundle(self, bundle, result, requested):
        """Cross-check the production discovery projection against actual route executions."""
        task = self.scope.research_task
        found = set(requested)
        for execution in bundle.search_executions:
            if (execution.run_id != self.scope.run_id or execution.source_id != result.source_id
                    or execution.parameters.get("task_id") != task.task_id
                    or execution.parameters.get("novelty_point_id") != task.novelty_point_id):
                raise PermissionError("search execution outside this task")
            if execution.status in (SearchExecutionStatus.SUCCEEDED, SearchExecutionStatus.PARTIAL):
                found.update(item.source_record_id for item in execution.results)
        if not result.results:
            return
        catalog = Catalog(self.reader, self.scope, RESEARCH)
        records = {r.source_record_id: r for r in bundle.source_records}
        artifacts = {a.artifact_id: a for a in bundle.artifacts}
        if len(records) != len(bundle.source_records) or len(artifacts) != len(bundle.artifacts):
            raise PermissionError("ambiguous discovery bundle")
        for row in result.results:
            rid = row.source_record_id
            recorded = records.get(rid)
            actual = catalog.check(row.work_id, rid)
            if (rid not in found or recorded is None or recorded.work_id != row.work_id
                    or recorded.source_id != row.source_id or recorded.external_id != actual.external_id
                    or recorded.abstract != actual.abstract):
                raise PermissionError("candidate is not bound to its acquisition or search execution")
            for aid in set(row.artifact_ids + row.full_text_artifact_ids):
                material = catalog.artifact(aid)
                if (material.source_record_id != rid or material.work_id != row.work_id
                        or artifacts.get(aid) != material):
                    raise PermissionError("material differs from discovery")
        return catalog

    def observe(self, observation: ResearcherToolObservation, *, scope: TaskResearchRequest) -> None:
        if scope != self.scope:
            raise PermissionError("discovery belongs to another invocation")
        if not observation.succeeded or observation.error:
            return
        if self.snapshot_sha256(self.snapshot()) != self._issued:
            raise PermissionError("cannot reissue a revoked grant")
        name = observation.tool_name
        payload = observation.payload
        recovery = self.scope.recovery
        self._check_discovery(name, observation.arguments.get("source_id"))
        namespace = SUBJECT if name == "reference_search" else RESEARCH
        grants = {}
        catalog = None

        def grant(artifact_id, record_id, work_id, *, source_id=None):
            nonlocal catalog
            catalog = catalog or Catalog(self.reader, self.scope, namespace)
            if namespace == SUBJECT:
                record_id = catalog.artifact(artifact_id).source_record_id
            version = catalog.version(artifact_id, record_id, work_id)
            if source_id and catalog.records[record_id].source_id != source_id:
                raise PermissionError("wrong provider")
            key = (namespace, artifact_id, record_id, work_id)
            if key in self._grants and self._grants[key][0] != version:
                raise PermissionError("discovery cannot silently replace an already bound version")
            grants[key] = self._grants.get(key, (version, name))

        if name == "reference_search":
            result = ReferenceSearchResult.model_validate(payload.get("reference_search_result"))
            for row in result.results:
                for handle in row.artifact_handles:
                    if handle.namespace != SUBJECT:
                        raise PermissionError("wrong reference namespace")
                    grant(handle.artifact_id, None, row.work_id)
        elif name == "browser":
            result = BrowserResult.model_validate(payload.get("browser_result"))
            if result.source_record_id != observation.arguments.get("source_record_id"):
                raise PermissionError("browser returned a different source")
            for item in result.artifacts:
                grant(item.artifact_id, result.source_record_id, result.work_id)
        elif name == "database_search":
            result = DatabaseSearchResult.model_validate(payload.get("database_search_result"))
            requested = set(observation.arguments.get("full_text_source_record_ids", []))
            if "research_bundle" not in payload:
                raise PermissionError("database discovery requires a verified bundle")
            catalog = self._check_bundle(ResearchBundle.model_validate(payload["research_bundle"]), result, requested)
            action = recovery.action if recovery else None
            fetch_only = action == RecoveryAction.FETCH_FULLTEXT
            if (result.source_id != observation.arguments.get("source_id")
                    or (fetch_only and not requested)
                    or (action in (RecoveryAction.RETRY_REQUEST, RecoveryAction.CHANGE_PROVIDER) and requested)
                    or any(not self.known_record(result.source_id, rid) for rid in requested)):
                raise PermissionError("unbound database request")
            for row in result.results:
                rid = row.source_record_id
                if row.source_id != result.source_id or (requested and rid not in requested):
                    raise PermissionError("unbound database result")
                if not fetch_only:
                    grant(None, rid, row.work_id, source_id=result.source_id)
                for aid in set(row.artifact_ids + row.full_text_artifact_ids):
                    grant(aid, rid, row.work_id, source_id=result.source_id)
        self._grants.update(grants)
        self._issued = self.snapshot_sha256(self.snapshot())


def _check_work(work, row):
    if any(k in row and row[k] != getattr(work, k) for k in ("title", "authors", "publication_year")):
        raise PermissionError("discovered work changed")
