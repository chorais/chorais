# P3-D8 — Gap Closure Realisation Report

> Commission: AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-REALISATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-REALISATION-01-DISPOSITION-01)

## 1. Question of record

What operator-surface gaps were identified by P3-D1..D5, what was closed under this commission, and what is routed onward?

## 2. Closures realised by this commission

Two new SDK surface files were realised in the implementation repository (`lattice`), together with their CLI-parity acceptance suites. Both files are strictly read-plane; no listener, endpoint, transport, trust seam or governance behaviour was created (P3T-9, P3T-10 hold by construction).

### 2.1 `sdk/synaptic.go` — Synaptic SDK read-plane closure (P3-4, P3-6)

- SDK-declared pure-data mirrors (AC-SDK-R7: no internal type in any exported signature): `Locator`, `Designation`, `Reference`, `Relationship` (all sixteen FA-RELATIONSHIP contract fields, provenance/authority/behaviour/metadata preserved field-for-field), `RelationshipTraceStep`, `RelationshipTraceResult`.
- Session operations closing the three parity gaps: `RelationshipContradictions(withImpact)` (contradiction entities + impact assessment keyed by entity identity, mirroring `synaptic contradictions [-impact]` exactly), `RelationshipExplain(id)` (full provenance/lineage explanation, WSG-SYNP6), `RelationshipTrace(id)` (promotion chain reconstruction with explicit missing-link disclosure, A1 AC-11).
- The governed write plane (`synaptic relate`) remains CLI stewardship surface only — stated in the file header of record.
- Acceptance suite `sdk/synaptic_test.go`: three CLI-parity tests including the certified contradiction recipe (trusted `Causes` auto-accept → trusted `Does-Not-Cause` escalation → single Logical contradiction entity of record) and dark cases on both surfaces.

### 2.2 `sdk/pathfinder.go` — Pathfinder SDK read-plane closure (P3-2, P3-6)

- SDK-declared pure-data mirrors: `Collection`, `CollectionMember`, `CollectionSummary`, `TraversalRequest`, `TraversalHop`, `DiscardedHop`, `TraversalOutcome` (hops, discards, denials, uncharted, termination posture all disclosed), `ExploreRequest`, `ExploreOutcome` (depth defaulting disclosed), `SurveyedRelationship`, `RelationshipGroup`, `RelationshipSurvey` (shown/total delta disclosure), `DiscoveryRecord`, `ExplainSession`.
- Read-only `Pathfinder` facade: `Session.Pathfinder()` hosting the visibility session of record; operations `Collections()`, `Traverse()`, `Explore()`, `SurveyRelationships()`, `Explain()` — each wrapping the identical internal functions the command surface wraps.
- Discovery doctrine preserved in the file header and behaviour of record: Discovery Influence remains NOT ESTABLISHED; nothing searches, expands, recommends, infers or discovers.
- Acceptance suite `sdk/pathfinder_test.go`: five CLI-parity tests (one per closed surface) with dark cases (unknown start/session, undeclared depth, outside-vocabulary filter) asserted on both surfaces.

### 2.3 Resulting state

- `go build ./...` clean; the full `go test ./sdk/` suite passes (52/52 test cases, see P3-D9).
- Every parity closure is verified against the real built binaries (`cmd/lattice`), never assumed (AT-1).

## 3. Gaps assessed and found absent

RegistryHub (P3-1): all named operator surfaces exist on both surfaces of record. No closure required.

## 4. Gaps assessed and accepted as disclosed asymmetries (not closures)

| Asymmetry | Disposition | Grounds |
|---|---|---|
| RegistryHub governed write (create/update/remove) SDK mirror | CLI-only, doctrinal | SP-3 governed write plane; SDK-C2 governance gate |
| Synaptic relate SDK mirror | CLI-only, doctrinal | Governed write plane; SDK-C2; AC-SDK-R7 |
| Lifecycle stewardship verbs (assertion/perspective/lens/engram) SDK mirror | CLI-only, doctrinal | Lifecycle transitions are governance acts (ADR-0121 D-9) |
| Pathfinder discovery execution SDK mirror | CLI-only, doctrinal | Materialisation act producing FD-DISCOVERY-RESULT-RECORDS; SDK consumes via Explain |
| Pathfinder differential harness SDK mirror | CLI-only, justified | Operator-operated comparator instrument, not a read-plane capability |

## 5. Recommendations routed to the Authority

The following candidate future surfaces were identified but **not** created (repo doctrine refuses un-commissioned surfaces). They are routed for Authority determination:

1. **Synthesis formation-act SDK mirror** (Run/Compare/Explain/Refresh): recommended for a future commission sequenced consistently with SCD-PD-7 (post-WS-S, post-trust fabric, pre-service realisation). Grounds: FD-1..FD-4 of the SCD disposition — formation acts are not yet wire-stabilised; premature fixation is the greater risk.
2. **Standalone tension SDK surface** (assessment-verb mirror beyond the existing executor dispatch path): recommended to remain deferred until the Understanding Tension Derivation Surface backlog item is addressed. Grounds: P3-5 advisory-only doctrine — an invocable programmatic tension act risks constituting a new decision pathway (P3T-7).

Neither recommendation blocks P3 acceptance: both asymmetries are disclosed and doctrine-grounded (P3T-5 satisfied by documentation + justification).

## 6. Determination

**Gap closure realisation: COMPLETE.** Eight parity gaps closed with acceptance evidence; four asymmetries disclosed as doctrinal; two recommendations routed to the Authority.
