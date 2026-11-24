import json
from concurrent.futures import ThreadPoolExecutor

import pytest
from backend.env import ModelResponse
from novelty_agent_framework.agents import SearchPlannerAgent
from novelty_agent_framework.agents.search_planner import SearchPlannerExhaustedError
from novelty_agent_framework.core.planner_validation import HAN
from novelty_agent_framework.schemas import NoveltyPoint, ResearchTask
from novelty_agent_framework.schemas.plan_reader import bind_plan, read_plan
from novelty_agent_framework.tools.database_search.adapter import compile_search_plan


class Client:
    def __init__(self, responses):
        self.responses = iter(responses)
        self.messages = []

    def complete(self, messages, *, options=None):
        self.messages.append(messages)
        return ModelResponse(content=json.dumps(next(self.responses), ensure_ascii=False))


def ref(i, *aliases):
    return {"concept_id": f"C{i}", "selected_aliases": list(aliases)}


def choice(i, enabled=False):
    return {"concept_id": f"C{i}", "use_aliases": enabled}


def group(op, *children):
    return {"op": op, "children": list(children)}


def skeleton(*roots):
    return {"strategies": [{"level": level, "root": root} for level, root in
                           zip(("strict", "medium", "broad"), roots)]}


def catalog():
    return {"concepts": [
        {"canonical_term": "assistive cart", "aliases": ["mobility cart"], "role": "object", "necessity": "required"},
        {"canonical_term": "speech synthesis", "aliases": [], "role": "method", "necessity": "optional"},
        {"canonical_term": "speaker", "aliases": [], "role": "component", "necessity": "optional"},
    ]}


def inputs():
    p = NoveltyPoint(point_id="N", claim="小车通过扬声器合成语音", technical_features=["语音合成"])
    t = ResearchTask(task_id="T", novelty_point_id="N", task_type="literature_search", language="en",
                     description="针对该查新点执行英文文献检索。")
    return p, t


def test_english_preparation_local_repair_and_persisted_tree(tmp_path):
    translation = {"translations": {"claim": "A talking assistive cart", "feature_0": "speech synthesis"}}
    bad = catalog()
    bad["concepts"][1]["aliases"] = ["合成"]
    roots = [group("AND", choice(1), choice(2), choice(3)), group("AND", choice(1), choice(2)), choice(1, True)]
    client = Client([translation, bad, catalog(), skeleton(*roots[:2], roots[1]), skeleton(*roots)])
    agent = SearchPlannerAgent(client, max_attempts=5)
    p, t = inputs()
    plan = agent.plan(p, t)
    assert len(client.messages) == 5
    assert all(not HAN.search(m.content) for messages in client.messages[1:] for m in messages)
    f = tmp_path / "plan.json"
    f.write_text(plan.model_dump_json())
    restored = bind_plan(json.loads(f.read_text()), t)
    assert restored == plan
    for database in ("arxiv", "springer", "ieee_xplore", "sciencedirect"):
        queries = compile_search_plan(restored, database=database)
        assert len(queries) == 3
        assert "mobility cart" not in queries[0].query
        assert '"mobility cart"' in queries[-1].query
    with pytest.raises(ValueError, match="language"):
        bind_plan(restored, t.model_copy(update={"language":"zh"}))
    with pytest.raises(ValueError):
        read_plan({**json.loads(f.read_text()), "schema_version":"unknown"})


def test_cross_role_or_and_semantic_absorption():
    from novelty_agent_framework.core.planner_validation import validate_strategy_set, validate_gradient, PlannerIssue
    from novelty_agent_framework.agents.search_plan_compiler import compile_strategies
    from novelty_agent_framework.schemas.planner_v1 import FrozenCatalog, StrategyDraftSet

    cat = FrozenCatalog(task_id="T", novelty_point_id="N", language="en", ruleset_version="1",
        concepts=[{"id": f"C{i}", **c} for i, c in enumerate(catalog()["concepts"], 1)])
    strict = group("AND", ref(1), ref(2))
    invalid = group("OR", strict, group("AND", ref(1, "mobility cart"), ref(3)))
    draft = StrategyDraftSet.model_validate(skeleton(invalid, strict, ref(1)))
    with pytest.raises(PlannerIssue, match="same role"):
        validate_strategy_set(draft, cat)
    absorbed = group("OR", strict, group("AND", strict, ref(3)))
    draft = StrategyDraftSet.model_validate(skeleton(strict, absorbed, ref(1)))
    with pytest.raises(PlannerIssue, match="exactly the same"):
        validate_gradient(compile_strategies(draft, cat), draft)


@pytest.mark.parametrize("language", ["zh", "en"])
def test_concept_input_is_prepared_evidence_without_search_language(language):
    from novelty_agent_framework.agents.coordinator import _initial_tasks_for_point

    point, _ = inputs()
    point = point.model_copy(update={"claim": "识别英语语音", "technical_features": ["声学建模"],
                                     "claim_en": "Recognize English speech",
                                     "technical_features_en": ["Acoustic modeling"]})
    task, = _initial_tasks_for_point(point, attempt=1, languages=[language])
    assert task.language == language and task.description and "文献证据" in task.description
    roots = skeleton(group("AND", choice(1), choice(2), choice(3)), group("AND", choice(1), choice(2)), choice(1))
    for description in (task.description,
                        "针对该查新点执行英文文献检索。" if language == "en" else "针对该查新点执行中文文献检索。",
                        "Focus on low-compute deployments."):
        client = Client([catalog(), roots])
        plan = SearchPlannerAgent(client).plan(point, task.model_copy(update={"description": description}))
        concept_input, strategy_input = [
            json.JSONDecoder().raw_decode(messages[1].content.split("Input:\n", 1)[1])[0]
            for messages in client.messages
        ]
        assert "task" not in concept_input and "language" not in concept_input
        assert concept_input.get("scope") == (None if HAN.search(description) else description)
        assert concept_input["novelty_point"]["claim"] == (point.claim_en if language == "en" else point.claim)
        assert plan.catalog.language == language
        assert strategy_input["task"]["description"] == ("" if HAN.search(description) else description)


def test_alias_switch_expands_only_terms_owned_by_this_concept():
    from pydantic import ValidationError
    from novelty_agent_framework.schemas.planner_v1 import FrozenCatalog, StrategyChoices

    entries = catalog()["concepts"]
    entries[0]["aliases"] = ["DSGNN", "another frozen alias"]
    cat = FrozenCatalog(task_id="T", novelty_point_id="N", language="en", ruleset_version="1",
                        concepts=[dict(id=f"C{i}", **c) for i, c in enumerate(entries, 1)])
    choices = StrategyChoices.model_validate(skeleton(choice(1), choice(1, True), choice(2, True)))
    leaves = [s.root for s in choices.bind(cat).strategies]
    assert [leaf.selected_aliases for leaf in leaves] == [(), ("DSGNN", "another frozen alias"), ()]
    with pytest.raises(ValidationError):
        StrategyChoices.model_validate(skeleton(choice(1), choice(1, True), ref(2, "DSGNN")))


def test_alias_reserve_feedback_only_for_saturated_equivalent_broad():
    from novelty_agent_framework.agents.search_plan_compiler import compile_strategies
    from novelty_agent_framework.core.planner_validation import PlannerIssue, validate_gradient
    from novelty_agent_framework.schemas.planner_v1 import FrozenCatalog, StrategyChoices

    entries = catalog()["concepts"]
    entries[1]["aliases"] = ["text to speech"]
    cat = FrozenCatalog(task_id="T", novelty_point_id="N", language="en", ruleset_version="1",
                        concepts=[dict(id=f"C{i}", **c) for i, c in enumerate(entries, 1)])
    strict = group("AND", choice(1), choice(2), choice(3))
    medium = group("AND", choice(1, True), choice(2, True), choice(3))
    def check(*roots, reserve=2):
        bound = StrategyChoices.model_validate(skeleton(*roots)).bind(cat)
        return validate_gradient(compile_strategies(bound, cat), bound, catalog=cat, broad_alias_reserve=reserve)

    equivalent = group("AND", choice(3, True), choice(2, True), choice(1, True))
    with pytest.raises(PlannerIssue) as error:
        check(strict, medium, equivalent)
    assert error.value.issue["path"] == "/strategies/2/root"
    assert "C1, C2" in str(error.value) and "Choose exactly 2" in str(error.value)
    assert len(check(strict, medium, group("AND", choice(1, True), choice(2, True)))) == 2

    partial = group("AND", choice(1, True), choice(2), choice(3))
    for roots, reserve, code in [
        ((strict, partial, partial), 2, "equivalent"),
        ((strict, medium, equivalent), 0, "equivalent"),
        ((medium, equivalent, equivalent), 2, "equivalent"),
        ((strict, medium, strict), 2, "non_monotonic"),
    ]:
        with pytest.raises(PlannerIssue) as error:
            check(*roots, reserve=reserve)
        assert error.value.issue["code"] == code and "Choose exactly" not in str(error.value)


def test_alias_reserve_rule_default_and_overrides(tmp_path):
    from novelty_agent_framework.core.planner_harness import load_rules

    rules = load_rules()
    assert rules.pop("broad_alias_reserve") == 1
    path = tmp_path / "rules.json"
    path.write_text(json.dumps(rules))
    assert load_rules(path)["broad_alias_reserve"] == 1
    for value in (0, 2):
        path.write_text(json.dumps({**rules, "broad_alias_reserve": value}))
        assert load_rules(path)["broad_alias_reserve"] == value
    for value in (-1, True, 1.5):
        path.write_text(json.dumps({**rules, "broad_alias_reserve": value}))
        with pytest.raises(ValueError, match="broad_alias_reserve"):
            load_rules(path)


def test_reserve_decision_retries_invalid_ids_and_applies_only_selected_switches():
    entries = catalog()
    entries["concepts"][1]["aliases"] = ["text to speech"]
    strict = group("AND", choice(1), choice(2))
    expanded = group("AND", choice(1, True), choice(2, True))
    client = Client([entries, skeleton(strict, expanded, expanded),
                     {"concept_ids": ["C3"]}, {"concept_ids": ["C2", "C2"]}, {"concept_ids": ["C2"]}])
    point, task = inputs()
    point = point.model_copy(update={"claim_en": "Talking cart", "technical_features_en": ["speech"]})
    plan = SearchPlannerAgent(client, max_attempts=5).plan(point, task)
    for messages in client.messages[2:]:
        payload = json.JSONDecoder().raw_decode(messages[1].content.split("Input:\n", 1)[1])[0]
        assert [c["id"] for c in payload["candidates"]] == ["C1", "C2"]
        assert "strategies" not in payload and payload["count"] == 1
    assert ["text to speech" in s.expression.model_dump_json() for s in plan.strategies] == [False, False, True]
    assert ["mobility cart" in s.expression.model_dump_json() for s in plan.strategies] == [False, True, True]


def test_alias_decision_runs_both_gradient_checks_after_applying():
    entries = catalog()
    entries["concepts"][1]["aliases"] = ["text to speech"]
    strict = group("AND", choice(1, True), choice(2))
    expanded = group("AND", choice(1, True), choice(2, True))
    client = Client([entries, skeleton(strict, expanded, expanded), {"concept_ids": ["C2"]}])
    point, task = inputs()
    point = point.model_copy(update={"claim_en": "Talking cart", "technical_features_en": ["speech"]})
    with pytest.raises(SearchPlannerExhaustedError, match="strict and medium match exactly") as error:
        SearchPlannerAgent(client, max_attempts=3).plan(point, task)
    assert error.value.audit["history"][-1]["issues"][0]["path"] == "/strategies/1/root"


def test_strategy_repair_preserves_draft_and_reports_each_levels_guarantees():
    concepts = catalog()
    concepts["concepts"][1]["necessity"] = "required"
    strict = group("AND", choice(1), choice(2), choice(3))
    old = skeleton(strict, group("OR", choice(1), choice(2)), choice(1))
    fixed = skeleton(strict, group("AND", choice(1), choice(2)),
                     group("AND", choice(1, True), choice(2)))
    client = Client([concepts, old, fixed])
    point, task = inputs()
    point = point.model_copy(update={"claim_en": "Talking cart", "technical_features_en": ["speech"]})
    SearchPlannerAgent(client, max_attempts=3).plan(point, task)
    prompt = client.messages[-1][-1].content
    payload = json.JSONDecoder().raw_decode(prompt.split("Input:", 1)[1].lstrip())[0]
    repair = payload["repair"]
    assert repair["previous_output"] == old
    assert repair["issues"][0]["code"] == "mixed_role_or"
    assert repair["issues"][0]["path"] == "/strategies/1/root"
    assert repair["coverage_by_level"] == [
        {"level": "strict", "path": "/strategies/0/root", "missing_required_ids": []},
        {"level": "medium", "path": "/strategies/1/root", "missing_required_ids": ["C1", "C2"]},
        {"level": "broad", "path": "/strategies/2/root", "missing_required_ids": ["C2"]},
    ]
    assert "AND" in repair["guidance"] and "use_aliases" in repair["guidance"]


@pytest.mark.parametrize("bad_medium", ["mixed_role_or", "equivalent"])
def test_strategy_recovery_with_no_model_calls_left(bad_medium):
    entries = catalog()
    entries["concepts"][1]["necessity"] = "required"
    entries["concepts"][1]["aliases"] = ["text to speech"]
    strict = group("AND", choice(1), choice(2))
    medium = (group("OR", choice(1), choice(2)) if bad_medium == "mixed_role_or"
              else group("AND", choice(1, True), choice(2)))
    broad = group("AND", choice(1, True), choice(2))
    client = Client([
        {"translations": {"claim": "Talking cart", "feature_0": "speech synthesis"}},
        entries,
        skeleton(strict, medium, broad),
    ])

    plan = SearchPlannerAgent(client, max_attempts=3).plan(*inputs())

    assert len(client.messages) == 3
    expressions = [strategy.expression.model_dump_json() for strategy in plan.strategies]
    assert all("assistive cart" in expr and "speech synthesis" in expr for expr in expressions)
    assert ["mobility cart" in expr for expr in expressions] == [False, True, True]
    assert ["text to speech" in expr for expr in expressions] == [False, False, True]


def test_concurrent_snapshot_publication(tmp_path):
    from novelty_agent_framework.persistence import _publish_planner_snapshot
    p, task = inputs()
    p = p.model_copy(update={"claim_en": "assistive cart", "technical_features_en": ["speech synthesis"]})
    strict = group("AND", choice(1), choice(2), choice(3))
    client = Client([catalog(), skeleton(strict, group("AND", choice(1), choice(2)), choice(1))])
    plan = SearchPlannerAgent(client).plan(p, task)
    task = ResearchTask(task_id=plan.task_id, novelty_point_id=plan.novelty_point_id,
                        language="en", task_type="literature_search")
    def publish(_):
        _publish_planner_snapshot(tmp_path, "run-1", task, plan)
    with ThreadPoolExecutor(max_workers=4) as pool:
        list(pool.map(publish, range(10)))
    [snapshot] = (tmp_path / "planner-snapshots").glob("*.json")
    assert read_plan(json.loads(snapshot.read_text())["plan"]) == plan
    different = plan.model_copy(update={"catalog":plan.catalog.model_copy(update={"ruleset_version":"changed"})})
    with pytest.raises(ValueError, match="Conflicting"):
        _publish_planner_snapshot(tmp_path, "run-1", task, different)


def test_translation_failure_never_starts_concepts():
    client = Client([{"translations": {"claim":"仍有中文"}}])
    p, t = inputs()
    with pytest.raises(SearchPlannerExhaustedError, match="translate_inputs"):
        SearchPlannerAgent(client, max_attempts=3).plan(p, t)
    assert len(client.messages) == 1


def test_paired_routes_and_local_aliases_round_trip_in_new_process(tmp_path):
    import os
    import subprocess
    import sys
    from novelty_agent_framework.agents.search_plan_compiler import compile_strategies
    from novelty_agent_framework.core.planner_validation import validate_strategy_set, validate_gradient
    from novelty_agent_framework.schemas.planner_v1 import FrozenCatalog, SearchPlanV1, StrategyDraftSet, Term

    concepts = catalog()["concepts"] + [
        dict(canonical_term="haptic coding", aliases=[], role="method", necessity="optional"),
        dict(canonical_term="振动阵列", aliases=[], role="component", necessity="optional"),
    ]
    frozen = FrozenCatalog(task_id="T", novelty_point_id="N", language="zh", ruleset_version="test",
                           concepts=[dict(id=f"C{i}", **c) for i, c in enumerate(concepts, 1)])
    left = group("AND", ref(1, "mobility cart"), ref(2), ref(3))
    right = group("AND", ref(1), ref(4), ref(5))
    strict = group("OR", left, right)
    medium = group("OR", group("AND", ref(1, "mobility cart"), ref(2)), right)
    draft = StrategyDraftSet.model_validate(skeleton(strict, medium, ref(1, "mobility cart")))
    validate_strategy_set(draft, frozen)
    compiled = compile_strategies(draft, frozen)
    validate_gradient(compiled, draft)
    plan = SearchPlanV1(schema_version="planner.search-plan.v1", catalog=frozen, strategies=compiled)
    def matches(node, terms):
        if isinstance(node, Term):
            return node.term in terms
        return (all if node.op == "AND" else any)(matches(child, terms) for child in node.children)
    expr = compiled[0].expression
    assert matches(expr, {"mobility cart", "speech synthesis", "speaker"})
    assert matches(expr, {"assistive cart", "haptic coding", "振动阵列"})
    assert not matches(expr, {"mobility cart", "haptic coding", "振动阵列"})
    assert not matches(expr, {"assistive cart", "speech synthesis", "振动阵列"})
    path = tmp_path / "plan.json"
    path.write_text(plan.model_dump_json(), encoding="utf-8")
    script = ("import json,sys; from novelty_agent_framework.schemas.plan_reader import read_plan; "
              "print(read_plan(json.load(open(sys.argv[1],encoding='utf-8'))).model_dump_json())")
    env = {**os.environ, "PYTHONPATH": os.pathsep.join(sys.path)}
    echoed = subprocess.check_output([sys.executable, "-c", script, str(path)], encoding="utf-8", env=env)
    assert json.loads(echoed) == plan.model_dump(mode="json")


def test_partial_translation_preserves_feature_order_and_english_source():
    p, t = inputs()
    p = p.model_copy(update={"claim":"An assistive cart", "technical_features":["语音", "LED"],
                             "technical_features_en":["unbound partial translation"]})
    roots = skeleton(group("AND", choice(1), choice(2), choice(3)), group("AND", choice(1), choice(2)), choice(1))
    client = Client([{"translations": {"feature_0": "speech"}}, catalog(), roots])
    SearchPlannerAgent(client, max_attempts=3).plan(p, t)
    prompt = client.messages[1][-1].content
    assert '["speech", "LED"]' in prompt and "An assistive cart" in prompt
    assert "unbound partial translation" not in prompt and not HAN.search(prompt)


def test_decision_diagram_matches_exhaustive_boolean_semantics():
    from itertools import product
    from random import Random
    from novelty_agent_framework.core.planner_validation import _DecisionDiagram, VerificationLimit
    from novelty_agent_framework.schemas.planner_v1 import Term, TermGroup

    rng = Random(801)
    names = ("a", "b", "c", "d")
    def tree(depth):
        if depth == 0 or rng.randrange(3) == 0:
            return Term(term=rng.choice(names))
        return TermGroup(op=rng.choice(("AND", "OR")), children=(tree(depth - 1), tree(depth - 1)))
    def evaluate(node, values):
        if isinstance(node, Term):
            return values[node.term]
        return (all if node.op == "AND" else any)(evaluate(child, values) for child in node.children)
    diagram = _DecisionDiagram(10000)
    cases = [dict(zip(names, bits)) for bits in product((False, True), repeat=len(names))]
    for _ in range(100):
        left, right = tree(3), tree(3)
        a, b = diagram.compile(left), diagram.compile(right)
        assert (diagram.combine("AND", a, b) == a) == all(
            not evaluate(left, case) or evaluate(right, case) for case in cases)
        assert (a == b) == all(evaluate(left, case) == evaluate(right, case) for case in cases)
        if diagram.combine("AND", a, b) != a:
            witness = diagram.witness(a, b)
            assert all(evaluate(left, case) and not evaluate(right, case) for case in cases
                       if all(case[k] == v for k, v in witness.items()))
    with pytest.raises(VerificationLimit):
        _DecisionDiagram(0).compile(TermGroup(op="OR", children=(Term(term="a"), Term(term="b"))))
