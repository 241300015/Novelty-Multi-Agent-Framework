import pytest

from scripts.reviewer_reading_pilot import Observation, check_features, split_text


def test_segment_offsets():
    text = "  abc\n" * 701 + "最后一段 "
    spans = list(split_text(text, 90))
    assert all(0 < b-a <= 90 for a,b in spans)
    assert text == "".join(text[a:b] for a,b in spans)


def test_note_scope_and_coverage():
    rows = [Observation(feature=f"F{i}", reason="核实", segments=["D1-S1"]) for i in range(1,4)]
    check_features(rows, {"D1-S1"})
    with pytest.raises(ValueError):
        check_features(rows, {"D2-S1"})
    with pytest.raises(ValueError):
        check_features(rows[:-1], {"D1-S1"})
