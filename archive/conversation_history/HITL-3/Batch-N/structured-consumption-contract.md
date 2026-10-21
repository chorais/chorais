# Structured Consumption Contract

**Contract ID:** structured-consumption-contract
**Unit:** HITL-3 Batch N / N3 — Structured Consumption Adoption
**Status:** Active (charter deliverable, session N.4, 2026-10-06)
**Implementation:** `chorais/runtime/structured_consumption.py`
**Validation:** `tests/test_hitl_3_batch_n_n3_structured_consumption.py`; evidence `tests/results/HITL-3/Batch-N/n3-structured-consumption-evidence.json`
**Placement:** programme record (`conversation_history/HITL-3/Batch-N/`) per N-R7 (`-contract.md` suffix per repository convention). Promotion to `docs/` requires explicit tech-lead approval (`docs/architecture|design|adr` are approval-gated).

---

## 1. Purpose and Posture

This contract defines how consumers adopt structured consumption of cognition output. It closes the gap recorded by the Batch M F-2 analysis: "runtime structured parser exists: **False** — runtime consumption: provider output as opaque text (PersonaResult.output)" (`tests/results/HITL-3/Batch-M/materialisations-f/structured-consumption-m54f.md` L5–6).

Posture (binding):

- **Observational only (ruling C-2 — never enforced).** Extraction never gates, blocks, rejects, or alters execution output. It is a pure read-side projection (`tests/results/HITL-3/Batch-M/m5s4d6-provider-corpus.py` L896–899).
- **No certified-surface change.** Nothing on the Batch-M-certified execution path imports the module; adoption is consumer-side (`N3-work-unit.md` §4/§8). Any future in-runtime carriage requires separate tech-lead authority (`N3-work-unit.md` §8).
- **Total.** `extract_structured()` returns a projection for ANY input text without raising on content; malformed output yields a low-fidelity projection, never an error path.
- **Deterministic.** Pure function of `(text, declared_fields, done_reason)`; sorted keys; no wall-clock, no randomness.
- **Not conformance.** Declared-field conformance measurement and enforcement belong to N4 (Output Conformance); parsing robustness and recovery belong to N5. This contract reports extraction mechanics only.

## 2. Consumption Pipeline

```text
provider output text            (as consumed today: PersonaResult.output,
   │                             chorais/runtime/persona_executor.py L73-79)
   ▼
extract_structured(text, declared_fields?, done_reason?)
   │
   ▼
StructuredProjection            (frozen dataclass; to_dict() JSON-ready)
   │
   ▼
consumer                        (analysis tooling, downstream consumers,
                                 N4 conformance layer, N6 handoff work)
```

Minimal adoption:

```python
from chorais.runtime.structured_consumption import extract_structured

# field-agnostic: container + JSON document/keys + markdown labels
projection = extract_structured(persona_result.output)

# declared-field projection: consumer supplies its own contract
projection = extract_structured(
    persona_result.output,
    declared_fields={"answer": {"declared_type": "string"}, "confidence": {"declared_type": "number"}},
    done_reason=provider_raw_summary.get("done_reason"),  # optional fidelity
)
```

## 3. API

| Function | Signature | Semantics |
|---|---|---|
| `classify_output` | `(text: str, done_reason: str \| None = None) -> dict` | Container classification + parse flags (F-2 methodology verbatim). `json_doc` / `json_trailing` added for extraction reuse. |
| `classify_field` | `(response: str, field_name: str, declared_type: str = "", labels: Sequence[str] \| None = None) -> dict` | Observational declared-field classification: present / partial / absent via json → separator → mention (C-2 methodology verbatim). |
| `extract_structured` | `(text: str, declared_fields: Mapping[str, Any] \| Sequence[str] \| None = None, done_reason: str \| None = None) -> StructuredProjection` | Pipeline entry point. Field-agnostic unless `declared_fields` supplied. Total; never raises on input content. |

`declared_fields` accepts a mapping (`name -> meta`; `meta["declared_type"]` is carried through to records) or a plain sequence of names. When supplied, `labels` bounds separator windows exactly as in the F-2 conformance passes.

## 4. StructuredProjection Schema

| Field | Type | Meaning |
|---|---|---|
| `container` | str | One of the six container classes (§5). |
| `fenced` | bool | Output began with a ``` fence. |
| `starts_json` | bool | Fenced-stripped body begins with `{` or `[`. |
| `json_prefix_parse_ok` | bool | Prefix JSON parse succeeded (`raw_decode`; never raises). |
| `json_strict_parse_ok` | bool | Parse succeeded AND consumed the whole body. |
| `json_trailing_prose` | bool | Parse succeeded with prose after the leading value. |
| `json_repair_probe_ok` | bool | Balance-aware repair probe succeeded — **reported observationally only; never used to extract or recover** (recovery is N5 scope). |
| `json_doc` | Any | Parsed leading JSON value (dict/list/scalar) when parse succeeded; else `None`. |
| `json_keys` | tuple[str, …] | Sorted keys when `json_doc` is a dict; else empty. |
| `md_labels` | tuple[str, …] | Sorted lowercase markdown labels/headings found. |
| `md_label_count` | int | Label + heading count (drives the markdown class boundary at 2). |
| `declared_fields` | tuple[dict, …] | Per-field records `{field, declared_type, classification, via, evidence}` (empty unless declared fields supplied). |
| `field_counts` | dict[str, int] | `{present, partial, absent}` tallies (empty unless declared fields supplied). |

`to_dict()` returns a JSON-ready canonical dict.

## 5. Container Taxonomy (F-2, adopted verbatim)

| Class | Definition | F-2 empirical share (model-a / model-b, 336 rows each) |
|---|---|---|
| `json` | Leading JSON value parses (strict = whole body; trailing = prose follows) | 147 (43.75%) / 165 (49.11%) — all strict in the accepted corpus |
| `json-truncated` | Body starts `{`, unparseable, `done_reason == "length"` | 0 / 0 in the accepted corpus |
| `json-malformed` | Body starts `{`/`[`, unparseable, not length-cut | 7 / 2 |
| `markdown-labelled` | ≥ 2 `**label**:` labels or markdown headings | 146 / 131 |
| `markdown-light` | Exactly one label/heading | 10 / 1 |
| `prose` | Neither | 26 / 37 |

Label-style caveat (observed and validated): `LABEL_RE` matches `**label**: value` — colon AFTER the closing asterisks, the style used throughout the accepted corpus. The common `**label:** value` style (colon inside) is NOT matched and classifies toward `prose`. Consumers relying on label extraction should not alter prompt label conventions without re-validating (charter constraint: no speculative changes; N4/N5 own downstream hardening).

`done_reason` caveat: `json-truncated` requires `done_reason == "length"`. `PersonaResult` does not carry provider raw summaries; consumers with access to them should pass `done_reason` for the truncation distinction, otherwise truncated bodies classify as `json-malformed` (F-2 classifier semantics, `m5s4d6-output-format-analysis.py` L122–125).

## 6. Declared-Field Classification (C-2 observational methodology)

Per-field records use the Batch M methodology verbatim (`m5s4d6-provider-corpus.py` L896–963):

| Classification | via | Meaning |
|---|---|---|
| `present` | `json` | Field key found in an embedded JSON object with a filled value (non-None/""/[]/{}). |
| `present` | `separator` | `field <sep> value` association found; window bounded by the next declared label (max +600 chars). |
| `partial` | `json` | Field key found with an empty value. |
| `partial` | `mention` | Field name mentioned (word-boundary) without a value association. |
| `absent` | `None` | No evidence found. |

This classification is never enforced at runtime and never feeds back into generation — it is a consumption-side observation (ruling C-2). Conformance baselines over corpora are N4 deliverables.

## 7. Guarantees and Non-Guarantees

Guaranteed:

- Totality: no exception on any input content; a projection is always returned.
- Determinism: identical inputs yield identical projections; `to_dict()` is JSON-serialisable with sorted-key stability.
- Non-enforcement: no API gates, rejects, or rewrites text; the module holds no execution-path references.
- Fidelity: the module reproduces the recorded F-2 analysis exactly over the full accepted Batch M corpus (672 rows; `n3-structured-consumption-evidence.json`).

Not guaranteed (explicitly out of scope):

- That outputs conform to any declared contract (N4).
- Recovery or repair of truncated/malformed JSON (N5; the repair probe is reported, never applied).
- Runtime carriage of the projection on execution surfaces (requires tech-lead authority; `N3-work-unit.md` §8).
- Enforcement of any kind (prohibited by ruling C-2).

## 8. Provenance

- Charter: session-log.md §4 L97 (N3 deliverables, verbatim; TIER-2 charter per §1 L25).
- Authority: A3 "Structured consumption APPROVED" (session-log.md §5 L212–213); entry-precondition disposition session-log.md §3 L72 (close-out report §5 L130).
- DECOR: routed item "Structured consumption adoption (F-2) → N3, Adopted" (DECOR.md L62; predecessor docs/design/cognition/m5s4f-decor-reconciliation.md §9 L174).
- Empirical base: tests/results/HITL-3/Batch-M/materialisations-f/structured-consumption-m54f.md (L5–7 gap; L16–31 taxonomy, distributions, conformance).
- Methodology: tests/results/HITL-3/Batch-M/m5s4d6-output-format-analysis.py (L16–28, L47–49, L59–109, L112–144); tests/results/HITL-3/Batch-M/m5s4d6-provider-corpus.py (L890–963).
- Work unit: conversation_history/HITL-3/Batch-N/work-units/N3-work-unit.md (governance state, five links, open decisions).
- Validation: tests/results/HITL-3/Batch-N/n3-structured-consumption-pytest.txt (32 passed); tests/results/HITL-3/Batch-N/n3-structured-consumption-evidence.json (corpus replay fidelity).