# WS3A-IMPLEMENTATION-COMMISSION-DRAFT-01

> **SUPERSEDED (additive note, 2026-12-14).** This draft was **ISSUED** by the Authority's decision of 14 December 2026 as
> `AUTHORITY-CHORAIS-MVP-ER-01-WS3A-REFERENCE-RESOLUTION-IMPLEMENTATION-01`, recorded at
> `.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS3A-REFERENCE-RESOLUTION-IMPLEMENTATION-01.md`,
> incorporating the GOV-1 (MVP-GOV1-01) determination (APPROVE WITH CONDITIONS, GC1–GC8, GOV1-01..10) recorded at
> `.fugue/history/CHORAIS-MVP-ER/programme-history/MVP-GOV1-01-RESOLUTION-LOCUS-DETERMINATION-AND-DESIGNATION-01.md`.
> The issued instrument is authoritative; this draft is preserved as the reviewed pre-issue text. The draft's two
> open Authority decision inputs (GOV-1 adjudication; issue of the commission) are both resolved.

**DRAFT FOR AUTHORITY ISSUE — grants no authority until issued by the Authority.** *(Superseded — see note above; authority now flows from the issued instrument.)*

Prepared under §18 of AUTHORITY-CHORAIS-MVP-ER-01-WS3-DESIGN-ACCEPTANCE-AND-ARCHITECTURE-RATIFICATION-01 ("Prepare the WS3-A implementation commission"). All §16 preconditions verified in `WS3A-COMMISSIONING-PRECONDITIONS-RECORD-01.md` (same dir).

Date: 2026-12-14. Executor: Zed. Programme: Chorais MVP Execution Realisation. Tranche: CHORAIS-MVP-ER-01.

---

AUTHORITY-CHORAIS-MVP-ER-01-WS3A-REFERENCE-RESOLUTION-IMPLEMENTATION-01 [DRAFT]
Authority Commission: Stage-1 Binding Producers, Qualified Reference Resolution and Invocation Loud-Failure Realisation

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS-3 Stage 1 (WS3-A), Reference Resolution
Parent ratification: AUTHORITY-CHORAIS-MVP-ER-01-WS3-DESIGN-ACCEPTANCE-AND-ARCHITECTURE-RATIFICATION-01
Classification: Bounded implementation commission
Status: DRAFT FOR AUTHORITY ISSUE — NOT ISSUED
Implementation authority: NONE UNTIL ISSUED

## 1. Purpose

The Authority commissions WS3-A, Stage 1 of the ratified four-stage WS-3 sequence, to resolve C-8a (Invocation Reference Resolution) through the ratified canonical binding contract.

WS3-A SHALL establish:

Binding producers for the ratified author-facing roots.
Invocation argument resolution through one canonical contract.
Loud, attributable failure for unavailable, unknown, ambiguous or prohibited references.
Hosted-input carriage as the `inputs.` source (AD-16).
Binding provenance attributable to value origin.
Reserved-key protection (B-G-1) before any stage-binding exposure.

WS3-A SHALL NOT implement join-result binding (Stage 2), interpolator filter chains (Stage 3) or memory integration (Stage 4) beyond what the shared resolution locus necessarily requires.

## 2. C-8a determination carried (instrument §4, AD-2)

An interpolation-marker string is a reference requiring resolution; a reference SHALL NOT silently become a literal argument because its target is unavailable. The WS-1 accepted silent `${...}` serialisation behaviour is superseded for WS-3 invocation-binding consumption (narrow EBC-1A evolution; WS-1 acceptance not retrospectively invalidated). Both silent-serialisation surfaces — `chorais/scena/ast.py` and `chorais/runtime/hydration.py` — SHALL be treated consistently; no alternative silent fallback. Loud diagnostics required before the dependent tool or memory operation executes for: unknown binding root; unknown reference path; unavailable value; prohibited value access; invalid type conversion; failed interpolation. AD-3/AD-4: no escape syntax, no optional-absence syntax — unsupported literal-marker intent receives an explicit diagnostic; absence remains loud.

## 3. Scope

1. Binding producers: expose the ratified qualified roots that Stage 1 can authoritatively populate — `inputs.` (hosted-input channel per AD-16) and `error.` (existing attributable error information); `stages.` only in its protected, B-G-1-corrected form as far as stage outputs already exist in the baseline; `joins.` and `memory.` roots are **out of WS3-A scope** (Stages 2 and 4 respectively).
2. Qualified roots: map internal runtime key formats to author-facing identities (R3) with no implicit unqualified lookup (R2) and no automatic exposure of stage-local scratch values (R4).
3. Invocation argument resolution: `_resolve_binding` consumes the canonical contract; resolved actual values reach the tool/provider boundary (C8A-09).
4. Loud failure: the six §4.2 conditions produce attributable diagnostics before dependent execution.
5. Hosted-input carriage: `inputs.` bindings sourced from the verified `initial_payload` chain (`chord/bootstrap/run_chord.py:473–518` → `stage_executor.py:1096–1097`), subject to explicit source and scope validation per AD-16.
6. Binding provenance: binding origin attributable (R5), distinguishing compile-time from runtime consumption surfaces (§7.2).
7. Reserved-key protection (B-G-1): `_policy_state`, `__last_error__` and analogous internal keys SHALL NOT become author-facing bindings; correction must preserve internal runtime and governance functionality (§11.1).

## 4. Permitted implementation surfaces

Governed by D12 §3 (verified pinned-surface exposure) and D12 §4 (PENDING AUTHORITY classification discipline). Every pinned-surface modification becomes a new interim ledger row (or extends existing rows 1–2) upon this commission's issue, under the §6.3 gate reconciliation of the transition disposition and instrument §14.

| Surface | Pinned? | WS3-A role |
|---|---|---|
| `chorais/runtime/stage_executor.py` (`_resolve_binding` `:1081–1114`, `_lookup_path` `:1895–1906`, `_extract_binding_error` `:1906–1910`, `_effective_governance_metadata` `:1718–1726`) | PINNED | Canonical resolution contract; loud failure; reserved-key read admission; GOV-1 candidate host |
| `chorais/scena/ast.py` (`:57–97`) | PINNED | Silent-serialisation surface 1 → loud treatment |
| `chorais/runtime/hydration.py` (`:97–120`) | UNPINNED | Silent-serialisation surface 2 → loud treatment (no XM8 cost; disclosed in evidence) |
| `chorais/runtime/runtime_classes.py` (`:29–49` frozen trace vocabulary) | PINNED | Binding-provenance events only if the frozen vocabulary permits; extension requires explicit disclosure |
| `chorais/runtime/runtime_loop.py` | PINNED (drift row 1) | Only if provenance or root exposure requires it; extends existing row 1 |
| `chord/bootstrap/assembly_lowering.py` (`:208`, sole `input_bindings` producer site) | UNPINNED | Binding-spec producers (no XM8 cost) |
| `chorais/runtime/context_builder.py` | PINNED | Only if scope sourcing requires it |
| New WS3-A modules | n/a | Preferred shape where functionally equivalent (D12 §4 design guidance) |

Compile-time assembly interpolation (`chord/ir/effective_builder.py`, `chord/ir/builder.py`) is NOT in WS3-A scope (§7.2: existing assembly-scoped compile-time behaviour unchanged).

## 5. Exclusions (instrument §17 + standing pauses)

No grammar or parser changes; no AST or EffectiveIR schema changes; no new interpolation syntax; no new filters (AD-8); no predicate carriage (AD-14); no `with` repurposing (AD-15); no declared bindings (AD-17); no new memory backends or namespaces (AD-9); no `joins.`/`memory.` roots (Stages 2/4); no System Probe extension (SP-X2 awaits its separate bounded commission per AD-10); no XM8 manifest modification or re-freeze; no aggregate-body execution mechanism (AD-6); no WS-5 opening; no remote push; no closure of C-8a or C-8b (closure follows accepted evidence, by Authority determination).

## 6. Acceptance matrix

Population C8A (10) and SP-A (4), per instrument §13 and D10. C8A-01..06 carry the earlier WS3-C8A-01..06 requirements, extended not superseded.

| ID | Scenario | Required outcome |
|---|---|---|
| C8A-01 | Valid composition input | Correct value consumed |
| C8A-02 | Unknown reference | Explicit failure |
| C8A-03 | Intentional literal | Preserved unchanged |
| C8A-04 | Multiple possible bindings | Explicit precedence or ambiguity |
| C8A-05 | Typed argument | Type preserved |
| C8A-06 | Replay | Binding source attributable |
| C8A-07 | Missing optional value | Contract-defined absence — **loud by default per AD-4** (no implicit null/empty/fallback) |
| C8A-08 | Prohibited reference | Governance refusal |
| C8A-09 | Reference used in tool arguments | Actual value reaches provider |
| C8A-10 | Invalid field path | Actionable diagnostic |
| SP-A1 | Input to tool (`greet`) | The shell subprocess receives the resolved value, not an unresolved interpolation token |
| SP-A2 | Tool output to tool input (`system_name` → `greet`) | The second subprocess receives the actual first result |
| SP-A3 | Invalid reference | Explicit failure before the dependent tool executes |
| SP-A4 | Literal preservation | Intentionally literal interpolation-like string remains literal under an explicit authoring contract |

Evidence standard (instrument §13.1): every claimed capability demonstrated through Chord source → Parser → AST → IR → EffectiveIR → Materialisation → Runtime consumption → Observable result, using real System Probe subprocess invocation; component-only tests insufficient. Fixtures: representative `.chord` fixtures for every new supported behaviour; `chord-sanity-all` green against the 106-fixture baseline. Regression (§13.3): WS-1 System Probe conformance, WS-4 parallelism, aggregate-strategy conformance, existing memory governance, parser/lowering tests, full unit regression (10,262/12 baseline) — no existing acceptance test weakened.

## 7. Gates

- **Gate WS3-G1..G3, G5, G7–G11** (instrument §14): one coherent binding model; authoring clarity; C-8a integrity (loud unresolved-reference outcomes); interpolator compatibility of the shared locus; System Probe end-to-end proof; language preservation; governance and replay; preservation (interim XM8 treatment per modified pinned surface); implementation readiness (exact surfaces, tests, stop conditions).
- **Gate GOV-1 (§10.3, AD-12)**: the exact existing governance enforcement point for binding eligibility SHALL be the one identified and accepted by the Authority in this commission's issue. If, during implementation, no suitable existing enforcement point can satisfy the accepted contract, implementation SHALL stop for a narrow Authority decision. GOV-1 is not a permission to bypass governance.
- **Gate B-G-1 (§11.1)**: reserved-key protection demonstrated before any stage-binding exposure is accepted.

## 8. Stop conditions

The Executor SHALL stop and return to the Authority if:

1. Any §16 precondition fails at implementation time.
2. GOV-1 §10.3 cannot be satisfied through the accepted enforcement point.
3. B-G-1 correction cannot preserve internal runtime/governance functionality.
4. Implementation requires grammar, parser, AST or EffectiveIR schema changes.
5. Any XM8 drift arises without an authorised ledger row (§6.2: stop-and-return).
6. Any required change exceeds this commission's scope.
7. Any existing acceptance test would need weakening.

## 9. Deliverables

D1: Implementation record with per-surface modification log and pinned-surface digest before/after.
D2: Interim XM8 ledger rows (new/extended) with attribution to this commission.
D3: C8A-01..10 acceptance evidence (Chord-source, end-to-end).
D4: SP-A1..A4 System Probe conformance evidence.
D5: GOV-1 enforcement-point implementation note (accepted host, eligibility rules, refusal evidence).
D6: B-G-1 reserved-key protection evidence.
D7: Loud-serialisation before/after evidence for both surfaces (including negative-path: no silent `${...}` carriage remains for invocation binding).
D8: Regression record (sanity 106/106; targeted; full unit 10,262/12; lockdown reconciled by exact path and digest).
D9: Residual-concern disposition and recommendation (accept / accept with conditions / return for reanalysis / blocked).

## 10. Final determination required

Acceptance of WS3-A, closure of C-8a, and authorisation of the Stage-2 (WS3-B) commission each remain separate Authority determinations. Nothing in this draft closes a concern or opens a workstream.

---

**Executor note to Authority.** Issuing this commission requires two Authority acts embedded in it: (i) adjudication of the GOV-1 candidate enforcement host identified in `AD-DISPOSITION-LEDGER-01.md` (memory root: existing point ✓; tool root: post-resolution content governance ✓; root/path-level binding-source eligibility: no dedicated existing enforcer — candidate host = the resolution locus consuming `_effective_governance_metadata`, consistent with the memory-preflight precedent; not self-authorised), and (ii) the issue act itself. Upon issue, the pinned surfaces in §4 acquire new interim XM8 ledger rows under PENDING-AUTHORITY→AUTHORISED classification, per D12 §4 discipline.
