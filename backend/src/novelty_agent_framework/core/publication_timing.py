"""Publication order is a property of the sources, independent of technical overlap."""
from __future__ import annotations

import re
from datetime import datetime

TIME_FIELDS = ("publication_cutoff_year", "publication_years", "time_relation", "time_reason")


def cutoff_from_paper(paper) -> int | None:
    """Only explicit input metadata can set a year. Never date a paper from its text or ID."""
    values = {value.strip() for key, value in paper.metadata.items()
              if key.casefold() in {"publication_cutoff_year", "publication_year"}}
    if len(values) != 1:
        return None
    text = values.pop()
    if not re.fullmatch(r"[1-9][0-9]{3}", text) or int(text) > datetime.now().year + 1:
        return None
    return int(text)


def publication_scope(paper, role):
    if getattr(getattr(role, "config", None), "execution_mode", None) != "standard":
        return {}
    year = cutoff_from_paper(paper)
    return {"publication_cutoff_year": year} if year is not None else {}


def publication_timing(cutoff, years, *, verified=True):
    """Same calendar years have no verifiable order at this precision."""
    years = sorted({y for y in years if type(y) is int and 1000 <= y <= 9999})
    if not verified:
        reason = "source_unverified"
    elif cutoff is None:
        reason = "target_year_unknown"
    elif not years:
        reason = "source_year_unknown"
    elif max(years) > cutoff:
        reason = "after_cutoff"
    elif len(years) != 1:
        reason = "conflicting_years"
    elif years[0] == cutoff:
        reason = "same_year"
    else:
        reason = "earlier_year"
    return {"publication_cutoff_year": cutoff, "publication_years": years, "time_reason": reason,
            "time_relation": "earlier_year" if reason == "earlier_year" else "unverified"}


def publication_notes(review):
    """The report retains publication limits even if the narrator omits them."""
    timing = review.summary_harness_state.get("publication_timing", {})
    notes = []
    for item in timing.values():
        years = "、".join(str(y) for y in item["publication_years"]) or "未知"
        cutoff = item["publication_cutoff_year"] or "未知"
        if item["time_relation"] == "earlier_year":
            order = "所记录的发表年份较早，比较精度为年。"
        else:
            order = "发表先后待核。技术特征的支持不能证明该文献早于目标论文。"
        notes.append(f'{review.novelty_point_id} 的文献 {item["work_id"]} 记录年份为{years}，'
                     f'目标截止年为{cutoff}。{order}')
    return list(dict.fromkeys(notes))
