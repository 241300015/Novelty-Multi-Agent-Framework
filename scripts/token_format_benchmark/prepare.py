"""Prepare controlled, same-content representations from a public arXiv paper.

Only public downloads, local parsing and rendering; no model or workflow calls.
Generated LaTeX/Markdown/HTML/XML/JSON are experiment fixtures, not publisher originals.
"""
from __future__ import annotations

import argparse
import copy
import html
import importlib.metadata
import json
import re
import shutil
import xml.etree.ElementTree as ET
from pathlib import Path

import httpx
import pymupdf
from bs4 import BeautifulSoup

from common import DEFAULT_OUT, ROOT, canonical, sha, utcnow, write_json

PAPER_URL = "https://arxiv.org/html/2402.03300v1"


def clean(node):
    node = copy.deepcopy(node)
    for math in node.find_all("math"):
        math.replace_with("$" + math["alttext"] + "$")
    return re.sub(r"\s+", " ", node.get_text(" ", strip=True)).strip()


def tex_escape(text):
    mapping = {"\\": r"\textbackslash{}", "&": r"\&", "%": r"\%", "$": r"\$", "#": r"\#", "_": r"\_", "{": r"\{", "}": r"\}", "~": r"\textasciitilde{}", "^": r"\textasciicircum{}"}
    return "".join(mapping.get(c, c) for c in text)


def tex_unescape(text):
    mapping = {r"\textbackslash{}": "\\", r"\textasciitilde{}": "~", r"\textasciicircum{}": "^"}
    for key, value in mapping.items():
        text = text.replace(key, value)
    return re.sub(r"\\([&%$#_{}])", r"\1", text)


def to_tex(blocks):
    parts = [r"\documentclass{article}", r"\usepackage{amsmath,graphicx}", r"\begin{document}"]
    for b in blocks:
        t = b["type"]
        if t == "paragraph": parts.append(tex_escape(b["text"]) + r"\par")
        elif t == "formula": parts.append("\\[\n" + b["latex"] + "\n\\]")
        elif t == "image": parts.append("\\begin{figure}\n\\includegraphics{" + b["src"] + "}\n\\caption{" + tex_escape(b["caption"]) + "}\n\\end{figure}")
        elif t == "table":
            rows = [" & ".join(tex_escape(c) for c in row) + r" \\" for row in [b["headers"], *b["rows"]]]
            parts.append("\\begin{table}\n\\caption{" + tex_escape(b["caption"]) + "}\n\\begin{tabular}{" + "l" * len(b["headers"]) + "}\n" + "\n".join(rows) + "\n\\end{tabular}\n\\end{table}")
    return "\n\n".join(parts) + "\n\n\\end{document}\n"


def from_tex(text):
    blocks = []
    for part in text.split("\n\n"):
        part = part.strip()
        if not part or part.startswith((r"\documentclass", r"\usepackage", r"\begin{document}", r"\end{document}")): continue
        if part.startswith(r"\["):
            blocks.append({"type": "formula", "latex": part[2:-2].strip()})
        elif part.startswith(r"\begin{figure}"):
            lines = part.splitlines()
            blocks.append({"type": "image", "src": lines[1][len(r"\includegraphics{"):-1], "caption": tex_unescape(lines[2][len(r"\caption{"):-1])})
        elif part.startswith(r"\begin{table}"):
            lines = part.splitlines()
            rows = [[tex_unescape(c.strip()) for c in re.split(r"(?<!\\)&", line[:-2].strip())] for line in lines[3:-2]]
            blocks.append({"type": "table", "caption": tex_unescape(lines[1][len(r"\caption{"):-1]), "headers": rows[0], "rows": rows[1:]})
        else:
            assert part.endswith(r"\par")
            blocks.append({"type": "paragraph", "text": tex_unescape(part[:-4])})
    return blocks


def to_html(blocks):
    out = ['<!DOCTYPE html>', '<html lang="en">', '<head><meta charset="UTF-8"><title>Document</title></head>', '<body><article>']
    for b in blocks:
        e = html.escape
        if b["type"] == "paragraph": out.append("  <p>" + e(b["text"]) + "</p>")
        elif b["type"] == "formula": out.append('  <div class="formula">' + e(b["latex"]) + "</div>")
        elif b["type"] == "image": out.append('  <figure><img src="' + e(b["src"]) + '" alt="Refer to caption"><figcaption>' + e(b["caption"]) + "</figcaption></figure>")
        else:
            out.append("  <table>\n    <caption>" + e(b["caption"]) + "</caption>")
            for index, row in enumerate([b["headers"], *b["rows"]]):
                tag = "th" if index == 0 else "td"
                out.append("    <tr>" + "".join("<" + tag + ">" + e(c) + "</" + tag + ">" for c in row) + "</tr>")
            out.append("  </table>")
    return "\n".join(out + ["</article></body></html>"]) + "\n"


def from_html(text):
    s = BeautifulSoup(text, "html.parser")
    out = []
    for n in s.article.find_all(recursive=False):
        if n.name == "p": out.append({"type": "paragraph", "text": n.get_text()})
        elif n.name == "div": out.append({"type": "formula", "latex": n.get_text()})
        elif n.name == "figure": out.append({"type": "image", "src": n.img["src"], "caption": n.figcaption.get_text()})
        elif n.name == "table":
            rows = [[c.get_text() for c in tr.find_all(["td", "th"])] for tr in n.find_all("tr")]
            out.append({"type": "table", "caption": n.caption.get_text(), "headers": rows[0], "rows": rows[1:]})
    return out


def to_xml(blocks):
    root = ET.Element("article")
    body = ET.SubElement(root, "body")
    for b in blocks:
        if b["type"] == "paragraph": ET.SubElement(body, "p").text = b["text"]
        elif b["type"] == "formula": ET.SubElement(ET.SubElement(body, "disp-formula"), "tex-math").text = b["latex"]
        elif b["type"] == "image":
            f = ET.SubElement(body, "fig")
            ET.SubElement(f, "graphic", {"href": b["src"]})
            ET.SubElement(f, "caption").text = b["caption"]
        else:
            t = ET.SubElement(body, "table-wrap")
            ET.SubElement(t, "caption").text = b["caption"]
            table = ET.SubElement(t, "table")
            for i, row in enumerate([b["headers"], *b["rows"]]):
                tr = ET.SubElement(table, "tr")
                for c in row: ET.SubElement(tr, "th" if i == 0 else "td").text = c
    ET.indent(root, space="  ")
    return '<?xml version="1.0" encoding="UTF-8"?>\n' + ET.tostring(root, encoding="unicode") + "\n"


def from_xml(text):
    out = []
    for n in ET.fromstring(text).find("body"):
        if n.tag == "p": out.append({"type": "paragraph", "text": n.text})
        elif n.tag == "disp-formula": out.append({"type": "formula", "latex": n.findtext("tex-math")})
        elif n.tag == "fig": out.append({"type": "image", "src": n.find("graphic").get("href"), "caption": n.findtext("caption")})
        else:
            rows = [[c.text for c in row] for row in n.find("table")]
            out.append({"type": "table", "caption": n.findtext("caption"), "headers": rows[0], "rows": rows[1:]})
    return out


def from_md(text):
    lines = text.strip().splitlines()
    out, i = [], 0
    while i < len(lines):
        if not lines[i]: i += 1; continue
        if lines[i] == "$$":
            j = lines.index("$$", i + 1)
            out.append({"type": "formula", "latex": "\n".join(lines[i+1:j])}); i = j + 1
        elif lines[i].startswith("!["):
            caption, src = lines[i][2:-1].rsplit("](", 1)
            out.append({"type": "image", "caption": caption, "src": src}); i += 1
        elif i+2 < len(lines) and lines[i+1] == "" and lines[i+2].startswith("| "):
            caption = lines[i]; i += 2; rows=[]
            while i < len(lines) and lines[i].startswith("| "):
                rows.append([c.strip() for c in lines[i].strip("|").split("|")]); i += 1
            out.append({"type": "table", "caption": caption, "headers": rows[0], "rows": rows[2:]})
        else:
            j = i+1
            while j < len(lines) and lines[j]: j += 1
            out.append({"type": "paragraph", "text": "\n".join(lines[i:j])}); i=j
    return out


def pdf_html(blocks):
    s = BeautifulSoup(to_html(blocks), "html.parser")
    for n in s.select("div.formula"):
        n.replace_with(s.new_tag("img", src="assets/equation.png", width="450"))
    for n in s.select("figure img"):
        n["width"] = "440"
    return str(s)


def render_pdf(blocks, path, out, columns=1):
    css = "body {font-family: sans-serif; font-size: 10pt;} p {margin: 8pt 0;} table {border-collapse: collapse; font-size: 9pt;} td,th {border: 0.5pt solid #888;padding:4pt;} figcaption,caption {font-size:9pt;}"
    story = pymupdf.Story(pdf_html(blocks), user_css=css, archive=pymupdf.Archive(str(out)))
    writer = pymupdf.DocumentWriter(str(path))
    more, pages = True, 0
    while more:
        dev = writer.begin_page(pymupdf.Rect(0,0,612,792)); pages += 1
        width = (528 - (columns-1)*20)/columns
        for col in range(columns):
            rect = pymupdf.Rect(42+col*(width+20),42,42+col*(width+20)+width,750)
            more, _ = story.place(rect)
            story.draw(dev)
            if not more: break
        writer.end_page()
        if pages > 8: raise RuntimeError("PDF layout overflow")
    writer.close()
    return pages


def prepare(out):
    out.mkdir(parents=True, exist_ok=True)
    if (out / "manifest.json").exists(): raise SystemExit("Manifest already exists; use a new output directory.")
    for d in ("source", "assets", "samples", "extracted", "variants", "pages"): (out/d).mkdir(exist_ok=True)
    # All text representations share the same logical relative image reference;
    # keep that reference usable when opening a sample directly from this folder.
    if not (out/'samples/assets').exists():
        (out/'samples/assets').symlink_to('../assets',target_is_directory=True)
    provenance = []
    registry = ROOT/"outputs/arxiv-acquisition-only-20261116/arxiv-material-smoke/references/materials.json"
    if registry.exists():
        for item in json.loads(registry.read_text())["raw"]:
            ext = item["format"]["family"]
            if ext not in ("html", "pdf"): continue
            src = registry.parent/item["relative_path"]
            assert sha(src.read_bytes()) == item["ref"]["sha256"]
            shutil.copyfile(src,out/"source"/f"paper.{ext}")
            provenance.append({"path":f"source/paper.{ext}","sha256":sha(src.read_bytes()),"origin":"existing_official_download","provenance":item["provenance"]})
    with httpx.Client(timeout=60,follow_redirects=True) as client:
        for ext,url in [("html",PAPER_URL),("pdf","https://arxiv.org/pdf/2402.03300v1")]:
            path=out/"source"/f"paper.{ext}"
            if not path.exists():
                r=client.get(url);r.raise_for_status();path.write_bytes(r.content)
                provenance.append({"path":str(path.relative_to(out)),"url":str(r.url),"acquired_at":utcnow(),"sha256":sha(r.content),"origin":"official_download"})
        soup=BeautifulSoup((out/"source/paper.html").read_text(),"html.parser")
        image=soup.find(id="S2.F2").img
        image_url="https://arxiv.org/html/"+image["src"]
        r=client.get(image_url);r.raise_for_status();(out/"assets/pipeline.png").write_bytes(r.content)
        provenance.append({"path":"assets/pipeline.png","url":str(r.url),"acquired_at":utcnow(),"sha256":sha(r.content),"origin":"official_download"})
    # A small, rectangular subset of the real table; preserve explicit header relationships.
    table_node=soup.find(id="S2.T3")
    source_rows=[[clean(c) for c in row.select('.ltx_td')] for row in table_node.select('.ltx_tr')]
    body_rows=[r for r in source_rows if len(r)==6 and r[1]=="7B"]
    assert len(body_rows)>=3, source_rows
    table={"type":"table","caption":"Table 3 (selected 7B rows). Problem solving with tools and informal-to-formal proving.","headers":["Model","Size","GSM8K+Python","MATH+Python","miniF2F-valid","miniF2F-test"],"rows":body_rows[:4]}
    prose=[{"type":"paragraph","text":clean(soup.find(id=x))} for x in ["S1.p1","S1.p2"]]
    figure={"type":"image","src":"assets/pipeline.png","caption":clean(soup.find(id="S2.F2").figcaption)}
    equation={"type":"formula","latex":soup.find(id="S4.E2.m1")["alttext"]}
    explanation={"type":"paragraph","text":"Equation (2) defines the token-level reward using the reward model, a reference policy, and the KL penalty coefficient beta. q is the question, o is the generated sequence, and t is the token position. This explanatory sentence is authored for the benchmark; the formula is transcribed from the source."}
    import matplotlib
    matplotlib.use("Agg")
    from matplotlib import pyplot as plt
    fig=plt.figure(figsize=(8,1.0));fig.text(.02,.38,"$"+equation["latex"]+"$",fontsize=16)
    fig.savefig(out/"assets/equation.png",dpi=180,bbox_inches="tight",pad_inches=.15);plt.close(fig)
    samples={"prose":prose,"image":[figure],"table":[table],"formula":[explanation,equation],"mixed":[prose[0],table,equation,figure]}
    manifest={"schema_version":1,"prepared_at":utcnow(),"paper":{"id":"2402.03300v1","url":PAPER_URL,"title":"DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models"},"provenance":provenance,"sample_selectors":{"prose":["S1.p1","S1.p2"],"image":["S2.F2"],"table":["S2.T3; first four 7B rows; flattened explicit headers"],"formula":["S4.E2.m1; benchmark-authored explanation"],"mixed":["S1.p1","S2.T3 subset","S4.E2.m1","S2.F2"]},"samples":{},"versions":{x:importlib.metadata.version(x) for x in ["pymupdf","beautifulsoup4","matplotlib","httpx","python-dotenv"]}}
    adapters={"md":(canonical,from_md),"latex":(to_tex,from_tex),"html":(to_html,from_html),"xml":(to_xml,from_xml),"json":(lambda b:json.dumps({"blocks":b},ensure_ascii=False,indent=2)+"\n",lambda t:json.loads(t)["blocks"])}
    for name,blocks in samples.items():
        write_json(out/"samples"/f"{name}.blocks.json",blocks)
        canon=canonical(blocks);(out/"samples"/f"{name}.canonical.txt").write_text(canon)
        record={"canonical_path":f"samples/{name}.canonical.txt","canonical_sha256":sha(canon),"blocks_path":f"samples/{name}.blocks.json","formats":{},"image_count":sum(b['type']=='image' for b in blocks),"formula_count":sum(b['type']=='formula' for b in blocks),"table_cells":sum((len(b['rows'])+1)*len(b['headers']) for b in blocks if b['type']=='table'),"characters":len(canon)}
        for fmt,(serialize,parse) in adapters.items():
            text=serialize(blocks);ext="tex" if fmt=="latex" else fmt
            path=out/"samples"/f"{name}.{ext}";path.write_text(text)
            recovered=parse(path.read_text())
            assert recovered==blocks,(name,fmt,"Round-trip content mismatch")
            extracted=canonical(recovered);ep=out/"extracted"/f"{name}.{fmt}.txt";ep.write_text(extracted)
            assert extracted==canon
            record["formats"][fmt]={"path":str(path.relative_to(out)),"sha256":sha(path.read_bytes()),"bytes":path.stat().st_size,"extracted_path":str(ep.relative_to(out)),"round_trip_equal":True,"origin":"generated_controlled_representation"}
        pdf=out/"samples"/f"{name}.pdf";pages=render_pdf(blocks,pdf,out)
        doc=pymupdf.open(pdf);extracted="\n".join(p.get_text(sort=True) for p in doc)
        ep=out/"extracted"/f"{name}.pdf.txt";ep.write_text(extracted)
        page_paths=[]
        for i,p in enumerate(doc):
            path=out/"pages"/f"{name}-{i+1}.png";p.get_pixmap(dpi=120).save(path);page_paths.append(str(path.relative_to(out)))
        doc.close()
        record["formats"]["pdf"]={"path":str(pdf.relative_to(out)),"sha256":sha(pdf.read_bytes()),"bytes":pdf.stat().st_size,"pages":pages,"page_images":page_paths,"extracted_path":str(ep.relative_to(out)),"round_trip_equal":False,"origin":"generated_typeset_pdf","losses":["Table reading order and cell boundaries require verification"] if any(b['type']=='table' for b in blocks) else []}
        if record['image_count']:record['formats']['pdf']['losses'].append("Figure pixels absent from text extraction")
        if record['formula_count']:record['formats']['pdf']['losses'].append("Rendered equation image absent from text extraction")
        variants={"json_compact":json.dumps({"blocks":blocks},ensure_ascii=False,separators=(',',':')),"reader_envelope":json.dumps({"source":"arxiv:2402.03300v1","sample":name,"content":canon},ensure_ascii=False,separators=(',',':')),"numbered_md":"\n".join(f"L{i:04d} {line}" for i,line in enumerate(canon.splitlines(),1))+'\n'}
        if name=="table":variants['table_tsv']=table['caption']+'\n\n'+'\n'.join('\t'.join(row) for row in [table['headers'],*table['rows']])+'\n'
        record['variants']={}
        for label,text in variants.items():
            path=out/'variants'/f'{name}.{label}.txt';path.write_text(text);record['variants'][label]=str(path.relative_to(out))
        manifest['samples'][name]=record
    # Same prose, new two-column layout: extraction order and native PDF cost can change.
    path=out/'variants/prose.two_column.pdf';render_pdf(prose,path,out,columns=2)
    doc=pymupdf.open(path);ep=out/'variants/prose.two_column.txt';ep.write_text('\n'.join(p.get_text(sort=True) for p in doc));doc.close()
    manifest['layout_control']={'pdf':str(path.relative_to(out)),'text':str(ep.relative_to(out)),'same_blocks_as':'prose'}
    write_json(out/'manifest.json',manifest)
    print(json.dumps({'samples':len(samples),'formats_per_sample':6,'text_round_trips':25,'output':str(out)}))


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--out',type=Path,default=DEFAULT_OUT)
    prepare(parser.parse_args().out.resolve())
