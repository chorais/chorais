# Work Unit — N2 — Governance Metadata Materialisation

Status: COMPLETE (2026-10-06, work session N.3; reconciliation pending — assigned by fugue-reconcile at tranche close-out)
Unit ID: N2 (charter work-unit ID; first unit executed under work-model v1.0 — model worked example W-1)
Tranche: HITL-3 Batch N — Production Cognition Materialisation (ACTIVE)
DECOR anchor: DECOR-X.9.1 (HITL-3 Successor Tranche Activation)
Model: .agents/skills/fugue-governance/work-model.md v1.0
Record location: conversation_history/HITL-3/Batch-N/work-units/N2-work-unit.md
Results location: tests/results/HITL-3/Batch-N/
Opened: 2026-10-06 (work session N.1)

---

## 1. Identity Summary

| Field | Value |
|---|---|
| Unit | N2 — Governance Metadata Materialisation |
| Charter origin | R5 / CR-08 (Batch M remainders) |
| Tranche | HITL-3 Batch N (ACTIVE; opened 2026-10-06) |
| DECOR anchor | DECOR-X.9.1 (HITL-3 Successor Tranche Activation) |
| Status | COMPLETE (2026-10-06, session N.3; reconciliation pending) |
| Record location | conversation_history/HITL-3/Batch-N/work-units/N2-work-unit.md |
| Results location | tests/results/HITL-3/Batch-N/ |
| Session | N.1–N.3 (session-log.md §6) |

## 2. Authority

### Charter authority (KNOWN)

Charter work unit N2 (user charter 2026-10-06, adopted verbatim as the authoritative tranche-definition package per A2; recorded session-log.md §4 Work Units):

> **N2 — Governance Metadata Materialisation** (origin: R5 / CR-08). Deliver: production governance ingress writer; governance metadata propagation; governance context persistence; governance trace continuity.

### A3 precondition decision (verbatim, KNOWN)

```text
Governance ingress writer
APPROVED
```
(recorded verbatim: session-log.md §5 A3; .fugue/state/active-tranche.md A3)

### A2 opening authorisation (binding context, verbatim extract, KNOWN)

```text
Batch N shall execute under the approved charter,
the inherited governance constraints,
and the Batch M closure and certification rulings.
```
(recorded verbatim: session-log.md §5 A2)

### Sequencing decision (KNOWN — user statement with conditions)

Tech lead, 2026-10-06 (verbatim operative lines):

```text
N2 sequencing accepted in principle.

Before implementation:

1. Create work-model.md as a governance model
   analogous to decor-model.md.

2. Use the N2 proposal as the first worked example.

3. Ensure every work unit links:

   Charter
      ↓
   DECOR
      ↓
   Work Unit
      ↓
   Evidence
      ↓
   Reconciliation

4. Do not create a work-unit skill yet.

5. Execute N2 using the model and observe what
   information is repeatedly required.
```

Condition status: work-model.md v1.0 created 2026-10-06 (condition 1 satisfied); N2 executed under the model as worked example W-1 (conditions 2, 3, 5 in progress); no work-unit skill created (condition 4 honoured).

### Implementation posture decision (verbatim, KNOWN)

Tech lead, 2026-10-06 — A3 Implementation Posture Decision, scope N2 (verbatim ruling; full authority record at session-log.md §6 N.2):

```text
N2 ingress posture is authorised as:

Opt-in at the production-decorated seam.

Governance metadata may be authored only where
the delegated execution path already requires
governance carriage.

This authority does not extend to universal
all-context governance authoring.

This authority preserves Activation Default OFF
by restricting ingress to existing
governance-aware execution paths.

This ruling authorises implementation of the
N2 governance ingress writer within those
boundaries.

Any expansion beyond governance-decorated seams,
including authoring governance metadata onto
previously ungoverned execution paths, requires
a separate authority decision.

Cluster activation authority remains unchanged.

ADR-RX constraints remain unchanged.

Batch M certification assumptions remain binding.
```

### Authority provenance tier

The governing charter is TIER-2 (session-log.md §1 Charter provenance row).

## 3. Traceability — Five Links

| Link | Reference | Locator |
|---|---|---|
| Charter | Charter unit N2 — deliver: production governance ingress writer; governance metadata propagation; governance context persistence; governance trace continuity (origin R5 / CR-08) | session-log.md §4 Work Units (charter adopted verbatim per A2) |
| DECOR | DECOR-X.9.1 routed item "Production governance-ingress writer (R5/CR-08/D2/E5)" → N2, Adopted; rulings N-R2 (scope), N-R5 (inherited constraints), N-R7 (placement) | conversation_history/HITL-3/Batch-N/DECOR.md Routed DECOR Items; predecessor row: docs/design/cognition/m5s4f-decor-reconciliation.md §9 L173 |
| Work Unit | This document | conversation_history/HITL-3/Batch-N/work-units/N2-work-unit.md |
| Evidence | Evidence Recovered (§7); validation outputs to tests/results/HITL-3/Batch-N/ | citations in §7 |
| Reconciliation | PENDING — work-item dispositions (RECORDED / PARTIAL-RECORDED / UNRECORDED / UNDECLARED / DEFERRED) assigned by fugue-reconcile at tranche close-out | — |

## 4. Scope

Deliver (charter, verbatim):

- Production governance ingress writer.
- Governance metadata propagation.
- Governance context persistence.
- Governance trace continuity.

In tranche terms: author governance metadata onto production execution contexts so that governance carriage, propagation, persistence, and trace continuity survive end-to-end processing — the charter success criterion "Governance materialisation" (governance ingress functionality operational; governance metadata survives end-to-end processing; traceability remains intact; session-log.md §4 Success Criteria).

The production gap this unit closes is documented in §7 (Evidence Recovered): production context creation emits no governance metadata; X.9 enforcement therefore takes the ungoverned-default branch on affected paths.

## 5. Non-Goals

- N2 does not implement production transport — that is N1 (N2-before-N1 sequencing accepted in principle, 2026-10-06).
- No cluster cognition work; cluster activation NOT APPROVED (A3; N-R3).
- No ADR-RX-01 implementation — standing pause CARRIED FORWARD (A1).
- No reactive architecture work (hooks, signals, events, triggers, actions) — the ADR-RX stream must not block Batch N (docs/design/cognition/m5s4f-decor-reconciliation.md §9 L176).
- No memory-output integration (CR-17 / DP-3) — deferred.
- No re-certification of Batch M deliverables (charter non-goal).
- No runtime mutation beyond governance-decorated seams — implementation authorised only at the production-decorated seam per the posture ruling (§8); any expansion requires separate authority (N-S7, N-S8; R-D6-0/DP-D7-2 boundary dispositioned for N2 by the ruling).

## 6. Constraints

| # | Constraint | Source (cited) |
|---|---|---|
| C1 | Governance inherited constraints: Activation Default OFF; coverage before activation; traceability-first operation; governance metadata preservation; R-C5 traceability requirements | session-log.md §4 Inherited Constraints (binding per N-R5) |
| C2 | Operational standing rules: pause-and-ask (N-S7); no speculative implementation (N-S8); no silent contradictions (N-S6); no unsolicited commits (N-S4); full-suite discipline — validation outputs to tests/results/HITL-3/Batch-N/ (N-S1) | session-log.md §2 |
| C3 | Placement: programme records conversation_history/HITL-3/Batch-N/; results tests/results/HITL-3/Batch-N/; fixtures tests/fixtures/<purpose>/ | N-R7 (session-log.md §2) |
| C4 | R-D6-0 / DP-D7-2 behavioural-effect boundary — changes altering runtime behaviour on Batch-M-certified surfaces require authority before implementation — authority granted for N2 at the production-decorated seam (§8; session-log.md §6 N.2) | session-log.md §5 Standing Pauses Carried Forward; DECOR.md Inherited boundary |
| C5 | Standing pause: "no ADR-RX-01 implementation" — CARRIED FORWARD | A1 (session-log.md §5); pause source conversation_history/HITL-3/Batch-M/session-log.md §39 L8564–8566 |
| C6 | Canonical schema only: governance metadata must carry schema ≥ CANONICAL_GOVERNANCE_SCHEMA_VERSION ("chorais-governance:1.0.0"); legacy governance fields banned | chorais/chorais/governance_metadata_family.py L6, L16+; chorais/chorais/execution/x9_enforcement_contract.py L56–80 |

## 7. Evidence Recovered

All locators verified against source 2026-10-06 (work session N.1). Citation form: `<artefact path> <locator>`.

### Identity and routing (KNOWN)

- The governance-ingress remainder is routed to Batch N as a Batch N entry precondition, identity "Production governance-ingress writer (R5/CR-08/D2/E5)" — docs/design/cognition/m5s4f-decor-reconciliation.md §9 L173.
- Cross-confirmed as Batch M close-out precondition row 3 — docs/design/cognition/m5s4f-close-out-report.md §5 L128 ("Production governance-ingress writer decision (`governanceMetadata` on production contexts, R5 / CR-08) | F-5 §9").
- Resolved by A3 "Governance ingress writer APPROVED" (session-log.md §5).

### Implementation posture authority (KNOWN)

- Implementation posture authority granted: N2 ingress posture authorised as "Opt-in at the production-decorated seam" — governance metadata may be authored only where the delegated execution path already requires governance carriage; any expansion beyond governance-decorated seams requires separate authority. Authority: Tech Lead, A3 Implementation Posture Decision, 2026-10-06 (verbatim ruling recorded: session-log.md §6 N.2; work unit §2).

### Batch M remainder provenance (KNOWN)

- D2 row: "Production context `governanceMetadata` writer remains absent → Batch N ingress precondition" — docs/design/cognition/m5s4f-decor-reconciliation.md §2 D2 row L65.
- E5 row: "production ingress Deferred … production writer remains absent (same remainder as D2)" — docs/design/cognition/m5s4f-decor-reconciliation.md §3 E5 row L81.
- R5 row: "Governance ambiguity (ungoverned-default) | Still Open (production ingress)" — docs/design/cognition/m5s4f-decor-reconciliation.md §6 R5 row L126.
- CR-08 row: "Resolved (carriage) / Deferred (production ingress)" — docs/design/cognition/m5s4f-decor-reconciliation.md §7 CR-08 row L143.

### Code sites (KNOWN)

- Production gap: production context creation returns ExecutionContext with `metadata={}` — no governance metadata authored — chorais/chorais/runtime/context.py L609–656 (`metadata={}` at L638).
- Ungoverned-default enforcement: X.9 treats absent governance metadata as ungoverned and allows execution — chorais/chorais/execution/x9_enforcement_contract.py L48–54 (`if not governed: return X9EnforcementResult(allowed=True, …)`).
- Governed enforcement: schema must be present and ≥ canonical minimum — chorais/chorais/execution/x9_enforcement_contract.py L56–80; provider allowlist enforced when governed — L82–92.
- Canonical schema: `CANONICAL_GOVERNANCE_SCHEMA_VERSION = "chorais-governance:1.0.0"` — chorais/chorais/governance_metadata_family.py L6; canonical `GovernanceMetadata` TypedDict fields governanceId / governance_schema_version / namespace / policySet — L9–13; legacy fields banned — `LEGACY_GOVERNANCE_FIELDS` L16+.
- Delegated path already requires governance carriage and refuses ungoverned execution loudly — chorais/chorais/runtime/persona_executor.py L832–847 (tranche-critical CR-08 comment; `raise ValueError(… "refusing to execute ungoverned (CR-08)")`). Provenance: delegated provider execution wired in Batch M §21.7 (conversation_history/HITL-3/Batch-M/session-log.md L6720).
- Registry-level domain: governance metadata flows through `metadata_extensions["governance_contract"]` — authored by discovery (chorais/chorais/execution/discovery.py L3170–3180 scena builder; L3256–3288 X9 discovery builder, including the autodiscovery default carrying `governance_schema_version: CANONICAL_GOVERNANCE_SCHEMA_VERSION`) and consumed by the governance evaluator, which raises X7G01 "Missing governance_contract metadata" when absent (chorais/chorais/execution/evaluators/governance.py L109–120).

### Implementation (work session N.3, KNOWN)

- Writer builder added — `X9_CONTEXT_ENVELOPE_FIELDS` (L65–70) and `build_context_governance_envelope` (L73–106): projects an authored governance decoration onto the X.9 execution-context envelope shape; canonical envelope field names only; returns None without an authoritative `governance_schema_version` so the CR-08 refusal stays loud; enforcement remains with the X.9 gate — chorais/chorais/governance_metadata_family.py L65–106.
- Seam integration — import (L12); `PersonaExecutor._authored_governance_decoration` (ValueIR-coerced persona decoration, L628–644); writer block in `_execute_via_delegation` after `_delegation_authorised` (L520–544): authors `context.metadata["governanceMetadata"]` only when the key is absent (governance metadata preservation), logs `persona.governance_ingress.authored fields=…`, and runs only on the delegated path — chorais/chorais/runtime/persona_executor.py L12, L520–544, L628–644. No other runtime mutation; CR-08, routing drift, echo drift and both X.9 gates untouched.
- Content-source resolution (design decision, evidence-backed): the delegated artefact's governance_contract is a round-trip of the context envelope (`_build_x9_persona_provider_metadata` L1045–1067 → DelegationRequest governance_metadata L698 → cognition artefact, cognition/engine/runtime.py L447–469 → CR-08 L832–847), so authoring from the artefact would be a no-op, and ungoverned contexts fail CR-08 before any writer could matter. The authoritative non-circular source at the seam is the persona IR's authored governance decoration (`persona_ir.governance_metadata` — the same surface `_delegation_policy` reads, L551–575; wired by the effective builder, chord/ir/effective_builder.py L2254–2264). Delegation-authorised personas are exactly the governance-decorated opt-in population.
- Shape decision (no invention): the emitted envelope uses the X.9 context family — governance_schema_version / governanceId / governance_profile_id / posture_ref / provider_allowlist — the field set both derivation sites consume (`_build_x9_persona_provider_metadata` L1053–1064; provider_runtime.py `_build_x9_provider_metadata` L38–49) and Batch M tests author (tests/golden/test_hitl_3_batch_m_s3_delegation_golden.py L198–204). The four-field canonical TypedDict family (namespace/policySet, governance_metadata_family.py L9–13) has no evidenced source on this path; namespace/policySet were not invented (N-S7/N-S8).
- X.9 invocation surface mapped (resolves the former UNKNOWN): loader — chorais/chorais/discovery_security_gate.py L495–499; discovery entry points / registry providers — chorais/chorais/execution/discovery.py L377–381, L734–744; hub entry enforcement — chorais/chorais/execution/hub.py L420–430; persona provider invocation — chorais/chorais/runtime/persona_executor.py L379–388; provider invocation — chorais/chorais/runtime/provider_runtime.py L248–257; scena envelope — chorais/chorais/scena/execution_envelope.py L2159–2169; suite helpers — chorais/tests/x9/suite/_x9_suite_helpers.py L12–18.
- Validation: new real-wired suite chorais/tests/test_hitl_3_batch_n_n2_governance_ingress.py (6 tests; Batch M S3 golden harness precedent; X.9 session log redirected to tmp) — ingress authoring (exact envelope; legacy-field absence; carriage round-trip; persona gate ungoverned → provider gate governed within one crossing), preservation (caller-authored governanceMetadata untouched), fidelity (schemaless decoration authors nothing + CR-08 loud; undecorated persona in-process default-green), enforcement (allowlist block at the provider gate, X9.E002), persistence (second crossing persona gate governed). Regression: 119 tests across nine Batch M certified-surface files (S3 golden/integration/dark, S4 golden/integration/dark, m5s2, m5s3, s6) — all pass; the writer is a no-op on pre-authored contexts. Combined 125 passed — tests/results/HITL-3/Batch-N/n2-governance-ingress-pytest.txt; structured evidence tests/results/HITL-3/Batch-N/n2-governance-ingress-evidence.json. Invocation note: `python -m pytest` is required for tests/golden|integration|dark (non-package dirs; CWD supplies the import roots).

### Inference (INFERRED — reasoning stated)

- Implementing the ingress writer will flip X.9 enforcement on affected paths from the ungoverned-allow branch (x9_enforcement_contract.py L48–54) to governed enforcement (L56–92) — a behavioural change on Batch-M-certified surfaces. Reasoning: enforcement is keyed on governance-metadata presence; the writer's purpose is to make that metadata present, so authoring it converts previously-ungoverned paths into governed ones. This inference was the basis of the posture decision (§8, resolved by authority 2026-10-06).

### Unknowns (UNKNOWN)

- Whether any production surface still emits legacy governance fields — not established; outside N2 scope. Narrowed for the N2 path (see R3): the writer's projection is canonical-only and the delegated-seam derivation chain cannot carry legacy fields to the gate.
- The tech-lead posture ruling — RESOLVED 2026-10-06 (opt-in at the production-decorated seam; §8; no longer unknown).

## 8. Decision — Ingress Posture (RESOLVED BY AUTHORITY)

Decision: how the production governance ingress writer is introduced on paths currently running ungoverned-default. RESOLVED BY AUTHORITY 2026-10-06 (Resolution below).

Considered options (retained as historical context; decision history preserved):

1. Author governance metadata on all contexts — full posture change; every production context becomes governed. NOT SELECTED — excluded by the ruling ("does not extend to universal all-context governance authoring").
2. Opt-in at the production-decorated seam — author governance metadata only where the delegated path already requires carriage (narrowest behavioural change; mirrors the existing persona_executor carriage requirement). SELECTED.
3. Writer utility + policy posture — ship the writer as a capability; activation governed by a separate policy decision, preserving Activation Default OFF. NOT SELECTED.

Original blocker (resolved): any option that authors governance metadata changes enforcement behaviour on Batch-M-certified surfaces (§7 Inference). The R-D6-0/DP-D7-2 behavioural-effect boundary (C4) and N-S7/N-S8 required explicit authority before implementation.

Resolution:

- Decision: Opt-in at the production-decorated seam.
- Authority: Tech Lead
- Date: 2026-10-06
- Source: N2 Authority Ruling (A3 Implementation Posture Decision; verbatim ruling recorded at session-log.md §6 N.2 and work unit §2)

Status: RESOLVED BY AUTHORITY. Implementation within the ruling boundaries is authorised. No implementation occurred as part of the ruling itself (work session N.2 was a governance event only); runtime code untouched through work session N.1. Unit status remains ACTIVE.

## 9. Risks

| # | Risk | Status | Evidence |
|---|---|---|---|
| R1 | Sequencing — N2 before N1; N2 work must not assume transport paths only N1 delivers | RESOLVED | "N2 sequencing accepted in principle" (tech lead, 2026-10-06; §2) |
| R2 | Enforcement posture — implementing the writer changes X.9 behaviour on certified surfaces | RESOLVED BY AUTHORITY | Implementation posture selected (opt-in at the production-decorated seam); behavioural-effect boundary dispositioned through explicit authority (Tech Lead, 2026-10-06; session-log.md §6 N.2) |
| R3 | Legacy-field compatibility — surfaces still emitting legacy governance fields would fail loudly under canonical-only enforcement | OPEN (narrowed for the N2 path) | C6; legacy ban at chorais/chorais/governance_metadata_family.py L16+. N.3 narrowing: the writer's projection is canonical-only (governance_metadata_family.py L73–106) and the delegated-seam derivation chain (`_build_x9_persona_provider_metadata` L1053–1067 → CR-08 L832–847) cannot carry legacy fields to the gate; repo-wide census remains outside N2 scope |
| R4 | Identifier collision — "R5" has multiple meanings in the Batch M corpus | RESOLVED (disambiguated) | authoritative identity is the cited row: docs/design/cognition/m5s4f-decor-reconciliation.md §9 L173 |

## 10. Expected Outputs

| # | Output | Verification |
|---|---|---|
| O1 | Production governance ingress writer | Implementation reviewed against C6 canonical schema; evidence recorded |
| O2 | Governance metadata propagation | Metadata survives end-to-end processing on affected paths — validated by real-wired tests (N-S5) |
| O3 | Governance context persistence | Metadata persisted with context across processing |
| O4 | Governance trace continuity | Traceability intact end-to-end (R-C5; C1) |
| O5 | Validation evidence | Results under tests/results/HITL-3/Batch-N/; fixtures under tests/fixtures/<purpose>/ (purpose names the unit focus) — created only when implementation starts |

Verification outcomes (work session N.3): O1 delivered (writer at governance_metadata_family.py L65–106 + persona_executor.py L520–544/L628–644); O2 delivered (carriage round-trip asserted at the backend call metadata; provider-gate governed decision; allowlist enforcement at the seam); O3 delivered (persistence across crossings on a shared context — second-crossing persona gate governed); O4 delivered (X.9 trace decisions captured before/after authoring; ingress log line in context.logs; legacy-field absence asserted); O5 delivered (tests/results/HITL-3/Batch-N/n2-governance-ingress-pytest.txt + n2-governance-ingress-evidence.json; no fixture files required — the harness is self-contained).

## 11. Evidence Requirements

- All validation outputs → tests/results/HITL-3/Batch-N/ (N-S1, N-R7).
- Real-wired tests preferred (N-S5).
- Every claim cites `<artefact path> <locator>`, verified at point of use.
- Behavioural-effect evidence (before/after X.9 outcomes) required for the authorised seam-scoped posture change (§8 resolved; evidence recorded during implementation).
- Session narrative → session-log.md §6; governance state → this unit.
- No commits without explicit user direction (N-S4).

## 12. Session Linkage and Mutation Record

- Work session N.1 (2026-10-06): work-model v1.0 created; this unit authored (status ACTIVE); evidence recovered and verified; locator corrections disclosed (session-log.md §6, N.1 entry). Runtime code not mutated.
- Work session N.2 (2026-10-06): governance event — N2 ingress posture RESOLVED BY AUTHORITY (opt-in at the production-decorated seam; verbatim ruling at session-log.md §6 N.2). No implementation occurred as part of the ruling; runtime code untouched; no commits (N-S4).
- Mutation record (work-model §8): what — §2 authority subsection added; §7 evidence item added; §8 OPEN → RESOLVED BY AUTHORITY; §9 R2 OPEN → RESOLVED BY AUTHORITY; linked touch-ups §1/§5/§6/§7/§11. Why — tech-lead posture ruling. Authority — Tech Lead, A3 Implementation Posture Decision, 2026-10-06. Evidence — session-log.md §6 N.2.
- Unit status: ACTIVE (implementation not yet started; not moved to COMPLETE; not moved to RECONCILED).
- Work session N.3 (2026-10-06): N2 implemented and validated under the N.2 ruling. What — §7 implementation evidence added; §7 invocation-surface UNKNOWN resolved; §9 R3 narrowed for the N2 path (remains OPEN — repo-wide census out of scope); §10 O1–O5 dispositioned delivered; status ACTIVE → COMPLETE. Why — authorised implementation executed and evidenced. Authority — N.2 ruling (Tech Lead, A3 Implementation Posture Decision, 2026-10-06; session-log.md §6 N.2). Evidence — tests/results/HITL-3/Batch-N/n2-governance-ingress-evidence.json; tests/results/HITL-3/Batch-N/n2-governance-ingress-pytest.txt (125 passed); session-log.md §6 N.3.
- RECONCILED not attempted (2026-10-06, honest disposition): the reconciliation link is assigned by fugue-reconcile at tranche close-out (§3) and R3 remains OPEN — forcing the transition would violate the work-model closure rule (§11). Recorded as a methodology observation in N2_PROCESS_REPORT.md.
- Unit status: COMPLETE (all expected outputs exist and are evidenced; awaiting reconciliation).