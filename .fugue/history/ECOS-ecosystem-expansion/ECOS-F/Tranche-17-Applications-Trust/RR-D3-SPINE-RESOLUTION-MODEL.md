# RR-D3 — Spine Resolution Model

> Commission: AUTHORITY-ECOS-F-17-WS-G-REGISTRY-RESOLVE-IMPLEMENTATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-REGISTRY-RESOLVE-IMPLEMENTATION-01-DISPOSITION-01)

## 1. SpineOf (RR-2)

`SpineOf(ref)` is realised additively in `internal/repository/chains.go` as the canonical resolution path for supersession identity:

```text
SpineOf(ref) → ([]store.RecordRef root→tip spine, ChainState, error)
```

Behaviour:

- absent reference → typed ET-2 refusal
- tombstone reference → single-element spine (the tombstone itself), state `RETIRED`
- otherwise → deterministic root→tip walk over the chain graph: resolve the chain root, then follow the unique successor edge from root until a tip carries no successors

The walk is deterministic: chains carry a single successor per revision by registry invariant, so the spine is a linear sequence with no branching, no ordering variance and no clock dependence.

## 2. Lineage disclosure in Resolve

Every FOUND result carries `Lineage` from `SpineOf`, rendered root→tip with root/tip roles:

```text
REGISTRY: RESOLVE FA-ASSERTION/asrt-rep-base-001 — FOUND (register revision 18)
  state: ACTIVE
  current: FA-ASSERTION/asrt-rep-succ-001
  superseded: true (resolved reference is an interior revision)
  lineage[0]: FA-ASSERTION/asrt-rep-base-001 (root)
  lineage[1]: FA-ASSERTION/asrt-rep-succ-001 (tip)
  document: 858 bytes
```

(rrv4-01, estate-superseded.) The resolved interior reference discloses: the authoritative current target (`current`), that the resolved reference is superseded, the full spine, and the tip document under the current-truth rule.

## 3. Revision-disclosed resolution (RR-3)

The three RR-3 cases and their disclosures:

| Case | Disclosure |
|---|---|
| Superseded definition | `Superseded: true` + `Current` (tip) + full spine; tip document served, not the stale interior document (rrv4-01) |
| Retired definition | `State: RETIRED` + `RetiredBy` tombstone + spine; no document served for the retired chain (rrv1-04, rrv4-02) |
| Resolved tombstone | `State: RETIRED` + `TombstoneFor` naming the retired root; the tombstone's own record is served as current truth of the retirement act (rrv1-03) |
| Derived definition | `DerivedFrom` typed references extracted from the served document (rrv4-03: `derived from: FA-ASSERTION/asrt-evidence-000`) |

**Deprecated**: the registry lifecycle declares no separate deprecated state; superseded-interior and retired are the terminal postures, both fully disclosed above. Resolution discloses posture; it never serves stale content as current truth.

## 4. DerivedFrom lineage — disclosure-only extraction

`derivedLineageOf` extracts the `Derived From` references of the served document via a shape-only envelope structure:

- **Disclosure-only**: it never asserts conformance of the reference set — conformance remains the generated validator's exclusive authority (ADR-0140 D-5)
- **Fail closed**: an unparseable document, or a lineage reference that is not a typed reference over an L1 identity (INV-9-L6: no persisted locator), refuses typed ET-1 — lineage cannot be honestly disclosed from an unparseable shape
- An absent lineage surface yields an empty set, never a conclusive nil-shape

## 5. Revision disclosure on every verdict

`RegisterRevision` is carried on every `ResolveResult` regardless of verdict (SP-4/RM-1). Every CLI banner discloses it:

```text
REGISTRY: RESOLVE <id> — <VERDICT> (register revision 18)
```

Evidence: rrv1-01 through rrv4-03, rrv7-02/04/06/08 — all banners carry `register revision 18`, matching the estates' governing register revision.

## 6. Deterministic identity of the spine

The spine is a pure function of register state: chain membership and successor edges are register truth; the walk order is forced by the single-successor invariant. `TestResolveDeterministicAcrossExecutions` and the replay battery (RRV-5) confirm identical lineage across executions and across estate copies.

## 7. Traceability

```text
Finding:      SpineOf is a linear root→tip walk forced by the single-successor invariant.
Evidence:     internal/repository/chains.go SpineOf; rrv4-01 two-element spine.
Determination: Spine resolution is deterministic without ordering rules beyond chain truth.
Implication:  RR-7 replay equivalence holds for lineage disclosure.

Finding:      Interior reference resolves to tip document with superseded posture.
Evidence:     rrv4-01 (active chain) and rrv4-02 (retired chain), both over the same base-001.
Determination: Current-truth posture preserved across both chain terminal states.
Implication:  Consumers never receive stale content presented as current truth.
```
