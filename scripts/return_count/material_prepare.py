"""Freeze versioned public arXiv materials for the historical candidate union."""
import argparse
from collections import Counter, defaultdict
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile
import time
from urllib.parse import urlparse

from lxml import html
import pymupdf
import requests

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "docs/experiments/retrieval-return-count/materials"
CACHE = Path(os.environ.get("NOVELTY_CT_BODY_CACHE", Path.home() / ".cache/novelty-citation-study-v1"))
PERMANENT = Path(os.environ.get("NOVELTY_RETURN_COUNT_MATERIAL_ARCHIVE", Path(os.environ.get("XDG_DATA_HOME", Path.home()/".local/share")) / "novelty/archives/return-count-20261129/sha256"))
ARCHIVE = "3461b17687d9fc4cb49ef7241456da2bd12ad730"
OLD = "docs/experiments/iterative-retrieval"
PLANS = "7892cacb79f12e5cd9ba8f0471a7cafa9ac664a6"
FIXED = "docs/experiments/planner-group-ablation/inputs/fixed.json"
LIMIT = 60 * 1024 * 1024

def archive(commit, filename):
    return subprocess.check_output(["git", "-C", str(ROOT), "show", f"{commit}:{filename}"])

def digest(body):
    return hashlib.sha256(body).hexdigest()

def stamp():
    return datetime.now(timezone.utc).isoformat()

def save(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    encoded = json.dumps(data, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
    with tempfile.NamedTemporaryFile("w", dir=path.parent, encoding="utf-8", delete=False) as temp:
        temp.write(encoded)
    os.replace(temp.name, path)

def target_pool():
    rows = [json.loads(s) for s in archive(ARCHIVE, OLD + "/feedback/results/prefix-runs.jsonl").splitlines()]
    fixed = json.loads(archive(PLANS, FIXED))
    by_case = {k:v["last_day"] for k, v in fixed.items()}
    pool = defaultdict(dict)
    for r in rows:
        if (r["cohort"],r["model"],r["cap"],r["rep"]) == ("system","luna","natural",1) and r["strategy"] in ("FB0","FB4"):
            for key in r["ranked"]:
                assert re.fullmatch(r"\d{4}\.\d{4,5}",key)
                pool[key][r["case"]] = by_case[r["case"]]
    return dict(pool)

def clean(value):
    return " ".join(value.split())

def meta(body, key):
    root = html.fromstring(body)
    def names(n):
        return [clean(x) for x in root.xpath('//meta[@name=$n]/@content', n=n)]
    cited = names("citation_arxiv_id")
    if not cited or re.sub(r"v\d+$","",cited[0]) != key:
        raise ValueError("abstract identity mismatch")
    section = root.xpath('//*[@class="submission-history"]')
    selected = [clean(x.text_content()) for node in section for x in node.xpath(".//strong[not(.//a)]")]
    if selected != ["[v1]"] or "/pdf/"+key+"v1" not in root.xpath("//a/@href"):
        raise ValueError("v1 is not the selected abstract version")
    history = clean(" ".join(x.text_content() for x in section))
    first = re.search(r"\[v1\]\s*(?:[A-Z][a-z]{2},?\s*)?(\d{1,2} [A-Z][a-z]{2} \d{4})",history)
    if not first:
        raise ValueError("v1 submission date unavailable")
    date = datetime.strptime(first[1], "%d %b %Y").date().isoformat()
    abstract = names("citation_abstract") or [clean(" ".join(n.text_content() for n in root.xpath('//blockquote[contains(@class,"abstract")]'))).removeprefix("Abstract:").strip()]
    return dict(title=names("citation_title")[0], authors=names("citation_author"), abstract=abstract[0],
                first_public_date=date, abstract_date=date, abstract_version_proof="selected_v1_history_and_versioned_pdf_link", doi=next(iter(names("citation_doi")),None),
                submission_versions=re.findall(r"\[v(\d+)\]", history))

def proof(body,kind,item):
    key = item["id"]
    if kind == "html":
        doc=html.fromstring(body)
        if (doc.xpath('//article[contains(@class, "ltx_document")]') and
                ("/abs/" + key + "v1") in doc.xpath("//a/@href")):
            return "versioned_article_navigation"
        raise ValueError("HTML article/version navigation unverified")
    if not body.startswith(b"%PDF-") or b"%%EOF" not in body[-2048:]:
        raise ValueError("incomplete PDF")
    with pymupdf.open(stream=body,filetype="pdf") as pdf:
        first=pdf[0].get_text()
        if re.search(r"arXiv\s*:\s*"+re.escape(key)+r"v1\b",first,re.I):
            return "embedded_v1_id"
        def normalize(t):
            return "".join(re.findall(r"[^\W_]+",t.casefold()))
        if item["submission_versions"] == ["1"] and normalize(first[:1200]).startswith(normalize(item["title"])):
            return "only_one_version_and_matching_front_title"
    raise ValueError("PDF identity/version not confirmed")

class Acquisition:
    def __init__(self, online):
        self.online=online
        self.last_request=0.0
        self.cache=CACHE
        self.cache.mkdir(parents=True,exist_ok=True)

    def fetch(self,url):
        if urlparse(url).netloc != "arxiv.org":
            raise ValueError("Only exact arXiv candidate URLs are in this protocol")
        key=digest(url.encode())
        path=OUT/"receipts"/(key+".json")
        pinned=None
        if path.exists():
            pinned=json.loads(path.read_text())
        else:
            history=subprocess.run(["git","-C",str(ROOT),"show",f"{ARCHIVE}:{OLD}/citation/receipts/{key}.json"],capture_output=True)
            if history.returncode==0:
                pinned=dict(json.loads(history.stdout), origin="previous_citation_experiment")
        if pinned is not None:
            if pinned.get("status")!=200 or pinned.get("error"):
                save(path,pinned)
                return pinned,None
            previous = PERMANENT / pinned["sha256"]
            if not previous.is_file():
                previous = self.cache / pinned["sha256"]
            if previous.is_file():
                data=previous.read_bytes()
                if digest(data)!=pinned["sha256"]:
                    raise ValueError("cache integrity mismatch")
                save(path,pinned)
                return pinned,data
        if not self.online:
            raise RuntimeError(f"Missing pinned response for {url}; run --online to populate the cache")
        time.sleep(max(0,3.1-(time.monotonic()-self.last_request)))
        record=dict(key=key,url=url,started=stamp(),origin="new_material_preparation",bytes=0,status=None)
        self.last_request=time.monotonic()
        data=None
        try:
            with requests.get(url,stream=True,allow_redirects=False, timeout=(10,35),
                              headers={"User-Agent":"NoveltyResearch/1.0 (public historical paper retrieval)"}) as response:
                record.update(status=response.status_code,content_type=response.headers.get("Content-Type",""),
                              etag=response.headers.get("ETag"),last_modified=response.headers.get("Last-Modified"))
                if response.status_code==200:
                    parts=[]; size=0
                    for chunk in response.iter_content(128*1024):
                        size+=len(chunk)
                        if size>LIMIT:raise ValueError("response exceeds 60 MiB")
                        parts.append(chunk)
                    data=b"".join(parts)
                    sha=digest(data)
                    (self.cache/sha).write_bytes(data)
                    record.update(bytes=len(data),sha256=sha)
        except (requests.RequestException, ValueError) as error:
            record["error"]=type(error).__name__+": "+str(error)
        record["finished"]=stamp()
        if pinned is not None:
            # Record an attempted rehydration as a new physical request while keeping
            # the original acquisition ledger immutable.
            replay_log=self.cache/"return-count-rehydration.jsonl"
            with replay_log.open("a",encoding="utf-8") as journal:
                journal.write(json.dumps(record,ensure_ascii=False)+"\n")
            if data is None or digest(data)!=pinned["sha256"]:
                raise ValueError("server response differs from frozen hash for "+url)
            save(path,pinned)
            return pinned,data
        save(path,record)
        return record,data

def prepare(online):
    transfer=Acquisition(online)
    pool=target_pool()
    works={}
    for key,cases in sorted(pool.items(),key=lambda kv:(int("dev-01" not in kv[1]),kv[0])):
        abs_url=f"https://arxiv.org/abs/{key}v1"
        item=dict(id=key, version="v1",cutoffs=cases, abstract_url=abs_url, receipts=[],
                  title=None,authors=[],abstract=None,body_status="not_attempted",format=None,
                  sha256=None,body_date=None,first_public_date=None,version_url=None)
        receipt,body=transfer.fetch(abs_url)
        item["receipts"].append(receipt["key"])
        if body:
            try:
                item.update(meta(body,key),metadata_status="available",metadata_sha256=receipt["sha256"])
            except (ValueError,IndexError) as err:
                item.update(metadata_status="unverified_metadata",metadata_error=str(err))
        else:
            item.update(metadata_status="retrieval_failure")
        if item["metadata_status"]=="available":
            if any(item["first_public_date"]>v for v in cases.values()):
                item["body_status"]="date_ineligible"
            else:
                item["body_status"]="unavailable"
                for fmt in ("html","pdf"):
                    url=f"https://arxiv.org/{fmt}/{key}v1"
                    rec,body=transfer.fetch(url)
                    item["receipts"].append(rec["key"])
                    if not body:continue
                    try:
                        evidence=proof(body,fmt,item)
                    except Exception as err:
                        item.setdefault("identity_or_parse_failures",[]).append({"format":fmt,"exception":str(err)})
                        continue
                    item.update(body_status="available",version_url=url,format=fmt,sha256=rec["sha256"],
                                body_date=item["first_public_date"],identity_proof=evidence,
                                body_receipt=rec["key"],content_type=rec["content_type"],byte_size=len(body),
                                acquired_at=rec.get("finished") or rec["started"])
                    break
        works[key]=item
        print(key,item["metadata_status"],item["body_status"],flush=True)
    rows=[json.loads(path.read_text()) for path in (OUT/"receipts").glob("*.json")]
    PERMANENT.mkdir(parents=True,exist_ok=True)
    for receipt in rows:
        checksum=receipt.get("sha256")
        if not checksum:continue
        permanent=PERMANENT/checksum
        if permanent.is_file():
            if digest(permanent.read_bytes())!=checksum:
                raise ValueError("persistent archive integrity mismatch")
            continue
        body=(CACHE/checksum).read_bytes()
        if digest(body)!=checksum:
            raise ValueError("raw material integrity mismatch")
        with tempfile.NamedTemporaryFile(dir=PERMANENT,delete=False) as handle:
            handle.write(body)
        os.replace(handle.name,permanent)
    index=dict(archive=ARCHIVE,coordinate_system="official LocalMaterialReader source map (HTML XPath or PDF page)",works=works)
    index_path=OUT/"index.json"
    if index_path.exists() and json.loads(index_path.read_text())!=index:
        raise ValueError("regenerated material index differs from the frozen observations")
    save(index_path,index)
    save(OUT/"summary.json",dict(works=len(works),metadata=dict(Counter(x["metadata_status"] for x in works.values())),
        body=dict(Counter(x["body_status"] for x in works.values())), formats=dict(Counter(x["format"] or "unavailable" for x in works.values())),
        request_counts=dict(Counter(r["origin"] for r in rows)),http_status=dict(Counter(str(r["status"]) for r in rows)),
        bytes_by_origin={k:sum(r["bytes"] for r in rows if r["origin"]==k) for k in sorted({r["origin"] for r in rows})}))

if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--online", action="store_true", help="fetch version-specific sources missing from the local cache")
    prepare(ap.parse_args().online)
