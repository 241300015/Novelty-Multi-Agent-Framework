"""Deterministic checks on concepts, strategy skeletons and compiled Boolean trees."""
from __future__ import annotations

from ..schemas.planner_v1 import AliasChoice, ConceptRef, HAN, LEVELS, Term



class PlannerIssue(ValueError):
    def __init__(self, code, path, message):
        super().__init__(message)
        self.issue = {"code": code, "path": path, "message": message}


class VerificationLimit(RuntimeError):
    pass


def _combine_guarantees(op, children):
    return set.union(*children) if op == "AND" else set.intersection(*children)


def strategy_repair_feedback(draft, required_ids, limits):
    """Describe coverage even when another check rejected an earlier subtree."""
    required = set(required_ids)
    coverage = []

    def visit(node, depth):
        nonlocal nodes
        nodes += 1
        if nodes > limits["max_tree_nodes"] or depth > limits["max_tree_depth"]:
            raise VerificationLimit("tree_limit")
        if isinstance(node, (AliasChoice, ConceptRef)):
            return {node.concept_id}
        return _combine_guarantees(node.op, [visit(child, depth + 1) for child in node.children])

    for i, strategy in enumerate(draft.strategies):
        nodes = 0
        level = {"level": strategy.level, "path": f"/strategies/{i}/root"}
        try:
            level["missing_required_ids"] = sorted(required - visit(strategy.root, 1))
        except VerificationLimit:
            level["coverage_unavailable"] = "tree_limit"
        coverage.append(level)
    return {
        "coverage_by_level": coverage,
        "guidance": (
            "Every level must require all required_ids together (AND) on every matching path. "
            "Restore each missing_required_id at the listed root. When broadening with aliases, "
            "set use_aliases to true on a leaf whose catalog entry has unused aliases. "
            "Keep the AND relationship between required concepts at medium and broad. "
            "Keep previously enabled aliases active and preserve valid alternative routes."
        ),
    }


def validate_concepts(draft, rules, language):
    for i, concept in enumerate(draft.concepts):
        for key in ("role", "necessity"):
            if getattr(concept, key) not in rules[key]:
                raise PlannerIssue("invalid_enum", f"/concepts/{i}/{key}", f"Select a listed {key}")
        if language == "en":
            fields = [("canonical_term", concept.canonical_term)]
            fields.extend((f"aliases/{j}", term) for j, term in enumerate(concept.aliases))
            for path, value in fields:
                if HAN.search(value):
                    raise PlannerIssue("untranslated_term", f"/concepts/{i}/{path}", "Use an English search term")
    if not any(c.necessity == "required" for c in draft.concepts):
        raise PlannerIssue("missing_required", "/concepts", "Identify at least one essential concept")


def validate_strategy_set(draft, catalog, *, max_depth=16, max_nodes=128):
    concepts = {c.id: c for c in catalog.concepts}
    required = {c.id for c in catalog.concepts if c.necessity == "required"}
    if {s.level for s in draft.strategies} != set(LEVELS):
        raise PlannerIssue("invalid_levels", "/strategies", "Return one strategy per level")

    def visit(node, path, depth):
        nonlocal nodes
        nodes += 1
        if nodes > max_nodes or depth > max_depth:
            raise PlannerIssue("tree_limit", path, f"Use at most {max_nodes} nodes and depth {max_depth} per strategy")
        if isinstance(node, ConceptRef):
            concept = concepts.get(node.concept_id)
            if concept is None:
                raise PlannerIssue("unknown_ref", path + "/concept_id", "Use a frozen ID")
            if set(node.selected_aliases) - set(concept.aliases):
                raise PlannerIssue("unknown_alias", path + "/selected_aliases", "Select aliases belonging to this ID")
            return {concept.id}
        guarantees = [visit(c, f"{path}/children/{i}", depth + 1) for i, c in enumerate(node.children)]
        common = _combine_guarantees(node.op, guarantees)
        if node.op == "AND":
            return common
        # Ignore common IDs only for role comparison; keep the source tree for compilation.
        def alternatives(child):
            if isinstance(child, ConceptRef):
                return [] if child.concept_id in common else [child.concept_id]
            if child.op == "OR":
                return [cid for c in child.children for cid in alternatives(c)]
            def conjuncts(node):
                if not isinstance(node, ConceptRef) and node.op == "AND":
                    for item in node.children:
                        yield from conjuncts(item)
                else:
                    yield node
            remaining = [c for c in conjuncts(child) if not (
                isinstance(c, ConceptRef) and c.concept_id in common)]
            return alternatives(remaining[0]) if len(remaining) == 1 else []
        roles = {concepts[cid].role for child in node.children for cid in alternatives(child)}
        if len(roles) > 1:
            raise PlannerIssue("mixed_role_or", path, "Direct alternative concepts must have the same role")
        return common

    for i, strategy in enumerate(draft.strategies):
        path = f"/strategies/{i}/root"
        nodes = 0
        missing = required - visit(strategy.root, path, 1)
        if missing:
            raise PlannerIssue("required_coverage", path, f"All paths must cover {sorted(missing)}")


class _DecisionDiagram:
    """Reduced ordered binary decision diagram shared across the three levels."""

    def __init__(self, max_steps):
        self.remaining = max_steps
        self.variables = {}
        self.nodes = [None, None]  # 0 is false, 1 is true
        self.unique = {}
        self.combinations = {}

    def node(self, var, low, high):
        if low == high:
            return low
        key = (var, low, high)
        if key not in self.unique:
            self.unique[key] = len(self.nodes)
            self.nodes.append(key)
        return self.unique[key]

    def combine(self, op, left, right):
        if left == right:
            return left
        left, right = sorted((left, right))
        if left == 0:
            return 0 if op == "AND" else right
        if left == 1:
            return right if op == "AND" else 1
        key = (op, left, right)
        if key not in self.combinations:
            self.remaining -= 1
            if self.remaining < 0:
                raise VerificationLimit("Boolean implication budget exhausted")
            a, a_low, a_high = self.nodes[left]
            b, b_low, b_high = self.nodes[right]
            var = min(a, b)
            if var < a:
                a_low = a_high = left
            if var < b:
                b_low = b_high = right
            low = self.combine(op, a_low, b_low)
            high = self.combine(op, a_high, b_high)
            self.combinations[key] = self.node(var, low, high)
        return self.combinations[key]

    def witness(self, left, right):
        """One partial assignment for left AND NOT right, after existence was proved."""
        assignment = {}
        names = tuple(self.variables)
        while (left, right) != (1, 0):
            lv = self.nodes[left][0] if left > 1 else len(names)
            rv = self.nodes[right][0] if right > 1 else len(names)
            var = min(lv, rv)
            for branch in (0, 1):
                a = self.nodes[left][1 + branch] if lv == var else left
                b = self.nodes[right][1 + branch] if rv == var else right
                if self.combine("AND", a, b) != a:
                    assignment[names[var]] = bool(branch)
                    left, right = a, b
                    break
            else:
                raise ValueError("Expected a proven Boolean difference")
        return assignment

    def compile(self, expression):
        if isinstance(expression, Term):
            var = self.variables.setdefault(expression.term, len(self.variables))
            return self.node(var, 0, 1)
        result = 1 if expression.op == "AND" else 0
        for child in expression.children:
            result = self.combine(expression.op, result, self.compile(child))
        return result


def _leaves(node, path):
    if isinstance(node, ConceptRef):
        yield node, path
    else:
        for i, child in enumerate(node.children):
            yield from _leaves(child, f"{path}/children/{i}")


class AliasReserveIssue(PlannerIssue):
    def __init__(self, path, eligible_ids, count):
        self.eligible_ids = eligible_ids
        self.count = count
        super().__init__("equivalent", path,
                         "medium and broad match exactly the same records. "
                         f"Choose exactly {count} distinct concept IDs to reserve for broad "
                         f"from {', '.join(eligible_ids)}.")

    def validate_selection(self, selection):
        ids = selection.get("concept_ids") if isinstance(selection, dict) else None
        if (not isinstance(ids, list) or set(selection) != {"concept_ids"}
                or len(ids) != self.count or any(cid not in self.eligible_ids for cid in ids)
                or len(set(ids)) != len(ids)):
            raise PlannerIssue("invalid_alias_selection", "/concept_ids",
                               f"Choose exactly {self.count} distinct IDs from {', '.join(self.eligible_ids)}.")
        return ids


def _alias_reserve_issue(medium, broad, catalog, count, path):
    if not count or catalog is None:
        return None
    eligible = {c.id: c.canonical_term for c in catalog.concepts
                if any(alias != c.canonical_term for alias in c.aliases)}
    enabled = {leaf.concept_id for leaf, _ in _leaves(medium.root, "")
               if any(alias != eligible.get(leaf.concept_id) for alias in leaf.selected_aliases)}
    if len(eligible) < 2 or not eligible.keys() <= enabled:
        return None
    present = {leaf.concept_id for leaf, _ in _leaves(broad.root, "")}
    choices = [cid for cid in eligible if cid in present]
    count = min(count, len(eligible))
    if len(choices) >= count:
        return AliasReserveIssue(path, choices, count)
    return None


def _alias_repair_hint(draft, catalog, level):
    """Report an available edit on the rejected candidate, without changing its tree."""
    if catalog is None:
        return ""
    concepts = {c.id: c for c in catalog.concepts}
    for i, strategy in enumerate(draft.strategies):
        if strategy.level == level:
            for leaf, path in _leaves(strategy.root, f"/strategies/{i}/root"):
                if concepts[leaf.concept_id].aliases and not leaf.selected_aliases:
                    return (f" At {path}/use_aliases, consider enabling aliases for {leaf.concept_id} "
                            f"at {level} and keeping them enabled at every broader level. "
                            "Preserve a further relaxation if another level follows.")
    return ""


def validate_gradient(strategies, draft, *, catalog=None, max_steps=250000, broad_alias_reserve=1):
    indices = {s.level: i for i, s in enumerate(draft.strategies)}
    diagram = _DecisionDiagram(max_steps)
    witnesses = []
    roots = [diagram.compile(s.expression) for s in strategies]
    for i, (strict, broad) in enumerate(zip(strategies, strategies[1:])):
        p, q = roots[i:i + 2]
        path = f"/strategies/{indices[broad.level]}/root"
        if diagram.combine("AND", p, q) != p:
            raise PlannerIssue("non_monotonic", path, f"Every {strict.level} hit must match {broad.level}. "
                               f"Counterexample: {diagram.witness(p, q)}")
        if p == q:
            if (strict.level, broad.level) == ("medium", "broad"):
                issue = _alias_reserve_issue(draft.strategies[indices["medium"]], draft.strategies[indices["broad"]],
                                             catalog, broad_alias_reserve, path)
                if issue:
                    raise issue
            hint = (f"Use an optional AND constraint only in {strict.level}, or enable a previously "
                    f"unused alias only in {broad.level}. Adjust both roots if necessary."
                    + _alias_repair_hint(draft, catalog, broad.level))
            raise PlannerIssue("equivalent", path,
                               f"{strict.level} and {broad.level} match exactly the same records. {hint}")
        witnesses.append({"narrower": strict.level, "broader": broad.level,
                          "assignment": diagram.witness(q, p)})
    return witnesses
