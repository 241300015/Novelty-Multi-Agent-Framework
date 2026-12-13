"""Offline reader equivalence microcheck. Run with PYTHONPATH=backend/src:tests:."""
import asyncio
import hashlib
import json
import tempfile
import time
from pathlib import Path
from unittest.mock import patch

from test_arxiv_materials import acquisition_tool, open_request, request

from novelty_agent_framework.schemas import ReferenceReadRequest
from novelty_agent_framework.tools import ReferenceArtifactReaderTool
from novelty_agent_framework.tools.material_reader import LocalMaterialReader


async def check(root):
    retrieval, req = acquisition_tool(root)
    discovered = await retrieval.ainvoke(req)
    await retrieval.acquire_full_texts(req, [discovered.source_records[0].source_record_id])
    materials = retrieval.material_store
    raw = materials.load(request().scope).raw[0]
    store = retrieval.reference_store
    parsed = LocalMaterialReader(materials).open_sync(open_request(raw)).document
    source, artifact = materials.legacy_artifacts(parsed)
    store.merge_manifest("paper-1", artifacts=[source, artifact])
    readers = [ReferenceArtifactReaderTool(store) for _ in range(2)]
    outputs = []
    cls = type(materials)
    original = cls.parsed
    calls = 0

    def counted(self, ref):
        nonlocal calls
        calls += 1
        return original(self, ref)

    with patch.object(cls, "parsed", counted):
        start = time.perf_counter()
        for i in range(100):
            result = await readers[i // 50].ainvoke(ReferenceReadRequest(
                subject_paper_id="paper-1", artifact_id=artifact.artifact_id, char_start=i % 5, max_chars=20))
            outputs.append(result.model_dump(mode="json"))
        digest = hashlib.sha256(json.dumps(outputs, sort_keys=True).encode()).hexdigest()
        print(digest, calls, round(time.perf_counter() - start, 3))


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as directory:
        asyncio.run(check(Path(directory)))
