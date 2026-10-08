# Output Conformance Contract

**Contract ID:** output-conformance-contract
**Unit:** HITL-3 Batch N / N4 — Output Conformance
**Status:** Active (charter deliverable, session N.7, 2026-10-07 per system clock)
**Implementation:** `chorais/runtime/output_conformance.py`
**Validation:** `tests/test_hitl_3_batch_n_n4_output_conformance.py` (61 passed, 2026-10-07); evidence `tests/results/HITL-3/Batch-N/n4-output-conformance-evidence.json`
**Placement:** programme record (`conversation_history/HITL-3/Batch-N/`) per N-R7 (`-contract.md` suffix per repository convention). Promotion to `docs/` requires explicit tech-lead approval (`docs/architecture|design|adr` are approval-gated).

---

## 1. Purpose and Posture

This contract defines the consumer-side conformance layer for production cognition output. It closes the N4 charter deliverable: output normalisation, contract conformance, governance-metadata conformance, structured-response guarantees, malformed-response handling, and conformance testing — as observational reporting over the certified runtime, not as a second enforcement authority.

Posture (binding):

- **Consumer-side, observational only (ruling C-2 — never enforced).** Nothing on the Batch-M-certified execution path imports this module; conformance reporting never gates, blocks, rejects, or alters execution output.
- **No certified-surface change.** Both normalisation sites are documented, not modified. Any runtime normalisation change requires separate tech-lead authority (work unit §8; the in-runtime pass and `default=str` alignment options are authority-gated and were NOT exercised).
- **Not enforcement.** The runtime remains the single loud enforcement authority: the cognition bridge strict-response gate (Batch M m5s3 precedent) and `provider_runtime._normalize_response` (L192–220) reject malformed payloads loudly; this contract *reports* the same shapes observationally.
- **Total.** `conform_output()` returns a report for ANY output text without raising on content (§8).
- **Deterministic.** Pure functions of inputs; sorted-key JSON in references; no wall-clock, no randomness.

## 2. Consumer Composition Pipeline

```text
output text (+ optional consumer-held context)
   │
   ▼
conform_output(output, declared_fields?, done_reason?,
               provider_payload?, governance_metadata?)
   │
   ▼
OutputConformanceReport         (frozen dataclass; to_dict() JSON-ready)
   ├─ projection:  N3 StructuredProjection (extraction mechanics — N3 contract)
   ├─ contract_shape:  D-M5.3 provider-response shape report (optional)
   └─ envelope:        X.9 governance-envelope conformance report (optional)
```

Minimal adoption:

```python
from chorais.runtime.output_conformance import conform_output

# field-agnostic baseline
report = conform_output(persona_result.output)

# full conformance context (consumer supplies only what it holds)
report = conform_output(
    persona_result.output,
    declared_fields={"answer": {"declared_type": "string"}},
    provider_payload=provider_response_dict,     # D-M5.3 shape check
    governance_metadata=carriage_envelope,       # X.9 envelope check
)
```

## 3. API

| Function | Signature | Semantics |
|---|---|---|
| `normalise_output` | `(response: Any) -> str` | Consumer-side reference for the as-observed in-process normalisation semantics (§5). Mirrors the runtime site verbatim, including the `default=str` asymmetry behaviour. |
| `check_provider_response_contract` | `(response: Any) -> ContractShapeReport` | Observational D-M5.3 shape check (§6). Never raises for shape issues; non-mapping input reported as a violation. |
| `check_governance_envelope` | `(metadata: Mapping \| None) -> EnvelopeReport` | Observational X.9 envelope conformance (§7). Absent/empty reported as not governed — never raised. |
| `classify_declared_fields` | `(text: str, fields_meta: Mapping) -> list[dict]` | Verbatim transpose of the Batch M derivation step (§8): `declared_type` from contract meta, `labels` bound to the declared field-name list; no `str()` coercion of `declared_type`. |
| `summarise_field_conformance` | `(records: Iterable[Mapping]) -> ConformanceTotals` | Rollup of classification records into present/partial/absent + observations. Raises loudly on any classification outside {present, partial, absent}. |
| `conform_output` | `(output, *, declared_fields=None, done_reason=None, provider_payload=None, governance_metadata=None) -> OutputConformanceReport` | Pipeline composition (§2). Optional checks embedded only when the corresponding context is supplied. |

Constants: `CANONICAL_OUTPUT_KEYS = ("output", "text", "result")` (probe order of the runtime site); `DM53_CONTRACT_FIELDS = ("output", "provider")`; `DM53_PROVIDER_FIELDS = ("provider_name", "model_name", "metadata")`; `GOVERNANCE_ENVELOPE_FIELDS` (alias of the family module's `X9_CONTEXT_ENVELOPE_FIELDS` — same object, no drift).

## 4. OutputConformanceReport Schema

| Field | Type | Meaning |
|---|---|---|
| `output` | str | The original output text, unmodified. |
| `normalised` | str | `normalise_output(output)` — the normalisation reference applied. |
| `normalised_equivalent` | bool (in `to_dict()`) | `normalised == output`; identity is the expected case for provider text output. |
| `projection` | StructuredProjection | The N3 structured projection (see the structured-consumption contract §4). |
| `contract_shape` | ContractShapeReport \| None | Present only when `provider_payload` was supplied. |
| `envelope` | EnvelopeReport \| None | Present only when `governance_metadata` was supplied. |
| `malformed` | bool | `projection.container` in {`json-malformed`, `json-truncated`}. |
| `truncated` | bool | `projection.container == "json-truncated"`. |
| `field_counts` | dict[str, int] | Declared-field classification counts when `declared_fields` was supplied (from the N3 projection). |

Report dataclasses (`ContractShapeReport`, `EnvelopeReport`, `ConformanceTotals`, `OutputConformanceReport`) are frozen; `to_dict()` is JSON-ready.

## 5. Normalisation Semantics (as-observed; pinned, not rewritten)

`normalise_output` mirrors `PersonaExecutor._normalize_response` (`chorais/runtime/persona_executor.py` L1226–1239) verbatim:

| Input | Result |
|---|---|
| `str` | passthrough, unchanged |
| `dict` | first **str** value among `output`, `text`, `result` (probe order); if none, canonical JSON `json.dumps(response, sort_keys=True)` |
| `list` | canonical JSON `json.dumps(response, sort_keys=True)` |
| `None` | `""` |
| anything else | `str(response)` |

**Recorded asymmetry (work unit §9 R5):** the in-process canonical-JSON fallback has **no `default=str`** (L1234), while the delegation output convention uses `json.dumps(..., default=str)` (L1021–1023). A dict containing a non-JSON-serialisable value therefore raises `TypeError` at the normalisation reference (and at the real site) — this is mirrored faithfully and asserted by the suite; it is recorded, not "fixed" (alignment is authority-gated §8 option 3).

**Provider-side gate (documented, not reimplemented):** `provider_runtime._normalize_response` (`chorais/runtime/provider_runtime.py` L192–220) accepts a `ProviderResponse` or a dict with string `output`/`text`, and raises `ProviderMalformedResponseRuntimeError` loudly otherwise. The suite proves the m5s3 malformed dict `{"output": "not-a-ProviderResponse"}` is *accepted* by that gate (dict with string output) and rejected instead by the cognition bridge's strict-response gate — i.e. the loud failure observed on the delegated path originates in the bridge, not in `provider_runtime`.

**Validation:** the suite proves reference/site equivalence across a 15-case semantics matrix (including probe order and TypeError parity) against the real `PersonaExecutor` method, plus identity over the full 672-row Batch M corpus.

## 6. D-M5.3 Provider-Response Contract Shape (observational)

Contract (from `cognition/engine/runtime.py` L279–318, loud validation M-S9): top-level mapping with `output` (str) and `provider` (mapping with `provider_name` non-empty str, `model_name` str|None, `metadata` mapping).

`check_provider_response_contract` reports violations observationally using these labels:

| Violation label | Condition |
|---|---|
| `response:not-a-mapping` | input is not a Mapping (str/list/None/int all reported, never raised) |
| `output:expected-str` | `output` missing or not a str |
| `provider:expected-mapping` | `provider` missing or not a Mapping |
| `provider.provider_name:expected-non-empty-str` | missing, non-str, or empty |
| `provider.model_name:expected-str-or-none` | present and neither str nor None |
| `provider.metadata:expected-mapping` | missing or not a Mapping |

`ok` is true iff no violations. The runtime's own loud gate (M-S9) remains the enforcement authority; this check exists so consumers can validate payloads they hold without touching the execution path.

## 7. Governance Envelope Conformance Semantics (canonical X.9 context family)

`check_governance_envelope` reports carriage conformance against the canonical X.9 context envelope family (`chorais/governance_metadata_family.py`: `X9_CONTEXT_ENVELOPE_FIELDS` L65–70 — `governance_schema_version`, `governanceId`, `governance_profile_id`, `posture_ref`; legacy detection delegated to `find_legacy_governance_fields` L29–30 over `LEGACY_GOVERNANCE_FIELDS` L16–26).

Report fields: `governed` (non-empty envelope present), `fields_present` (canonical fields with non-empty values, in family order), `legacy_fields` (present legacy names, sorted), `schema_version_present` (non-empty string `governance_schema_version`), `canonical_schema_version` (equals `CANONICAL_GOVERNANCE_SCHEMA_VERSION`), `ok`.

Conformance semantics (evidence-derived, binding for this contract):

- **Absent/empty ⇒ not governed**, reported (`ok=False`) — consistent with the CR-08 posture in which ungoverned delegated execution refuses loudly (m5s3 L744–759). Never raised.
- **`ok = governed ∧ no legacy fields ∧ schema version present`.** Presence of an authoritative schema is the conformance requirement.
- **`canonical_schema_version` is reported separately** and is NOT part of `ok`: a non-canonical version string is surfaced (not silently accepted as canonical, not silently rejected as ungoverned) — escalation is a consumer/authority concern, not an automatic one.
- **Optional canonical fields may legitimately be absent.** The family projects non-empty values only (`build_context_governance_envelope` L87–91), so authored envelopes omitting e.g. `posture_ref` are conformant. The accepted Batch M corpus carriage carries exactly `governance_schema_version` per row and conforms on all 672 rows (evidence: `fields_present_distribution`).

## 8. Declared-Field Conformance (Batch M derivation, verbatim transpose)

`classify_declared_fields(text, fields_meta)` transposes the Batch M F derivation step verbatim (`m5s4f-natural-completion.py` L1155–1169): per declared field name, classify via the N3 `classify_field` with `declared_type = (fields_meta.get(name) or {}).get("declared_type", "")` (**no `str()` coercion** — unlike the N3 `extract_structured` convenience path, which coerces) and `labels` bound to the declared field-name list.

Oracle and provenance:

- **Oracle:** `tests/results/HITL-3/Batch-M/materialisations-f/conformance-m54f.json` — the `models` counts (a: present 958 / partial 100 / absent 55; b: 828/196/89; observations 1113 each). The `d6_baseline` block {827, 178, 108} and the file's md header are comparison reference points, **not** the replay target.
- **Derivation source:** per-(persona, scenario) D-6 IO contract (`_d6_io_contract` L856–866 of the Batch M corpus script, imported read-only via importlib) → `fields_meta` → `classify_declared_fields`.
- **Replay result (2026-10-07):** exact parity on both models over the full 336+336-row accepted corpus — counts and observations match (`tests/results/HITL-3/Batch-N/n4-replay-derivation.py`; suite `TestF2FieldConformanceReplay`). Work-unit risk R3 (oracle fidelity) resolved as validated.
- **Caveats (from the N3 contract §5/§6, inherited):** markdown label style is `**label**:` (colon AFTER asterisks); `done_reason` modulates classification fidelity; firing/non-firing and absent-in-truncated/complete splits are recorded in the oracle but were **not** attempted here (derivation not established — not invented).

## 9. Guarantees and Non-Guarantees

Guarantees:

- G1 — Totality: `conform_output` returns a report for any input text (validated over garbage corpus: empty, control bytes, broken JSON, unclosed fences/lists, prose); never raises on output content.
- G2 — Normalisation fidelity: the reference matches the real runtime site across the semantics matrix (including TypeError parity) and is the identity over the full corpus.
- G3 — Observational neutrality: no call in this module gates, blocks, rejects, alters, or reorders execution; nothing on the certified path imports it.
- G4 — Determinism: pure functions; same inputs → same reports; sorted-key canonical JSON in references.
- G5 — Oracle parity: declared-field conformance over the accepted corpus reproduces the Batch M F-2 oracle exactly.
- G6 — Governance conformance: delegated-carriage envelopes (authored and backend-received) conform to the canonical X.9 family on the real delegated path and on all corpus rows.

Non-guarantees:

- NG1 — No enforcement: a conformant report is evidence, not a gate; the runtime's loud gates remain the only enforcement authorities.
- NG2 — No runtime normalisation change: the `default=str` asymmetry and any in-runtime normalisation pass are authority-gated (§8 of the work unit) and remain OPEN, non-gating.
- NG3 — No recovery: malformed/truncated output is flagged, never repaired (recovery is N5 scope; the N3 repair probe is reported only and never used).
- NG4 — No provider crossing in N4: conformance was validated on the accepted Batch M corpus (672 real provider outputs) and the real-chain delegated harness; no new live provider calls were made or required.
- NG5 — No split-level replay: firing/non-firing and absent-in-truncated/complete oracle splits are not reproduced (derivation not established).

## 10. Provenance

- Charter: session-log §4 L99 (N4 deliverables); DECOR L68 (charter addition → N4, no predecessor routing; no A3 grant applies — reasoned in work unit §2).
- Authority: A2 binding context (work unit §5); no authority consumed for posture (consumer-side inheritance from N3 ruling C-2).
- Implementation: `chorais/runtime/output_conformance.py` (authored N.7, 2026-10-07).
- Validation: `tests/test_hitl_3_batch_n_n4_output_conformance.py` (61 passed); N2 crosscheck `tests/test_hitl_3_batch_n_n2_governance_ingress.py` (6 passed); evidence `tests/results/HITL-3/Batch-N/n4-output-conformance-evidence.json`; replay provenance `tests/results/HITL-3/Batch-N/n4-replay-derivation.py`.
- Precedents: N3 structured-consumption contract (posture inheritance); Batch M m5s3 dark-precedent suite (loud failure); Batch M m5s4f derivation (oracle).