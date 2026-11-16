"""Runtime-owned excerpts and append-only source notes. No semantic verdicts."""
import json
import re

from ..schemas.context_memory import ContinuationMemory, IndexedMemory


def excerpts(sources):
    result = {}
    for ref, source in sources.items():
        # Partition all bytes by character offset, preserving whitespace and
        # punctuation. A long sentence is split without rewriting its text.
        start = 0
        index = 0
        for match in re.finditer(r"(?<=[.!?])\s+|\n\n+", source.text):
            end = match.end()
            while end - start > 360:
                result[f"{ref}:p{index}"] = (ref, start, start + 360, source.text[start:start + 360])
                index += 1
                start += 360
            if end > start:
                result[f"{ref}:p{index}"] = (ref, start, end, source.text[start:end])
                index += 1
                start = end
        while start < len(source.text):
            end = min(len(source.text), start + 360)
            result[f"{ref}:p{index}"] = (ref, start, end, source.text[start:end])
            index += 1
            start = end
    return result


def annotate_history(history, sources, spans):
    history = json.loads(json.dumps(history, ensure_ascii=False))
    for ref, source in sources.items():
        annotated = "".join(f"[{key}]" + value[3] for key, value in spans.items() if value[0] == ref)
        found = False
        for row in history:
            if ref not in row["source_refs"]:
                continue
            content = row["message"].get("content") or ""
            for original, replacement in ((source.text, annotated),
                    (json.dumps(source.text, ensure_ascii=False)[1:-1], json.dumps(annotated, ensure_ascii=False)[1:-1]),
                    (json.dumps(source.text)[1:-1], json.dumps(annotated)[1:-1])):
                if original in content:
                    row["message"]["content"] = content.replace(original, replacement)
                    found = True
                    break
        if not found:
            raise ValueError("source text missing from complete history")
    return history


def resolve_indexed(content, sources, previous):
    value = IndexedMemory.model_validate_json(content)
    if set(value.source_notes) != set(sources):
        raise ValueError("new source coverage mismatch")
    spans = excerpts(sources)
    data = previous.model_dump(mode="json") if previous else dict(
        source_notes={}, details={}, findings=[], unresolved=[], contradictions=[], unprocessed=[], next_information=[])
    for ref, note in value.source_notes.items():
        if ref in data["source_notes"]:
            raise ValueError("attempt to overwrite protected source note")
        items = []
        for field in ("method", "conditions", "results", "limitations"):
            fact = getattr(note, field)
            if fact is None:
                continue
            citations = []
            for key in fact.excerpt_refs:
                if key not in spans or spans[key][0] != ref:
                    raise ValueError("excerpt is not from this source")
                citations.append({"source_ref": ref, "quote": spans[key][3]})
            items.append({"kind": "fact", "text": f"{field}: {fact.text}", "citations": citations})
        if not items:
            raise ValueError("no supported reading note; original must remain")
        data["source_notes"][ref] = {"kind": "unknown", "text": "已提取候选笔记，尚未认证业务分析完成。", "citations": []}
        data["details"][ref] = [*items, *({"kind": "unknown", "text": t, "citations": []} for t in note.unknowns)]
    data["next_information"] = value.next_information
    return ContinuationMemory.model_validate(data)
