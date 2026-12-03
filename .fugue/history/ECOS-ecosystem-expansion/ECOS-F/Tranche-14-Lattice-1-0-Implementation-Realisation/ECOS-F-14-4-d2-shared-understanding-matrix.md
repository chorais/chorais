# ECOS-F-14-4-d2 — Shared Understanding Matrix (F14-D4-D2)

> Work unit: **ECOS-F:14:4**. Deliverable F14-D4-D2.
> Status: REVIEW-READY — INEFFECTIVE UNTIL AUTHORITY-ECOS-F-14-4-REVIEW-01.
> Method: every major concept discussed in the 13 `shared-understanding/`
> corpus files was mapped to expected behaviour vs implementation evidence.

## 1. Status totals

| Status | Count |
|---|---|
| IMPLEMENTED | 12 |
| PARTIAL | 15 |
| MISSING | 8 |
| DRIFTED | 3 |
| (concepts covered) | 47 |

## 2. Concept table (condensed; full concept list maintained in the corpus reconciliation notes)

Representative rows — concept / expected behaviour / evidence / status:

| Concept | Expected behaviour | Implementation evidence | Status |
|---|---|---|---|
| Registry-governed admission | All objects admitted through governed registries | FA/FC/FD/FB class registries; envelope E-ENVELOPE admission (SM-14-D-7 registry create) | IMPLEMENTED |
| Discovery chain (Governance→Visibility→Discovery→Addressing) | End-to-end executable chain | 6-stage chain per discover transcript; monotonic narrowing; persisted discovery records | IMPLEMENTED |
| Addressability ≠ authority | Address resolution never confers authority | AM-7 legend in `lattice explain`; NO-AUTHORITY for `plugins://` (SM-14-D-7) | IMPLEMENTED |
| Knowledge evolution (successor chains) | Version succession with retained history | UPS-2 successor chain, tip change (SM-14-D-5) | IMPLEMENTED (assertion class only) |
| Replay guarantee | Replay never mints; consumption without re-delegation | Replay in understanding demonstrator; ECOS-F:8 settlement posture | IMPLEMENTED |
| Structural absence (federation/collaboration) | Absent by disposition, machine-verified | `internal/absence/absence.go` AB-1..AB-7 PASS | IMPLEMENTED |
| Perspectives | Influence discovery / mediate view | **Identical ordering digest before/after perspective creation** (SM-14-D-2); content withheld on VG-2 plane | MISSING (influence) / PARTIAL (storage) |
| Lenses | Execute over discovery; differential outcomes | No `-lens` flag on discover; no lens execution engine | MISSING (execution) / PARTIAL (storage) |
| Understanding→engram production | Discovery→understanding→engram composition | UE ref placeholder `fa-understanding-event-000` (`internal/operator/craft.go:296`); echo demonstrator only | MISSING |
| Engram maturity/stimulus growth | FF-family maturity machinery on stimuli | FF-MATURITY-CANDIDATE/EVIDENCE classes declared; machinery dormant (TA-01-deferred) | PARTIAL |
| Knowledge evolution beyond assertions | Perspective/lens/engram evolution | UPS-9 typed refusal (SM-14-D-5) | PARTIAL |
| Re-evaluation loop | Discovery triggers re-evaluation sessions | `re_evaluation_executed: false` (`internal/evolution/doc.go`); no re-eval sessions/degrees/cycle detection (IA-09) | PARTIAL |
| Synaptic engine / relationship execution | Relationships as executable engine | Relationships embedded in records (FA-RELATIONSHIP, FA-RELATIONSHIP-AGGREGATE); no engine | PARTIAL (ownership tension routed to Authority) |
| Progressive discovery | Multi-pass refinement | Single-pass discovery (`internal/discovery/request.go` closed `{request, scope{classes}, materialisation}`) | PARTIAL |
| Collections | Runtime collection surface incl. containment | `internal/behaviour/collection.go` memberClasses cannot contain collections; no runtime collection surface | DRIFT (declared but not realised as discussed) |
| Nomenclature (Pathfinder/Synthesis/Iceberg/RegistryHub) | Corpus naming reflected | Names unreflected in realised estate (superseded naming) | DRIFT |
| Distributed discovery / exchange | Cross-estate operation | Absent by disposition; machine-verified absence (AB-1..AB-7) | MISSING (correct, dispositioned) |
| Weak-reference verification state | VG-3 weak-reference attribute | Unrealised | MISSING |
| Roles / permissions on visibility | Role-driven visibility outcomes | Classification-driven only (SM-14-D-7); PSU-004 divergence | MISSING |
| Identity on the record path | Actor attribution on mutation | Anonymous record mutation (PSU-004; F14-D4-D3) | MISSING |
| Two stale contract deferral notes (FA-PERSPECTIVE, FA-COLLECTION) | — | Notes say "code generation deferred" but generated types exist | DRIFT (stale notes, not behaviour) |

## 3. The three DRIFTED rows, precisely

1. **Collections containment** — `internal/behaviour/collection.go`
   `memberClasses` excludes collections as members, while the shared
   understanding discussion allowed collections to contain collections.
   Recorded as DRIFT (behaviour differs from discussed expectation).
2. **Corpus nomenclature** — Pathfinder / Synthesis / Iceberg / RegistryHub
   naming was never carried into the realised estate; realised components use
   discovery/resolution/seam/register vocabulary. DRIFT in vocabulary only;
   no behavioural conflict identified.
3. **Stale deferral notes** — FA-PERSPECTIVE / FA-COLLECTION contract notes
   still state "code generation deferred" while generated contract types
   exist and are enforced. Documentation drift, no behavioural divergence.

## 4. Top gaps (summary of the ten recorded corpus gaps)

1. Interpretive engine does not run — no lens execution; discovery request is
   a closed structure; lenses are pinned replay inputs only.
2. Understanding→engram production unwired (placeholder UE reference).
3. Engrams static — no maturity/stimulus growth/invalidation triggers.
4. Evolution stops short of mutation (`re_evaluation_executed: false`).
5. No Synaptic engine — relationships embedded, ownership tension routed.
6. Discovery single-pass, not progressive.
7. Collections lack runtime surface; no collection-of-collections (DRIFT).
8. Distributed/exchange absent-by-disposition (correct; machine-verified).
9. Replay redefined (never mints; ECOS-F:8 settlement).
10. Nomenclature unreflected.

## 5. Bottom line

The shared-understanding estate is roughly one quarter fully implemented and
about half partial. The dominant unrealised axis is the **interpretive and
evolutionary layer** (perspectives/lenses/understanding/engram production),
which the SM-14-D-2..D-5 scenarios demonstrate is absent as executable
behaviour rather than merely unexposed. Routing recommendations are recorded
in the walk-the-walk report (F14-D4-D10).
