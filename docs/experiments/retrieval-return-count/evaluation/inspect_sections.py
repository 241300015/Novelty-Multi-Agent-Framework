"""Display provenance-bound excerpts for the independent material review. No downstream inputs."""
import argparse
import re
from material_review import INDEX, HERE, sources, load_json

def main():
    args=argparse.ArgumentParser()
    args.add_argument("works", nargs="+")
    args.add_argument("--pattern", default=".")
    args.add_argument("--max",type=int,default=5)
    args.add_argument("--chars",type=int,default=440)
    args.add_argument("--abstract",action="store_true")
    opt=args.parse_args()
    index=load_json(INDEX)["works"]
    sample={s["work_id"]:s["case_id"] for s in load_json(HERE/"sample.json")["works"]}
    pattern=re.compile(opt.pattern,re.I)
    for wid in opt.works:
        if wid not in index:
            print(wid,"pending");continue
        w=index[wid]
        cit=sources(w,sample[wid])
        print(wid,w["title"],w["body_status"])
        if opt.abstract:
            print("ABSTRACT",dict(cit).get("abstract",""))
        seen=set()
        for loc,para in cit:
            if loc=="abstract" or loc.endswith("article/div[2]/p") or len(para)<40:
                continue
            match=pattern.search(para)
            if not match: continue
            a=max(0,match.start()-min(120,opt.chars//3))
            fragment=para[a:a+opt.chars]
            if fragment in seen: continue
            print(loc,fragment)
            seen.add(fragment)
            if len(seen)>=opt.max:break

if __name__=="__main__":
    main()
