# ECOS-F:6:3 D-8 — Execution Record & Recommendations

Closing implementation deliverable, produced under the ECOS-F:6:3 Query
Behaviour Implementation commission. Records the execution, dispositions
the 36 strong acceptance criteria and the 12 exclusions, states the
inherited-obligation (DI) posture, dispositions the ECOS-F:6:2
observation (OBS-6:2-A), and records execution observations and
recommendations for the Authority's consideration. Submitted for the
ECOS-F:6:3 Disposition Review; no self-acceptance occurs.

---

# 1. Execution Record

| Item | Value |
|---|---|
| Work unit | ECOS-F:6:3 — Query Behaviour Implementation (B-9) |
| Executed | 2026-11-20 |
| Repository | `lattice` (uncommitted working tree atop `0e618a9`; nothing committed, per standing practice) |
| New code | `internal/query/` (executor, request parser, evaluator, outcome); `internal/restart/query.go` + tests (additive SD-1 query chain); `cmd/restartcheck` additive phases + `-qmanifest`; `cmd/lattice` INV-1 query realisation + tests |
| Verification | build PASS; vet PASS; 1192 test executions / 0 fail / 0 skip; registergen −verify PASS; behaviourgen −verify PASS; CP-1 certify PASS (D-7) |
| Restart | fresh-process SD-1 chain PASS on all three providers; record/enumeration/discovery/query equivalence AGREE × 3 (D-6) |

# 2. Acceptance Criteria Disposition (AC-1..AC-36)

| AC | Requirement | Status | Evidence |
|---|---|---|---|
| AC-1 | Executable query behaviour exists | MET | D-1 §2–3; behaviour = code + tests + runtime evidence |
| AC-2 | IA-04 runtime execution exists | MET | D-2 §2 — §1–§18 realised or explicitly dispositioned |
| AC-3 | Query executes through runtime paths | MET | INV-1 CLI + invocation runtime registration; D-1 §4, D-6 |
| AC-4 | No dead query behaviour | MET | every code path executed by tests or the restart chain; rejection and denial paths included |
| AC-5 | No test-only query behaviour | MET | fresh-process CLI + restart-chain executions on live providers (D-6) |
| AC-6 | IA-04 §1–18 dispositioned | MET | D-2 §2 |
| AC-7 | No IA-04 clause unimplemented | MET | D-2 §3 completeness statement (§11/§12 no-ops evidenced, §16 fail-closed disposition) |
| AC-8 | Conformance matrix satisfied | MET | D-2 §2 — every 6:0 allocation row realised |
| AC-9 | Malformed queries rejected | MET | D-3 §2; 37 negative parse cases |
| AC-10 | Unsupported constructs rejected | MET | D-3 §2 (registry surfaces, boolean operators, unadvertised fields, chaining keywords) |
| AC-11 | Unsafe input rejected | MET | D-3 §2, §4 (unsafe-component gate; escape surface) |
| AC-12 | Fail-closed posture demonstrated | MET | D-3 §3 — three independent fail-closed layers |
| AC-13 | Visibility evaluated at access | MET | D-4 §2 (Stage 3, per-candidate per-execution) |
| AC-14 | Visibility denial honoured | MET | D-4 §2 (mesh denial, content-free counting) |
| AC-15 | Visibility not cached | MET | D-4 §2 (posture-mutation no-cache proof) |
| AC-16 | Trust consumed where required | MET | D-4 §3 (Stage 4, ASSESS surface consumption) |
| AC-17 | Trust not cached | MET | D-4 §3 (divergent-posture no-cache proof) |
| AC-18 | Trust boundaries preserved | MET | D-4 §3 (positive resolution by `TRUST-USE-DECISION` proposal only; boundary battery) |
| AC-19..AC-21 | fs / sqlite / postgres validated | MET | D-5 §2 |
| AC-22 | Provider equivalence demonstrated | MET | D-5 §2–§3 (byte-identical outcomes; identical error surfaces) |
| AC-23 | Ordering equivalence demonstrated | MET | D-5 §4 (singular ordering authority) |
| AC-24 | Restart equivalence demonstrated | MET | D-6 §3–§4 |
| AC-25 | Discovery remains operational | MET | full battery green incl. all 6:2 discovery suites; discovery restart chain re-PASS |
| AC-26 | CP-1 remains passing | MET | certify PASS (D-7 §1) |
| AC-27 | CP-2 remains passing | MET | behaviourgen −verify PASS, 0 orphans; corpus regression green |
| AC-28 | Register Revision 11 unchanged | MET | registergen −verify empty diff; executor asserts revision 11 |
| AC-29 | Layer-1 unchanged | MET | no layer-1 file touched; query additive-only |
| AC-30 | All thirteen pauses remain unlifted | MET | no pause touched by this execution |
| AC-31..AC-35 | CP3-C1/C2/C3/C4/C7 evidence produced | MET | D-7 §3 |
| AC-36 | Completion statement demonstrably true | ASSERTED | see §5 — for Authority determination, not self-acceptance |

# 3. Exclusion Disposition (E-1..E-12)

| Exclusion | Status |
|---|---|
| E-1 No indexing | HELD — no index structure created or consulted; §11 no-op posture |
| E-2 No pagination | HELD — post-ordering LIMIT truncation only; no paging/streaming capability |
| E-3..E-6 No OP-1/OP-2/OP-4/OP-5 ownership | HELD — read-path scope unchanged; `Store.Enumerate` consumed, never extended; routing to ECOS-F:11 preserved |
| E-7 No mutation capability | HELD — `TestQueryNonMutation`: class populations byte-stable across executions; query persists nothing |
| E-8 No governance authority | HELD — behaviour runtime consumed; proposals tallied, never decided |
| E-9 No Register Revision 11 modification | HELD — register gate empty diff |
| E-10 No layer-1 modification | HELD — no layer-1 file touched |
| E-11 No discovery regression | HELD — full battery green; discovery restart chain re-executed PASS |
| E-12 No expansion into ECOS-F:11 scope | HELD — enumeration consumed as a capability; no general enumeration capability constructed |

# 4. Inherited-Obligation Posture (DI-1..DI-4)

| DI | Posture |
|---|---|
| DI-1 (OBS-V01-A — invocation-surface inheritance) | ADVANCED — the Scoped Runtime Invocation Surface now hosts both chartered behavioural kinds (INV-1 realises `discovery` and `query`); the production-invocation concern narrows further; closure remains a CP-3/closure-stage matter |
| DI-2 (OBS-V01-B — kind-complete corpus) | CARRIED — not a 6:3 obligation; corpus expansion is a CP-3 certification-stage activity (CP3-C3) |
| DI-3 (OBS-V01-C — operational behaviour inheritance) | CARRIED FORWARD — the SD-1 query restart chain extends the operational-restart estate; the SQLite storage-root precondition posture is preserved and re-exercised |
| DI-4 (generator/store direct-test rule) | NOT ACTIVATED BY 6:3 — `internal/store` was NOT modified in this unit (query consumes the 6:1 capability additively), so DI-4 was not triggered. Its binding remains in force for any future unit that modifies `internal/store` or generators. The 6:3 provider tests nonetheless exercise all three providers directly |

# 5. Completion Statement Assertion

The commissioned completion statement is asserted true on the following
grounds: query behaviour exists as executable runtime capability
integrated with discovery, invocation and enumeration infrastructure
(D-1); IA-04 runtime execution is realised and validated with every
clause dispositioned (D-2); malformed and unsafe queries fail closed
(D-3); visibility is evaluated at access and never cached (D-4 §2);
trust is consumed where required and never cached (D-4 §3); provider,
ordering and restart equivalence are demonstrated (D-5, D-6); discovery
remains operational (D-7 §2 regression rows); no mutation capability
has been introduced (§3); and the evidence exists to commence
ECOS-F:6:4. Determination remains the Authority's alone.

# 6. Execution Observations

| OBS | Content |
|---|---|
| OBS-6:3-A | **§16 registry mode is realised fail-closed.** Knowledge mode is the ECOS-F:6 query realisation; registry targets (`chorais://`, `plugins://`) fail closed with `E-REGISTRY-SURFACE` rather than being evaluated. This preserves the Scoped Runtime Invocation Surface and the ECOS-F:7/8/10/11 boundaries; it is recorded as a realisation disposition for the Authority's review, not silently as conformance |
| OBS-6:3-B | **Field authority is the register, case-insensitive.** Filter fields resolve against the advertisement (register-declared field names plus `id`/`type`/`trust`); a lowercase advertisement key maps to the canonical register field name and no lowercase alias is invented. Unadvertised fields fail closed — nothing is invented on a query's behalf |
| OBS-6:3-C | **Positive trust resolution is proposal-detected.** Resolution uses the behaviour runtime's `TRUST-USE-DECISION` proposal as the sole positive-resolution signal. Outcome-absence heuristics (e.g. "no fail-closed outcomes") would wrongly resolve partial-lineage postures, whose discipline is governance-configured `NotEvaluable`; the proposal signal is exact and is recorded as the durable resolution rule for future consumers |
| OBS-6:3-D | **Query outcome identity is the served document digest.** `query_sha256` binds each outcome to the exact IA-04 document that produced it; query persists no record, so the digest is the request identity and the restart chain's byte-identity measure is well-defined |
| OBS-6:3-E | **Restart chain non-mutating placement.** The query restart phases are read-only over the corpus, so they are placed after discovery-verify in the chain without disturbing its population expectations; the full chain order is recorded in `cmd/restartcheck` and D-6 §2 |

# 7. Recommendations for ECOS-F:6:4

1. Execute CP-3 certification under discovery-only authority per the
   ECOS-F:6:0 D-7 plan: fresh, non-sampled, every component PASS —
   CP3-C5 (structural floor re-execution) and CP3-C6 (provider/restart
   re-execution) in particular must be freshly executed, not carried
   from this unit's evidence.
2. Treat CP3-C3 corpus expansion as its own commissioned surface:
   discovery/query fixtures (positive, negative, boundary, dark-path,
   fail-closed, ambiguity) with Rule → Code → Test → Fixture → Outcome
   traceability (ECOS-F:5:4 pattern).
3. Consume the OBS-6:3-A §16 disposition explicitly in the certification
   plan: registry-mode absence should be certified as a dark-path
   surface, not left implicit.
4. Carry the OBS-6:3-C positive-resolution rule forward as a durable
   behavioural-contract note for any future surface that consumes B-6
   at use.
5. Preserve the read-only doctrine in any certification tooling: the
   query surface persists nothing; certification evidence must never
   gain a mutation path through tooling convenience.

End of D-8.
