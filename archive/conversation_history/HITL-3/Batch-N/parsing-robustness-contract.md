# Parsing Robustness Contract

**Contract ID:** parsing-robustness-contract
**Unit:** HITL-3 Batch N / N5 — Parsing Robustness
**Status:** Active (charter deliverable, session N.8, 2026-10-07 per system clock)
**Implementation:** `chorais/runtime/parsing_robustness.py`
**Validation:** `tests/test_hitl_3_batch_n_n5_parsing_robustness.py` (51 passed, 2026-10-07); evidence `tests/results/HITL-3/Batch-N/n5-parsing-robustness-evidence.json`
**Placement:** programme record (`conversation_history/HITL-3/Batch-N/`) per N-R7 (`-contract.md` suffix per repository convention). Promotion to `docs/` requires explicit tech-lead approval (`docs/architecture|design|adr` are approval-gated).

---

## 1. Purpose and Posture

This contract defines the consumer-side parsing-robustness layer for production cognition output. It closes the N5 charter deliverable — parser resilience, recovery behaviour, conformance validation, edge-condition handling, consumer robustness, and failure-mode governance — as consumer-side observational recovery and deterministic reporting over the certified runtime, not as a second enforcement authority.

Posture (binding):

- **Consumer-side, observational only (ruling C-2 lineage — never enforced).** Nothing on the Batch-M-certified execution path imports this module; robustness reporting never gates, blocks, rejects, or alters execution output.
- **Recovery is syntactic viability only.** A successful closer-append parse proves the completed body parses as JSON; it makes NO claim that the recovered document equals producer intent. `RecoveryOutcome.semantic_guarantee` is always `False`; no recovered value is ever applied to execution. Batch M recorded that "repairability of truncated JSON bodies is bounded" (`output-format-m54d6.md` §5 L88–91).
- **Owns the recovery behaviour N3 explicitly deferred.** The N3 repair probe is "reported, never used to extract or recover content (N5 owns recovery behaviour)" (`structured_consumption.py` L104–109; N3 contract §7 L127; N4 contract §9 NG3). This module applies the probe's own construction consumer-side and reports the outcome.
- **Failure-mode governance is deterministic reporting.** Parse failures are classified by a precedence taxonomy computed from the same structural scan the probe performs; corpus aggregation is deterministic; taxonomy drift raises loudly (`ValueError`) — never absorbed silently (N-S6).
- **Total.** `robustness_report()` returns a report for ANY `str` input without raising on content (§7).
- **Deterministic.** Pure functions of inputs; no wall-clock, no randomness.

## 2. Consumer Composition Pipeline

```text
output text (+ consumer-held done_reason / declared_fields)
   │
   ▼
robustness_report(output, declared_fields?, done_reason?)
   │   composes N4 conform_output (which embeds the N3 extraction)
   ▼
RobustnessReport                (frozen dataclass; to_dict() JSON-ready)
   ├─ projection:    N3 StructuredProjection (extraction mechanics — N3 contract)
   ├─ parse_failure: ParseFailure | None  (failure classes; failure containers only)
   ├─ recovery:      RecoveryOutcome | None (closer-append; syntactic viability only)
   └─ edge_flags:    empty / whitespace_only / control_bytes / fenced
```

Minimal adoption:

```python
from chorais.runtime.parsing_robustness import robustness_report

# field-agnostic baseline
report = robustness_report(persona_result.output)

# with provider context the consumer already holds
report = robustness_report(
    persona_result.output,
    declared_fields={"answer": {}},
    done_reason=raw_summary.get("done_reason"),   # enables json-truncated distinction
)
```

The failure/recovery layer applies **exactly when** the N3 classifier placed the body in a JSON-failure container (`json-malformed` / `json-truncated`) — the only case in which the N3 probe result is computed. All other containers are failure-free by definition.

## 3. API

| Function | Signature | Semantics |
|---|---|---|
| `classify_parse_failure` | `(text: str, container: str) -> ParseFailure \| None` | Classifies why a JSON body failed to parse (§5). `None` for every non-failure container. |
| `recover_json` | `(text: str) -> (bool, Any \| None)` | Syntactic recovery via the balance-aware closer-append construction (§6). Non-JSON bodies (not starting `{`/`[`) are never recovered. |
| `robustness_report` | `(output: str, *, declared_fields=None, done_reason=None) -> RobustnessReport` | Pipeline composition (§2). `declared_fields`/`done_reason` pass through to the N3 extraction. Input contract is `str` (consumers holding non-str values normalise first via the N4 `normalise_output`). |
| `failure_mode_summary` | `(reports: Iterable[RobustnessReport \| Mapping]) -> FailureModeSummary` | Deterministic aggregation (§8). Accepts report objects or their `to_dict()` mappings. Raises `ValueError` on any container outside the N3 `CONTAINER_CLASSES` or any failure class outside `FAILURE_CLASSES`. |

Constants: `JSON_FAILURE_CONTAINERS = ("json-malformed", "json-truncated")` (the N4 malformed predicate, output-conformance-contract §4 L80 — parity asserted by the suite); `FAILURE_CLASSES = ("unterminated-string", "unbalanced-delimiters", "invalid-syntax")` (§5 — `empty` is an edge flag, not a failure class: an empty body never reaches the failure containers, it classifies prose).

## 4. RobustnessReport Schema

| Field | Type | Meaning |
|---|---|---|
| `output` | str | The original output text, unmodified. |
| `normalised` | str | `normalise_output(output)` (N4 reference; identity over the full corpus). |
| `container` | str | N3 container class for the output. |
| `projection` | StructuredProjection | The N3 projection (see the structured-consumption contract §4). |
| `parse_failure` | ParseFailure \| None | Present only for failure containers: `failure_class` + `detail`. |
| `recovery` | RecoveryOutcome \| None | Present only for failure containers: `probe_ok` (echoes `projection.json_repair_probe_ok` — parity asserted per corpus row), `recovered`, `doc`, `keys`, `method="balance-aware-closer-append"`, `semantic_guarantee` (always `False`). |
| `edge_flags` | dict[str, bool] | `empty`, `whitespace_only`, `control_bytes` (excludes `\n\t\r`), `fenced` (from the N3 projection). |
| `malformed` / `truncated` | bool (properties) | Container predicates, mirroring the N4 report flags. |

`to_dict()` is JSON-ready and includes `normalised_equivalent` (`normalised == output`).

## 5. Parse-Failure Taxonomy (corpus-derived)

Classification precedence (deterministic, from the same structural scan the N3 repair probe performs — D-6 script L81–109 lineage):

1. **`unterminated-string`** — a string was still open at end of body (discloses additional unclosed openers when present).
2. **`unbalanced-delimiters`** — openers were never closed (innermost-first detail, e.g. `2 unclosed opener(s): [{`).
3. **`invalid-syntax`** — delimiters balanced and strings closed, body still unparseable.

Corpus distributions over JSON-failure rows (43 D-6 = 39 truncated + 4 malformed; 9 F):

| Corpus | unterminated-string | unbalanced-delimiters | invalid-syntax | total |
|---|---|---|---|---|
| D-6 (336 ok rows) | 27 | 15 | 1 | 43 |
| F model-a (336) | 4 | 1 | 2 | 7 |
| F model-b (336) | 0 | 0 | 2 | 2 |
| **Aggregate** | **31** | **16** | **5** | **52** |

First derivation: session N.8 (no prior recorded oracle existed for these distributions; recorded as suite constants and re-derived in `n5-recovery-derivation.py`). Inherited caveats (N3 contract §5): markdown label style is `**label**:`; `done_reason` modulates classification fidelity — an unparseable JSON body classifies `json-malformed` without `done_reason` and `json-truncated` with `done_reason="length"` (§7 pin), in both cases reaching the failure layer.

## 6. Recovery Semantics (syntactic viability only)

`recover_json` applies the balance-aware closer-append construction — the N3 repair probe's own repair, ported verbatim from `m5s4d6-output-format-analysis.py` L81–109 (via `structured_consumption.py` L104–136): strip fences, guard on `{`/`[`, scan delimiters with the same string/escape automaton, append the closing quote (if in-string) and outermost-last closers, parse. Tails tried: `(closers, "\n" + closers)`.

Because `recover_json` uses the probe's construction, `recovery.recovered` agrees with `projection.json_repair_probe_ok` by construction — the suite asserts parity per row over the full corpus (0 mismatches observed).

Corpus recovery outcomes: D-6 — 29 of 39 truncated bodies repairable, 0 of 4 malformed (exact parity with the recorded `machine_readability.json_truncated_repair_probe_ok: 29`); F — exactly 1 of 9 malformed (model-a fenced row), 0 of 2 in model-b (recorded: recovery-matrix-m54f.md).

**Non-guarantees (binding):** a recovered document is consumer-held observational information only — mid-object cuts lose trailing fields, so recovery makes no producer-intent claim; the recovered document is never fed back into execution, extraction, or enforcement. The N3 extraction remains the only content-extraction surface.

## 7. Edge Conditions

| Input | Container | edge_flags | Failure layer |
|---|---|---|---|
| `""` (incl. D-6 failed rows, which carry no `output` key) | prose | `empty` | none |
| whitespace-only | prose | `whitespace_only` | none |
| control bytes (excl. `\n\t\r`) | prose | `control_bytes` | none |
| unclosed fence (`... \n```) | json-malformed | `fenced` | failure + recovery (not recoverable when delimiters unparseable) |
| closed valid fence | json | `fenced` | none |
| `{"a": 1}\ntrailing prose` | json | — | none (trailing prose tolerated upstream) |
| unparseable JSON, `done_reason="length"` | json-truncated | — | failure + recovery |
| same body, no `done_reason` | json-malformed | — | failure + recovery (same failure class) |

**done_reason both-ways pin (N3 contract §5 L99):** the truncated/malformed distinction is `done_reason`-modulated; without provider context the body still reaches the failure layer as `json-malformed` with identical failure class. This is recorded behaviour, not a contradiction.

**Totality and determinism:** `robustness_report` never raises on content and is a pure function of its inputs (validated over the edge matrix and the full corpus, twice, byte-identical `to_dict()`).

## 8. Oracle Baselines

- **D-6 recorded analysis:** `tests/results/HITL-3/Batch-M/materialisations-d6/output-format-m54d6.json` — `container_d6` (L194–201: json 111 / json-malformed 4 / json-truncated 39 / markdown-labelled 143 / markdown-light 9 / prose 30), `container_x_done_reason` (L209–219), `machine_readability` (L220–228: strict_whole_body 111, prefix_parseable 111, json_truncated 39, json_truncated_repair_probe_ok 29). Replayed exactly over the 336 ok rows (done_reason from `raw_summary.done_reason`); the 4 failed rows enter only as empty edge inputs.
- **F recorded oracle:** container distributions per the N3 contract §5 table (a: 147/7/146/10/26; b: 165/2/131/1/37; truncated 0/0; all malformed `done_reason="stop"`); repair probe 1/9 (recovery-matrix-m54f.md). Replayed exactly over 336 + 336 accepted rows.
- **Test basis (user direction, session N.8, N5 work unit §2):** the Batch M materialised per-cell `response.txt` files (`materialisations-*/outputs.<scenario>/<persona>/response.txt`). Byte-identity with ledger `output` verified 1008/1008 at point of use; N4 normalisation identity holds over all 1008 cells.
- **Validation:** suite 51 passed (`n5-parsing-robustness-pytest.txt`); derivation provenance `n5-recovery-derivation.py` / `n5-recovery-derivation-output.txt` (all oracle match flags true); evidence `n5-parsing-robustness-evidence.json`; N2 crosscheck 6 passed (`n5-session-n2-crosscheck-pytest.txt`).
- **Full-corpus failure-mode summary (1012 reports):** containers {json 423, json-malformed 13, json-truncated 39, markdown-labelled 420, markdown-light 20, prose 97}; malformed 52; truncated 39; failures {unterminated-string 31, unbalanced-delimiters 16, invalid-syntax 5}; recovery probe/recovered 30/30.

## 9. Guarantees and Non-Guarantees

Guarantees:

- G1 — Totality: `robustness_report` returns a report for any `str` input; never raises on output content.
- G2 — Determinism: pure functions; same inputs → byte-identical `to_dict()`.
- G3 — Observational neutrality: no call in this module gates, blocks, rejects, alters, or reorders execution; nothing on the certified path imports it.
- G4 — Probe parity: `recovery.probe_ok` equals the N3 `json_repair_probe_ok` and `recovery.recovered` equals the direct `recover_json` outcome on every corpus row (same construction, asserted).
- G5 — Oracle parity: D-6 and F replays reproduce every recorded oracle exactly (containers, done_reason cross-tab, machine readability incl. 29, probe outcomes).
- G6 — Loud taxonomy drift: `failure_mode_summary` raises `ValueError` on unknown container or failure class; contradictions surface, never absorb (N-S6).

Non-guarantees:

- NG1 — No enforcement: a robustness report is evidence, not a gate; the runtime's loud gates remain the only enforcement authorities.
- NG2 — No semantic recovery claim: `semantic_guarantee` is always `False`; a recovered parse proves syntactic viability only (§6).
- NG3 — No certified-surface change: the N3 and N4 modules are consumed, not modified; no runtime parsing behaviour changed in N5.
- NG4 — No provider crossing in N5: validated on the accepted Batch M corpus (1008 ok rows + 4 failed edge inputs) and materialised cells; no new live provider calls were made or required.
- NG5 — No extraction: the recovery document is never used to extract content or feed execution; the N3 extraction owns content (§6).
- NG6 — No split-level replay: firing/non-firing and absent-in-truncated/complete oracle splits are not reproduced (derivation not established — not invented).

## 10. Provenance

- Charter: session-log §4 L101 (N5 deliverables); DECOR L69 (charter addition → N5, no predecessor routing; no A3 grant applies — reasoned in work unit §2).
- Authority: A2 binding context (work unit §2); no authority consumed for posture (consumer-side inheritance from the N3 ruling C-2 lineage and the N5 work-unit posture resolution).
- Implementation: `chorais/runtime/parsing_robustness.py` (authored N.8, 2026-10-07).
- Validation: `tests/test_hitl_3_batch_n_n5_parsing_robustness.py` (51 passed); N2 crosscheck (6 passed); evidence `tests/results/HITL-3/Batch-N/n5-parsing-robustness-evidence.json`; derivation provenance `tests/results/HITL-3/Batch-N/n5-recovery-derivation.py`.
- Precedents: N3 structured-consumption contract (posture inheritance; §7 recovery deferral); N4 output-conformance contract (composition pipeline; §4 malformed predicate); Batch M D-6 output-format analysis (classification/probe origin, L47–144) and m5s4f recovery matrix (probe outcomes).