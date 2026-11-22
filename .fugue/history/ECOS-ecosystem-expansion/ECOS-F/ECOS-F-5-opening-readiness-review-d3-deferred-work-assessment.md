# ECOS-F:5 Opening Readiness Review — D-3
# Deferred Work Assessment (OR-3)

## Status

Inter-tranche review deliverable, produced under the ECOS-F:5 Opening
Readiness Review commission. Read-only. Assesses all deferred items
inherited from ECOS-F:4, with focus on the semantic-enforcement family
named by the commission.

---

## Semantic Enforcement Items

| Item | Origin | Belongs in ECOS-F:5? | Affects F:4 closure? | Requires charter treatment? |
|---|---|---|---|---|
| OBS-4:3-C — Sequence-of-ClosedEnumValue element-membership enforcement | ECOS-F:4:3 acceptance act (CARRIED FORWARD TO ECOS-F:5); re-routed at 4:4 (OBS-4:4-C); re-affirmed at V-01 §4 | **YES** — runtime semantic-invariant execution is the F:5 mandate (roadmap: Behaviour & Invariants; M-3 Semantics executable; F:4 charter exclusion: "runtime semantic-invariant evaluation (ECOS-F:5; WBS gate G-7; ADR-0140 D-5)") | NO — V-01 D-8 §4: "the deferred items do not weaken any ECOS-F:4 acceptance boundary"; closure act finding C-5 reconciled it without blocker severity | **YES** — must appear as commissioned scope in the F:5 charter, not as ambient expectation |
| OBS-4:4-C — same item re-disclosed at FD/FE cohort | ECOS-F:4:4 acceptance act | YES (same item) | NO | YES (same treatment) |
| TemporalInstant bare-shape enforcement | ECOS-F:4:1 (routed to ECOS-F:5); re-affirmed at V-01 §4 | YES | NO | YES |
| OBS-V-01-D — ghost-identifier admission boundary | ECOS-F:4:V-01 (layer-1 admits references to non-existent identifiers; schema validation is not governance resolution; designed boundary per ADR-0140 D-5) | YES — as **awareness**: F:5's semantic layer is the natural owner of governance resolution; F:5 must consciously decide whether resolution behaviour changes the admission boundary. It does not oblige changing layer-1 | NO — explicitly assessed non-blocking; recorded disposition accepted | YES — as a design-decision input the F:5 charter/evaluation must acknowledge |

## Other Inherited Deferred Items

| Item | Destination | Assessment |
|---|---|---|
| X-12 Estate Policy Pack | ECOS-F:5 (OG-4, charter-approval act) | Active obligation on this opening review — see D-2 SI-5 and condition C-3 in D-7 |
| Extended repository surfaces | Pause-gated (TA-01 D-7; ADR-0137; IA-01) | NOT F:5 work unless a pause is lifted by its own authority act; F:5 charter must not presume lifts |
| Identity issuance | Successor issuance-authority work | Not named for F:5 by any recorded act; remains unassigned |
| Lattice platform binary | First runtime-capability tranche (ECOS-F:3:7 D-8) | Roadmap position ECOS-F:10 Platform Surfaces; not F:5 |

---

## OR-3 Determinations

1. **The semantic-enforcement family belongs in ECOS-F:5.** All four
   items were routed to F:5 by accepted authority acts, twice in one
   case, and independently re-affirmed by the V-01 review. No
   recorded evidence places them elsewhere.
2. **None affects ECOS-F:4 closure.** ECOS-F:4's Non-Runtime boundary
   made their absence correct rather than deficient; V-01 confirmed
   the deferrals do not weaken any acceptance boundary.
3. **All require charter treatment.** Because they are routed
   obligations with named destinations, an ECOS-F:5 charter that
   omitted them would contradict the accepted record. They must
   appear as explicit commissioned scope (enforcement items) or
   explicit design-decision inputs (OBS-V-01-D). This becomes
   condition C-2 in D-7.

## End Of D-3
