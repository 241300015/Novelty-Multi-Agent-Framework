"""Read-only evidence checks and fixed-budget scoring. No automatic semantic judge."""
import asyncio
from itertools import zip_longest

import flow
from novelty_agent_framework.agents.search_plan_compiler import build_fallback_chain
from novelty_agent_framework.ports import SearchHit
from novelty_agent_framework.schemas import SearchPlan, StructuredSourceRetrievalRequest
from novelty_agent_framework.tools.database_search import RetrievalSource, StructuredSourceRetrievalTool
from novelty_agent_framework.tools.database_search.providers.arxiv import ArxivQueryAdapter


async def replay_selection(data, key, lists):
    plan = SearchPlan.model_validate(data["plans"][key])
    adapter = ArxivQueryAdapter()
    replies = {q.query: ids for q, ids in zip(adapter.compile(plan), lists, strict=True)}

    class Offline:
        source_id = "arxiv"

        def search(self, query, *, limit):
            flow.check(limit == 8, "budget changed")
            return [SearchHit(external_id=u, document_id=u, source_id=self.source_id,
                              title=data["candidates"][u]["title"]) for u in replies.pop(query)]

    request = StructuredSourceRetrievalRequest(
        source_id="arxiv", subject_paper_id=data["paper"]["paper_id"], run_id="academic-" + key,
        novelty_point=data["points"][key], research_task=data["tasks"][key], search_plan=plan)
    tool = StructuredSourceRetrievalTool(
        source=RetrievalSource(source_id="arxiv", query_adapter=adapter, search_tool=Offline()),
        reference_store=None, candidate_limit=8, per_query_limit=8,
        max_provider_requests=6, full_text_limit=0)
    chain = build_fallback_chain(plan, preserve_protected=tool.fallback_protection)
    _, failed, selected, _ = await tool._search(chain, request)
    flow.check(not failed and not replies, "incomplete replay")
    return [hit.external_id for hit in selected.values()]


def verify(data):
    rules = flow.load("academic.json")
    for point, page, fragment, meaning in rules["guards"]:
        flow.check(fragment in "".join(data["parsed"][page - 1].split()), (point, meaning))
    for uid, (page, fragment) in rules["cited"].items():
        flow.check(fragment in "".join(data["parsed"][page - 1].split()), uid)
    flow.check(set(rules["by_point"]) == set(data["points"]), "point coverage")
    anchors = [uid for group in rules["by_point"].values() for uid in group]
    flow.check(len(anchors) == len(set(anchors)) == 6 and
               set(anchors) == set(flow.load("case.json")["anchors"]), "changed denominator")
    flow.check([row["card"] for row in rules["cards"]] == list(data["cards"]), "card coverage")
    for row in rules["cards"]:
        item = data["reading"][row["card"]]
        flow.check(row["version"].split("v")[0] == item["arxiv_id"], "wrong source")
    return rules


def score(data):
    rules = verify(data)
    pool = flow.load("replay.json")["plans"]["reference"]
    for key, group in rules["by_point"].items():
        # Reconstruct the three lists from actual origin tuples, independent of anchor order.
        routes = {}
        for uid, item in data["candidates"].items():
            for point, task, route, rank in item["origins"]:
                if point == key and task == data["tasks"][key]["task_id"]:
                    routes.setdefault(route, []).append((rank, uid))
        lists = [[uid for _, uid in sorted(routes[s["level"]])]
                 for s in data["plans"][key]["strategies"]]
        ranked = list(dict.fromkeys(u for batch in zip_longest(*lists) for u in batch if u))
        flow.check(asyncio.run(replay_selection(data, key, lists)) == ranked[:8], "selection drift")
        for label, ids in (("route_union", ranked), ("round_robin_8", ranked[:8])):
            print(key, label, len(ids), "hits", sorted(set(group) & set(ids)),
                  "missing", sorted(set(group) - set(ids)))
    print("paper", pool["size"], "hits", pool["hits"])


if __name__ == "__main__":
    score(flow.build())
