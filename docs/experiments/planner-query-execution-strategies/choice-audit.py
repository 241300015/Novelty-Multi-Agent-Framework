"""Pre-ranked technical choice references, set using only native B drafts, before opening D outputs."""
import json
from pathlib import Path

HERE=Path(__file__).resolve().parent
OLD=HERE.parent/"planner-group-ablation"
# Preferred group to OMIT, one-based here, in filename order then raw route order.
# Same route comparison is descriptive, this single reviewer is not an authoritative gold standard.
REFERENCES={
"luna":[(3,"tokens and attention define the core, patch/region partly duplicates tokens"),
(3,"keep image classification and its required relational effect; specific architecture is a check"),
(2,"vision transformer plus patch representation already anchors domain; classification is a check"),
(3,"patches and attention anchor mechanism; patch projection is a detail"),
(3,"retrieving comparable spatial relations need not specify one architecture"),
(2,"ViT and patch embedding identify a method; classify suitability at reading"),
(3,"self-attention and encoder/global attention partially overlap"),
(2,"classification with global context targets the effect across mechanisms"),
(3,"low rank + pretrained language models captures operation and domain"),
(3,"freeze/base restriction matters more than the specific projection layer"),
(3,"frozen weights and linear projections are different alternatives in the same group"),
(3,"retain distributed GNN and graph partitioning; sync is an execution detail"),
(2,"connect sketch to GNN or minibatch; the particular hash narrows a mechanism route"),
(1,"keep graph sampling and structural preservation to find alternative means of achieving the effect"),
(3,"distributed GNN plus sketch identifies system family; loss aggregation is a check"),
(3,"distributed GNN and sync identify comparable training behavior; server topology is optional"),
(3,"distributed graph training + sketch defines main combination"),
(2,"sketch/sampling anchors the graph and hashing anchors the operation; independence is a detail"),
(2,"distributed GNN and boundary information target a distinctive effect"),
(3,"stream partitioning and degree estimation anchor method; heap is an implementation"),
(3,"frequency estimator and heavy hitters are a portable mechanism outside graph streams"),
(3,"partitioning + communication cost identifies an effect independent of training framework"),
(3,"stream partitioning + estimator identifies method"),
(3,"Count-Min and heavy hitters capture portable frequency identification"),
(2,"partitioning and comm/balance capture effect; GNN training is context"),
(3,"heap is a detail of a degree-guided partitioner"),
(3,"streaming algorithm partly restates sketch context"),
(2,"partitioning + communication/balance captures effect across applications")],
"qwen":[(3,"image patching plus transformer is technically distinctive; classify at reading"),
(2,"generic deep learning adds less than an operation and image domain"),
(3,"spatial relationship modeling + patches anchors effect across architectures"),
(1,"patches and embedding retain input and transform; segmentation can be misleading"),
(2,"self attention and inter-patch relationships are more specific than patch-based modeling"),
(3,"global and patch classification jointly define the comparable outcome"),
(2,"image patching and self attention are distinctive; linear mapping is a detail"),
(3,"transformer mostly duplicates self-attention for this mechanism route"),
(2,"patch-based classification and feature learning capture effect; segmentation conflates tasks"),
(2,"retain stream partitioning and degree estimation; heap is an implementation detail"),
(2,"retain partitioning + estimator"),
(2,"retain partitioning + estimator"),
(1,"dynamic graphs and sketch-based degree estimation capture the mechanism"),
(2,"load balance and targeted edge restoration capture intended effects; neighborhood loss describes motivation")]}
# Human-readable coding of the returned D decisions. Missing batches are marked X.
# W = defensible, T = explicit tradeoff, P = poor alignment, X = no decision.
POST_REVIEW={"luna":"W W T W T T W W W W X W T T W W W P T W T T W T T W W T",
             "qwen":"X X X T T T X X X P P P T T"}
def load(path):return json.loads(path.read_text())
def generate():
    entries=[]
    for model,folder in (("luna","data"),("qwen","local-data")):
        triples=[]
        for f in sorted((OLD/folder/"plans").glob("*-B-*.json")):
            draft=load(f)
            if not draft["valid"]:continue
            for route in draft["draft"]["routes"]:
                if len(route["concepts"])==3:triples.append((draft,route))
        assert len(triples)==len(REFERENCES[model])
        grades=POST_REVIEW[model].split()
        assert len(grades)==len(triples)
        for (draft,route),(omit,reason),grade in zip(triples,REFERENCES[model],grades):
            case,rep,level=draft["case"],draft["replicate"],route["level"]
            entry=dict(model=model,case=case,rep=rep,level=level,groups=route["concepts"],
                       reference_omit=omit-1,reference_reason=reason)
            f=HERE/"model-runs"/model/"D"/f"{case}-{rep}.json"
            if f.exists():
                decision=load(f)
                choice=next((r for r in decision.get("routes",[]) if r["level"]==level),None)
                if decision.get("valid") and choice:
                    keep=choice["options"][0]["keep"]
                    entry.update(chosen_omit=next(i for i in range(3) if i not in keep),decision=choice)
            entry["judgment"]={"W":"合理","T":"有取舍","P":"欠妥","X":"未决策"}[grade]
            assert (grade=="X")==("chosen_omit" not in entry)
            entries.append(entry)
    return entries
if __name__=="__main__":
    (HERE/"choice-audit.json").write_text(json.dumps(generate(),indent=2,ensure_ascii=False)+"\n")
