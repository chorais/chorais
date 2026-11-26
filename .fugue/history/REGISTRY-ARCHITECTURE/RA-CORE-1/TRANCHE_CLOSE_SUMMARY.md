# RA-CORE:1 — Registry Core — Executive Close Summary

> Informational and non-authoritative (FM-M1). The authoritative records
> remain: Session Log, DECOR, Closure Record, Ratification Record,
> Reconciliation Report, Authority Determinations. Where this summary
> differs from a record, the record governs.
> Date: 2026-11-25 · Programme: REGISTRY-ARCHITECTURE

## What Was Intended

Recover, extract, formalise, and specify the irreducible registry model
currently embodied within Chorais and related architecture records —
answering "What is a Registry?" independently of Python, Go, Lattice, and
RegistryHub implementation details, and establishing the architectural
foundation for the remainder of REGISTRY-ARCHITECTURE
(RA-1-COMMISSION-01 §1–§2).

## What Was Delivered

Four ratified authoritative specifications (all ACCEPTED by recorded
authority acts):

- `registry-core-v1.md` — the Registry as a semantic surface (C-1..C-6),
  independent of implementation, language, storage, runtime
- `registry-object-v1.md` — the Registry Object contract with Required /
  Optional / Implementation property separation
- `registry-identity-v1.md` — identity-first model; `namespace/name@version`
  canonical form; Identity/Locator/Discovery layering; lineage-only
  continuity
- `registry-architecture-corpus-review-v1.md` — Authoritative Input Set v1:
  recovered decisions RD-1..RD-11, tensions, and gaps from the historical
  architecture corpus

Plus the tranche review (`RA-CORE-1-REVIEW.md` — AC-1..AC-7 all SATISFIED)
and the full closure evidence package (reconciliation, ratification record,
capability assessment, preserved state, closure record, successor inputs,
draft successor charter).

## Key Decisions

- **AD-WS1-CORPUS-REVIEW-01** — corpus review accepted; CC-1 SATISFIED;
  T-12 resolved via ownership separation; T-1/G-13 routed to FCQR /
  GOV-DEBT-1; WS-2 directed.
- **AD-WS2-REGISTRY-CORE-01** — D-1..D-3 accepted; Q-1..Q-7 SATISFIED, Q-8
  PARTIALLY SATISFIED by designed reservation (federation → RA-FED:5);
  WF-6/WF-7/WF-8 adopted as governing principles (semantic surface; identity
  before persistence before discovery; Authority/Evidence/Lineage CORE);
  all `[F]` clauses accepted under presumption.
- **AD-RA-CORE-1-REVIEW-01** — tranche COMPLETE; closure approved; AC-1..7
  SATISFIED; OC-1..OC-10 NON-BLOCKING; durable findings AF-1..AF-4
  recorded; RA-TAX:2 READY TO CHARTER.

## What Changed

The Registry was elevated from a reference implementation (RegistryHub) to
an architectural model: it can now be specified, discussed, and implemented
against without reference to Python, Go, Lattice, or RegistryHub internals
(success condition met — RF-4). The programme moved from Recovery to
Specification; historical recovery is capped at one pass (R-7 — Recover
Once, Reuse Many Times). Successor charter provenance improved from TIER-2
to TIER-1. Governance state: RA-CORE:1 CLOSED; programme INTER-TRANCHE.

## Residual Work

Within programme scope (by tranche design): 8 of 12 CC-2 artefacts remain —
taxonomy/family/type (RA-TAX:2), relationships (RA-REL:3), APIs (RA-API:4),
federation/convergence/compliance (RA-FED:5). CC-3 (Logical Registry
Surface) is FOUNDATION ESTABLISHED, not yet satisfied. Open space carried
with destinations: T-7/T-10, G-7/G-8/G-10, T-8, T-4, ED-30, identity
retirement and issuance. Outside programme scope: T-1/G-13/T-13 (FCQR /
GOV-DEBT-1), OC-9 (B7 promotion — separate approval-gated governance step
if the Authority directs it), OC-10 (citation spot-checks if load-bearing).

## Ownership Transfers

None transferred out of the programme beyond the recorded routings: FCQR
governance debt remains with FCQR / GOV-DEBT-1 (R-4 — FCQR concerns are not
inherited debt); distributed-runtime activation authority remains with FCQR
and successor authorities (T-12 ownership separation). Taxonomy items route
to RA-TAX:2; API items to RA-API:4; federation items to RA-FED:5.

## Successor Inputs

`SUCCESSOR_INPUTS.md` and `SUCCESSOR_TRANCHE_CHARTER.md` (Status: DRAFT ·
Authority: NOT APPROVED) propose **RA-TAX:2 — Registry Taxonomy**:
families, types, and allocation rules (CC-6), consuming T-7/T-10, G-7,
G-8, G-10 and the Implementation-class vocabularies, under ACX-2 (families
first-class; Type not assumed highest) and RD-8 (families keep meaning and
authority local). Entry precondition EP-5 (Authority commission) is UNMET
until RA-TAX-2-COMMISSION-01 is issued.

## Executive Summary

RA-CORE:1 defined The Registry, not A Registry: in a single-day lifecycle
under five sequential authority acts, the tranche recovered the registry
architecture decisions scattered across the historical corpus, separated
the architectural from the implementation and the accidental, and ratified
four implementation-neutral specifications that now anchor the programme.
Reconciliation found no gap between declared and recorded work (12
RECORDED, 15 items routed with destinations, none unresolved), capability
truth is Demonstrated (specifications accepted; nothing operational by
design), and closure executed on authority already recorded. The programme
now sits at INTER-TRANCHE with a draft RA-TAX:2 charter awaiting the
Authority's commission — the next step toward One Logical Registry Surface
across many implementations and many nodes.

---

```text
END OF EXECUTIVE CLOSE SUMMARY

TRANCHE_CLOSE_SUMMARY.md — fugue-tranche-closure v1.1 Phase 14 (FM-M1)
Protected on closure
```
