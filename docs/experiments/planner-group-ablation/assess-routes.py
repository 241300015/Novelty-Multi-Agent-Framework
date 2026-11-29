"""Encode an analyst reading of unique route expressions, independent of their retrieval responses."""
from collections import Counter
from plan import HERE, load, save

# Indices refer to lexically sorted distinct expressions within a case (saved in full below).
# Flags are independent. Mixed = unlike functions as OR alternatives, overlap = repeated function
# across mandatory groups, narrow = simultaneous application/detail/outcome gates that may hide precursors.
FLAGS={
"sketch-dbh":{
    "mixed":[3,8,9,12,14,15,17,19,20,22,24,25,26,28,30,31,32],
    "overlap":[5,29,33],
    "narrow":[1,3,4,5,6,7,10,11,12,13,16,23,24,25,26,27,28,29,30]},
"dsgnn":{
    "mixed":[1,5,6,8,9,13,15,16,17,20,25,26,31,33,34,36],
    "overlap":[4,7,9,15,16,26,29,31,35],
    "narrow":[3,4,7,8,9,10,12,13,14,15,16,19,21,22,23,24,25,26,27,28,29,31,32,33,35,36]},
"dev-01":{
    "mixed":[3,8,13,16,23,24,25,26,28],
    "overlap":[13,18,19,21,33],
    "narrow":[2,3,7,9,14,15,17,18,19,20,21,22,27,28,29,33]},
"dev-02":{
    "mixed":[1,3,4,5,6,8,10,15,20,22,31],
    "overlap":[18],
    "narrow":[1,2,3,4,5,6,7,8,11,17,18,20,23,25,26,27,32]}}
GUIDE={
"sketch-dbh":"The edge-placement decision, estimated degree and maintaining heavy hitters are distinct parts of the claim. A heap is a data structure; heavy hitters are the entities tracked. Requiring streaming graphs for a frequency-estimation building block can hide cross-domain precursors.",
"dsgnn":"Distributed GNN training, sketch construction, loss aggregation and parameter synchronization play distinct roles. SimHash is a hashing technique; pairwise independence is a property. Conjoining the framework, sampler and synchronization can hide precursors of each mechanism.",
"dev-01":"Patches, tokenization, attention and classification are distinct roles. The encoder and its self-attention are nested concepts; requiring both phrases can repeat a constraint. Alternatives mixing tasks, objects and operations can satisfy the query without the intended relationship.",
"dev-02":"Frozen base weights, additive low-rank updates, projection targets and parameter efficiency play distinct roles. Low-rank factorization and a factorized update can restate one mathematical feature. Requiring the target method name can exclude earlier work with different terminology."}
LOCAL_FLAGS={
    "sketch-dbh":{"mixed":[],"overlap":[5,8,9,10,11,18],"narrow":[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19]},
    "dsgnn":{"mixed":[],"overlap":[],"narrow":[]},
    "dev-01":{"mixed":[2,3,7,8,16,18,25,30,32,33],"overlap":[1,2,5,6,7,16,20,21,23,24,25,26,27,28,31,34,35],"narrow":[1,2,3,5,6,7,8,9,10,11,13,14,15,16,17,18,20,21,23,24,25,26,27,28,30,31,32,33,34,35]},
    "dev-02":{"mixed":[4,6],"overlap":[],"narrow":[2]}}
def main(data, flags):
    rows=[load(f) for f in sorted((data/"plans").glob("*.json"))]
    by_case={}
    for case in flags:
        expressions=sorted({tuple(tuple(g) for g in route["concepts"]) for r in rows if r["case"]==case
                            for route in r.get("draft",{}).get("routes",[]) if route.get("concepts") and all(isinstance(g,list) for g in route["concepts"])})
        by_case[case]=[dict(groups=g,flags=[name for name,positions in flags[case].items() if i in positions])
                       for i,g in enumerate(expressions,1)]
    scores={a:Counter() for a in "ABCD"}
    for r in rows:
        c,a=r["case"],r["arm"]
        for t in r.get("draft",{}).get("routes",[]):
            if not t.get("concepts") or not all(isinstance(g,list) for g in t["concepts"]):
                scores[a]["malformed"]+=1
                continue
            key=tuple(tuple(g) for g in t["concepts"])
            entry=next(x for x in by_case[c] if x["groups"]==key)
            scores[a]["routes"]+=1
            scores[a].update(entry["flags"])
    save(data/"route-assessments.json",dict(rubric=GUIDE,expressions=by_case,by_arm=scores))
if __name__=="__main__":
    main(HERE/"data",FLAGS)
    main(HERE/"local-data",LOCAL_FLAGS)
