"""Local blind review of cached metadata. Does not contact any service."""
import argparse
import hashlib
import re
from pathlib import Path
from plan import HERE, load, save

CAT={
"sketch-dbh":{"c":("component","Reduces feature communication or recovers missing neighbor information in distributed graph training by a concrete alternative."),"p":("direct","Places graph vertices or edges in a streaming partitioning process."),
"g":("component","Graph partitioning, replication or placement addresses distributed cost, balance or locality."),
"h":("component","Streaming heavy-hitter tracking, frequency sketches or degree estimation supplies a concrete building block.")},
"dsgnn":{"s":("component","Constructs graph sketches or graph summaries that preserve structural information, a building block for sketched subgraphs."),"p":("direct","Addresses distributed or partition-based training of graph neural networks."),
"g":("component","Samples or summarizes graph neighborhoods/subgraphs specifically for GNN training."),
"b":("component","Addresses cross-partition information or training communication related to the target."),
"l":("component","Aggregates losses or complementary graph views to preserve graph information during training.")},
"dev-01":{"p":("direct","Uses image tokens/regions with attention to model relationships for visual recognition."),
"a":("component","Uses spatial attention or long-range relational/context aggregation across image locations."),
"b":("component","Aggregates local patches or region instances for image-level recognition.")},
"dev-02":{"p":("direct","Adapts a base network via trainable low-rank changes or factorized additive weights."),
"a":("component","Adapts pretrained models with a specific parameter-efficient or frozen-backbone mechanism."),
"b":("component","Learns factorized weight corrections or related low-dimensional parameter updates.")}}
CUES={"sketch-dbh":r"partition|replicat|heavy.hitter|frequen|sketch|node degree",
      "dsgnn":r"partition|subgraph|sampl|communication|distributed|mini.batch|loss|graph sketch",
      "dev-01":r"attention|context|patch|long.range|region|relation|token|classif",
      "dev-02":r"freez|frozen|low.rank|trainable|fine.tun|paramet|pre.train|additive|adapter"}
GEN={"i":("incidental","The text does not establish one of the case's specified technical relationships."),
     "u":("unclear","Insufficient title/abstract evidence to identify a concrete matching operation.")}

def refresh(root):
    dst=root/"blind-index.json"
    idx=load(dst) if dst.exists() else []
    known={(r["case"],r["id"]) for r in idx}
    fresh={}
    for name in ("data","local-data"):
        for f in (root/name/"pages").glob("*.json"):
            p=load(f)
            for h in p.get("hits",[]):
                key=p["case"],h["id"]
                if key not in known:fresh[key]=dict(case=p["case"],**h)
    for key in sorted(fresh,key=lambda k:hashlib.sha256(repr(k).encode()).digest()):
        h=fresh[key]
        sents=re.split(r"(?<=[.!?])\s+(?=[A-Z(])",h["abstract"])
        nonempty=[s for s in sents if s.strip()]
        def merit(s):
            return (len(set(re.findall(CUES[key[0]],s.lower()))), int(bool(re.search(r"we |our |propos|method|approach",s.lower()))))
        best=max(nonempty,key=merit) if nonempty else h["title"]
        idx.append(dict(number=len(idx)+1,case=key[0],id=key[1],title=h["title"],abstract=h["abstract"],excerpt=best))
    save(dst,idx)
    return idx

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--root",type=Path,default=HERE,help="Study folder containing data/ and local-data/")
    p.add_argument("--show",nargs=2,type=int)
    p.add_argument("--full",nargs="*",type=int)
    p.add_argument("--label",nargs=2,metavar=("FIRST","CODES"))
    p.add_argument("--publish",action="store_true")
    args=p.parse_args(); idx=refresh(args.root)
    path=args.root/"blind-labels.json"
    labels=load(path) if path.exists() else {}
    if args.show:
        for h in idx[args.show[0]-1:args.show[1]]:
            print(h["number"],h["case"],h["title"],"|",h["excerpt"][:340])
    if args.full:
        for n in args.full:
            h=idx[n-1];print(n,h["title"],"|",h["abstract"])
    if args.label:
        start,text=args.label
        codes=text.replace(" ","")
        for n,code in enumerate(codes,int(start)):
            h=idx[n-1]; grade,reason=(CAT[h["case"]]|GEN)[code]
            labels[str(n)]=dict(case=h["case"],id=h["id"],grade=grade,reason=reason,code=code,
                quote=h["excerpt"],quote_verified=h["excerpt"] in (h["abstract"]+" "+h["title"]))
        save(path,labels)
    if args.publish:
        assert len(labels)==len(idx)
        for folder in ("data","local-data"):
            d=args.root/folder
            pool={(p["case"],h["id"]) for f in (d/"pages").glob("*.json") for p in [load(f)] for h in p.get("hits",[])}
            out={c:{} for c in CAT}
            for item in labels.values():
                c,i=item["case"],item["id"]
                if (c,i) in pool:out[c][i]=item
            save(d/"screening.json",out)
    print(f"{len(labels)} graded / {len(idx)} available")
if __name__=="__main__":
    main()
