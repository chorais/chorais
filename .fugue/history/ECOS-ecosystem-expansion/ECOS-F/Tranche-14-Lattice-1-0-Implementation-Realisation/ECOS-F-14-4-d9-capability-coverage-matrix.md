# ECOS-F-14-4-d9 — Capability Coverage Matrix (F14-D4-D9)

> Work unit: **ECOS-F:14:4**. Deliverable F14-D4-D9.
> Status: REVIEW-READY — INEFFECTIVE UNTIL AUTHORITY-ECOS-F-14-4-REVIEW-01.
> Basis: scenario transcripts (SM-14-D-1..7), corroborating gates, and the
> four reconciliation matrices (F14-D4-D1..D4).

## 1. Domain coverage

| Domain | Capability | Coverage | Evidence |
|---|---|---|---|
| Records | Assertion create/show/query/update/retire/verify/export/import | FULL | SM-14-D-1/D-5; F:14-3 gates |
| Records | Perspective/lens/engram create/show/query/verify | FULL (storage plane) | SM-14-D-2/D-3/D-4 |
| Records | Perspective/lens/engram content read-back | **NONE** — VG-2 fail-closed withholding | SM-14-D-2/D-3/D-4 |
| Records | Perspective/lens/engram update | NONE — UPS-9 typed refusal | SM-14-D-5 |
| Registry | 10 registry operations + families view | FULL | SM-14-D-1/D-7; WS-14-A review |
| Addressing | Canonical addresses, resolve, lookup, trace, verify, explain, inspect | FULL | SM-14-D-1/D-4/D-6/D-7 |
| Topology | Lattice/family/sub-lattice/boundary derivation, validation | FULL | doctor/validate transcripts; WS-14-B review |
| Discovery | DM-1 six-stage chain, persisted records, digests | FULL (within ratified scope set) | SM-14-D-2/D-6 |
| Discovery | Scope breadth (FA-PERSPECTIVE/FA-LENS in scope) | NONE — outside ratified scope set, content-free denial | SM-14-D-3 |
| Discovery | Progressive refinement, "Everything" scope (DM-6) | ABSENT | Corpus G-3 |
| Interpretive | Perspective-influenced discovery | ABSENT — identical digest | SM-14-D-2 |
| Interpretive | Lens execution | ABSENT — no lens input surface | SM-14-D-3 |
| Interpretive | Understanding→engram production | ABSENT — placeholder UE ref | SM-14-D-4 |
| Maturity | Engram maturity/stimulus growth | ABSENT — classes declared, machinery dormant | IA-06; FID-1 rows |
| Evolution | Assertion successor chains | FULL | SM-14-D-5 |
| Evolution | Re-evaluation loop | ABSENT — `re_evaluation_executed: false` | IA-09 |
| Identity | Record-path attribution | ABSENT — anonymous mutation | PSU-004 (F14-D4-D3) |
| Identity | Operator identity/principals | ABSENT | F14-D4-D6 |
| Access | Classification-driven visibility (B-7/VG-2) | FULL | SM-14-D-7 |
| Access | Roles/permissions | ABSENT | F14-D4-D6 |
| Admin auth | AUTH-1..9 on 14 admin actions | FULL (admin plane only) | F14-D4-D6 |
| Integration | Programmatic client / service surface | ABSENT — CLI-only boundary | F14-D4-D5 |
| Boundary | Single-estate posture, machine-verified absence | FULL | AB-1..AB-7 PASS |
| Boundary | Mesh machinery (reserved) | ABSENT BY DISPOSITION — reservation gate operational | SM-14-D-7; ADR-0149/ADR-0150 |
| Trust | At-use evaluation, no carriage | FULL | FID-4 PASS; demonstrator TRUST line |
| Fidelity | C-12 contract checks | FULL (claim classes); claim classes empty in scenario estate | corroborating gates |
| Concurrency | Transactions / optimistic concurrency | DECLARED FALSE — deferred by design | `capabilities` output; OP-7/OP-14 |

## 2. Coverage profile

- **Fully covered:** records (assertion plane), registry, addressing,
  topology, discovery-within-scope, assertion evolution, classification
  access control, admin authentication, trust, single-estate boundary
  discipline.
- **Partial:** perspective/lens/engram (storage + verification without
  content read-back or evolution), discovery scope breadth, Chorais
  integration (CLI boundary only), knowledge evolution (assertion class
  only).
- **Absent:** interpretive execution (perspective influence, lens engine),
  understanding→engram production, maturity/stimulus machinery,
  re-evaluation loop, record-path identity/attribution, roles/permissions,
  programmatic integration surface, cross-estate machinery (dispositioned).

## 3. Notable asymmetry (recorded for the Authority)

The estate is **strong on the substrate and weak on the interpreter**: every
infrastructure capability is operational with typed, fail-closed discipline,
while the entire understanding layer — the programme's stated differentiator
— exists only as stored, addressable, content-withheld records. This
asymmetry, not any defect, is the dominant finding of F:14:4.
