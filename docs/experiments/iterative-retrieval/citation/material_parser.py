"""Offline extraction of bibliography entries and linked or text-matched citation windows.

Numeric PDF markers link by the printed bibliography number. Author/year PDF markers
require an unambiguous first-surname/year key. Evidence carries its matching method.
"""
import re
import unicodedata
from collections import Counter, defaultdict

from lxml import html
import pymupdf


YEAR = re.compile(r"(?<!\d)((?:18|19|20)\d{2})([a-z]?)(?!\d)")
ARXIV = re.compile(r"(?:arxiv\s*:\s*|arxiv\.org/(?:abs|pdf)/|(?:CoRR,\s*)?abs/)([a-z][\w.-]+/\d{7}|\d{4}\.\d{4,5})(?:v\d+)?",re.I)
DOI = re.compile(r"\b10\.\d{4,9}/[-._;()/:A-Za-z0-9]+",re.I)
NUMBERED = re.compile(r"^(?:\[(\d{1,3})\]|(\d{1,3})[.)]\s+)\s*")
CITES = re.compile(r"\[(\s*\d{1,3}(?:\s*[,;–−—-]\s*\d{1,3})*\s*)\]")
BIBHEAD = re.compile(r"^(?:[IVX\d.]+\s+)?(?:References?(?:\s+and\s+Notes)?|Bibliography|Literature cited|参考文献)$",re.I)
END = re.compile(r"^(?:[A-Z]\s+)?(?:appendix\b|appendices\b|supplementary material\b|(?:Table|Figure)\s+\d+[:.]|致\s*谢$|作者简介|acknowledg(?:e)?ments\b)",re.I)


def clean(s):
    return " ".join(unicodedata.normalize("NFKC",s).replace("\u00ad","").split())


def in_class(name):
    return f"contains(concat(' ',normalize-space(@class),' '),' {name} ')"


def text(node):
    return clean(" ".join(node.itertext()))


def title_guess(raw):
    quoted=re.search(r'[“"]([^“”"]{8,250})[”"]',raw)
    if quoted:
        return quoted[1].strip(" .,")
    chinese=re.search(r'\.\s+(.+?)\s*\[(?:[JCMD]|J/OL)\]',raw)
    if chinese:
        return chinese[1].strip(" .")
    yy=re.search(r'\b(?:19|20)\d\d[a-z]?[.)]\s+([^.;]{7,230})[.;]',raw)
    if yy:
        return yy[1].strip()
    sentences=re.split(r"(?<=[a-z)\d])\.\s+(?=[A-Z])",raw)
    if len(sentences)>=2:
        s=sentences[1].strip(" .,")
        if len(s.split())>=3 and not s.lower().startswith(("in ","arxiv","url ","https:","http:","proceedings","journal","vol.")):
            return s
    return None


def record(ref_id,raw,title=None,links=()):
    src=raw+" "+" ".join(links)
    # Modern IDs can also be printed with an explicit gap around the year/number dot.
    src=re.sub(r"(?<=\d)\.\s+(?=\d{4,5}\b)",".",src)
    aid=ARXIV.search(src)
    doi=DOI.search(src)
    term=doi[0].rstrip(".,;:") if doi else None
    if term and term.endswith(")") and term.count("(")<term.count(")"):
        term=term[:-1]
    yr=YEAR.search(raw)
    return dict(ref_id=str(ref_id),raw=raw,title=title or title_guess(raw),
                arxiv_id=aid[1] if aid else None,doi=term,year=int(yr[1]) if yr else None,contexts=[])


def add_context(ref,paragraph,marker,offset,section,method,page=None):
    if offset<0:
        return
    # Use a local window. The sentence or paragraph may span a page/column break.
    lo=max(0,offset-240);hi=min(len(paragraph),offset+len(marker)+240)
    snippet=paragraph[lo:hi].strip()
    ctx=dict(text=snippet,marker=marker,section=section,match_method=method)
    if page is not None:
        ctx["page"]=page
    if snippet and ctx not in ref["contexts"]:
        ref["contexts"].append(ctx)


def html_refs(body):
    root=html.fromstring(body)
    by_anchor={}
    refs=[]
    for node in root.xpath(f"//*[{in_class('ltx_bibitem')}]"):
        if not node.get("id"):
            continue
        blocks=node.xpath(f"./*[{in_class('ltx_bibblock')}]")
        raw=clean(" ".join(text(x) for x in blocks)) if blocks else text(node)
        titles=node.xpath(f".//*[{in_class('ltx_bib_title')}]")
        row=record(node.get("id"),raw,text(titles[0]) if titles else None,node.xpath(".//a/@href"))
        by_anchor[node.get("id")]=row
        refs.append(row)
    for anchor in root.xpath("//a[@href]"):
        target=anchor.get("href").rsplit("#",1)
        if len(target)!=2 or target[1] not in by_anchor or anchor.xpath(f"ancestor::*[{in_class('ltx_bibliography')}]"):
            continue
        ps=anchor.xpath("ancestor::p[1] | ancestor::figcaption[1]")
        if not ps:
            continue
        container=ps[-1];para=text(container)
        parents=container.xpath("ancestor::section[1]/*[self::h1 or self::h2 or self::h3 or self::h4]")
        sec=text(parents[0]) if parents else None
        marker=text(anchor)
        # Temporarily mark this exact DOM anchor so "1" cannot match "10" elsewhere in the paragraph.
        saved=anchor.text
        sentinel="NOVELTY_REF_START_"
        anchor.text=sentinel+(saved or "")
        marked=text(container)
        anchor.text=saved
        offset=marked.index(sentinel)
        add_context(by_anchor[target[1]],para,marker,offset,sec,"html_fragment")
    return refs


def pdf_lines(doc):
    pages=[]
    for page in doc:
        lines=[]
        for block in page.get_text("dict",flags=pymupdf.TEXTFLAGS_TEXT)["blocks"]:
            for line in block.get("lines",()):
                s=clean("".join(x["text"] for x in line["spans"]))
                if s:
                    x,y,_,bottom=line["bbox"]
                    lines.append((s,round(x),round(y),round(bottom)))
        pages.append(lines)
    # Drop running headings & page numbering, preserving reference labels like [12].
    frequencies=Counter(s for ls in pages for s in {l[0] for l in ls[:3]+ls[-3:]})
    for n,lines in enumerate(pages):
        pages[n]=[l for j,l in enumerate(lines) if not ((j<3 or j>=len(lines)-3) and
              (re.fullmatch(r"\d{1,4}",l[0]) or (len(pages)>=3 and frequencies[l[0]]>=max(3,len(pages)//3))))]
    return pages


def pdf_ref_records(pages):
    lines=[(n,*l) for n,pg in enumerate(pages,1) for l in pg]
    start=next((i for i,(_,s,_,_,_) in enumerate(lines) if BIBHEAD.fullmatch(s)),None)
    if start is None:
        return [],[]
    tail=lines[start+1:]
    stop=next((i for i,(_,s,_,_,_) in enumerate(tail) if i>2 and len(s)<110 and (END.search(s) or (s=="A" and i+1<len(tail) and tail[i+1][1].isupper()) or re.match(r"^A(?:[.0-9]+)?\s+[A-Z][A-Z -]{6,}",s))),len(tail))
    tail=tail[:stop]
    first=[NUMBERED.match(s) for _,s,_,_,_ in tail[:12]]
    numbered=any(m and (m[1] or m[2])=="1" for m in first)
    headers=Counter(x for _,_,x,_,_ in tail)
    margins=[x for x,k in sorted(headers.items()) if k>=2 and not any(0<x-l<28 for l in headers if headers[l]>=2)]
    rows=[];rid=None;parts=[];last=None
    for n,s,x,y,bottom in tail:
        tag=NUMBERED.match(s) if numbered else None
        if tag:
            num=int(tag[1] or tag[2])
            if rid is not None and num!=int(rid)+1:
                tag=None
        # With hanging indentation a new author starts on the short left margin.
        begins=(not numbered and (not parts or (any(abs(x-l)<=1 for l in margins)
                and bool(re.match(r"^[A-ZÀ-Þ][\w’'.-]*",s)) and last and
                (x<last[1]-2 or y>last[2]+2 or n!=last[0]))))
        if tag or begins:
            if rid is not None and parts:
                rows.append(record(rid,clean(" ".join(parts))))
            rid=int(tag[1] or tag[2]) if tag else len(rows)+1
            parts=[s[tag.end():]] if tag else [s]
        elif rid is not None:
            if parts and parts[-1].endswith("-") and s[0].islower():
                parts[-1]=parts[-1][:-1]+s
            else:
                parts.append(s)
        last=(n,x,bottom)
    if rid is not None and parts:
        rows.append(record(rid,clean(" ".join(parts))))
    return rows,lines[:start]


def first_family(raw):
    author_prefix=re.split(r"(?<=[a-z])\.\s+(?=[A-Z])",raw,maxsplit=1)[0]
    head=re.split(r",|\s+and\s+|&",author_prefix,1)[0]
    tokens=head.strip().split()
    if not tokens:
        return None
    if len(tokens)==1:
        return tokens[0].strip(" .")
    if len(tokens[-1].strip("."))<3:
        return tokens[0].strip(" .")
    return tokens[-1].strip(" .")


def pdf_refs(body):
    with pymupdf.open(stream=body,filetype="pdf") as doc:
        refs,body_lines=pdf_ref_records(pdf_lines(doc))
    by_num={int(r["ref_id"]):r for r in refs}
    names=defaultdict(list)
    for ref in refs:
        family=first_family(ref["raw"])
        if family and len(family)>=3 and ref["year"]:
            names[family.casefold(),ref["year"]].append(ref)
    sections=defaultdict(list)
    sec=None
    for page,s,*_ in body_lines:
        if len(s)<95 and re.match(r"^(?:[1-9]\d*(?:\.\d+)*\.?|[IVX]+[.])\s+[A-Z]\w+",s):
            sec=s
        sections[page,sec].append(s)
    for (page,sec),ss in sections.items():
        para=clean(" ".join(ss))
        for m in CITES.finditer(para):
            nums=set()
            for token in re.split(r"\s*[,;]\s*",m[1].strip()):
                span=re.fullmatch(r"(\d+)\s*[–−—-]\s*(\d+)",token)
                if span and 0<=int(span[2])-int(span[1])<40:
                    nums.update(range(int(span[1]),int(span[2])+1))
                elif token.isdigit():
                    nums.add(int(token))
            for n in sorted(nums):
                if n in by_num:
                    add_context(by_num[n],para,m[0],m.start(),sec,"pdf_printed_number",page)
        for (name,year),rr in names.items():
            if len(rr)!=1 or str(year) not in para or name not in para.casefold():
                continue
            pat=rf"\b{re.escape(name)}(?:\s+et\s+al\.?|\s+(?:and|&)\s+[A-Z][\w-]+)?\s*[,(\[]\s*{year}[a-z]?\b"
            for m in re.finditer(pat,para,re.I):
                add_context(rr[0],para,m[0],m.start(),sec,"pdf_author_year",page)
    return refs


def parse_material(body:bytes,format:str):
    kind=format.lower().split(";")[0]
    if kind in ("pdf","application/pdf"):
        return pdf_refs(body)
    if kind in ("html","text/html","application/xhtml+xml"):
        return html_refs(body)
    raise ValueError(f"Unrecognized material format {format}")
