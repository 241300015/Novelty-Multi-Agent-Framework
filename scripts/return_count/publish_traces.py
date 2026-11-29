"""Publish a deduplicated, source-text-redacted replay projection of completed attempts."""
import argparse
from collections import Counter
from functools import lru_cache
import gzip
import hashlib
import json
import os
from pathlib import Path
import re
import sys
import tempfile
from urllib.parse import urlsplit


REPO = Path(__file__).resolve().parents[2]
DEFAULT = REPO / "docs/experiments/retrieval-return-count"
SOURCE = {"abstract", "quote", "exact_quote", "quotation", "snippet", "excerpt", "chunk", "passage",
          "full_text", "raw_text", "text", "body", "raw_html", "markdown", "evidence_quote", "before_text", "after_text"}
PRIVATE_KEYS = {"authorization", "proxy_authorization", "api_key", "apikey", "access_token", "refresh_token",
                "password", "cookie", "set_cookie", "secret", "secret_key", "client_secret", "organization_id",
                "reasoning_content", "encrypted_content"}
PUBLIC_HOSTS = {"arxiv.org","crossref.org","doi.org","datacite.org","springer.com","springernature.com",
                "openai.com","github.com","w3.org","json-schema.org","schema.org"}
RUN_FILES = {"start.json","task-request.json","research-result.json","validator.json","reviewer.json",
             "adjudication.json","outcome.json","tools.jsonl.gz","card-drafts.json"}
COORDS = ("read_id","artifact_id","work_id","namespace","source_record_id","char_start","char_end","offset",
          "max_chars","sha256","content_hash","role","section","page","block_id","location","record_id","artifact_role")
WORD = re.compile(r"[A-Za-z0-9]+")
URL = re.compile(r"(?:https?|socks5?)://[^\s<>\"'\\]+", re.I)
LOCAL = re.compile(r"(?i)(?:[a-z]:[\\/]|\\\\(?:wsl(?:\.localhost|\$)|localhost)\\|(?<![\w/:])/(?:home|mnt|Users|tmp|private|root|var/tmp)/)[^\s\"'<>]*")
TOKEN = re.compile(r"(?i)(?:\bsk-(?:proj-|svcacct-)?[a-z0-9_-]{12,}|\b(?:gh[pousr]_|github_pat_)[a-z0-9_]{12,}|\bBearer\s+[a-z0-9._~+/-]{12,}|\beyJ[A-Za-z0-9_-]{9,}\.[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+)")
AUTH_ASSIGN = re.compile(r'(?i)\b(authorization|api[_-]?key|password|client[_-]?secret|access[_-]?token)\s*[:=]\s*(?:Bearer\s+)?[^\s,"\x27}\]]{6,}')
DECODER = json.JSONDecoder()


def packed(x):
    return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(",",":")).encode()


def sha(b):
    return hashlib.sha256(b).hexdigest()


def descriptor(text, reason):
    data=text.encode() if isinstance(text,str) else packed(text)
    return {"_omitted":reason,"sha256":sha(data),"utf8_bytes":len(data),
            **({"characters":len(text)} if isinstance(text,str) else {})}


def public_url(match):
    value=match.group()
    try:
        u=urlsplit(value)
        domain=(u.hostname or "").lower()
        if not u.username and not u.password and not u.query and any(domain==h or domain.endswith("."+h) for h in PUBLIC_HOSTS):
            return value
        if not u.username and not u.password and any(domain==h or domain.endswith("."+h) for h in PUBLIC_HOSTS):
            return value.split("?")[0]+"?[redacted-query:"+sha(u.query.encode())[:16]+"]"
    except ValueError:
        pass
    return "[private-url:"+sha(value.encode())[:16]+"]"


def scrub(text):
    text=URL.sub(public_url,text)
    text=LOCAL.sub("[local-path]",text)
    text=TOKEN.sub("[redacted-token]",text)
    return AUTH_ASSIGN.sub("[redacted-credential]",text)


def private_key(key):
    normalized=re.sub(r"(?<=[a-z0-9])(?=[A-Z])","_",str(key)).lower().replace("-","_")
    return normalized in PRIVATE_KEYS


def source_field(key):
    return key in SOURCE or key.endswith(("_quote","_excerpt","_snippet","_abstract","_passage","_full_text"))


def lines(path):
    if not path.exists():
        return []
    opener=gzip.open if path.suffix==".gz" else open
    with opener(path,"rt",encoding="utf8") as stream:
        return [json.loads(s) for s in stream if s.strip()]


def walk(obj):
    if isinstance(obj,dict):
        yield obj
        for val in obj.values():
            yield from walk(val)
    elif isinstance(obj,list):
        for val in obj:
            yield from walk(val)


class Publication:
    def __init__(self):
        self.shingles=set()
        self.learned=set()
        self.objects={}
        self.message_refs={}

    def learn(self,text):
        key=sha(text.encode())
        if key in self.learned:
            return
        self.learned.add(key)
        words=WORD.findall(text.lower())
        for n in range(len(words)-11):
            self.shingles.add(hash(tuple(words[n:n+12])))

    def learn_sources(self,obj):
        for row in walk(obj):
            for key,val in row.items():
                if source_field(key) and isinstance(val,str):
                    self.learn(val)

    @lru_cache(maxsize=32768)
    def prose(self,text):
        text=scrub(text)
        if len(text)<24 or not self.shingles:
            return text
        words=list(WORD.finditer(text))
        folded=[m.group().lower() for m in words]
        ranges=[]
        for n in range(len(words)-11):
            if hash(tuple(folded[n:n+12])) in self.shingles:
                a,b=words[n].start(),words[n+11].end()
                if ranges and a<=ranges[-1][1]:
                    ranges[-1][1]=max(ranges[-1][1],b)
                else:
                    ranges.append([a,b])
        if not ranges:
            return text
        last=0
        out=[]
        for a,b in ranges:
            out.extend((text[last:a],"[source-span sha256="+sha(text[a:b].encode())+" chars="+str(b-a)+"]"))
            last=b
        out.append(text[last:])
        return "".join(out)

    def clean_string(self,text,role=None):
        """Agent prompts can mix prose with multiple JSON objects, or fence a JSON response."""
        if not text:
            return text
        pos=0
        segments=[]
        for hit in re.finditer(r"[\[{]",text):
            if hit.start()<pos:
                continue
            try:
                raw,end=DECODER.raw_decode(text,hit.start())
            except (ValueError,RecursionError):
                continue
            if not isinstance(raw,(dict,list)):
                continue
            segments.extend((self.prose(text[pos:hit.start()]), self.clean(raw,role=role)))
            pos=end
        if not segments:
            if role=="tool" and len(text)>500:
                return descriptor(text,"unstructured_tool_observation")
            return self.prose(text)
        segments.append(self.prose(text[pos:]))
        return {"_decoded_json_text":True,"original_sha256":sha(text.encode()),"parts":[v for v in segments if v!=""]}

    def clean(self,obj,key=None,role=None):
        if private_key(key):
            return {"_omitted":"sensitive_or_private_field"}
        if isinstance(obj,dict):
            role=obj.get("role",role)
            return {k:self.clean(v,k,role) for k,v in obj.items()}
        if isinstance(obj,list):
            return [self.clean(v,key,role) for v in obj]
        if isinstance(obj,str):
            if source_field(key or ""):
                return descriptor(obj,"source_text") if obj else obj
            if key in {"content","arguments","prompt","message","context","model_context","response_text","raw_response"}:
                return self.clean_string(obj,role)
            if key in {"title","document_title","query","artifact_id","read_id","read_ids","work_id","location"}:
                return scrub(obj)
            return self.prose(obj)
        return obj

    def object(self,obj):
        digest=sha(packed(obj))
        self.objects.setdefault(digest,obj)
        return {"_ref":digest}

    def call_body(self,body):
        cleaned={}
        for key,value in body.items():
            if key=="messages" and isinstance(value,list):
                refs=[]
                for msg in value:
                    original=sha(packed(msg))
                    if original not in self.message_refs:
                        self.message_refs[original]=self.object(self.clean(msg))
                    refs.append(self.message_refs[original])
                cleaned[key]=refs
            elif key in {"tools","functions","response_format"}:
                cleaned[key]=self.object(self.clean(value))
            else:
                cleaned[key]=self.clean(value,key)
        return cleaned


def dump(path,obj, *, jsonlines=False):
    path.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent,delete=False) as out:
        if path.suffix==".gz":
            with gzip.GzipFile(filename="",mode="wb",fileobj=out,compresslevel=6,mtime=0) as archive:
                for row in obj:
                    archive.write(packed(row)+b"\n")
        elif jsonlines:
            for row in obj:
                out.write(packed(row)+b"\n")
        else:
            out.write((json.dumps(obj,ensure_ascii=False,indent=2)+"\n").encode())
    os.replace(out.name,path)


def archive_path(private, info, call_id, side):
    expected=f"raw/{call_id}.{side}.json.gz"
    if not re.fullmatch("[0-9a-f_-]+",call_id) or info.get("path")!=expected:
        raise ValueError("Unexpected private archive reference")
    data=gzip.decompress((private/expected).read_bytes())
    if sha(data)!=info["uncompressed_sha256"]:
        raise ValueError(f"Private {side} failed SHA-256 verification for {call_id}")
    return json.loads(data)


def read_local(path):
    return lines(path) if path.suffix==".gz" else json.loads(path.read_bytes())


def public_read_locators(data,physical_id,source):
    for r in walk(data):
        if r.get("read_id") and r.get("artifact_id") and isinstance(r.get("text"),str):
            yield {"physical_run_id":physical_id,"source":source,**{k:r[k] for k in COORDS if k in r},
                   "published_text":descriptor(r["text"],"source_text")}


def publish(root, private, *, snapshot=False):
    """Read immutable raw material only after the run has reached a recorded terminal state."""
    destination=root/"traces"
    attempts=lines(root/"calls.jsonl")
    runs={r["physical_run_id"]:r for r in lines(root/"runs.jsonl")}
    active={run for run,row in runs.items() if row["status"]=="started"}
    if active and not snapshot:
        raise RuntimeError("Active physical runs must finish before final publication")
    if active:
        attempts=[a for a in attempts if a["physical_run_id"] not in active]
    unknown={a["physical_run_id"] for a in attempts}-runs.keys()
    if unknown:
        raise ValueError("Calls have no corresponding physical run")
    selection=sorted(set(runs)-active)
    for name in selection:
        if not re.fullmatch(r"[A-Za-z0-9._-]+",name) or name in (".",".."):
            raise ValueError("Unexpected run identifier")
    projection=Publication()
    for path in (root/"materials/index.json",root/"freeze/pools.json"):
        if path.exists():
            projection.learn_sources(read_local(path))
    files=[]
    for run in selection:
        raw=root/"raw"/run
        recorded={p.name for p in raw.iterdir() if p.is_file()}
        unknown=recorded-RUN_FILES
        if unknown:
            raise ValueError(f"Unexpected run artifacts ({run}), classify before publication: {sorted(unknown)}")
        if not {"start.json","outcome.json"}.issubset(recorded):
            raise ValueError(f"Terminal run {run} missing start or outcome")
        for name in sorted(recorded):
            path=raw/name
            projection.learn_sources(read_local(path))
            files.append((run,path))
    records=[]
    coordinates=[]
    paths={}
    for run,path in files:
        data=read_local(path)
        target=destination/"runs"/run/path.name
        if path.name=="tools.jsonl.gz":
            cleaned=[projection.clean(r) for r in data]
            dump(target,cleaned)
        else:
            dump(target,projection.clean(data))
        coordinates.extend(public_read_locators(data,run,path.name))
        paths[target.relative_to(destination).as_posix()]={"source_file_sha256":sha(path.read_bytes()),
            "published_file_sha256":sha(target.read_bytes())}
    for row in attempts:
        entry={k:row.get(k) for k in ("call_id","physical_run_id","nominal_cell_ids","phase","retry_of",
               "response_id","model","service_tier","started_at","ended_at","status","transport_invoked","usage_available")}
        for side in ("request","response"):
            info=row.get(side+"_archive")
            if not info:
                entry[side]=None
                continue
            body=archive_path(private,info,row["call_id"],side)
            entry[side]={"uncompressed_sha256":info["uncompressed_sha256"],
                         "representation":projection.call_body(body)}
        records.append(entry)
    coords=list({packed(c):c for c in coordinates}.values())
    dump(destination/"calls.jsonl.gz",records)
    dump(destination/"objects.jsonl.gz",({"sha256":key,"value":projection.objects[key]}
                                        for key in sorted(projection.objects)))
    dump(destination/"reader-coordinates.jsonl.gz",coords)
    for name in ("calls.jsonl.gz","objects.jsonl.gz","reader-coordinates.jsonl.gz"):
        paths[name]={"published_file_sha256":sha((destination/name).read_bytes())}
    result={"schema":"return-count-public-traces-1","scope":"terminal physical runs",
            "snapshot":snapshot,"active_excluded":sorted(active),"physical_run_ids":selection,
            "attempts":len(records),"requests":sum(r["request"] is not None for r in records),
            "responses":sum(r["response"] is not None for r in records),
            "distinct_message_and_schema_objects":len(projection.objects),
            "reader_coordinate_occurrences":len(coords),"archived_files":paths}
    dump(destination/"index.json",result)
    return result


def verify(root):
    destination=root/"traces"
    manifest=json.loads((destination/"index.json").read_bytes())
    artifacts=manifest["archived_files"]
    actual={p.relative_to(destination).as_posix() for p in destination.rglob("*") if p.is_file()}
    if actual-set(artifacts)-{"README.md","index.json"}:
        raise ValueError("Published directory contains unclassified files")
    for rel,entry in artifacts.items():
        if sha((destination/rel).read_bytes())!=entry["published_file_sha256"]:
            raise ValueError("Published trace integrity failure: "+rel)
    objects={}
    for obj in lines(destination/"objects.jsonl.gz"):
        k=obj["sha256"]
        if k in objects or sha(packed(obj["value"]))!=k:
            raise ValueError("Duplicate or changed content-addressed message")
        objects[k]=obj["value"]
    count=Counter()
    source_rows={r["call_id"]:r for r in lines(root/"calls.jsonl") if r["physical_run_id"] in manifest["physical_run_ids"]}
    attempts=set()
    for call in lines(destination/"calls.jsonl.gz"):
        key=call["call_id"]
        if key in attempts or key not in source_rows or call["physical_run_id"]!=source_rows[key]["physical_run_id"]:
            raise ValueError("Call ledger mismatch: "+key)
        attempts.add(key)
        for side in ("request","response"):
            receipt=source_rows[key][side+"_archive"]
            if bool(receipt)!=(call[side] is not None):
                raise ValueError("Archive accounted for inconsistently")
            if call[side] is not None and call[side]["uncompressed_sha256"]!=receipt["uncompressed_sha256"]:
                raise ValueError("Private digest differs from the calls ledger")
            count[side]+=int(call[side] is not None)
        for node in walk(call):
            if "_ref" in node and node["_ref"] not in objects:
                raise ValueError("Missing shared message")
    if set(source_rows)!=attempts or len(attempts)!=manifest["attempts"]:
        raise ValueError("Published call count differs from ledger")
    if count["request"]!=manifest["requests"] or count["response"]!=manifest["responses"]:
        raise ValueError("Published response count differs from manifest")
    for rel in artifacts:
        data=read_local(destination/rel)
        verify_strings(data,rel)
    return manifest


def verify_strings(data,rel,key=""):
    if isinstance(data,list):
        for value in data:
            verify_strings(value,rel,key)
    elif isinstance(data,dict):
        for k,v in data.items():
            if private_key(k) and v!={"_omitted":"sensitive_or_private_field"}:
                raise ValueError("Unredacted private field in "+rel)
            verify_strings(v,rel,k)
    elif isinstance(data,str):
        if TOKEN.search(data) or LOCAL.search(data) or AUTH_ASSIGN.search(data):
            raise ValueError("Unsafe local path or authentication text in "+rel)
        for match in URL.finditer(data):
            if public_url(match).startswith("[private-url"):
                raise ValueError("Private URL in "+rel)
        if source_field(key) and data:
            raise ValueError("Unredacted evidence string in "+rel)


def cli():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root",type=Path,default=DEFAULT)
    parser.add_argument("--private",type=Path,default=Path(os.environ.get("NOVELTY_RETURN_COUNT_LEDGER_DIR",
                                                                          REPO/"outputs/return-count-budget")))
    parser.add_argument("--verify",action="store_true",help="verify the public archive and calls ledger offline")
    parser.add_argument("--snapshot",action="store_true",help="publish terminal runs while another run is active")
    args=parser.parse_args()
    if not args.verify:
        publish(args.root,args.private,snapshot=args.snapshot)
    result=verify(args.root)
    print(json.dumps({key:result[key] for key in ("attempts","requests","responses","distinct_message_and_schema_objects",
                                                 "reader_coordinate_occurrences","active_excluded")}))


if __name__=="__main__":
    cli()
