"""查新任务的解释语言约定，与文献检索语言独立。"""

CHINESE_EXPLANATIONS = (
    "<response_language>\n"
    "Use Simplified Chinese for generated summaries, descriptions of contributions, comparisons, "
    "reasons for judgments, explanations, and user-facing prose, even when the search scope, "
    "the Query Paper, or ResearchTask.language is English.\n"
    "Keep search terms and expressions in the language required by the Research Task. Preserve "
    "paper titles, authors, proper names, URLs, DOI values, original quotations, and exact_quote. "
    "MUST NOT translate or rewrite quotations.\n"
    "Preserve the contract formats for JSON field names, enum values, IDs, tool names, option labels, "
    "and fields that explicitly require English, such as claim_en.\n"
    "</response_language>"
)


def with_chinese_explanations(system: str) -> str:
    """在模型调用边界追加约定，覆盖文件模板和内置备用提示词。"""
    return system if CHINESE_EXPLANATIONS in system else f"{system}\n\n{CHINESE_EXPLANATIONS}"
