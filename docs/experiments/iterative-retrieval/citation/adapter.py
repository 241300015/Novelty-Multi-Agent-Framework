"""Version-pinned paper acquisition and conservative bibliographic identity resolution."""
from datetime import date, datetime
import hashlib
from pathlib import Path
import re
import unicodedata
from urllib.parse import quote
from lxml import html
import json

from transport import HERE, fetch, read, save
from material_parser import parse_material

ID = re.compile(r"(?:\d{4}\.\d{4,5}|[a-z][a-z.-]+/\d{7})(?:v\d+)?",re.I)
DOI = re.compile(r"10\.\d{4,9}/[^\s<>]+",re.I)


def clean(s):
    return " ".join(str(s or "").split())


def norm(s):
    return " ".join(re.findall(r"[^\W_]+",unicodedata.normalize("NFKD",s).casefold()))


def parsed_html(s):
    return clean(html.fromstring(s).text_content()) if s else ""


def read_arxiv(identifier):
    x=re.sub(r"v\d+$","",identifier)
    result=dict(identity_status="unresolved",arxiv_id=None,doi=None,title="",abstract="",first_date=None,
                date_source=None,version_url=None,provenance=[])
    if not ID.fullmatch(x):
        return result
    url="https://arxiv.org/abs/"+x+"v1"
    receipt,body=fetch(url)
    result["provenance"].append(receipt["key"])
    if not body:return result
    tree=html.fromstring(body)
    meta={m.get("name"):m.get("content","") for m in tree.xpath("//meta[@name]")}
    if re.sub(r"v\d+$","",meta.get("citation_arxiv_id","")) != x:return result
    history=clean(" ".join(t.text_content() for t in tree.xpath('//*[@class="submission-history"]')))
    match=re.search(r"\[v1\]\s*(?:[A-Z][a-z]{2},?\s*)?(\d{1,2} [A-Z][a-z]{2} \d{4})",history)
    if not match:return result
    first=datetime.strptime(match[1],"%d %b %Y").date().isoformat()
    result.update(identity_status="resolved",arxiv_id=x,doi=meta.get("citation_doi") or None,
                  title=meta.get("citation_title",""),abstract=meta.get("citation_abstract") or clean(" ".join(n.text_content() for n in tree.xpath('//blockquote[contains(@class,"abstract")]'))).removeprefix("Abstract:").strip(),
                  arxiv_first_date=first,abstract_date=first,evidence_version=x+"v1",
                  first_date=first,date_source=url,version_url=url,submission_versions=re.findall(r"\[v(\d+)\]",history))
    return result


def gate(obj,cutoff):
    out=dict(obj)
    out["first_public_date"]=out.get("first_date")
    out["eligible"]=out.get("identity_status")=="resolved" and bool(out.get("first_date")) and out["first_date"]<=cutoff
    if not out.get("abstract_date") or out["abstract_date"]>cutoff:
        out["abstract"]=""
    return out


def material_identity(body, fmt, arxiv_id, metadata):
    if fmt=="html":
        root=html.fromstring(body)
        return ("versioned_article_navigation" if root.xpath('//article') and ("/abs/"+arxiv_id+"v1") in root.xpath("//a/@href") else None)
    import pymupdf
    with pymupdf.open(stream=body,filetype="pdf") as doc:
        first=doc[0].get_text()
        if re.search(r"arXiv\s*:\s*"+re.escape(arxiv_id)+r"v1\b",first,re.I):
            return "embedded_v1_id"
        # Some PDFs lack an arXiv stamp. Accept only a single published version,
        # a matching leading title, and the explicitly pinned, nonredirected URL.
        title = norm(metadata["title"])
        if metadata.get("submission_versions")==["1"] and title and norm(first[:1000]).startswith(title):
            return "only_one_version_and_exact_front_title"
        return None


def load_paper(arxiv_id, *, cutoff):
    x=re.sub(r"v\d+$","",str(arxiv_id or ""))
    if not ID.fullmatch(x):
        return dict(id=x,materials_status="unavailable",references=[],provenance=[],eligible=False,
                    identity_status="unresolved",first_date=None,first_public_date=None,version_url=None)
    obj=gate(read_arxiv(x),cutoff)
    dst=HERE/"papers"/(x.replace("/","_")+"v1.json")
    if dst.exists() and (not obj["eligible"] or (read(dst).get("materials_status")=="available" and read(dst).get("extraction_revision")==2)):
        item=gate(read(dst),cutoff)
        if not item["eligible"]:return dict(item,references=[],materials_status="date_or_identity_blocked")
        return item
    out=dict(obj,id=x,extraction_revision=2,materials_status="date_or_identity_blocked",references=[])
    if not obj["eligible"]:return out
    out["materials_status"]="unavailable"
    for fmt in ("html","pdf"):
        url=f"https://arxiv.org/{fmt}/{x}v1"
        receipt,body=fetch(url)
        out["provenance"].append(receipt["key"])
        if not body:continue
        if fmt=="html" and b"<article" not in body.lower():continue
        if fmt=="pdf" and not (body.startswith(b"%PDF-") and b"%%EOF" in body[-4096:]):continue
        try:
            proof=material_identity(body,fmt,x,obj)
            if not proof:
                out.setdefault("parse_failures",[]).append(dict(format=fmt,error="version_identity_not_verified"));continue
            refs=parse_material(body,fmt)
        except Exception as exc:
            out.setdefault("parse_failures",[]).append(dict(format=fmt,error=str(exc)))
            continue
        if refs:
            out.update(references=refs,format=fmt,version_url=url,sha256=receipt["sha256"],material_identity_proof=proof,
                       materials_status="available")
            break
    save(dst,out)
    return out


def supported_date(work):
    events=[]
    for k in ("published-online","published-print","published","issued","posted"):
        part=work.get(k,{}).get("date-parts",[[]])[0]
        if len(part)==3:
            try:events.append((date(*part).isoformat(),k))
            except ValueError:pass
    return min(events) if events else (None,None)


def blank():
    return dict(identity_status="unresolved",arxiv_id=None,doi=None,title="",abstract="",first_date=None,
                date_source=None,version_url=None,provenance=[])


def title_matches(title,ref):
    a,b,c=norm(title),norm(ref.get("title") or ""),norm(ref["raw"])
    if b:
        return len(a)>=12 and a==b
    return len(a)>=18 and len(a.split())>=4 and (" "+a+" ") in (" "+c+" ")


def reference_years(source):
    text=re.sub(r'https?://\S+|(?:arxiv\s*:\s*)?\d{4}\.\d{4,5}',"",source,flags=re.I)
    return set(re.findall(r'(?<![\w./-])(?:19|20)\d{2}(?![\w./-])',text))


def compatible_edition(row, raw):
    cited=reference_years(raw)
    recorded={str(v[0]) for key in ("published-print","published-online","posted","issued","published")
              for v in row.get(key,{}).get("date-parts",[]) if v}
    return not cited or not recorded or bool(cited & recorded)


def arxiv_by_title(title):
    """Use only exact normalized title matches and reject ambiguity within the returned page."""
    if not title or len(title)<10:return None,[]
    url="https://arxiv.org/search/"
    rec,body=fetch(url,dict(query='"'+title.replace('"',' ')+'"',searchtype="title",size="25",order="-announced_date_first"))
    if not body:return None,[rec["key"]]
    matches=set()
    tree=html.fromstring(body)
    for li in tree.xpath('//li[contains(concat(" ",@class," ")," arxiv-result ")]'):
        names=li.xpath('.//p[contains(concat(" ",@class," ")," title ")]')
        ids=li.xpath('.//a[contains(@href,"/abs/")]/@href')
        if names and ids and norm(clean(names[0].text_content()))==norm(title):
            matches.add(ids[0].split("/abs/")[-1])
    return (matches.pop() if len(matches)==1 else None),[rec["key"]]


def resolve_reference(ref, *, cutoff):
    raw=ref["raw"]
    key=hashlib.sha256(json.dumps([raw,ref.get("title"),ref.get("arxiv_id"),ref.get("doi")],
                                  ensure_ascii=False).encode()).hexdigest()
    dst=HERE/"resolved-v2"/(key+".json")
    if dst.exists() and read(dst).get("resolver_revision")==3:return gate(read(dst),cutoff)
    result=blank()
    a=ref.get("arxiv_id")
    if a and ID.fullmatch(a):
        result=read_arxiv(a)
        if result["identity_status"]=="resolved":
            result["match_method"]="explicit_arxiv";result["resolver_revision"]=3;save(dst,result);return gate(result,cutoff)
    doi=ref.get("doi")
    if doi and DOI.fullmatch(doi):
        method="explicit_doi"
        rec,data=fetch("https://api.crossref.org/works/"+quote(doi,safe="/"))
        try:
            work=json.loads(data)["message"] if data else None
            if work and work.get("DOI","").lower()!=doi.lower():work=None
        except (ValueError,TypeError,KeyError):work=None
    else:
        method="exact_reference_title"
        rec,data=fetch("https://api.crossref.org/works",{"query.bibliographic":clean(raw)[:470],"rows":3})
        try:items=json.loads(data)["message"]["items"] if data else []
        except (ValueError,TypeError,KeyError):items=[]
        matches={v.get("DOI"):v for v in items if v.get("type") in {"journal-article","proceedings-article","posted-content","book-chapter","dissertation","report"} and v.get("DOI") and v.get("title") and compatible_edition(v,raw) and any(title_matches(t,ref) for t in [v["title"][0],v["title"][0]+": "+" ".join(v.get("subtitle") or [])])}
        work=next(iter(matches.values())) if len(matches)==1 else None
    result["provenance"].append(rec["key"])
    if work:
        d,source=supported_date(work)
        result.update(identity_status="resolved",doi=work.get("DOI"),first_date=d,date_source=source,
                      version_url="https://doi.org/"+work["DOI"],title=(work.get("title") or [""])[0],
                      abstract="",current_metadata_abstract=parsed_html(work.get("abstract")),abstract_date=None,evidence_version=None,match_method=method)
        deposit=work.get("deposited",{}).get("date-time","")[:10]
        if result["current_metadata_abstract"] and re.fullmatch(r"\d{4}-\d{2}-\d{2}",deposit):
            result.update(abstract=result["current_metadata_abstract"],abstract_date=deposit,
                          evidence_version="crossref_last_deposit_"+deposit)
    title=result["title"] or ref.get("title","")
    aid,trace=arxiv_by_title(title)
    result["provenance"].extend(trace)
    if aid:
        m=read_arxiv(aid)
        result["provenance"].extend(m["provenance"])
        if m["identity_status"]=="resolved" and norm(m["title"])==norm(title):
            d,source=result["first_date"],result["date_source"]
            crossref_doi=result["doi"];trail=result["provenance"]
            if not crossref_doi or not m.get("doi") or crossref_doi.lower()==m["doi"].lower():
                result=dict(m,doi=crossref_doi or m.get("doi"),provenance=trail,match_method="exact_title_arxiv")
                if d and d<m["first_date"]:
                    result.update(first_date=d,date_source=source)
    result["resolver_revision"]=3
    save(dst,result)
    return gate(result,cutoff)
