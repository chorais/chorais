# ECOS-F:5:5 D-8 — Execution Record & Recommendations

Work unit ECOS-F:5:5. Deliverable D-8 per the commission: AC-9..AC-35
consolidation, boundary and design-input disposition, completion
statement review, and evidence-backed recommendations. Status: Submitted
for Authority Disposition Review (no self-acceptance).

## 1. Scope → Deliverable → Acceptance Crosswalk

| Commission scope | Deliverable | Acceptance criteria | Evidence |
|---|---|---|---|
| S-1..S-8 CP-2 C-1..C-8 | D-1 (with D-2..D-5 detail) | AC-1..AC-8 | fresh executions, all COMPLETE |
| S-9 M-3 verification | D-6 | AC-19..AC-24 | M3-1..M3-5 individually ACHIEVED |
| S-10 closure readiness | D-7 | AC-31..AC-34 | closure readiness; risks and findings surfaced |
| Mandatory battery VB-1..VB-10 | D-1..D-5 | AC-9..AC-18 | results below §2 |
| Boundaries | D-4, D-5 | AC-25..AC-30 | Register Rev 11, layer-1, ADR-0140, G-7, no governance authority, thirteen pauses |
| Completion statement | this document §4 | AC-35 | clause review below |

## 2. Fresh Verification Battery Results (VB-1..VB-10, all 2026-11-20, none cached)

| VB | Command | Result |
|---|---|---|
| VB-1 build | `go build ./...` | PASS |
| VB-2 vet | `go vet ./...` | PASS |
| VB-3 unit battery | `go test -count=1 ./...` | 13 packages ok; 1,019 executions; 239 PASS; **0 SKIP, 0 FAIL** |
| VB-4 behaviour battery | behaviour package | 116 top-level tests PASS (130 executions incl. subtests) |
| VB-5 corpus | `behaviourgen -verify` | `BEHAVIOURAL CORPUS GATE: PASS (empty diff, 0 orphans)` |
| VB-6 register | `registergen -verify` | `REGENERATION GATE: PASS (empty diff)` |
| VB-7 CP-1 | `certify` | `CERTIFICATION: PASS` (revision 11; LINKAGE/REGENERATION/ERROR TAXONOMY/PATH/DRIFT PASS) |
| VB-8 providers | `conformance -provider filesystem/sqlite/postgres` | each 401 fixtures: 42 accepted, 359 rejected, 0 failed → PASS; equivalence sqlite↔filesystem PASS, postgres↔{filesystem,sqlite} PASS |
| VB-9 restart | `restartcheck` persist→verify→compare | RESTART VALIDATION: PASS ×3; three-way RESTART EQUIVALENCE: PASS |
| VB-10 truth inspection | non-sampled inventory + claim→reality + shadow search | D-5; clean, findings OBS-5:5-A/B/C recorded |

Skip census: the first VB-3 execution reported 16 skips, all
PostgreSQL-reachability guards (D-5 §5 OBS-5:5-A); after starting the
local server, the complete battery was re-executed fresh with **0 skips
and 0 failures**. No provider excluded.

## 3. Boundary & Design-Input Disposition

| Item | Disposition |
|---|---|
| Register Revision 11 | unchanged (AC-25/45 analogues: VB-6 empty diff; certify REGISTER revision 11) |
| Layer-1 authority | unchanged (`internal/contract/gen`, `internal/store` untouched — D-5 §3) |
| ADR-0140 / G-7 | preserved (D-4 §6) |
| Governance authority | none created in layer-2 (D-4 §2) |
| Thirteen standing pauses | unlifted, unimpacted |
| DI-1 OBS-V-01-A | acknowledged, preserved, not resolved |
| DI-2 OBS-V-01-B | acknowledged, preserved, not reclassified |
| DI-3 OBS-V-01-C | honoured, interpretation untouched |
| DI-4 OBS-V-01-F | trigger NOT MET (gen/store untouched) — no direct-test obligation |
| Trust Never Cached | re-verified by execution (D-4 §3) |
| Visibility Evaluated At Access | re-verified by execution (D-4 §4) |
| Engines Propose, Governance Decides | re-verified structurally and by execution (D-4 §2) |
| Schema ≠ Governance | holds (D-4 §6) |
| No self-correction authority | honoured: findings surfaced (OBS-5:5-A/B/C, F-1/F-2), nothing repaired |

## 4. Completion Statement Review (AC-35)

Commissioned statement: *"CP-2 has been executed in full across C-1
through C-8; the complete verification battery has been re-executed; all
provider and restart obligations have been certified; repository truth
has been established through non-sampled inspection; M-3 has been
individually assessed and dispositioned; governance and layer boundaries
remain intact; all certification findings have been surfaced; and the
Authority possesses sufficient evidence to determine whether ECOS-F:5
should be closed."*

Clause-by-clause:

1. **CP-2 executed in full C-1..C-8** — D-1; each component COMPLETE;
   X-1..X-4 honoured (once, complete population, no sampling, no
   abbreviation).
2. **Complete battery re-executed** — §2 above; all fresh, `-count=1`,
   new processes; no cached result reused.
3. **Provider and restart obligations certified** — D-2; three-way
   conformance, equivalence and SD-1 restart; no provider excluded.
4. **Repository truth established non-sampled** — D-5; complete
   inventory, claim→reality, shadow search, DI-4 verification.
5. **M-3 individually dispositioned** — D-6; M3-1..M3-5 each ACHIEVED
   with named evidence.
6. **Governance and layer boundaries intact** — D-4; D-5 §3.
7. **All certification findings surfaced** — OBS-5:5-A (skip census,
   resolved by environment), OBS-5:5-B (restartcheck sqlite root
   precondition), OBS-5:5-C (duplicate-key guard posture); F-1, F-2 in
   D-7. Nothing repaired, nothing suppressed.
8. **Sufficient evidence for closure determination** — D-7: closure
   readiness with zero closure blockers.

The execution team finds the commissioned completion statement
demonstrably true, and submits it for Authority evaluation — no
self-acceptance is asserted.

## 5. Recommendations (evidence-backed)

1. **Confirm M-3 and accept CP-2 at disposition** — the milestone and
   certification evidence is fresh, complete and non-sampled; the
   natural authority act is the ECOS-F:5:5 Disposition Review accepting
   D-1..D-7 and confirming M-3 ACHIEVED.
2. **Commission the ECOS-F:5 Closure Determination next** — D-7 finds
   closure readiness with no blockers; closure remains an authority act.
3. **Record OBS-5:5-A/B/C into the observation estate** — the skip
   census, the restartcheck sqlite storage-root precondition, and the
   duplicate-key guard posture are durable facts about the repository
   worth carrying with explicit destinations rather than leaving
   implicit.
4. **Carry the PostgreSQL-availability requirement forward** — any
   future full-skip-free verification run (including any ECOS-F:5
   closure re-verification) must have a reachable PostgreSQL maintenance
   server or `LATTICE_PG_BASE_DSN` set; recommend recording this as a
   standing verification precondition.
5. **Defer restartcheck root-normalisation to a future commissioning
   decision** — the fail-closed behaviour is conformant; normalisation
   (if desired) is a small, well-scoped work item that must not be
   executed under certification authority.
