"""Describe the three oversized routes from the two original production incidents."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = HERE.parent / "planner-group-ablation"

def load(path):
    return json.loads(path.read_text())

def summarize():
    historical = {}
    route_rows = load(BASE / "data/routes.json")
    labels = load(BASE / "data/screening.json")
    for row in route_rows:
        if row["arm"] != "historical" or row["variant"] == "first_two":
            continue
        key = f"{row['case']}/{row['level']}"
        route = historical.setdefault(key, {"groups":row["groups"],"variants":[]})
        page = load(BASE / "data/pages" / (row["page"] + ".json"))
        assert page["http_status"] == 200 and not row["notes"]
        hits = [{"id":h["id"],"title":h["title"],"grade":labels[row["case"]][h["id"]]["grade"]} for h in page["hits"]]
        route["variants"].append({"variant":row["variant"],"removed":row["removed"],
                                  "page":row["page"],"query":row["query"],"hits":hits})
    return historical

if __name__ == "__main__":
    (HERE/"historical-diagnostic.json").write_text(json.dumps(summarize(),ensure_ascii=False,indent=2)+"\n")
