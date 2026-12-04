"""The standard Reader only receives rights from the current discovery scope."""

import pytest

from novelty_agent_framework.persistence import ReferenceStore, SubjectReferenceStore, read_only_references
from novelty_agent_framework.schemas import ResearcherToolObservation
from novelty_agent_framework.schemas.failures import RecoveryDecision
from novelty_agent_framework.schemas.research import TargetPaperIdentity
from novelty_agent_framework.tools.read_access import ReadAccess, RESEARCH, SUBJECT
from novelty_agent_framework.tools.reference_reader import ReferenceArtifactReaderTool
from test_reader_namespace_chain import _scope, _put, PAPER_ID


@pytest.fixture
def materials(tmp_path):
    research = ReferenceStore(tmp_path)
    for store, text in ((research, "research"), (SubjectReferenceStore(tmp_path), "reference")):
        _put(store, work_id="W1", artifact_id="A1", title="Prior work", text=text)
    return ReferenceArtifactReaderTool(research)


def database(materials, *, scope=None, requested=(), succeeded=True):
    scope = scope or _scope()
    manifest = materials.reference_store.load_manifest(scope.subject_paper_id)
    record = manifest.source_records[0]
    rid = record.source_record_id
    # Replaying discovery must not silently grant artifacts registered by a later read.
    artifacts = [a for a in manifest.artifacts if a.source_record_id == rid
                 and not a.source_field and a.provenance.get("material_representation") != "parsed"]
    row = {"source_record_id": rid, "work_id": record.work_id, "title": record.title,
           "source_id": record.source_id, "access_status": record.access_status,
           "artifact_ids": [a.artifact_id for a in artifacts]}
    bundle = {
        "bundle_id": "fixture", "producer": "fixture",
        "works": [w.model_dump(mode="json") for w in manifest.works],
        "source_records": [record.model_dump(mode="json")],
        "artifacts": [a.model_dump(mode="json") for a in artifacts],
        "search_executions": [] if requested else [{
            "execution_id": "q", "run_id": scope.run_id, "tool_name": "database_search",
            "source_id": record.source_id, "query": "prior",
            "parameters": {"task_id": scope.research_task.task_id, "novelty_point_id": scope.novelty_point.point_id},
            "started_at": "2026-01-01T00:00:00Z", "status": "succeeded",
            "results": [{"source_record_id": rid, "rank": 1}],
        }],
    }
    return ResearcherToolObservation(
        tool_name="database_search", succeeded=succeeded,
        arguments={"source_id": record.source_id, "full_text_source_record_ids": list(requested)},
        payload={"database_search_result": {"source_id": record.source_id, "results": [row]},
                 "research_bundle": bundle},
    )


def reference():
    return ResearcherToolObservation(
        tool_name="reference_search", succeeded=True,
        payload={"reference_search_result": {"query": "prior", "results": [{
            "reference_id": "ref", "work_id": "W1", "title": "Prior work", "score": 1,
            "artifact_handles": [{"namespace": SUBJECT, "artifact_id": "A1"}],
        }]}},
    )


def test_grants_are_atomic_scope_bound_and_namespace_specific(materials):
    scope = _scope()
    access = ReadAccess(materials, scope=scope)
    grant = (RESEARCH, "A1", "src_W1", "W1")
    access.observe(database(materials, succeeded=False), scope=scope)
    with pytest.raises(PermissionError):
        access.observe(database(materials), scope=scope.model_copy(update={"run_id": "other"}))
    bad = database(materials)
    rows = bad.payload["database_search_result"]["results"]
    rows.append({**rows[0], "artifact_ids": ["missing"]})
    with pytest.raises(PermissionError):
        access.observe(bad, scope=scope)
    assert not access(*grant)
    assert not access.known_record("namespace-test", "src_W1")
    access.observe(reference(), scope=scope)
    assert access(SUBJECT, *grant[1:]) and not access(*grant)
    access.observe(database(materials), scope=scope)
    assert access(*grant)
    assert access.known_record("namespace-test", "src_W1")
    assert not access.known_record("other", "src_W1")
    store = materials.reference_store
    manifest = store.load_manifest(PAPER_ID)
    manifest.artifacts[0].version_label = "changed"
    manifest.source_records[0].abstract = "changed"
    store.persist_manifest(PAPER_ID, manifest)
    assert not access(*grant)
    assert not access.known_record("namespace-test", "src_W1")
    with pytest.raises(PermissionError):
        access.observe(database(materials), scope=scope)


def test_target_rechecked_against_manifest(materials):
    scope = _scope().model_copy(update={"target_identity": TargetPaperIdentity(title="Prior work")})
    access = ReadAccess(materials, scope=scope)
    with pytest.raises(PermissionError):
        access.observe(database(materials), scope=scope)


@pytest.mark.parametrize("change", ["missing_bundle", "other_point", "failed_route", "invented_artifact",
                                     "changed_original"])
def test_database_bundle_must_confirm_actual_route_and_material(materials, change):
    scope = _scope()
    result = database(materials)
    bundle = result.payload["research_bundle"]
    route = bundle["search_executions"][0]
    if change == "missing_bundle":
        del result.payload["research_bundle"]
    elif change == "other_point":
        route["parameters"]["novelty_point_id"] = "other"
    elif change == "failed_route":
        route.update(status="failed", error="unavailable", results=[])
    elif change == "invented_artifact":
        bundle["artifacts"] = []
    else:
        bundle["artifacts"][0]["sha256"] = "0" * 64
    access = ReadAccess(materials, scope=scope)
    with pytest.raises(PermissionError):
        access.observe(result, scope=scope)
    assert not access.known_record("namespace-test", "src_W1")


def test_recovery_binds_only_requested_handles(materials):
    scope = _scope().model_copy(update={"recovery": RecoveryDecision(
        point_id="NP-NS", action="read_artifact", reason="reread",
        artifacts=[{"namespace": SUBJECT, "artifact_id": "A1"}],
    )})
    access = ReadAccess(materials, scope=scope)
    assert access(SUBJECT, "A1", "src_W1", "W1")
    assert not access(SUBJECT, None, "src_W1", "W1")
    with pytest.raises(PermissionError):
        access.observe(database(materials), scope=scope)
    assert not access(RESEARCH, "A1", "src_W1", "W1")


def test_fetch_recovery_only_grants_material_returned_for_the_bound_record(materials):
    scope = _scope().model_copy(update={"recovery": RecoveryDecision(
        point_id="NP-NS", action="fetch_fulltext", reason="acquire",
        source_id="namespace-test", source_record_ids=["src_W1"],
    )})
    access = ReadAccess(materials, scope=scope)
    assert access.known_record("namespace-test", "src_W1")
    for invalid in (database(materials), database(materials, requested=["other"])):
        with pytest.raises(PermissionError):
            access.observe(invalid, scope=scope)
    assert not access(RESEARCH, "A1", "src_W1", "W1")
    access.observe(database(materials, requested=["src_W1"]), scope=scope)
    assert access(RESEARCH, "A1", "src_W1", "W1")
    assert not access(RESEARCH, None, "src_W1", "W1")
    store = materials.reference_store
    manifest = store.load_manifest(PAPER_ID)
    manifest.source_records[0].external_id = "changed"
    store.persist_manifest(PAPER_ID, manifest)
    assert not access.known_record("namespace-test", "src_W1")


def test_restore_requires_a_trusted_digest_scope_and_unchanged_originals(materials):
    scope = _scope()
    def fresh(invocation="one"):
        return ReadAccess(materials, scope=scope, invocation_id=invocation)

    access = fresh()
    access.observe(reference(), scope=scope)
    access.observe(database(materials), scope=scope)
    saved = access.snapshot()
    digest = access.snapshot_sha256(saved)
    restored = fresh()
    restored.restore(saved, expected_sha256=digest)
    assert restored.snapshot() == saved
    assert restored.known_record("namespace-test", "src_W1")
    assert restored(SUBJECT, "A1", "src_W1", "W1")
    with pytest.raises(PermissionError):
        fresh("other").restore(saved, expected_sha256=digest)
    with pytest.raises(PermissionError):
        fresh().restore(saved, expected_sha256="0" * 64)
    _, path, _ = materials.reference_store.verify_artifact_file(PAPER_ID, "A1")
    path.write_text("tampered")
    failed = fresh()
    with pytest.raises((ValueError, PermissionError)):
        failed.restore(saved, expected_sha256=digest)
    assert failed.snapshot()["grants"] == []


def test_restore_rechecks_recovery_and_origin_even_for_a_consistently_hashed_file(materials):
    scope = _scope().model_copy(update={"recovery": RecoveryDecision(
        point_id="NP-NS", action="read_artifact", reason="reread",
        artifacts=[{"namespace": SUBJECT, "artifact_id": "A1"}],
    )})
    access = ReadAccess(materials, scope=scope, invocation_id="one")
    saved = access.snapshot()
    access.restore(saved, expected_sha256=access.snapshot_sha256(saved))
    rogue = ReadAccess(materials, scope=_scope())
    rogue.observe(database(materials), scope=_scope())
    saved["grants"].extend(rogue.snapshot()["grants"])
    with pytest.raises(PermissionError):
        access.restore(saved, expected_sha256=access.snapshot_sha256(saved))
    assert not access(RESEARCH, "A1", "src_W1", "W1")


def test_history_rechecks_unread_granted_bytes_and_never_reissues_a_removed_grant(materials):
    access = ReadAccess(materials, scope=_scope())
    observations = [database(materials), reference()]
    for observation in observations:
        access.observe(observation, scope=_scope())
    saved = access.snapshot()
    with read_only_references():
        access.revalidate_history(observations, web_records=set())
    assert access.snapshot() == saved
    store = SubjectReferenceStore(materials.reference_store.output_root)
    _, path, original = store.verify_artifact_file(PAPER_ID, "A1")
    path.write_text("unread version changed")
    with read_only_references(), pytest.raises(ValueError):
        access.revalidate_history(observations, web_records=set())
    path.write_bytes(original)
    access._grants.clear()
    with pytest.raises(PermissionError):
        access.observe(observations[0], scope=_scope())
    assert not access.snapshot()["grants"]


def test_reference_preview_without_any_readable_artifact_is_still_history(materials):
    access = ReadAccess(materials, scope=_scope())
    store = SubjectReferenceStore(materials.reference_store.output_root)
    manifest = store.load_manifest(PAPER_ID)
    record = manifest.source_records[0]
    observation = reference()
    row = observation.payload["reference_search_result"]["results"][0]
    row.update(artifact_handles=[], abstract_preview=record.abstract)
    access.observe(observation, scope=_scope())
    access.revalidate_history([observation], web_records=set())
    record.abstract = "changed preview"
    store.persist_manifest(PAPER_ID, manifest)
    with pytest.raises(PermissionError):
        access.revalidate_history([observation], web_records=set())
