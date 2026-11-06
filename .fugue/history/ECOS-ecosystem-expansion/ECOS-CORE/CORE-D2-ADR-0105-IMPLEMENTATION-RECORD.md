# CORE-D2 — ADR-0105 Provenance, Trust & Integrity: Implementation Record

Tranche: ECOS-CORE
Work unit: `ECOS-CORE:4:provenance-trust-integrity` (Stratum 4)
ADR: ADR-0105 — Provenance, Trust & Integrity (digest L407–506)
Policy basis: Stratum 4 authority commission (standing constraints: **provider-path surfaces out of scope; transport-path surfaces out of scope; certified-surface authority gate binding**); CORE-D1 plan §3 dependency #1/#6 (Plugin Distribution/Version chain links after Stratum 1; remaining §6B links consume ADR-0010…0013 machinery unchanged); OQ-1…OQ-7 deferred per plan Q-table; §21A/DQ-1…DQ-7 recorded, not implemented (foundation-not-policy, CORE-R6)
Date: 2026-11-04

## 1. Gates cleared before implementation

- **§18C estate inventory & dispositions:** `CORE-D2-ADR-0105-SURFACE-DISPOSITIONS.md` — all §18C-named surfaces inventoried against live code with locators: **12 CONSUME / 0 MIGRATE / 0 SUPERSEDE / 0 modifications** (incl. 3 clarified models: ADR-0019/0020-lineage, ADR-0021, ADR-0048; 1 consume-by-reference-no-live-surface: attestation). Standing-constraint observability recorded (§3 of that record): provider-path and transport-path surfaces inventoried and consumed by reference only.
- **Acceptance criteria authored before implementation** (CORE-R5): `CORE-D2-ADR-0105-ACCEPTANCE-CRITERIA.md` — 18 criteria traced to digest §5 testable behaviours and ADR-0105 sections, with measure/demonstrate columns and the CORE-R3 validation matrix row.

## 2. Surfaces implemented (mapped to digest §2 required surfaces)

| Required surface (digest §2) | Module / implementation |
|---|---|
| 1. Provenance evaluation (§6.1, §6B) | `chorais/execution/provenance_evaluation.py` — `evaluate_provenance_chain` answers all seven §6B questions in canonical enumeration with the distinct `PROVENANCE_UNKNOWN` value for absent data (NR-1); `evaluate_plugin_of_origin` determines Plugin-of-Origin from the Stratum 1 `PluginOrigin` carriage (plugin-originated object without origin = loud §9 error; non-originated = unknown, never guessed); `ProvenanceFinding` emitted for governance consumption (§9.2); no ordering mandated, no storage model/serialisation adopted (OQ-3 — ADR-0012 format consumed unchanged) |
| 2. Provenance immutability enforcement (§6A.1, NR-10) | `assert_history_unmodified` (byte-equality guard — the NR-10 enforcement point for trust/integrity/governance outcomes); frozen `PublisherIdentityRecord` + `assert_publisher_identity_preserved` (later changes never rewrite the record, §6B); `TrustRevocationOutcome` construction rejects rewritten histories (guard-in-depth) |
| 3. Trust evaluation (§7, §12) | `chorais/execution/trust_evaluation.py` — `evaluate_trust` consumes the five §7.2 evidence classes (`EvidenceRecord` frozen carriers with mandatory by-reference `source_ref`) and emits `TrustFinding` / `ConfidenceFinding` / `GovernanceInput` (§7.3); absent evidence → `NO_FINDING` + LOW confidence, never synthesised evidence (NR-6); finding vocabularies illustrative and non-ratified (OQ-1 deferred); no trust decisions (FA-4); declaration-side metadata consumed as evidence only via `declaration_as_evidence` (§7A — returns an `EvidenceRecord`, not a finding) |
| 4. Integrity evaluation (§8, §13) | `chorais/execution/integrity_evaluation.py` — `evaluate_integrity` over the five §8.2 input classes; trust findings and trust evidence records supplied as integrity inputs are loud §8.3/NR-2 errors; absent inputs → UNKNOWN, never fabricated (NR-7); `integrity_event_from_hash_comparison` produces the §8A illustrative event record (Original Hash, Current Hash, Integrity Status, Integrity Failure Reason) and **raises nothing** on failure (RA-9); no event format adopted (OQ-4) |
| 5. Integrity event / audit records (§8A, NR-5) | `IntegrityEventRecord` (illustrative fields; internal record, no format claim); `EvaluationAuditRecord` in `chorais/execution/evaluation_records.py` emitted by all four flows (`AUDIT_FLOW_TRUST_PARTICIPATION` / `INTEGRITY_EVALUATION` / `PROVENANCE_EVALUATION` / `GOVERNANCE_CONSEQUENCE`) |
| 6. Governance consequence (§9, §14) | `chorais/execution/governance_consequence.py` — consumes only `TrustFinding`/`IntegrityFinding`/`ProvenanceFinding` (raw evidence = loud NR-9 error); §9A change-tolerance chain `determine_operational_consequence`: with a `GovernanceDecision` the outcome is exactly the decision's illustrative outcome (execution behaviour affected only by Restrict/Deny — Record/Require Review/Escalate/Allow add governance state without constraining execution); **without a decision the posture is RECORD with `execution_affected=False`** — no code path maps an integrity FAIL to automatic execution failure (RA-9 rejected); outcomes illustrative, no taxonomy ratified (OQ-2); estate FAIL_STOP vocabulary referenced by `ESTATE_FAIL_STOP_REFERENCE` (consumed by reference, never extended, §18C surface 6) |
| 7. Participation surfaces into ADR-0104 (§11, §11A) | `TrustParticipationCarrier` surface-typed for exactly one of `resolution` / `admission`; `resolution_time_participation` / `admission_time_participation` builders freeze consumed findings at construction (§18B); `assert_participation_surface` raises `TrustParticipationSurfaceError` on cross-surface consumption — collapse is a testable violation. **Zero modifications to the ADR-0104 pipeline modules**: carriers are evidence types consumable by the existing caller-supplied `GovernanceAdmissibility` (selection) and `ConcernResult` (admission trust concern) contracts without wiring changes; resolution/admission ownership stays ADR-0104 (NR-8) |
| 8. Observation transport integrity posture (§10.1) | `assess_observation_transport_posture` — contract-level governance predicate: `verify_signatures=True` → VERIFIED; `False` → consumes the estate gate `assert_observation_transport_governed` **by reference** (raises `ObservationTransportIntegrityError` without an explicit governance record); key absent → INHERITED_UNVERIFIED posture (cannot silently inherit the estate sync-engine posture) unless explicitly governed; `SYNC_ENGINE_VERIFY_SIGNATURES_HAZARD` records the named estate hazard. **No transport-path code modified** (standing constraint; observation remains ADR-0103) |
| 9. Trust revocation / replay posture (§6A.2, §6A.3) | `TrustRevocationRecord` (future-facing decision input) + `apply_trust_revocation` (post-revocation history byte-identical, verified at construction); `evaluate_replay_under_current_trust` — replay evaluated under current trust, may become non-replayable, historical records unaffected; replay ownership stays ADR-0104 (participation posture only) |
| 10. Determinism composition (§18B) | `evaluation_records.py` — `freeze_evaluation_inputs` (per-element canonical serialisation + stable SHA-256 digest, deterministic across processes) / `FrozenEvaluationInput` / `verify_frozen_input_equality` (verify-equality semantics, no recomputation); carriers freeze findings at construction |
| 11. Consumption inventory (§18C) | `CORE-D2-ADR-0105-SURFACE-DISPOSITIONS.md` (12 CONSUME) + §18C reference constants (`ESTATE_FAIL_STOP_REFERENCE`, `SYNC_ENGINE_VERIFY_SIGNATURES_HAZARD`); no surface vocabulary or behaviour redefined |
| 12. Integration points | Consumes `PluginOrigin` / `plugin_origin_from_metadata` (Stratum 1), `assert_observation_transport_governed` / `ObservationTransportIntegrityError` (ADR-0103 §11.6) by reference; ADR-0095/0096/0097/0098/0099/0100 composed (no semantic-domain addition §18A, frozen-input determinism §18B, outside RegistryHub, participation via carriers, no duplicate vocabulary, no identity-resolution mechanism); ADR-0106 language surfaces **not** implemented here (downstream dependency) |

## 3. Acceptance criteria disposition (CORE-R5 record `CORE-D2-ADR-0105-ACCEPTANCE-CRITERIA.md`)

| AC | Result | Evidence |
|---|---|---|
| AC-0105-1 §6B chain + unknown | **MET** | `TestProvenanceChainCapability` — seven questions in canonical order; UNKNOWN distinct and representable; non-§6B questions rejected |
| AC-0105-2 Plugin-of-Origin | **MET** | `TestPluginOfOrigin` — origin carriage resolution; metadata read; non-originated → UNKNOWN; missing origin loud |
| AC-0105-3 Publisher preservation | **MET** | `TestPublisherIdentityPreservation` — record immutable; changed identity rejected |
| AC-0105-4 Revocation immutability | **MET** | DT-0105-01 — byte-identical history across revocation; mutated history loud; guard-in-depth on outcome construction |
| AC-0105-5 Replay under current trust | **MET** | `TestReplayUnderCurrentTrust` — non-replayable posture; current-trust input mandatory; no replay-machinery ownership (structural: no ADR-0104 module modified) |
| AC-0105-6 Integrity event, no auto-abort | **MET** | DT-0105-02 — mismatch returns finding+event, raises nothing; no-decision posture RECORD/execution unaffected |
| AC-0105-7 §8.3 independence | **MET** | `TestIntegrityTrustIndependence` + DT-0105-06 — trust findings/trust evidence rejected as integrity inputs; integrity findings consumed as trust *evidence* class (§7.2) without implication |
| AC-0105-8 NR-6/NR-7 no evidence creation | **MET** | DT-0105-03 — absent evidence → NO_FINDING/UNKNOWN with no EvidenceRecord in results; source-ref mandatory; raw values rejected |
| AC-0105-9 NR-9 no finding creation | **MET** | DT-0105-03 — raw evidence rejected by consequence surface; decisions require finding refs; no-findings posture emits none |
| AC-0105-10 NR-5 audit records | **MET** | `TestAuditCoverage` — all four flows emit audit records |
| AC-0105-11 §18B frozen inputs | **MET** | `TestFrozenInputs` + DT-0105-04 — freeze/verify roundtrip; stable digest; recorded inputs survive trust change |
| AC-0105-12 §11A surface separation | **MET** | `TestParticipationCarriers` + DT-0105-05 — cross-surface consumption loud; invented surfaces rejected; ADR-0104 modules unmodified (structural) |
| AC-0105-13 §10.1 transport posture | **MET** | `TestObservationTransportPosture` — VERIFIED/EXPLICITLY_GOVERNED/INHERITED_UNVERIFIED; estate gate consumed by reference; zero sync-engine modification (grep evidence: only the pre-existing §10.1/§11.6 locators touched) |
| AC-0105-14 §7A declaration-as-evidence | **MET** | `TestDeclarationAsEvidence` — declaration yields `EvidenceRecord` (not a finding); evaluation ownership separate |
| AC-0105-15 §18C inventory | **MET** | Dispositions record rendered before implementation (12 CONSUME) |
| AC-0105-16 §9A change tolerance | **MET** | `TestChangeToleranceChain` — Restrict/Record/Require Review exercisable over the same integrity finding; no automatic Deny path; OQ-2 unratified |
| AC-0105-17 No format adoption (OQ-3) | **MET** | Structural — no serialisation claim over provenance/integrity records (audit/frozen-input serialisations are internal, labelled non-ratified); ADR-0012 records consumed unchanged |
| AC-0105-18 Anti-collapse invariants | **MET** | DT-0105-06 — cross-typed inputs rejected loudly (trust finding/trust evidence ≠ integrity input; unknown link cannot smuggle a value; invalid stances rejected); vocabulary sets structurally distinct |

**18/18 criteria MET.**

## 4. Boundary compliance

- **Provider-path surfaces:** untouched — `runtime_security_enforcement.py` trust-posture fields and `distributed/endpoints/routing.py` trust evaluation consumed by reference only (surface-dispositions §3); no Stratum 4 module wires trust evaluation over provider-identity evidence paths.
- **Transport-path surfaces:** untouched — `distributed_registry_sync_engine.py` receives zero modification (§10.1 posture is a governance predicate over transport configuration only).
- **Certified-surface authority gate:** binding — signature-verification machinery (registry_security_gate_contract) consumed as an input source only; nothing verified, nothing certified here.
- **Foundation-not-policy (§4B):** no governance policy (FA-2), no trust decisions (FA-4), no organisation-specific integrity rules (FA-6); finding/outcome vocabularies illustrative and labelled non-ratified (OQ-1/OQ-2).
- **Zero existing-file modifications:** all five modules net-new in `chorais/execution/`, outside RegistryHub (§18A/ADR-0097); no ADR-0104 pipeline module modified (participation via evidence carriers); no protected area touched.
- **No re-synthesis of FB-3:** the removed synthesis path remains removed; `RegistryEntrySynthesisForbiddenError` posture untouched.

## 5. Validation

- **91/91 new tests PASS** — 57 unit (`tests/unit/test_ecoscore_provenance_trust.py`) + 34 dark (`tests/dark/test_ecoscore_provenance_trust_dark.py`; DT-0105-01…06 as mapped in the acceptance-criteria matrix).
- **Full regression:** unit suite **9788 passed / 1 skipped** (baseline 9731 + 57); dark suite **309 passed** (baseline 275 + 34). No estate regression.
- **Diagnostics clean** on all five modules; ruff: only findings consistent with the established module style (RUF022/UP035/ISC004 also present on Strata 1–3 modules).

## 6. Per-ADR status (CORE-R2)

**ADR-0105: IMPLEMENTED** (18/18 AC MET; §18C gate cleared; DT-0105-01…06 present; evidence recorded). **Not VALIDATED** — integration (participation wiring into live ADR-0104 flows) and golden (frozen-input determinism, chain-evaluation determinism, CORE-D6) outstanding per CORE-R3. Truth-scale discipline: no VALIDATED claim is made.

## 7. Open-question posture (OQ-1…OQ-7, §21A, DQ-1…DQ-7)

- OQ-1 trust model — deferred; illustrative finding stances only.
- OQ-2 governance taxonomy — deferred; six illustrative outcomes, extensible by governance, nothing ratified.
- OQ-3 provenance representation — deferred; evaluation over supplied values/ADR-0012 records; no storage model or serialisation adopted.
- OQ-4 integrity event format — deferred; illustrative fields carried as an internal record.
- OQ-5 trust-boundary exposure rules — deferred (concern accepted §10.2; posture recorded in the dispositions record).
- OQ-6 federated provenance representation — deferred.
- OQ-7 runtime-admission governance-consequence mechanism — deferred; the consequence surface produces evidence records consumable by admission's caller-supplied Trust concern, without mechanism ownership.
- §21A forward concerns + DQ-1…DQ-7: recorded, not implemented (foundation-not-policy).

**Next:** Stratum 5 — ADR-0106 Chord Query Surfaces (expression-only, Class A Runtime Only; digest L508+), the final implementation stratum, followed by CORE-D6/CORE-D7 validation and the CORE-R3 integration/golden pass across Strata 1–5.