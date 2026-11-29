"""Private on-disk body cache; public manifest of pinned requests and receipt hashes."""
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlsplit
import fcntl
import hashlib
import json
import os
import time

import requests

HERE = Path(__file__).resolve().parent
CACHE = Path(os.environ.get("NOVELTY_CT_BODY_CACHE",str(Path.home()/".cache"/"novelty-citation-study-v1")))
HOSTS = {"arxiv.org":3.1,"api.crossref.org":0.25}
REC = HERE/"receipts"
BODY_LIMIT = 60*1024*1024


def stamp():
    return datetime.now(timezone.utc).isoformat()


def read(p):
    return json.loads(p.read_text())


def save(p,x):
    p.parent.mkdir(parents=True,exist_ok=True)
    tmp=p.with_name(p.name+f".{os.getpid()}.tmp")
    tmp.write_text(json.dumps(x,ensure_ascii=False,indent=2)+"\n")
    tmp.replace(p)


def fetch(url,params=None):
    dest=requests.Request("GET",url,params=params).prepare().url
    host=urlsplit(dest).hostname
    if host not in HOSTS or urlsplit(dest).scheme!="https":
        raise ValueError("Unexpected citation transport endpoint")
    key=hashlib.sha256(dest.encode()).hexdigest()
    path=REC/(key+".json")
    CACHE.mkdir(parents=True,exist_ok=True)
    with (CACHE/(key+".lock")).open("a+") as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        archived=None
        if path.exists():
            info=read(path)
            archived=info
            body=CACHE/(info.get("sha256") or "unavailable")
            if info.get("error") or info.get("status")!=200:
                return info,None
            if body.is_file():
                data=body.read_bytes()
                if hashlib.sha256(data).hexdigest()==info["sha256"]:
                    return info,data
        info=dict(url=dest,key=key,started=stamp(),status=None,bytes=0)
        with (CACHE/(host+".gate")).open("a+") as gate:
            fcntl.flock(gate,fcntl.LOCK_EX);gate.seek(0)
            prior=float(gate.read() or 0)
            time.sleep(max(0,HOSTS[host]-(time.time()-prior)))
            gate.seek(0);gate.truncate();gate.write(str(time.time()));gate.flush()
        info["sent"]=stamp()
        try:
            with requests.get(dest,timeout=(7,20),stream=True,allow_redirects=False,
                              headers={"User-Agent":"NoveltyResearch/1.0 (public scholarly citation metadata study)"}) as resp:
                info.update(status=resp.status_code,content_type=resp.headers.get("Content-Type",""),
                            redirected_to=resp.headers.get("Location"),retry_after=resp.headers.get("Retry-After"))
                if resp.status_code==200:
                    chunks=[]; size=0
                    for chunk in resp.iter_content(128*1024):
                        size+=len(chunk)
                        if size>BODY_LIMIT:
                            raise ValueError("Response exceeds experiment body limit")
                        chunks.append(chunk)
                    data=b"".join(chunks); sha=hashlib.sha256(data).hexdigest()
                    info.update(bytes=size,sha256=sha)
                    (CACHE/sha).write_bytes(data)
                else:
                    data=None
        except (requests.RequestException,ValueError) as e:
            info["error"]=f"{type(e).__name__}: {e}"
            data=None
        info["finished"]=stamp()
        if archived:
            # Rehydrating raw bytes from an archive must preserve the original observation.
            if data is None or info.get("sha256")!=archived.get("sha256"):
                raise ValueError("Pinned response could not be restored byte-for-byte: "+dest)
            return archived,data
        save(path,info)
        return info,data
