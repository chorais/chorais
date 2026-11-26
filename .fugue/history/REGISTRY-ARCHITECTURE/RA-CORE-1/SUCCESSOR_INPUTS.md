# Successor Inputs — RA-CORE:1

```text
Artefact:     SUCCESSOR_INPUTS.md (fugue-tranche-closure v1.1 Phase 9)
Programme:    REGISTRY-ARCHITECTURE
Origin:       RA-CORE:1 — Registry Core — closure, 2026-11-25
Purpose:      carry forward everything the next tranche must know so that
              successor work does not rediscover recorded information
Consumed by:  SUCCESSOR_TRANCHE_CHARTER.md (DRAFT) and the future
              RA-TAX:2 opening (fugue-tranche-open Tier-1 charter work)
```

---

## 1. Ratified Foundations (must be respected, never re-derived)

| Input | Source (path + locator) | Successor obligation |
|---|---|---|
| Authoritative Input Set v1 — corpus review with RD-1..RD-11, tensions T-1..T-15, gaps G-1..G-15 | `RA-CORE-1/registry-architecture-corpus-review-v1.md` (ACCEPTED — AD-WS1 §3) | Consume as the single authoritative input set; no second historical deep-dive unless materially contradictory evidence emerges (R-7) |
| Registry definition — semantic surface, C-1..C-6 | `RA-CORE-1/registry-core-v1.md` (ACCEPTED — AD-WS2 §3) | Taxonomy classifies a surface already defined; definitions govern over implementation (C-4) |
| Registry Object contract — RP-1..6 / OP-1..6 / Implementation classes | `RA-CORE-1/registry-object-v1.md` §2 (ACCEPTED) | Family/type/category vocabularies are Implementation-class raw material (§2.3/§4), not architecture to be re-derived |
| Identity model — identity-first, `namespace/name@version`, Identity/Locator/Discovery layering | `RA-CORE-1/registry-identity-v1.md` I-1..I-11 (ACCEPTED) | Family and type identifiers must respect the ratified identity model and lineage-only continuity |
| Governing principles — WF-6 (semantic surface), WF-7 (identity before persistence before discovery), WF-8 (Authority/Evidence/Lineage CORE) | AD-WS2 §2; R-8 | Bind all successor tranche work |
| Durable findings AF-1..AF-4 | AD-RA-CORE-1-REVIEW-01 §9 | Standing architectural context |

## 2. Deferred Items Routed to the Successor (reconciliation routing table)

| Item | Source | Destination | Rationale |
|---|---|---|---|
| T-7 / T-10 — category vocabulary and naming divergences | corpus review §6; RA-CORE-1-REVIEW §4.3 | RA-TAX:2 | Vocabulary divergence is precisely taxonomy raw material |
| G-7 — cross-family reference semantics | corpus review §8 | RA-TAX:2 | Family relationship rules are CC-6 scope |
| G-8 — family advertisement class | corpus review §8 | RA-TAX:2 | Determines how families declare membership rules |
| G-10 — family dual sense | corpus review §8 | RA-TAX:2 | Must be resolved to define "family" coherently |
| T-8 — compatibility model interaction | RA-CORE-1-REVIEW §5 OC-5 | RA-TAX:2 / RA-API:4 | Version/compatibility interacts with type taxonomy first, then API contracts |
| CC-2 remainder — 8 of 12 programme artefacts | DECOR Design L77–84 | RA-TAX:2 / RA-REL:3 / RA-API:4 / RA-FED:5 | Programme tranche sequence |

## 3. Authority Expectations Carried Forward

- **CC-6 (Amendment A2):** top-level registry families must be defined,
  justified, related, and ratified; family-allocation rules and
  cross-family relationship rules must exist. This is the successor
  tranche's completion condition.
- **ACX-2 (context, non-authoritative):** families are expected to become
  first-class concepts; the successor must not assume "Type = highest-level
  classification" without analysis.
- **RD-8 (recovered decision):** families keep meaning and authority local
  — the governing recovered decision for family definition.
- **Programme non-goals (charter §8) and RA-P1..RA-P5** continue to bind.
- **FCQR boundary (R-4):** FCQR concerns are not inherited debt.

## 4. Open Space Map for the Successor

From RA-CORE-1-REVIEW §4.3 — the successor's work list is precisely:

- registry-core-v1 C-1/C-3/C-5/C-6 (the surface it classifies; the
  Registry/Register vocabulary it extends)
- registry-object-v1 §2.3/§4 (category vocabularies as Implementation-class
  raw material)
- corpus review RD-8, §6 T-7/T-10, §8 G-7/G-8/G-10
- ACX-2 family-first expectation; CC-6 allocation rules

## 5. Governance State Carried Forward

- Standing pauses B1–B9 in force, none lifted (closure lifts nothing).
- TIER-1 charter provenance now available from this tranche's ratified
  outputs (unlike RA-CORE:1's TIER-2 opening).
- Programme state after closure: INTER-TRANCHE; prior-tranche.md is the
  authoritative inter-tranche reference.
- DECOR seed material for the successor: see SUCCESSOR_TRANCHE_CHARTER.md
  §14 (advisory only).

---

```text
END OF SUCCESSOR INPUTS

SUCCESSOR_INPUTS.md — fugue-tranche-closure v1.1 Phase 9
```
