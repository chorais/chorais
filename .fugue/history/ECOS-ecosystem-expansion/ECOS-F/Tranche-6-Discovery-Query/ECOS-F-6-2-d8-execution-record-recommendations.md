# ECOS-F:6:2 D-8 — Execution Record & Recommendations

Closing implementation deliverable, produced under the ECOS-F:6:2
Discovery Behaviour Implementation commission. Records the execution,
dispositions the 31 strong acceptance criteria and the 12 exclusions,
states the inherited-obligation (DI) posture, and records execution
observations and recommendations for the Authority's consideration.
Submitted for the ECOS-F:6:2 Disposition Review; no self-acceptance
occurs.

---

# 1. Execution Record

| Item | Value |
|---|---|
| Work unit | ECOS-F:6:2 — Discovery Behaviour Implementation (B-8) |
| Executed | 2026-11-20 |
| Repository | `lattice` (uncommitted working tree atop `0e618a9`; nothing committed, per standing practice) |
| New code | `internal/discovery/` (executor, request parser, record builder, outcome); `internal/restart/discovery.go` + tests (additive SD-1 discovery chain); `cmd/restartcheck` additive phases; `cmd/lattice` INV-1 realisation + tests |
| Verification | build PASS; vet PASS; 1108 test executions / 0 fail / 0 skip; registergen −verify PASS; behaviourgen −verify PASS; CP-1 certify PASS (D-7) |
| Restart | fresh-process SD-1 chain PASS on all three providers; discovery + enumeration equivalence AGREE × 3 (D-6) |

# 2. Acceptance Criteria Disposition (AC-1..AC-31)

| AC | Requirement | Status | Evidence |
|---|---|---|---|
| AC-1 | Executable discovery behaviour exists | MET | D-1 §2-3; behaviour = code + tests + runtime evidence |
| AC-2 | Discovery records produced at runtime | MET | D-2; records persisted in every execution, restart estate enumerated 7/7 |
| AC-3 | Executes through real invocation paths | MET | INV-1 CLI + invocation runtime registration; D-1 §4, D-6 |
| AC-4 | No dead discovery behaviour | MET | every code path executed by tests or the restart chain; collision and denial paths included |
| AC-5 | No test-only discovery behaviour | MET | fresh-process CLI executions on live providers (D-6) |
| AC-6 | Visibility evaluated at access | MET | D-3 §2; per-candidate `Runtime.Evaluate` per execution |
| AC-7 | Visibility denial honoured | MET | D-3 §2.2; Mesh, marker-absence and gate-refusal postures all denied |
| AC-8 | No visibility bypass | MET | D-3 §4; single gated read path |
| AC-9 | No visibility caching | MET | D-3 §3; executable no-cache test |
| AC-10..AC-12 | fs / sqlite / postgres round-trip | MET | D-4 §3 |
| AC-13 | Cross-provider equivalence | MET | D-4 §4, D-6 §3 |
| AC-14 | Canonical ordering enforced | MET | D-5 §2 (explicit `SortRecordRefs`, Stage 6) |
| AC-15 | Provider-independent ordering | MET | D-5 §3 (cross-provider digest equivalence) |
| AC-16 | Determinism | MET | D-5 §3; byte-identical records and outcomes |
| AC-17..AC-21 | Runtime / visibility / persistence / ordering / restart tests implemented and passing | MET | D-7 §2 (T-1..T-24 all PASS) |
| AC-22 | CP-1 remains passing | MET | certify PASS (D-7 §1) |
| AC-23 | CP-2 remains passing | MET | behaviourgen −verify PASS, 0 orphans; corpus regression green |
| AC-24 | Register Revision 11 unchanged | MET | registergen −verify empty diff; executor asserts revision 11 |
| AC-25 | Layer-1 unchanged | MET | no layer-1 file touched; discovery additive-only |
| AC-26 | Enumeration foundation remains valid | MET | enumerate-verify PASS per provider; 42-class equivalence AGREE × 3 |
| AC-27 | All thirteen pauses remain unlifted | MET | no pause touched by this execution |
| AC-28 | CP3-C1 evidence produced | MET | D-7 §3 |
| AC-29 | CP3-C2 evidence produced | MET | D-7 §3 |
| AC-30 | CP3-C4 evidence produced | MET | D-7 §3 |
| AC-31 | Completion statement demonstrably true | ASSERTED | see §5 — for Authority determination, not self-acceptance |

# 3. Exclusion Disposition (E-1..E-12)

| Exclusion | Status |
|---|---|
| E-1 No B-9 Query | HELD — `query` kind degrades NOT REALISED; IA-04-shaped request keys fail ET-1 at parse |
| E-2 No IA-04 execution | HELD — no from/using/where surface exists in discovery |
| E-3 No indexing | HELD — no index structure created or consulted |
| E-4 No pagination | HELD — full deterministic sets only |
| E-5 No search ranking | HELD — `Ranking Strategy` is null by construction |
| E-6 No mutation capability | HELD — only validated `Persist` writes; no update/delete path |
| E-7..E-10 No OP-1/OP-2/OP-4/OP-5 ownership | HELD — read-path scope unchanged; routing to ECOS-F:11 preserved |
| E-11 No governance authority | HELD — engines propose, governance decides; semantic evaluation is observational only |
| E-12 No Register Revision 11 modification | HELD — register gate empty diff |

# 4. Inherited-Obligation Posture (DI-1..DI-4)

| DI | Posture |
|---|---|
| DI-1 (OBS-V01-A — invocation-surface inheritance) | ADVANCED — production invocation surfaces are now partially realised: INV-1 hosts discovery (B-8) through the CLI; `query` remains explicitly NOT REALISED for 6:3. The OBS-V01-A production-invocation concern narrows but does not close with 6:2 |
| DI-2 (OBS-V01-B — kind-complete corpus) | CARRIED — not a 6:2 obligation; corpus expansion is a CP-3 certification-stage activity |
| DI-3 (OBS-V01-C — operational behaviour inheritance) | CARRIED FORWARD — the SD-1 discovery restart chain extends the operational-restart estate; the SQLite storage-root precondition posture is preserved and re-exercised |
| DI-4 (generator/store direct-test rule) | NOT ACTIVATED BY 6:2 — `internal/store` was NOT modified in this unit (discovery is an additive package consuming the 6:1 capability), so DI-4 was not triggered. Its binding remains in force for any future unit that modifies `internal/store` or generators. The 6:2 discovery tests nonetheless include direct provider-level tests (T-9..T-12) beyond indirect coverage |

# 5. Completion Statement Assertion

The commissioned completion statement is asserted true on the following
grounds: discovery behaviour exists as executable runtime capability
integrated with the invocation and enumeration foundations (D-1);
discovery records are produced, persisted, retrieved and verified
across all certified providers with byte identity (D-2, D-4); visibility
is evaluated at access and never cached (D-3); deterministic canonical
ordering is preserved across providers (D-5); restart and equivalence
obligations are satisfied in fresh processes (D-6); CP-1 and CP-2
remain preserved (D-7); no query capability has been prematurely
implemented (§3); and the evidence exists to commence ECOS-F:6:3.
Determination remains the Authority's alone.

# 6. Execution Observations

| OBS | Content |
|---|---|
| OBS-6:2-A | **No trust (B-6) consumption occurs in 6:2 discovery.** Discovery has no computed-field or WHERE surface on which trust postures could be consumed, so Trust Never Cached is preserved trivially and structurally in this unit. Trust consumption rides with computed fields in ECOS-F:6:3 and will require its own no-cache evidence there |
| OBS-6:2-B | **Request-document positioning.** The discovery request document is a B-8-owned runtime surface (IA-04-shaped keys are deliberately ET-1). IA-04 execution semantics belong to B-9 / ECOS-F:6:3; no request syntax is pre-emptively generalised |
| OBS-6:2-C | **Discovery-record population accounting.** The restart verify phase derives the expected discovery-record population from the manifest (corpus fixture `fd-discovery-result-records-001` + 3 canonical + 3 reproduction = 7) rather than a hardcoded count, keeping the check valid as the corpus grows |

# 7. Recommendations for ECOS-F:6:3 (Query Behaviour Implementation)

1. Consume the realised enumeration capability and canonical ordering
   authority unchanged — one ordering authority must persist into query.
2. Define the IA-04 execution boundary inside the existing request-parse
   posture (the ET-1 IA-04-key rejection in discovery must be replaced
   by the B-9-owned parse surface, not extended).
3. Produce CP3-C3 corpus kind-completeness work as part of the
   certification stage plan, not silently.
4. Carry OBS-6:2-A forward: trust consumption via computed fields will
   become live in 6:3 and needs explicit Trust Never Cached evidence.
5. Preserve the identity-collision doctrine: query result references
   must never overwrite or mutate discovery records.
