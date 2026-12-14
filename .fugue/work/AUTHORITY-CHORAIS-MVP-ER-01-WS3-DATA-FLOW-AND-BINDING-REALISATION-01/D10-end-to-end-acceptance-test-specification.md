# D10 — End-to-End Acceptance Test Specification

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-DATA-FLOW-AND-BINDING-REALISATION-01
**Deliverable:** D10 (§13) — consolidated acceptance population for the WS-3 implementation commissions
**Executor:** Zed · **Date:** 2026-12-14 · **Status:** Design input — specifies the acceptance populations; authorises no implementation.

## 0. Specification principles (commission §15, binding on any implementation commission)

1. **Canonical pathway only.** Every acceptance scenario is a Chord-authored `.chord` fixture executed through the canonical source-to-runtime pathway. No direct coordinator/resolver calls count as evidence.
2. **Real process boundaries.** Where a tool is involved, the System Probe executes as a real subprocess; "the value reached the tool" means argv/output evidence at that boundary (D8 §1–§2).
3. **No component-only realisation claims.** No R4 (runtime-realised) or R5 claim for binding or result access may rest solely on component tests — every population below names its Chord-source + process-boundary proving instrument, per the RC-FCP-1A lesson recorded in WS3-TRANSITION §8.1.
4. **Loud by default.** Every negative scenario asserts failure **before** the dependent execution (invocation dispatch, body execution, filter evaluation), with an attributable diagnostic (D4 §3 family), mirroring the C-7a refusal posture.
5. **Replay discipline.** Replay-comparable evidence excludes non-deterministic fields (`latency_ms`, D8 §6.4); binding provenance (D4 §4) is deterministic by construction.
6. **Fixtures.** Canonical fixtures live with the existing corpus conventions (e.g. `tests/fixtures/concurrency/`, sanity suite `tests/`); every new fixture is additive; `chord-sanity-all` remains green; no existing fixture is re-authored without separate authority (D-REQ-1 discipline).

## 1. WS3-A population — reference resolution (C8A-01..10; contract D4)

| Test | Scenario | Required outcome | Proving instrument |
|---|---|---|---|
| C8A-01 | Valid composition input referenced | Correct value consumed | Fixture: `inputs.*` → `greet`; SP-A1 argv evidence (D8 §2) |
| C8A-02 | Unknown root `${bogus.x}` | Explicit failure before invocation; `binding.reference.unknown_root` names root/path/stage/tool | Fixture + negative-path assertion; **no probe subprocess starts** (SP-A3 evidence form) |
| C8A-03 | Intentional literal | Preserved unchanged under the authorised escape/literal contract (D4 §2.5) | Fixture; SP-A4 byte-faithful modulo `Hello ` prefix |
| C8A-04 | Multiple possible bindings | Explicit precedence or ambiguity — dissolved by construction (root always named, D3 §2) | Structural assertion + fixture demonstrating qualified disambiguation |
| C8A-05 | Typed argument | Type preserved to invocation | String: `greet`/`delayed_echo`; typed round-trip honesty: SP-X2 **if authorised** (D8 §3) |
| C8A-06 | Replay | Binding source attributable | Binding-provenance record (D4 §4): root, path, origin, consuming stage |
| C8A-07 | Missing optional value | Contract-defined absence; **default is loud** | Fixture under the authorised optional-absence decision (D4 §6.4) |
| C8A-08 | Prohibited reference | Governance refusal, attributed | Governance evidence pattern (R8; D11 GOV-1) |
| C8A-09 | Reference in tool arguments | Actual value reaches provider | SP-A1/SP-A2 argv evidence; SP-B5 for join values |
| C8A-10 | Invalid field path | Actionable `binding.reference.unresolved_path` diagnostic | Negative fixture; no dependent execution |

**Stage-output carriage:** `stages.<id>.*` resolution is proven inside C8A-01/09 via the SP-A2 chain (`system_name` → `greet`).

## 2. WS3-B population — participant and join results (C8B-01..12; contract D5)

| Test | Scenario | Required outcome | Proving instrument |
|---|---|---|---|
| C8B-01 | One participant output addressable | `joins.<id>.participants.<key>.*` resolves | SP-B1 fixture (three `delayed_echo` participants, ALL) |
| C8B-02 | Two distinct participants | Identity preserved per §D5 §3 keys | SP-B1; provenance carries verbatim runtime keys |
| C8B-03 | ANY join | Only the selected result exposed (`winner`) | SP-B2 fixture |
| C8B-04 | QUORUM(2) join | Selected population exposed (`selected`) | SP-B3 fixture |
| C8B-05 | Failed participant | Not silently treated as success; attribution only | Negative-path fixture with a failing participant; join_evidence statuses asserted |
| C8B-06 | Late participant | Cannot alter completed bindings | SP-B4: A(0.6s) excluded under timeout; dropped-output assertion + attribution |
| C8B-07 | Missing participant result | Explicit loud absence naming participant + join decision | Negative fixture |
| C8B-08 | Join result → tool hand-off | Actual value consumed by downstream `: tool` stage | SP-B5: selected identifier → `greet`, `Hello B` argv evidence |
| C8B-09 | Chord-source end-to-end | Full source→runtime→result evidence | The SP-B fixtures themselves (canonical pathway) |
| C8B-10 | Governance | Result access respects restrictions | GOV-1 boundary treatment (D11) |
| C8B-11 | Same field name, two participants | No silent collision; unqualified ambiguity inexpressible | Fixture with colliding field names; participant-qualified access succeeds, ambiguous form is unauthorable (D5 §5) |
| C8B-12 | Replay | Selected population reproducible | join_evidence-derived binding provenance; deterministic re-run comparison |

## 3. WS3-C population — interpolators (INT-01..08; contract D6)

| Test | Scenario | Required outcome | Proving instrument |
|---|---|---|---|
| INT-01 | String transformation | Chain applied to resolved string | Fixture: `${ref \| filter}` → `greet` |
| INT-02 | Structured input transformation | Filter over canonical mapping shape (R7) | Fixture; SP-X2 if authorised for arrival honesty |
| INT-03 | Chained transformations | Deterministic left-to-right | Multi-filter fixture |
| INT-04 | Invalid input type | Loud attributed failure at evaluation point | Negative fixture; no invocation dispatch |
| INT-05 | Missing reference | Loud before any filter runs (D6 §2.4) | Negative fixture |
| INT-06 | Transformation failure | Loud, attributable, pre-execution | Negative fixture |
| INT-07 | Provenance | Chain identity in binding-provenance record (D6 §3) | Evidence assertion |
| INT-08 | Deterministic replay | Identical transformation evidence on re-run | Re-run comparison |

## 4. WS3-D population — memory (MEM-01..08; contract D7)

| Test | Scenario | Required outcome | Proving instrument |
|---|---|---|---|
| MEM-01 | Store authorised value | Governed write succeeds with acknowledgement | Family A binding ops (D7 §3, `stage_executor.py:1223-1349`) |
| MEM-02 | Retrieve same execution | Round-trip through scope store | Binding-op fixture |
| MEM-03 | Retrieve subsequent execution | Cross-execution retrieval via the durable crossing | **Requires SP-X3 (Authority-reserved, D8 §3); Family A co-tenancy proves nothing by contract (D7 §11)** |
| MEM-04 | Type preserved | Resolved-before-write, pinned wrapping | D7 §11 (end-to-end typed honesty rides SP-X2) |
| MEM-05 | Provenance preserved | Per-op event family + delta journal + D4 §4 record | Evidence assertions (D7 §11) |
| MEM-06 | Unauthorised storage refused | Loud preflight refusal, evidence retained | Governance negative fixture (D7 §11) |
| MEM-07 | Missing memory explicit | Explicit-empty payload or loud refusal — distinct outcomes, never silent fallback | Negative fixture (D7 §11; loudness refinement rides D4 §3 family) |
| MEM-08 | Deterministic retrieval evidence | Ordered, attributable, deterministic | Evidence assertions |

## 5. Cross-cutting requirements (satisfied across populations)

| Requirement (commission §15) | Where proven |
|---|---|
| Actual Chord-source execution | Principle 1; every fixture |
| Real System Probe subprocess invocation | Principle 2; SP-A/SP-B argv evidence |
| Correct typed value carriage | C8A-05, MEM-04, INT-02 |
| Explicit unresolved-reference failure | C8A-02/07/10, INT-05 |
| Participant-qualified result access | C8B-01/02/11 |
| Join-selected result consumption | C8B-03/04/08 |
| Governance-preserving bindings | C8A-08, C8B-10, MEM-06 |
| Deterministic provenance and replay | C8A-06, C8B-12, INT-07/08, MEM-05/08 |
| Canonical `.chord` fixtures | Principle 6 |
| `chord-sanity-all` passing | Regression gate (§6) |
| Full unit regression passing | Regression gate (§6) |
| No unexplained XM8 drift | Regression gate (§6); D12 ledger reconciliation at each gate |

## 6. Regression and preservation gates (per implementation stage, D13)

At every stage gate the implementation commission SHALL run, and record:

1. The stage's new acceptance population (above).
2. `chord-sanity tests` — green (baseline 106/106 at evidence HEAD `91f7d8c3`, re-confirmed during this design package).
3. Full unit suite (`pytest tests/unit -q`) — green (baseline 10,262 pass / 12 skip).
4. XM8 lockdown — failures reconcile **exactly, by path and digest**, against the interim ledger (D12); the count of expected failures is never the criterion (WS3-TRANSITION §6.3).
5. Existing aggregate-strategy, WS-4 and WS-1 conformance populations — green.
6. The interim ledger updated with any newly authorised drift rows before the stage is declared complete.

## 7. Boundary

This specification authorises no implementation and no fixture creation. It is the acceptance baseline the D13 sequence hands to each implementation commission; populations may only be tightened, never weakened, without separate Authority determination.
