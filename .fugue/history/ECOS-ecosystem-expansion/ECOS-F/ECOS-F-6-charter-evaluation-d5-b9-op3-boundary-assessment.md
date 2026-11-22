# ECOS-F:6:C-01 Charter Evaluation — D-5
# B-9 / OP-3 Boundary Assessment (CE-5) — Condition C-3

## Status

Inter-tranche evaluation deliverable, produced under the ECOS-F:6:C-01
Charter Evaluation commission. Read-only evaluation producing an
explicit authority **recommendation**; the Authority disposes at the
ECOS-F:6:C-01 Acceptance Determination and/or ECOS-F:6 Charter
Approval Determination. No self-disposition occurs. Evidence-backed
only.

---

## Condition C-3

The readiness review (D-8, condition C-3) required "an authority
decision at charter evaluation — scoped enumeration within the
ECOS-F:6 mandate, an explicit dependency re-route, or an ECOS-F:11
activation/sequencing decision."

## The Dependency, As Recorded

```text
P-01 D-2 dependency table:
  C-17 Query  depends on  C-16 Discovery  +  C-09 (enumeration OP-3)

P-01 D-1 capability inventory (C-09):
  "Enumeration/Query (OP-3) / Indexing (OP-4) / Pagination (OP-5)"
  → [ABSENT]

P-01 D-4 remaining work:
  O-1  Extended repository surfaces: update, delete, enumeration/
       query, indexing, pagination — OP-1..OP-5 — Gate: None
       (un-paused)
  O-11 routed per D-5 to ECOS-F:11 (Advanced Repository
       Capabilities, NOT OPENED; parallel option after T1, AM-3)

P-01 D-6 roadmap:
  P (ECOS-F:11) — M-11 "the repository is manageable" — OP-1..OP-5
  certified; SD-1 restart chain re-run per SD-1 on every
  store-semantics change.
```

B-9 (query) carries a recorded dependency on an ABSENT capability
(OP-3 enumeration) whose full family is routed to ECOS-F:11. No
recorded artefact draws the boundary between them.

## Options Considered

| Option | Description | Assessment |
|---|---|---|
| A — Whole OP-3 within ECOS-F:6 | Absorb the full enumeration capability as recorded in outstanding-persistence §2 | REJECTED: OP-3 sits in the OP-1..OP-5 extended-repository-surfaces family that D-5/D-6 route to ECOS-F:11; absorbing it silently absorbs ECOS-F:11 scope and re-sequences a recorded parallel option (AM-3) without authority |
| B — No enumeration; re-route query | Declare B-9 blocked on ECOS-F:11 and defer query entirely | REJECTED: M-4 requires queryable; deferral would break the ratified M-4 position without an authority sequencing act; ECOS-F:11 is NOT OPENED and its opening is the Authority's alone |
| C — Scoped read-path enumeration | ECOS-F:6 delivers the **minimal read-path enumeration surface required for query evaluation over realised records**; OP-1 (update), OP-2 (delete), OP-4 (indexing), OP-5 (pagination) explicitly remain ECOS-F:11 (O-1) work | **RECOMMENDED** |

## Recommendation (Option C)

```text
IN SCOPE (bounded):
  - A scoped read-path enumeration surface: the minimal, deterministic,
    ordered read capability over realised persisted records that query
    evaluation (B-9) requires to execute. Read-only; no mutation
    semantics; canonical ordering satisfied within query evaluation
    (deterministic ordering), not via store indexing.

EXPLICITLY EXCLUDED (routed — ECOS-F:11, O-1, NOT OPENED):
  - OP-1 (update), OP-2 (delete), OP-4 (indexing), OP-5 (pagination)
    and any generalisation of the enumeration surface beyond the
    query-evaluation requirement.
```

## Rationale

1. **Minimal dependency treatment.** Option C is the smallest
   capability that makes M4-2 executable without re-sequencing the
   roadmap: query must read persisted realised records; reading is
   the only part of the OP-3 family M-4 needs.
2. **No silent scope absorption.** OP-1/OP-2/OP-4/OP-5 remain
   explicitly ECOS-F:11 work; ECOS-F:11's recorded position (parallel
   option after T1, AM-3) and NOT-OPENED status are untouched.
3. **SD-1 consequence, owned.** Adding any store read semantics is a
   store-semantics change: the redraft binds SD-1 restart-chain
   re-execution as mandatory at CP-3 (CP3-C6) whenever the scoped
   enumeration touches store semantics — never assumed (P-01 D-6 CP-n
   note; ECOS-F:5:5 C-6 precedent).
4. **Read-only preserves B-12.** A read-path surface cannot violate
   the non-mutation boundary; mutation semantics stay wholly with
   ECOS-F:11.

## Authority Action Required

This evaluation recommends; it does not authorise. The Authority
disposes the boundary at the ECOS-F:6:C-01 Acceptance Determination
and/or the ECOS-F:6 Charter Approval Determination. The redraft
implements Option C as the proposed boundary, marked as subject to
Authority disposal. If the Authority instead prefers an ECOS-F:11
activation or a dependency re-route, the redraft's enumeration clause
is the single section to amend.

## CE-5 Output

```text
Condition C-3: DISPOSITION PROPOSED — scoped read-path enumeration
within the ECOS-F:6 mandate; OP-1/OP-2/OP-4/OP-5 explicitly excluded
to ECOS-F:11.
Matrix status updated in D-7 (DISPOSITION PROPOSED — authority
confirmation at Charter Approval Determination).
```

## End Of D-5
