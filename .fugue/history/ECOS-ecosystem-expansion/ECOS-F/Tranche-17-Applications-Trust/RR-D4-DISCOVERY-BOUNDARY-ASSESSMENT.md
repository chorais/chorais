# RR-D4 — Discovery Boundary Assessment

> Commission: AUTHORITY-ECOS-F-17-WS-G-REGISTRY-RESOLVE-IMPLEMENTATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-REGISTRY-RESOLVE-IMPLEMENTATION-01-DISPOSITION-01)

## 1. Question of record

RR-6 requires the implementation to demonstrate **Resolution ≠ Discovery**, preserving the accepted programme determination `Discovery Influence: NOT ESTABLISHED` (CF-PFR-2-DISPOSITION-01). Resolve shall Locate, Identify and Return; it shall not Search, Expand, Recommend, Infer or Discover.

## 2. Structural separation

| Axis | Resolve | Discovery (Pathfinder) |
|---|---|---|
| Operation | identifier classification over register truth | goal-ranked candidate generation over declared scope |
| Ordering | canonical listing order only | goal-token relevance ranking |
| Candidate set | the identifier's match set (0/1/N) | ranked candidates across the scope surface |
| Ambiguity | AMBIGUOUS verdict, no silent winner | candidates coexist by design |
| Absence | definitive NOT_FOUND verdict | ranked set over scope (goal absence is not refusal) |
| Writes | none (read plane, SP-2) | discovery record `FD-DISCOVERY-RESULT-RECORDS/…` persisted |
| Governance | none consulted | per-class authority consultation + B-7 visibility evaluation |
| Scope | declared register classes (RM-2) | realised discovery scope of record |

No resolve path invokes Pathfinder machinery, consults governance, or writes a discovery record. The separation is structural (different code paths, different output verbs) and behaviourally proven below.

## 3. Behavioural proof — RRV-7 legs (rrv7-01..08)

### 3.1 Distinct semantics on identical input (flat estate)

- **rrv7-01 (discovery, goal `rr-active-001`)**: ranked 3 candidates by goal relevance, persisted discovery record `FD-DISCOVERY-RESULT-RECORDS/rr-disc-001`, ordering digest `c08841b6…`, narrowing chain disclosed, exit 0.
- **rrv7-02 (resolve, `rr-active-001`)**: single FOUND verdict with posture and lineage, zero writes, exit 0.

Same estate, same identifier — **distinct semantics, distinct outputs**: 3 ranked candidates + a persisted discovery record vs one definitive posture.

### 3.2 Scope boundary (rrv7-03 / rrv7-04) — structural finding

Goal/identifier `rr-shared-001`, estate holding `rr-shared-001` in **both** FA-ASSERTION and FA-PERSPECTIVE:

- Discovery's realised scope of record is `FA-ASSERTION, FA-COLLECTION, FA-ENGRAM, FA-RELATIONSHIP` — **FA-PERSPECTIVE is excluded**. Discovery therefore ranks **1** candidate (the FA-ASSERTION record).
- Resolve classifies over declared register classes and discloses **2** competing targets → **AMBIGUOUS** (rrv7-04), refusing a silent winner.

This is a genuine semantic boundary, not a defect: resolve discloses register truth across declared classes; discovery operates within its declared realised scope. A consumer that trusted discovery's ranked set as authoritative resolution would silently lose the FA-PERSPECTIVE ambiguity — precisely the failure resolve exists to prevent.

### 3.3 Absent target (rrv7-05 / rrv7-06)

- Discovery with goal `rr-no-such-001`: empty ranked contribution, ranked set still returned over scope, no verdict, exit 0 — goal absence is a discovery input, not a refusal.
- Resolve `rr-no-such-001`: definitive `NOT_FOUND`, exit 1 — a determinate classification outcome.

### 3.4 Chain estate (rrv7-07 / rrv7-08) — structural finding

Goal/identifier `FA-ASSERTION/asrt-rep-succ-001` (a superseded interior revision over the rep chain):

- **Discovery fail-closed**: `designated candidate assertion://asrt-rep-base-001 failed resolution: resolution did not deliver content (estate inconsistency; fail closed)` — exit 1. Discovery's reference-resolution stage demands content for every designated candidate; an interior chain revision cannot deliver content as current truth, so discovery treats the estate as inconsistent and fails closed.
- **Resolve succeeds** (rrv7-08): FOUND with retired-chain posture (`state: RETIRED`, `retired by: FA-ASSERTION/asrt-rep-tomb-001`, two-element spine) — resolution delivers current-truth posture over chain revisions by design.

This is the second genuine boundary: discovery demands deliverable content per candidate; resolve discloses posture including supersession. The discovery fail-closed behaviour is correct under its own doctrine (it must not serve interior revisions as content); resolve's posture disclosure is correct under RR-3. Neither behaviour is a defect of the other.

## 4. Determination

```text
Resolution ≠ Discovery — demonstrated structurally and behaviourally.
Discovery Influence: NOT ESTABLISHED — preserved, and now sharpened:
  resolve contributes nothing to discovery candidate generation, ranking,
  or records; the two capabilities disagree productively at the scope and
  chain boundaries, which is incompatible with any shared causal path.
```

No resolve leg wrote any record (RRV-6); no discovery leg was influenced by resolve machinery.

## 5. Traceability

```text
Finding:      Discovery scope excludes FA-PERSPECTIVE; resolve discloses the cross-class ambiguity resolve finds.
Evidence:     rrv7-03 (1 ranked candidate) vs rrv7-04 (AMBIGUOUS, 2 candidates).
Determination: Genuine semantic boundary between declared register truth and realised discovery scope.
Implication:  Consumers must resolve, not discover, for authoritative targets — and ambiguity survives neither scope truncation nor ranking.

Finding:      Discovery fail-closes on interior chain candidates; resolve delivers posture.
Evidence:     rrv7-07 (exit 1, "resolution did not deliver content") vs rrv7-08 (FOUND, retired posture).
Determination: Boundary preserved without defect attribution in either direction.
Implication:  Chain-aware consumption goes through resolve; discovery's fail-closed discipline is unaffected.
```
