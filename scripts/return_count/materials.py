"""Install only a caller's selected version-verified bytes in its official MaterialStore."""
from __future__ import annotations

from datetime import datetime
import hashlib
import json
import os
from pathlib import Path
import re
import tempfile

import httpx

from novelty_agent_framework.material_store import MaterialStore
from novelty_agent_framework.persistence import ReferenceStore
from novelty_agent_framework.schemas.materials import MaterialAcquisitionRequest, MaterialOpenRequest, MaterialScope, canonical_material_json
from novelty_agent_framework.tools.database_search.providers.arxiv_materials import ArxivMaterialProvider
from novelty_agent_framework.tools.full_text_reader import FullTextReader
from novelty_agent_framework.tools.material_reader import LocalMaterialReader

OUT = Path(__file__).resolve().parents[2] / "docs/experiments/retrieval-return-count/materials"

def cache_path(sha):
    if not re.fullmatch(r"[a-f0-9]{64}", sha):
        raise ValueError("malformed material digest")
    archive=Path(os.environ.get("NOVELTY_RETURN_COUNT_MATERIAL_ARCHIVE",Path(os.environ.get("XDG_DATA_HOME",Path.home()/".local/share"))/"novelty/archives/return-count-20261129/sha256")) / sha
    if archive.is_file():
        return archive
    return Path(os.environ.get("NOVELTY_CT_BODY_CACHE", Path.home()/".cache/novelty-citation-study-v1")) / sha

def register_body(source_store, scope, work_id, source_record_id, external_id, item):
    """Register raw content in one isolated run; no fetch, search, or read occurs here."""
    if item["body_status"] != "available":
        return None
    key = item["id"]
    if external_id not in {key, key+"v1"} or item["version"]!="v1":
        raise ValueError("candidate external identity does not match the frozen material")
    if (not item["body_date"] or any(item["body_date"]>day for day in item["cutoffs"].values())
            or item["metadata_status"] != "available" or not item["identity_proof"]):
        raise ValueError("ineligible material")
    data=cache_path(item["sha256"]).read_bytes()
    if len(data)!=item["byte_size"] or hashlib.sha256(data).hexdigest()!=item["sha256"]:
        raise ValueError("frozen material body failed integrity check")
    url = f"https://arxiv.org/{item['format']}/{key}v1"
    if item["version_url"] != url:
        raise ValueError("frozen URL contradicts identity")
    store = source_store if isinstance(source_store, MaterialStore) else MaterialStore(source_store)
    req=MaterialAcquisitionRequest(schema_version=1,request_id="frozen_"+item["body_receipt"][:20],
        run_id="frozen_return_count_materials",scope=scope,source_id="arxiv",
        target=dict(work_id=work_id,source_record_id=source_record_id,external_id=external_id,requested_version="v1"),
        requested_role="full_text",format_preferences=[item["format"]],max_bytes=len(data))
    # Replay the retained status, MIME type, URL and exact bytes into production's
    # own arXiv descriptor. No HTTP client sends this in-process response.
    resp=httpx.Response(200,request=httpx.Request("GET",url),headers={"content-type":item["content_type"]},
                        content=data,extensions={"arxiv_request_id":item["body_receipt"]})
    raw=ArxivMaterialProvider(store)._describe(req,item["format"],key+"v1","v1",resp)
    provenance=raw.provenance.model_copy(update={"acquired_at":datetime.fromisoformat(item["acquired_at"])})
    return store.save_raw(raw.model_copy(update={"provenance":provenance}),data)

def verify(works=None):
    """Re-run the shipping parsers and retain their output hashes and readable ranges."""
    index=json.loads((OUT/"index.json").read_text())["works"]
    result={}
    with tempfile.TemporaryDirectory() as tmp:
        store=MaterialStore(ReferenceStore(tmp))
        reader=LocalMaterialReader(store)
        for key,item in sorted(index.items()):
            if works is not None and key not in works:continue
            if item["metadata_status"]=="available":
                metadata=cache_path(item["metadata_sha256"]).read_bytes()
                if hashlib.sha256(metadata).hexdigest()!=item["metadata_sha256"]:
                    raise ValueError("metadata receipt failed verification")
            scope=MaterialScope(subject_paper_id="rc_"+key.replace(".","_"),namespace="research_reference")
            raw=register_body(store,scope,"w_"+key.replace(".","_"),"src_"+key.replace(".","_"),key+"v1",item)
            if raw is None:
                result[key]={"status":"no_eligible_original"}
                continue
            bind=raw.bindings[0]
            req=MaterialOpenRequest(schema_version=1,request_id="verify",run_id="frozen_return_count_verify",
                raw_ref=raw.ref,source_record_id=bind.source_record_id,binding_sha256=bind.binding_sha256,
                max_output_chars=FullTextReader.max_output_chars)
            opened=reader.open_sync(req)
            row={"status":opened.status,"raw_sha256":raw.ref.sha256,
                 "issues":[e.model_dump(mode="json") for e in opened.issues]}
            if opened.document:
                parsed,text,mapping=store.parsed(opened.document.ref)
                reproducible=[e.model_dump(mode="json") for e in mapping.entries]
                row.update(parser=parsed.parser.model_dump(mode="json"),parsed_sha256=parsed.ref.sha256,
                    char_count=len(text),source_range_count=len(reproducible),content_extent=parsed.content_extent.value,
                    range_sha256=hashlib.sha256(canonical_material_json(reproducible)).hexdigest(),
                    warnings=parsed.warnings)
            result[key]=row
    return result

if __name__=="__main__":
    result=verify()
    (OUT/"reader-verification.json").write_text(json.dumps(result,ensure_ascii=False,indent=2,sort_keys=True)+"\n")
    from collections import Counter
    print(dict(Counter(r["status"] for r in result.values())))
