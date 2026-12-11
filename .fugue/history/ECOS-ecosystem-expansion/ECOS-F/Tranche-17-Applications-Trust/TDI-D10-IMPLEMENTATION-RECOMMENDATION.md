# TDI-D10 — Tension Implementation Recommendation

Commission: AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-DESIGN-01
Deliverable: TDI-D10 (Implementation Recommendation)
Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-TENSION-IMPLEMENTATION-DESIGN-01-DISPOSITION-01)
Date: 2026-12-11

## 1. Purpose

This deliverable assesses implementation readiness for the Tension
primitive against the full TDI design corpus (TDI-D1..D9), produces the
consolidated deliverable tracking matrix and assumption register required
by the commission addendum, and issues the implementation recommendation
required by AC-TDI-10:

**NO IMPLEMENTATION REQUIRED · IMPLEMENTATION RECOMMENDED · IMPLEMENTATION
REQUIRED.**

## 2. Readiness Assessment

### 2.1 Doctrine readiness — COMPLETE

Every doctrinal question the definition act reserved for this design act
has been answered without re-litigating any protected determination
(CAV-1..CAV-7 preserved throughout):

| Question | Answered by | Status |
|---|---|---|
| How is tension represented? | TDI-D1 contract (five types, identity rules) | Complete |
| Where does it live in the runtime? | TDI-D2 package architecture | Complete |
| How do services contribute derivations? | TDI-D3 provider model | Complete |
| When are assessments generated? | TDI-D4 generation model (on-demand primary) | Complete |
| What are the replay obligations? | TDI-D5 replay tiers (R1/R2) | Complete |
| Which inputs may drive derivation? | TDI-D6 matrix (6 Valid, 2 Conditional, 0 rejected outright; 6 non-authorised inputs affirmatively rejected) | Complete |
| How is the signal surfaced? | TDI-D7 taxonomy (5 versioned bands) | Complete |
| How does each service integrate? | TDI-D8 matrices with concrete seams | Complete |
| How does tension interact with contradiction? | TDI-D9 (one-way influence, ≥ MODERATE floor, side-effect resolution) | Complete |

### 2.2 Runtime readiness — VERIFIED

The design consumes only mechanisms that already exist and operate:

- contradiction entities, conflict types, policy constants, rungs
  (`internal/synaptic` — promote.go:158, graph.go, synaptic.go:84–86);
- digest-divergence discipline (`internal/synthesis` Formulate/replay.go);
- governance routing payloads (`internal/reeval` governance.go:34);
- derived-signal precedent (`internal/understandingevent/signals.go`,
  `internal/repository` IDX);
- two-tier replay practice (I05 battery; D04 replay model).

No new record classes, no new persistence, no governance changes, no LRV
surface changes are required by the design. `internal/tension` does not
exist and must be created by the implementation act.

### 2.3 Risk posture

| Risk | Mitigation in design | Residual risk |
|---|---|---|
| Tension becomes a de-facto authoritative artefact | No write surface (TDI-D4 §4); no serial identity (TID-ID2); no FA-TENSION | Low — structurally enforced |
| Services re-implement scoring/banding | Single pure scoring path; builder refuses signals, providers never score (T-I4) | Low — contract-enforced |
| Determinism failure | Structural purity (TDI-D2 §3); zero-variance rule (TDI-D5 §4); test obligations recorded for implementation (TDI-D5 §5) | Low, contingent on implementation tests |
| Governance bypass via tension | Advisory-only interaction table for every band incl. CRITICAL (TDI-D7 §4); C-3 preserved | Low |
| Scope creep into LRV/conditioning | C-4 prohibited edges (TDI-D2 §4.2); provider-LLM prohibited input (TDI-D5 §2) | Low |
| Discovery consumption promotes CF-PFR-2 silently | Consumer-matrix caution (TDI-D8 §3) | Low — carried explicitly into implementation constraints |

## 3. Recommendation

**IMPLEMENTATION RECOMMENDED.**

Tension is a ratified core semantic primitive (ADR-0160) with a complete,
evidence-traced runtime design and verified runtime seams. The primitive
currently exists only as doctrine; three services already hold recorded
state from which relationship, understanding and governance tension could
be derived today. Deferring implementation leaves ratified doctrine
unoperationalised while the estate continues emitting informal tension
language (e.g. `cmd/lrv/provider_llm.go:173` disclosure sense, `cmd/lattice/synaptic.go:303`
"claims in tension" prose) without a shared primitive beneath it.

**Recommended next act: TENSION-IMPLEMENTATION-01, issued only after this
design's disposition.** Recommended scope:

1. create `internal/tension` per TDI-D2 §3 skeleton (model.go,
   contracts.go, assessment.go, derive.go, replay.go);
2. implement the TDI-D1 contract types, identity rules and the pure
   scoring/banding path with the TDI-D6 matrix and TDI-D7 mapping as
   versioned policy constants (initial DerivationRevision);
3. wire the Synaptic relationship-tension derivation surface first
   (TDI-D3 §4) — the narrowest, best-evidenced surface;
4. add Synthesis understanding-tension and reeval governance-tension
   surfaces as separately evidenced steps;
5. implement the TDI-D5 §5 determinism test suite (mandatory, not
   optional);
6. read-only operator surfacing (assessment display) in `cmd/lattice`
   only if separately authorised; **no `cmd/lrv` changes whatsoever**
   (C-4);
7. evidence-grade materialisation only for acceptance evidence of the
   implementation act itself (TDI-D4 §5 discipline).

**Explicitly out of scope for TENSION-IMPLEMENTATION-01** (each requiring
its own authority): authoritative persistence / FA-TENSION (rejected,
ratified), governance behaviour changes (C-3), LRV/lens/MPV/conditioning
changes (C-4), CLI command creation beyond authorised read-only surfacing,
Pathfinder discovery-tension surfacing (gated by CF-PFR-2 caution), and
any reopening of I05 or DESIGN-05 determinations (CAV-7).

## 4. Acceptance Criteria Mapping (AC-TDI-1..11)

| AC | Requirement | Satisfied by |
|---|---|---|
| AC-TDI-1 | A runtime contract exists | TDI-D1 (five types, required/optional fields, identity rules, replay requirements) |
| AC-TDI-2 | Package placement is justified | TDI-D2 §2 (all TD-WP4 dimensions; rejected placements re-affirmed) |
| AC-TDI-3 | Dependency direction is defined | TDI-D2 §4 permitted/prohibited edges; TDI-D8 §5 dependency matrix |
| AC-TDI-4 | Replay requirements are defined | TDI-D5 (deterministic input enumeration, R1/R2 tiers, zero-variance rule, test obligations) |
| AC-TDI-5 | Derivation providers are defined | TDI-D3 (provider contract, initial set, extension model); TDI-D6 (input matrix enforced in builder) |
| AC-TDI-6 | Assessment generation is defined | TDI-D4 (G-4 hybrid, on-demand primary); TDI-D7 (taxonomy) |
| AC-TDI-7 | Service integrations are defined | TDI-D8 (producer/consumer/stewardship/dependency matrices + integration sequences) |
| AC-TDI-8 | Contradiction interaction is defined | TDI-D9 (one-way influence, floor, side-effect resolution, conflict-type mapping) |
| AC-TDI-9 | Implementation readiness is assessed | §2 (doctrine COMPLETE, runtime VERIFIED, risk posture) |
| AC-TDI-10 | A future implementation path is recommended | §3 (IMPLEMENTATION RECOMMENDED; TENSION-IMPLEMENTATION-01 scoped) |
| AC-TDI-11 | Evidence completeness — every recommendation traces to ≥ 1 accepted artefact + 1 explicit design rationale | Traceability tables in TDI-D1..D10; every TR-* row cites accepted programme artefacts (ADR-0160, TD1–TD10, I05 deliverables/CE evidence, runtime audit) plus design rationale |

## 5. Evidence Traceability Summary (addendum E-1..E-6 consumption)

| Source | Consumed in |
|---|---|
| E-1 TENSION-DEFINITION-01 DISPOSITION-01 | D1 §2; D4 §3; D7 §2; D9 §2 (placement, persistence, governance doctrine as binding) |
| E-2 ADR-0160 | All deliverables (§2 binding-inputs tables; CAV compliance throughout) |
| E-3 IMPLEMENTATION-05 (D1–D10, A1, SYN-TP1) | D3 §4 (contradiction entities, policy constants, rungs); D6 §2 (CE-1..CE-8 evidence); D9 (contradiction doctrine) |
| E-4 DESIGN-04 (Synthesis) | D3 §4, D6 input 6, D8 §6.2 (divergence-of-record; engram exclusion per D-6) |
| E-5 LRV2 / MPV context | D5 §2 (provider-LLM prohibited input); D8 §3 (disclosure sense subsumed, untouched) |
| E-6 TR-8 | D3 §5, D8 §3 (historical tension senses preserved; unqualified "Tension" = the primitive per ratified reconciliation) |

## 6. Deliverable Tracking Matrix (consolidated, required by addendum)

| Deliverable | Not Started | In Progress | Delivered | Accepted |
|---|---|---|---|---|
| TDI-D1 Runtime Contract | — | — | ✓ | — |
| TDI-D2 Package Architecture | — | — | ✓ | — |
| TDI-D3 Derivation Provider Model | — | — | ✓ | — |
| TDI-D4 Assessment Generation Model | — | — | ✓ | — |
| TDI-D5 Replay & Determinism | — | — | ✓ | — |
| TDI-D6 Derivation Matrix | — | — | ✓ | — |
| TDI-D7 Assessment Taxonomy | — | — | ✓ | — |
| TDI-D8 Service Integration Design | — | — | ✓ | — |
| TDI-D9 Contradiction Integration | — | — | ✓ | — |
| TDI-D10 Implementation Recommendation | — | — | ✓ | — |

## 7. Assumption Register (full, required by addendum)

| ID | Assumption | Status | Disposition |
|---|---|---|---|
| A-1 | Tension remains deterministic | Verify → **Verified** | Structural purity + prohibited-input enumeration (D1 §5, D2 §3, D5 §2); implementation must add D5 §5 tests |
| A-2 | Replay requirements are achievable | Verify → **Verified** | R1 recompute needs only store digests + versioned policy constants, both runtime-standard (D5 §3) |
| A-3 | All derivation providers share a common contract | Verify → **Verified** | Single SignalBuilder/Assessor surface (D3 §3, D4 §4) |
| A-4 | No authoritative persistence required | **Ratified** | ADR-0160 §7; FA-TENSION not authorised; no write surface designed (D4 §4) |
| A-5 | Existing service boundaries remain valid | **Verify at implementation** | Design encodes the observed sibling-import discipline as prohibited edges (D2 §4.2, D8 §5); CI import checks recommended at implementation |
| A-6 (added) | Initial DerivationRevision constants (weights, thresholds, band mapping, floors) can be set without operational tuning data | **Verify at implementation** | Acceptance leg of TENSION-IMPLEMENTATION-01 must exercise the I05 CE scenarios against the initial revision; constants are revisable only by new revision |
| A-7 (added) | Read-only operator surfacing requires no new command surface beyond display | Verify at implementation | Any new CLI behaviour needs its own authority; C-4 excludes `cmd/lrv` entirely |

Unsupported assumptions become recommendations nowhere: A-6/A-7 are
explicitly carried into the recommended implementation scope rather than
assumed away.

## 8. Protected Determinations Audit (CAV-1..CAV-7)

| CAV | Preserved? | Where |
|---|---|---|
| CAV-1 TD-2B classification | Yes — primitive is axis-crossing; relationship tension is a specialisation | D1 §3.3 Axis; D6 §4 |
| CAV-2 placement direction | Yes — `internal/tension` refined, never reconsidered | D2 §2 |
| CAV-3 persistence doctrine | Yes — derived only; caching/evidence gates only | D4 §3 |
| CAV-4 governance doctrine | Yes — advisory-only, all bands | D7 §4 |
| CAV-5 no record class | Yes — no serial identities, no write surface | D1 §4; D4 §4 |
| CAV-6 contradiction preservation | Yes — one-way influence; never merged | D9 throughout |
| CAV-7 I05 closure | Yes — I05 outputs consumed; no acceptance determinations reopened | D3 §4; D6 §2; TR-D3-6 |

## 9. Posture

**UNCOMMITTED (G-11/G-12), AWAITING AUTHORITY DISPOSITION.** The design
corpus TDI-D1..D10 is complete and traceable. No runtime, package,
fixture, governance or LRV surface has been modified. The Authority is
asked to adjudicate AC-TDI-1..11; on acceptance, the recommended next act
is **TENSION-IMPLEMENTATION-01** within WS-G, scoped per §3 above.
