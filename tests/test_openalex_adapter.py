import json

import pytest

from novelty_agent_framework.schemas import SearchConcept, SearchPlan, SearchStrategy
from novelty_agent_framework.tools.openalex_adapter import (
    OPENALEX_SELECT,
    OpenAlexQueryAdapter,
    map_openalex_work,
    reconstruct_abstract,
)


def plan():
    return SearchPlan(
        task_id="T1",
        novelty_point_id="NP1",
        concepts=[
            SearchConcept(concept_id="C1", name="方法", terms=["动态 邻居", "图学习"]),
            SearchConcept(concept_id="C2", name="场景", terms=["通信"]),
        ],
        strategies=[
            SearchStrategy(strategy_id="S1", level="strict", expression="C1 AND C2"),
            SearchStrategy(strategy_id="S2", level="broad", expression="C1 OR C2"),
        ],
    )


def test_openalex_strict_zh_then_unfiltered_broad_queries():
    compiled = OpenAlexQueryAdapter().compile(plan())
    strict, broad = [json.loads(item.query) for item in compiled]
    assert strict["exact"] is True and strict["language"] == "zh"
    assert broad["exact"] is False and broad["language"] is None
    assert '"动态 邻居"' in strict["search"]
    assert strict["select"] == OPENALEX_SELECT


def test_abstract_inverted_index_reconstruction_is_deterministic():
    text, warnings = reconstruct_abstract({"中文": [0], "摘要": [1], "内容": [2]})
    assert text == "中文 摘要 内容" and warnings == []
    assert reconstruct_abstract({"a": [0], "b": [0]})[0] == ""
    assert reconstruct_abstract({"a": [0], "b": [2]})[0] == ""


def test_openalex_mapping_preserves_oa_and_retraction_state():
    hit, warnings = map_openalex_work(
        {
            "id": "https://openalex.org/W1",
            "doi": "https://doi.org/10.1/test",
            "display_name": "中文论文",
            "publication_year": 2025,
            "language": "zh",
            "type": "article",
            "authorships": [{"author": {"display_name": "张三"}}],
            "best_oa_location": {
                "landing_page_url": "https://example.org/article",
                "pdf_url": "https://example.org/article.pdf",
            },
            "open_access": {"oa_status": "gold"},
            "abstract_inverted_index": {"摘要": [0]},
            "cited_by_count": 12,
            "is_retracted": True,
            "is_paratext": False,
        }
    )
    assert hit.document_id == "W1"
    assert hit.authors == ("张三",)
    assert hit.abstract == "摘要"
    assert hit.raw_metadata["is_retracted"] is True
    assert warnings and "retracted" in warnings[-1]


def test_paratext_is_excluded():
    hit, warnings = map_openalex_work({"id": "W1", "display_name": "x", "is_paratext": True})
    assert hit is None and warnings


def test_not_expression_is_supported():
    value = plan().model_copy(
        update={"strategies": [SearchStrategy(strategy_id="S3", level="broad", expression="C1 AND NOT C2")]}
    )
    payload = json.loads(OpenAlexQueryAdapter().compile(value)[0].query)
    assert "AND NOT" in payload["search"]


def test_long_top_level_or_query_is_split_deterministically():
    concepts = [SearchConcept(concept_id=f"C{i}", name=f"n{i}", terms=["词" * 800]) for i in range(1, 7)]
    value = SearchPlan(
        task_id="T1",
        novelty_point_id="NP1",
        concepts=concepts,
        strategies=[SearchStrategy(strategy_id="S-long", level="broad", expression=" OR ".join(f"C{i}" for i in range(1, 7)))],
    )
    compiled = OpenAlexQueryAdapter().compile(value)
    assert len(compiled) > 1
    assert all(len(item.query.encode()) <= 3800 for item in compiled)
    assert compiled[0].strategy_id.startswith("S-long:part-1-of-")
