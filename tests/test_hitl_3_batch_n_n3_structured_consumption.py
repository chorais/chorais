"""HITL-3 Batch N, unit N3 — structured consumption validation (real-wired).

Charter N3 (session-log.md §4 L97): structured extraction; structured
consumption pipeline; consumer-facing consumption contracts; consumption
validation. Posture: observational-only extraction (ruling C-2 — never
enforced, m5s4d6-provider-corpus.py L896-899); no certified execution surface
is modified by this unit (behavioural-effect boundary, session-log.md §5 L235).

Validation layers:
1. Container taxonomy fixtures — every F-2 container class
   (structured-consumption-m54f.md L16-26; m5s4d6-output-format-analysis.py
   L112-144 methodology).
2. Declared-field classification mechanics — present/partial/absent via
   json / separator / mention (C-2 methodology, m5s4d6-provider-corpus.py
   L896-963).
3. Determinism and totality (non-enforcement) guarantees.
4. Repair probe reported observationally only — never used to extract.
5. Structured consumption pipeline — real PersonaResult consumption type.
6. F-2 corpus replay — the module's container distribution over the full
   accepted Batch M corpus (336 + 336 rows) must equal the recorded F-2
   analysis (structured-consumption-m54f.md L18-26); deviations would be
   surfaced as contradictions (N-S6), never absorbed.
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from chorais.runtime.structured_consumption import (
    CONTAINER_CLASSES,
    StructuredProjection,
    classify_output,
    extract_structured,
)

REPO = Path(__file__).resolve().parent.parent
F2_DIR = REPO / "tests" / "results" / "HITL-3" / "Batch-M" / "materialisations-f"

# Recorded F-2 empirical base (structured-consumption-m54f.md L18-26).
F2_RECORDED = {
    "a": {
        "rows": 336,
        "containers": {
            "json": 147,
            "json-malformed": 7,
            "markdown-labelled": 146,
            "markdown-light": 10,
            "prose": 26,
        },
        "strict": 147,
    },
    "b": {
        "rows": 336,
        "containers": {
            "json": 165,
            "json-malformed": 2,
            "markdown-labelled": 131,
            "markdown-light": 1,
            "prose": 37,
        },
        "strict": 165,
    },
}

STRICT_JSON = (
    '{"answer": "42", "confidence": 0.9, '
    '"reasoning_summary": "derived by careful analysis", '
    '"metadata": {"source": "validation"}}'
)
TRAILING_JSON = STRICT_JSON + "\n\nHope this helps."
TRUNCATED_JSON = '{"answer": "42", "confidence": 0.9'
MALFORMED_JSON = '{"answer": 42, "confidence": }'
FENCED_JSON = '```json\n{"answer": "42", "confidence": 0.9}\n```'
# Label style matches the accepted corpus (colon after the closing
# asterisks — the style LABEL_RE matches; verified against model-a/model-b
# corpus rows, e.g. adversarial_critic Q1).
MARKDOWN_LABELLED = (
    "**Answer**: 42\n\n**Confidence**: high\n\n"
    "**Reasoning Summary**: careful analysis\n"
)
MARKDOWN_LIGHT = "**Answer**: 42\n"
PROSE = "The answer is forty-two, arrived at by careful reasoning."

DECLARED_FIELDS = ["answer", "confidence", "reasoning_summary", "metadata"]


# ---------------------------------------------------------------------------
# 1. Container taxonomy fixtures
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("text", "done_reason", "expected"),
    [
        (STRICT_JSON, None, "json"),
        (TRAILING_JSON, None, "json"),
        (TRUNCATED_JSON, "length", "json-truncated"),
        (TRUNCATED_JSON, None, "json-malformed"),
        (MALFORMED_JSON, "stop", "json-malformed"),
        (FENCED_JSON, None, "json"),
        (MARKDOWN_LABELLED, None, "markdown-labelled"),
        (MARKDOWN_LIGHT, None, "markdown-light"),
        (PROSE, None, "prose"),
        ("", None, "prose"),
    ],
)
def test_container_taxonomy(text, done_reason, expected):
    cls = classify_output(text, done_reason)
    assert cls["container"] == expected
    assert cls["container"] in CONTAINER_CLASSES


def test_strict_vs_trailing():
    strict = classify_output(STRICT_JSON)
    trailing = classify_output(TRAILING_JSON)
    assert strict["json_strict_parse_ok"] is True
    assert strict["json_trailing_prose"] is False
    assert trailing["json_strict_parse_ok"] is False
    assert trailing["json_trailing_prose"] is True
    assert trailing["json_doc"] == json.loads(STRICT_JSON)
    assert trailing["json_trailing"] == "Hope this helps."


def test_fenced_flag_and_parse():
    cls = classify_output(FENCED_JSON)
    assert cls["fenced"] is True
    assert cls["json_prefix_parse_ok"] is True
    assert cls["json_keys"] == ["answer", "confidence"]


def test_repair_probe_reported_not_applied():
    # json-truncated: repairable body — probe True (reported), doc stays None
    # (observational only; extraction from repair is N5 scope).
    cls = classify_output(TRUNCATED_JSON, "length")
    assert cls["container"] == "json-truncated"
    assert cls["json_repair_probe_ok"] is True
    assert cls["json_doc"] is None

    # genuinely malformed: probe False.
    bad = classify_output(MALFORMED_JSON, "stop")
    assert bad["container"] == "json-malformed"
    assert bad["json_repair_probe_ok"] is False


# ---------------------------------------------------------------------------
# 2. Declared-field classification mechanics (C-2 observational)
# ---------------------------------------------------------------------------


def test_declared_fields_all_present_via_json():
    p = extract_structured(STRICT_JSON, declared_fields=DECLARED_FIELDS)
    assert [f["classification"] for f in p.declared_fields] == [
        "present",
        "present",
        "present",
        "present",
    ]
    assert all(f["via"] == "json" for f in p.declared_fields)
    assert p.field_counts == {"present": 4, "partial": 0, "absent": 0}


def test_declared_field_partial_via_json_empty_value():
    p = extract_structured(
        '{"answer": "", "confidence": 0.5}',
        declared_fields=["answer", "confidence"],
    )
    by_field = {f["field"]: f for f in p.declared_fields}
    assert by_field["answer"]["classification"] == "partial"
    assert by_field["answer"]["via"] == "json"
    assert by_field["confidence"]["classification"] == "present"
    assert p.field_counts == {"present": 1, "partial": 1, "absent": 0}


def test_declared_fields_via_separator_and_absent():
    p = extract_structured(MARKDOWN_LABELLED, declared_fields=DECLARED_FIELDS)
    by_field = {f["field"]: f for f in p.declared_fields}
    assert by_field["answer"]["classification"] == "present"
    assert by_field["answer"]["via"] == "separator"
    assert by_field["confidence"]["classification"] == "present"
    assert by_field["confidence"]["via"] == "separator"
    assert by_field["reasoning_summary"]["classification"] == "present"
    assert by_field["reasoning_summary"]["via"] == "separator"
    assert by_field["metadata"]["classification"] == "absent"
    assert by_field["metadata"]["via"] is None
    assert p.field_counts == {"present": 3, "partial": 0, "absent": 1}


def test_declared_field_partial_via_mention():
    p = extract_structured(PROSE, declared_fields=["answer"])
    (record,) = p.declared_fields
    assert record["classification"] == "partial"
    assert record["via"] == "mention"
    assert p.field_counts == {"present": 0, "partial": 1, "absent": 0}


def test_declared_fields_mapping_with_declared_type():
    p = extract_structured(
        STRICT_JSON,
        declared_fields={"answer": {"declared_type": "string"}},
    )
    (record,) = p.declared_fields
    assert record["field"] == "answer"
    assert record["declared_type"] == "string"
    assert record["classification"] == "present"


def test_field_agnostic_without_declared_fields():
    p = extract_structured(MARKDOWN_LABELLED)
    assert p.declared_fields == ()
    assert p.field_counts == {}
    assert p.md_labels == ("answer", "confidence", "reasoning summary")
    assert p.md_label_count == 3
    assert p.json_doc is None
    assert p.json_keys == ()


def test_json_doc_and_keys_exposed():
    p = extract_structured(STRICT_JSON)
    assert p.json_doc == json.loads(STRICT_JSON)
    assert p.json_keys == ("answer", "confidence", "metadata", "reasoning_summary")


# ---------------------------------------------------------------------------
# 3. Determinism and totality (non-enforcement)
# ---------------------------------------------------------------------------


def test_determinism():
    a = extract_structured(MARKDOWN_LABELLED, declared_fields=DECLARED_FIELDS)
    b = extract_structured(MARKDOWN_LABELLED, declared_fields=DECLARED_FIELDS)
    assert a == b
    d1 = json.dumps(a.to_dict(), sort_keys=True)
    d2 = json.dumps(b.to_dict(), sort_keys=True)
    assert d1 == d2


@pytest.mark.parametrize(
    "garbage",
    ["", "\x00\x01 binary-ish garbage", "{", "```", "* ", "}", "```json\n{"],
)
def test_totality_never_raises_never_gates(garbage):
    p = extract_structured(garbage)
    assert isinstance(p, StructuredProjection)
    assert p.container in CONTAINER_CLASSES


def test_projection_is_frozen():
    p = extract_structured(STRICT_JSON)
    with pytest.raises(Exception):
        p.container = "prose"  # type: ignore[misc]


# ---------------------------------------------------------------------------
# 5. Structured consumption pipeline — real PersonaResult consumption type
# ---------------------------------------------------------------------------


def test_pipeline_from_persona_result():
    # The certified consumption type (chorais/runtime/persona_executor.py
    # L73-79) is the documented pipeline source: its opaque-text output feeds
    # the extraction surface. No certified surface is modified — the flow is
    # consumer-side adoption (work unit §4/§8).
    from chorais.runtime.persona_executor import PersonaResult

    result = PersonaResult(
        output=MARKDOWN_LABELLED,
        memory_written=[],
        safety_violations=[],
        provider_metadata={},
        logs=[],
    )
    p = extract_structured(result.output, declared_fields=DECLARED_FIELDS)
    assert p.container == "markdown-labelled"
    assert p.field_counts == {"present": 3, "partial": 0, "absent": 1}
    assert result.output == MARKDOWN_LABELLED  # output untouched (observational)


# ---------------------------------------------------------------------------
# 6. F-2 corpus replay — adoption fidelity against the empirical base
# ---------------------------------------------------------------------------


def _replay(tag: str) -> tuple[int, dict[str, int], int]:
    ledger = F2_DIR / f"model-{tag}" / "corpus-m54f.jsonl"
    distribution: dict[str, int] = {}
    strict = 0
    rows = 0
    with ledger.open(encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            record = json.loads(line)
            if record.get("status") != "ok":
                continue
            rows += 1
            done = (record.get("raw_summary") or {}).get("done_reason")
            cls = classify_output(record["output"], done)
            distribution[cls["container"]] = distribution.get(cls["container"], 0) + 1
            if cls["json_strict_parse_ok"]:
                strict += 1
    return rows, distribution, strict


@pytest.mark.parametrize("tag", ["a", "b"])
def test_f2_corpus_replay_matches_recorded_analysis(tag):
    ledger = F2_DIR / f"model-{tag}" / "corpus-m54f.jsonl"
    if not ledger.exists():
        pytest.skip(f"accepted Batch M F-2 ledger not present: {ledger}")
    rows, distribution, strict = _replay(tag)
    recorded = F2_RECORDED[tag]
    assert rows == recorded["rows"], f"model-{tag}: row count drifted from F-2"
    assert distribution == recorded["containers"], (
        f"model-{tag}: container distribution contradicts the recorded F-2 "
        f"analysis (structured-consumption-m54f.md L23-26) — surface, do not absorb"
    )
    assert strict == recorded["strict"], (
        f"model-{tag}: strict-JSON count contradicts the recorded F-2 analysis "
        f"(structured-consumption-m54f.md L20-21)"
    )