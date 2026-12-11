# WSG-PF3 — Traversal & Topology Analysis

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-02 (§8 knowledge topology questions PF-1..PF-5, §10 WSG-PF3) · ADDENDUM-02 (§8 failure semantics, §9 no-result) · ADDENDUM-03 (§7 error contract PF-E100..109, §8 no-result contract) · ADDENDUM-04 (§2 execution plan)
> Workstream: T17-W1 WS-G · Date: 2026-12-10 · Status: EXECUTED — COMPLETE · AWAITING AUTHORITY DISPOSITION
> Evidence discipline: **Fact** = verified in code / executed command / programme record; **Inference** = derived; **Assumption** = unverified posture. Overall confidence: HIGH (~88%). All quoted CLI outputs below were executed this session against a throwaway filesystem estate (`/tmp/pf-exercise`); no repository file was modified.

## 1. PF-1 — What constitutes a discovery path? (REALISED)

A discovery path is the **DM-1 discovery chain**: six fixed stages with a checked monotonic-narrowing
property — `enumerated ≥ governed ≥ collected ≥ discovered ≥ designated ≥ resolved`
(`internal/addressing/chain.go`).

**Fact (exercised this session):** `lattice discover -provider filesystem -location estate -class FA-ASSERTION`
on an empty estate renders the full path and completes:

```
DISCOVERY CHAIN — request discover-20261210T231859.520496000
  scope: FA-ASSERTION
  STAGE GOVERNANCE-FILTER — in 0, out 0 — authority consultation per scope class plus pre-discovery B-7 visibility evaluation
    authority consulted: class FA-ASSERTION (mode class, revision 18, regime RG-1)
  STAGE COLLECTION-FILTER — in 0, out 0 — declared class subset narrowing the governed candidate set (DM-8 accelerator)
  STAGE DISCOVERY — in 0, out 0 — delegation to the real B-8 discovery executor over the effective scope
    discovery record FD-DISCOVERY-RESULT-RECORDS/discover-20261210T231859.520496000
  STAGE RANKED-CANDIDATES — in 0, out 0 — canonical result set (Result References + ordering digest)
  STAGE DESIGNATION-HANDOFF — in 0, out 0 — candidate provenance rendered into designated canonical object addresses
  STAGE REFERENCE-RESOLUTION — in 0, out 0 — designated addresses resolved (authority, lookup, revalidation, B-7)
  NARROWING: enumerated 0 > governed 0 > collected 0 > discovered 0 > designated 0 > resolved 0 (monotonic true)
  DISCOVER: DONE (DM-1 chain executed and its discovery record persisted)
```

Path evidence of record = the persisted discovery record (`FD-DISCOVERY-RESULT-RECORDS/<request>`,
record SHA-256, ordering digest, round-trip verification) plus the rendered chain trace.

## 2. PF-2 — What constitutes a traversal? (PROPOSED — not realised)

**Fact:** no relationship graph walk exists in `cmd/`, `internal/` or `sdk/` (verified absence; the
only graph-like walks are the collection-parent cycle walk and the fidelity integrity walk — neither
is relationship-semantic traversal). Traversal exists today only as lens vocabulary
(`lens-pathfinder` terms; `lens-synaptic`/`lens-relationship` vocabulary listing
`supports, contradicts, corroborates, challenges, derived-from`).

**Traversal model of record (definition):** a traversal is a **depth-bounded walk over
FA-RELATIONSHIP participants**, using the aggregate Incoming/Outgoing Relationship References
(`FA-RELATIONSHIP-AGGREGATE`, contract L1096-1103), where each hop is admissible only if:

1. both participant endpoints resolve and pass the B-7 visibility gate;
2. the relationship's Acceptance State and the traversal's relationship filter admit the hop;
3. the relationship Type participates in traversal per the participation vocabulary (§4);
4. the depth bound has not been reached — exhaustion produces a **valid completed traversal** (a
   dead end, §3), never a silent truncation.

Every hop must be explainable ("why did traversal continue?") and replayable. Traversal writes
nothing; traversal runs are Tier-3 (regenerable) consistent with WSG-D1 row 3.

## 3. PF-3 — What constitutes a dead end?

A dead end is a traversal state in which **no admissible outgoing hop exists within the declared
constraints** (depth exhausted, filter admits nothing, or no participating relationships). A dead
end is a **valid completion** (ADDENDUM-02 §9; ADDENDUM-04 NR-3: "Traversal Completed · No Further
Paths · Explanation") — not a failure. The no-result contract below (§7) carries the same doctrine
and is already exercised on the discovery plane.

## 4. PF-4 — What relationship types participate in traversal?

**Fact:** FA-RELATIONSHIP `Type` is a **VocabularyReference** — not a closed enum in the register
(`internal/contract/gen/latticecontracts_gen.go` L1072-1082). Type vocabularies present in code:

- Understanding-strategy vocabulary: `RelationshipTypes: []string{"Supports", "Contradicts"}`
  (`cmd/lattice/understand.go` L229, `cmd/lrv/main.go` L1159).
- Lens vocabulary (lowercase, vocabulary data only): `supports, contradicts, corroborates,
  challenges, derived-from` (`cmd/lrv/main.go` L1646-1647).
- The ADDENDUM-01 §3 output classes name five classes: Supports · Contradicts · Corroborates ·
  Derives · Challenges.

**Determination of record:** the traversal participation set **must be registry/contract-driven** —
never invented by Pathfinder (ADDENDUM-02 §4; ADDENDUM-03 §9; SDK-C3 Vocabulary Gate heritage).
Because no closed participation enum is ratified in the register, the exact participation vocabulary
is a **realisation requirement of record** (contract/register work), not something this assessment
may assume. Title-case `Corroborates`/`Derives`/`Challenges` do not occur in Go code today (Fact);
alignment between the ADDENDUM-01 output classes and the ratified vocabulary is part of that
requirement.

## 5. PF-5 — How should collections influence traversal?

- **Class-level (REALISED):** the DM-8 accelerator narrows the *scope classes* of the chain — "the
  accelerator narrows, never widens". Exercised refusal when violated:
  `DISCOVER: FAIL (chain): chain: collection filter class GOVERNANCE is outside the requested scope; the accelerator narrows, never widens (DM-8)` (exit 1).
- **Membership-level (PROPOSED):** collection membership is B-4 behaviour (`Manual`, `Rule Derived`,
  `Query Derived`, `Hybrid`; member classes closed to FA-ASSERTION/FA-RELATIONSHIP/FA-ENGRAM per
  ADR-0125). Membership-constrained traversal (walk only members of Collection Y) is proposed and
  gated on traversal realisation; it must fail closed on unknown collections (PF-E100).

## 6. Error contract PF-E100..E109 mapping (ADDENDUM-03 §7)

Silent failure is prohibited — and the runtime's existing discipline already refuses silently in no
case. Mapping of record:

| Code | Meaning | Existing mechanism | Status |
|---|---|---|---|
| PF-E100 Unknown Collection | structured failure | DM-8 narrowing refusal (class-level, exercised); membership-level gated | **REALISED (class-level)** |
| PF-E101 Unknown Relationship | structured failure | no relationship surface yet | PROPOSED |
| PF-E102 Unknown Assertion | structured failure | resolution path: `NOT FOUND` terminal in `Session.Explain` / `NODE: FAIL (show) — node %q does not exist... (DT-6)` | REALISED (resolution plane) |
| PF-E103 Traversal Failure | typed error, context preserved | gated on traversal | PROPOSED |
| PF-E104 Invalid Filter | typed error + filter explanation | **EXERCISED**: `ET-1 query [E-UNKNOWN-FIELD] (NonexistentField): field NonexistentField is outside the IA-04 §18 capability advertisement...` (exit 1); also `Lifecycle=Draft` unadvertised-field refusal | REALISED |
| PF-E105 Invalid Query | typed error + query explanation | **EXERCISED**: `ET-1 discovery-request [E-UNKNOWN-FIELD] (bogus_key): request key bogus_key is outside the closed B-8 request key set (IA-04 query documents belong to B-9, ECOS-F:6:3)` (exit 1) | REALISED |
| PF-E106 Unsupported Query Combination | typed error | closed-key-set refusals generalise; combination-level codes proposed | PARTIAL |
| PF-E107 Scope Violation | typed error + scope explanation | **EXERCISED**: out-of-scope discovery request → content-free denial record persisted, `denial: true` + `denial_reason: request scope contains classes outside the ratified discovery scope set (ECOS-F:6 Scoped Read-Path Enumeration); no content evaluated...` | REALISED |
| PF-E108 Governance Refusal | typed error + governance record | B-7 visibility gate + authority consultation (regime RG-1); content-free denial records | REALISED (discovery plane) |
| PF-E109 Replay Failure | typed error + replay context | replay classification exists at exchange level (`ReplayReference`); discovery-level replay-failure classification proposed | PARTIAL |

**Classification discipline (Fact):** failures classify through the typed store error mechanism —
`store.Error` classes ET-1 (structural, governed refusal, no estate effect) and ET-2 (honest
degradation), sentinels and classifiers `IsET1`/`IsET2`, with CLI banners such as
`LATTICE: FAIL (dispatch discovery)` / `DISCOVER: FAIL (chain)`. Dedicated PF-E10x codes would be a
naming/classification layer over this existing discipline — a realisation detail, not a new
mechanism.

## 7. No-result contract (ADDENDUM-03 §8) — EXERCISED

**Fact (exercised this session, NR-1 zero matches):** in-scope discovery over an empty estate
completes successfully:

```
LATTICE: discovery
kind: discovery
request: pf-nr1-zero
record_ref: FD-DISCOVERY-RESULT-RECORDS/pf-nr1-zero
record_sha256: 399d76c5...
round_trip_verified: true
enumerated: 0 ... results: 0
ordering_digest: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
exit=0
```

Zero results is a valid completion with persisted, digest-verified, replayable evidence — Search
Completed · No Matching Results · Explanation (the outcome is fully deterministic and the empty-set
ordering digest is the SHA-256 of the empty input). **Fact (query plane):** `from: [FA-ASSERTION]`
over the empty estate returns `count: 0`, `results: []`, exit 0. NR-2 (valid collection, no matches)
is exercisable at class level; NR-3 (traversal dead end) is gated on traversal realisation.

## 8. Execution plan requirement (ADDENDUM-04 §2) — REALISED for discovery

**Fact:** the DM-1 `ChainTrace.Render()` already emits the EP-1..EP-4 structure for every chain
request: request context (goal/scope equivalent: scope classes, accelerator), candidate set with
per-stage in/out counts (`STAGE ... — in N, out M`), traversal/filter decisions (governance
admission, DM-8 retention, per-stage authority consultation), and final output (result references,
ordering digest, narrowing invariant). The SDK `DiscoverResult.Rendered` trace is byte-identical.

This satisfies the plan-as-explanation-layer doctrine for the realised discovery plane: the plan is
a view over the executed chain, not a replay replacement — the replayable artefact of record remains
the persisted discovery record + digest. Traversal-level plan views (EP-3 path accepted/rejected/
truncated) are gated on traversal realisation.

**Compatibility note (Fact):** the discovery corpus seeds pin register revision 13 while the
executor pins 18 — a known corpus/executor tension recorded here as an observation for the
determination report (re-derivation event posture), not silently resolved.
