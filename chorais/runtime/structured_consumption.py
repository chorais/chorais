"""Structured consumption (HITL-3 Batch N, unit N3): read-only structured
extraction from provider output text.

Posture (evidence-derived; work unit
conversation_history/HITL-3/Batch-N/work-units/N3-work-unit.md):

- The runtime consumes provider output as opaque text (``PersonaResult.output``,
  ``chorais/runtime/persona_executor.py``); this module is the consumer-side
  adoption surface for structured consumption (charter N3). Nothing on the
  certified execution path imported this module at N3 delivery; since Batch N
  N6 the completion-handoff derivation
  (``chorais/providers/completion_handoff.py``) imports ``classify_output``
  to author the observational ``container_type`` field on provider metadata
  (validated response handoff contract, N6-work-unit.md §8 D1/D2) — the
  certified path imports this module for that derivation only. This module's
  own functions remain observational and never enforced: they never gate,
  block, reject, or alter execution output.
- Extraction is observational and never enforced: it never gates, blocks,
  rejects, or alters execution output (ruling C-2 — "Observational conformance
  classification (ruling C-2 — never enforced)",
  ``tests/results/HITL-3/Batch-M/m5s4d6-provider-corpus.py``).
- Container taxonomy and parse semantics are adopted verbatim from the Batch M
  output-format analysis (six classes; prefix JSON parse; balance-aware repair
  probe reported observationally only — never used to extract or recover;
  recovery behaviour is N5 scope, declared-field conformance is N4 scope).
- Declared-field classification (present / partial / absent) runs only when the
  consumer supplies its declared fields; field-agnostic extraction reports the
  container, the parsed JSON document/keys, and markdown labels.
- Determinism: every function is a pure function of
  ``(text, declared_fields, done_reason)``; output keys are sorted where a
  canonical order exists; no wall-clock, no randomness.

Methodology provenance (adopted verbatim):
- ``tests/results/HITL-3/Batch-M/m5s4d6-output-format-analysis.py`` —
  ``classify()`` L112-144, regexes L47-49, ``strip_fences`` L59-69,
  ``parse_leading_json`` L72-78, ``repair_probe`` L81-109.
- ``tests/results/HITL-3/Batch-M/m5s4d6-provider-corpus.py`` —
  ``_classify_field()`` L896-963, ``_field_variants()`` L890-893.
- ``tests/results/HITL-3/Batch-M/materialisations-f/structured-consumption-m54f.md``
  — the F-2 empirical base (gap, taxonomy, distributions).

Known fidelity caveat: ``json-truncated`` requires ``done_reason == "length"``
(F-2 classifier semantics). Consumers without provider raw summaries classify
truncated bodies as ``json-malformed``; the distinction is unavailable without
``done_reason``.
"""

from __future__ import annotations

import json
import re
from collections.abc import Mapping, Sequence
from dataclasses import dataclass, field
from typing import Any

__all__ = [
    "CONTAINER_CLASSES",
    "StructuredProjection",
    "classify_field",
    "classify_output",
    "extract_structured",
]

# Six-class container taxonomy (F-2 parse_taxonomy,
# tests/results/HITL-3/Batch-M/m5s4f-natural-completion.py L1411-1418).
CONTAINER_CLASSES = (
    "json",
    "json-trailing",
    "json-truncated",
    "json-malformed",
    "markdown-labelled",
    "markdown-light",
    "prose",
)

# Adopted verbatim from m5s4d6-output-format-analysis.py L47-49.
LABEL_RE = re.compile(r"\*\*([A-Za-z0-9_ .\-/]+)\*\*\s*:")
HEAD_RE = re.compile(r"^#{1,6}\s+([A-Za-z0-9_ .\-/]+)\s*$", re.M)
FENCE_RE = re.compile(r"^```(?:json)?[ \t]*\n(.*)", re.S)

# Adopted verbatim from m5s4d6-provider-corpus.py L906 (embedded-object scan).
_JSON_OBJECT_RE = re.compile(r"\{[^{}]*(?:\{[^{}]*\}[^{}]*)*\}", re.S)

# Adopted verbatim from m5s4d6-provider-corpus.py L933 (separator-window strip).
_WINDOW_STRIP = " \t\n\r*:|-`)\"'["


def strip_fences(text: str) -> str:
    """Strip a leading fenced code block (m5s4d6-output-format-analysis.py L59-69)."""
    s = text.lstrip()
    if s.startswith("```"):
        m = FENCE_RE.match(s)
        if m:
            inner = m.group(1)
            close = inner.find("```")
            if close != -1:
                inner = inner[:close]
            return inner
    return text


def parse_leading_json(body: str) -> tuple[bool, Any, str | None]:
    """Prefix JSON parse (m5s4d6-output-format-analysis.py L72-78); never raises."""
    try:
        doc, end = json.JSONDecoder().raw_decode(body)
        return True, doc, body[end:].strip()
    except Exception:
        return False, None, None


def repair_probe(body: str) -> bool:
    """Balance-aware closer append (m5s4d6-output-format-analysis.py L81-109).

    Observational heuristic ONLY: the result is reported, never used to
    extract or recover content (N5 owns recovery behaviour).
    """
    stack: list[str] = []
    in_str = False
    esc = False
    for ch in body:
        if in_str:
            if esc:
                esc = False
            elif ch == "\\":
                esc = True
            elif ch == '"':
                in_str = False
        elif ch == '"':
            in_str = True
        elif ch in "{[":
            stack.append(ch)
        elif ch in "}]":
            if stack:
                stack.pop()
    t2 = body + ('"' if in_str else "")
    closers = "".join("}" if c == "{" else "]" for c in reversed(stack))
    for tail in (closers, "\n" + closers):
        try:
            json.loads(t2 + tail)
            return True
        except Exception:
            continue
    return False


def classify_output(text: str, done_reason: str | None = None) -> dict[str, Any]:
    """Classify provider output into the F-2 container taxonomy.

    Ported from ``m5s4d6-output-format-analysis.py`` ``classify()`` L112-144,
    with the parsed document and trailing prose added for extraction reuse.
    ``done_reason`` (when the consumer has provider raw summaries) enables the
    json-truncated distinction; without it, unparseable JSON bodies classify
    as ``json-malformed``.
    """
    fenced = text.lstrip().startswith("```")
    body = strip_fences(text).lstrip()
    starts_json = body.startswith("{") or body.startswith("[")
    ok, doc, trailing = parse_leading_json(body)
    labels = {m.group(1).strip().lower() for m in LABEL_RE.finditer(body)}
    heads = {m.group(1).strip().lower() for m in HEAD_RE.finditer(body)}
    n_md = len(labels) + len(heads)
    if ok:
        cls = "json"
    elif starts_json and done_reason == "length":
        cls = "json-truncated"
    elif starts_json:
        cls = "json-malformed"
    elif n_md >= 2:
        cls = "markdown-labelled"
    elif n_md == 1:
        cls = "markdown-light"
    else:
        cls = "prose"
    keys = sorted(doc.keys()) if (ok and isinstance(doc, dict)) else []
    return {
        "container": cls,
        "fenced": fenced,
        "starts_json": starts_json,
        "json_prefix_parse_ok": ok,
        "json_strict_parse_ok": bool(ok and not trailing),
        "json_trailing_prose": bool(ok and trailing),
        "json_repair_probe_ok": bool(starts_json and not ok and repair_probe(body)),
        "json_keys": keys,
        "md_labels": sorted(labels | heads),
        "md_label_count": n_md,
        "json_doc": doc,
        "json_trailing": trailing,
    }


def _field_variants(field_name: str) -> list[str]:
    """Declared-field label variants (m5s4d6-provider-corpus.py L890-893)."""
    base = field_name.lower()
    spaced = base.replace("_", " ")
    return [base, spaced, base.replace("_", "-"), spaced.title()]


def _window_value(low: str, other_labels: Sequence[str], sep_end: int) -> str:
    """Separator-associated value window (m5s4d6-provider-corpus.py L924-933)."""
    ends = []
    for other in other_labels:
        for other_variant in _field_variants(other):
            idx = low.find(other_variant, sep_end)
            if idx != -1:
                ends.append(idx)
    window_end = min(min(ends, default=sep_end + 600), sep_end + 600)
    value = low[sep_end:window_end]
    return value.strip(_WINDOW_STRIP)


def classify_field(
    response: str,
    field_name: str,
    declared_type: str = "",
    labels: Sequence[str] | None = None,
) -> dict[str, Any]:
    """Observational declared-field classification (ruling C-2 — never enforced).

    Ported from ``m5s4d6-provider-corpus.py`` ``_classify_field()`` L896-963.
    Methodology verbatim: present / partial / absent via (1) JSON-object key
    match, (2) separator association, (3) bare mention. ``labels`` bounds the
    separator window (declared field names, as in the F-2 conformance passes).
    """
    low = response.lower()
    variants = _field_variants(field_name)
    other_labels = [f for f in (labels or []) if f != field_name]

    # 1. JSON-object detection (fenced or bare).
    for match in _JSON_OBJECT_RE.finditer(response):
        try:
            obj = json.loads(match.group(0))
        except Exception:
            continue
        if isinstance(obj, dict):
            for key in obj:
                if key.lower().replace("-", "_") == field_name.lower():
                    value = obj[key]
                    filled = value not in (None, "", [], {})
                    return {
                        "field": field_name,
                        "declared_type": declared_type,
                        "classification": "present" if filled else "partial",
                        "via": "json",
                        "evidence": f'"{key}": {json.dumps(value)[:80]}',
                    }

    # 2. separator-based association: field <sep> value.
    for variant in variants:
        for match in re.finditer(re.escape(variant) + r"[\s*`]*[:=]\s*", low):
            value = _window_value(low, other_labels, match.end())
            if value:
                start = max(0, match.start() - 20)
                return {
                    "field": field_name,
                    "declared_type": declared_type,
                    "classification": "present",
                    "via": "separator",
                    "evidence": response[start : match.end() + 80].replace("\n", " ")[
                        :120
                    ],
                }

    # 3. bare mention (word-boundary) without a value association
    for variant in variants:
        match = re.search(r"\b" + re.escape(variant) + r"\b", low)
        if match:
            start = max(0, match.start() - 60)
            return {
                "field": field_name,
                "declared_type": declared_type,
                "classification": "partial",
                "via": "mention",
                "evidence": response[start : match.end() + 60].replace("\n", " ")[
                    :120
                ],
            }

    return {
        "field": field_name,
        "declared_type": declared_type,
        "classification": "absent",
        "via": None,
        "evidence": "",
    }


@dataclass(frozen=True, slots=True)
class StructuredProjection:
    """Consumer-facing structured projection of provider output text.

    Total: produced for ANY input text without raising (non-enforcement —
    C-2 observational posture). Deterministic: pure function of the input
    text and the supplied declared fields / done_reason.
    """

    container: str
    fenced: bool
    starts_json: bool
    json_prefix_parse_ok: bool
    json_strict_parse_ok: bool
    json_trailing_prose: bool
    json_repair_probe_ok: bool
    json_doc: Any
    json_keys: tuple[str, ...]
    md_labels: tuple[str, ...]
    md_label_count: int
    declared_fields: tuple[dict[str, Any], ...] = ()
    field_counts: dict[str, int] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        """Canonical dict (JSON-ready; sorted-key friendly)."""
        return {
            "container": self.container,
            "fenced": self.fenced,
            "starts_json": self.starts_json,
            "json_prefix_parse_ok": self.json_prefix_parse_ok,
            "json_strict_parse_ok": self.json_strict_parse_ok,
            "json_trailing_prose": self.json_trailing_prose,
            "json_repair_probe_ok": self.json_repair_probe_ok,
            "json_doc": self.json_doc,
            "json_keys": list(self.json_keys),
            "md_labels": list(self.md_labels),
            "md_label_count": self.md_label_count,
            "declared_fields": [dict(f) for f in self.declared_fields],
            "field_counts": dict(self.field_counts),
        }


def _normalise_declared(
    declared_fields: Mapping[str, Any] | Sequence[str],
) -> tuple[list[str], dict[str, dict[str, Any]]]:
    """Accept declared fields as a mapping (name -> meta) or a name sequence."""
    if isinstance(declared_fields, Mapping):
        names = list(declared_fields.keys())
        meta = {
            name: (value if isinstance(value, Mapping) else {})
            for name, value in declared_fields.items()
        }
    else:
        names = [str(name) for name in declared_fields]
        meta = {name: {} for name in names}
    return names, meta


def extract_structured(
    text: str,
    declared_fields: Mapping[str, Any] | Sequence[str] | None = None,
    done_reason: str | None = None,
) -> StructuredProjection:
    """Extract a structured projection from provider output text.

    The structured consumption pipeline entry point: provider output text (as
    consumed today via ``PersonaResult.output``) in, ``StructuredProjection``
    out. Total and observational — never raises on input content, never gates,
    never alters the text. Declared-field classification runs only when
    ``declared_fields`` is supplied (consumer's own contract); without it the
    projection is field-agnostic (container + JSON doc/keys + markdown labels).
    """
    cls = classify_output(text, done_reason)
    fields: list[dict[str, Any]] = []
    counts: dict[str, int] = {}
    if declared_fields is not None:
        names, meta = _normalise_declared(declared_fields)
        counts = {"present": 0, "partial": 0, "absent": 0}
        for name in names:
            record = classify_field(
                text,
                name,
                declared_type=str(meta[name].get("declared_type", "")),
                labels=names,
            )
            fields.append(record)
            counts[record["classification"]] += 1
    return StructuredProjection(
        container=cls["container"],
        fenced=cls["fenced"],
        starts_json=cls["starts_json"],
        json_prefix_parse_ok=cls["json_prefix_parse_ok"],
        json_strict_parse_ok=cls["json_strict_parse_ok"],
        json_trailing_prose=cls["json_trailing_prose"],
        json_repair_probe_ok=cls["json_repair_probe_ok"],
        json_doc=cls["json_doc"],
        json_keys=tuple(cls["json_keys"]),
        md_labels=tuple(cls["md_labels"]),
        md_label_count=cls["md_label_count"],
        declared_fields=tuple(fields),
        field_counts=counts,
    )