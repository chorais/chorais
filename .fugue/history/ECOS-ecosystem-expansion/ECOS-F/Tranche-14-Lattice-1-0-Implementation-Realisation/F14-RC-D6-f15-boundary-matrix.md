# F14-RC-D6 — F:15 Boundary Matrix (F14-RC-D6)

> Work unit: **ECOS-F:14:5** — Lattice 1.0 Release Candidate Assessment
> Commission: AUTHORITY-ECOS-F-14-5-COMMISSION-01 (§11, RC-8)
> Status: REVIEW-READY — INEFFECTIVE UNTIL AUTHORITY-ECOS-F-14-5-REVIEW-01.
> Sources: F14-D4-D11 + F14-D4-D12 + WTW-10, per commission §11.

## 1. Mandatory F:15 candidate scope

| # | Boundary item | Origin | Bounding evidence | Notes for commissioning |
|---|---|---|---|---|
| 1 | Perspective Execution | AD-14-UL-3 / WTW-10-B | Identical ordering digests with perspectives present (LS-1/3/7); UPS-9 immutability | IL-1 semantics; mutability law is an Authority question (G-6) |
| 2 | Lens Execution | AD-14-UL-3 / WTW-10-B | No lens input surface on `discover` | IL-2 semantics |
| 3 | Interpretive Discovery | AD-14-UL-3 / WTW-10-B | FA-PERSPECTIVE/FA-LENS outside ratified scope set (content-free ECOS-F:6 denial); digest invariance | Includes WTW-4 scope-set decision |
| 4 | Understanding Generation | AD-14-UL-3 / WTW-10-B | Echo producer (`cmd/understanding`, IA-05/WTW-8); placeholder `fa-understanding-event-000` | UD-2 execution mechanisms (human/LLM/hybrid) are an Authority question |
| 5 | Understanding Services | AD-14-UL-3 / WTW-10-B | No operator-invokable generation/service surface (G-2) | Named explicitly per RV-2 |
| 6 | Engram Production | AD-14-UL-3 / WTW-10-B | Engram creation is operator craft (`internal/operator/craft.go:296`) | AD-14-ENGRAM-1 field gaps (Derived Assertions, Lenses, Evidence References) fall here |
| 7 | Engram Maturity | AD-14-UL-3 / WTW-10-B | Preservation Mode declares Mutable-with-history; no executable maturity/decay machinery | IL-5; AD-14-ENGRAM-2 |
| 8 | Derived Assertions | AD-14-UL-3 / WTW-10-B | Structural fields only (`internal/understanding/admission.go:314-316`); no record ever materialised | New record class requires Register revision by Authority disposition |
| 9 | Confidence-Aware Retrieval | AD-14-UL-3 / WTW-10-B | Confidence-invariant retrieval and discovery ordering (G-5, digest evidence) | IL-3 semantics |
| 10 | Re-Evaluation | AD-14-UL-3 / WTW-10-B | FD-RE-EVALUATION-* declared, `re_evaluation_executed: false`, zero sessions | UD-3 machinery; FF-EVOLUTION-* surface exists unexecuted |

## 2. Mandatory routed entries (commission §11)

| # | Boundary item | Origin | Evidence | Notes |
|---|---|---|---|---|
| 11 | Identity (record-path identity, principals, attribution) | COND-A / commission §11 | Anonymous mutation (`store.Persist([]byte)`); admin-plane AUTH-1..9 exists | PSU-004; blocking only for multi-actor platform |
| 12 | Roles | COND-A / commission §11 | No role model (d9; G-8) | PSU-004 posture |
| 13 | Permissions | COND-A / commission §11 | No permission model; classification gates only (G-8) | PSU-004 posture |
| 14 | Attribution | COND-A / commission §11 | No record-path attribution (G-9) | PSU-004 posture |

## 3. Evidence-supported additions

| # | Boundary item | Origin | Evidence |
|---|---|---|---|
| 15 | Signal record class disposition (IR-1) | WTW-10-R3 additions; corpus G-4 | `lattice lookup -class SIGNAL` → `UNRESOLVED (IR-1)`; signals enter as operator-captured assertions |
| 16 | Retired-content plane | WTW-10-R3 additions; corpus G-3 | Retired chains located but content withheld; post-retirement discovery fail-closed |
| 17 | Perspective/lens/engram content-visibility confirmation | WTW-3 / WTW-10-R3; corpus G-7 | B-7 fail-closed withholding across all CLI surfaces |
| 18 | Programmatic integration surface | WTW-5 / WTW-10-R3 | CLI-only boundary (F:14:4 d9: "ABSENT — CLI-only boundary") |
| 19 | Perspective/lens/engram mutability law (UPS-9 disposition) | D11/D12 evolution columns; G-6 | Typed refusals on update; evolution beyond assertions undeclared in law |
| 20 | Understanding Event materialisation | D11 additional row | FA-UNDERSTANDING-EVENT declared (`fa-knowledge.yaml:1067`), never materialised; engrams reference the placeholder |

## 4. Explicitly outside the F:15 candidate scope (as evidenced)

- **Mesh / federation / collaboration machinery** — D-3 standing pause; F14-ARCH-1
  Option B; a future D-3 activation decision, not an Understanding Layer item.
- **Concurrency / transactions** — declared false by design (`capabilities` output;
  OP-7/OP-14); a separate disposition if ever commissioned.
- **Successor-id naming scheme (G-10)** — disclosed minor behaviour; an Authority
  acceptance or amendment item, included here only so it is not silently lost.

## 5. RC-8 answer

**What becomes F:15 scope?** The Understanding Realisation tranche: the ten AD-14-UL-3
interpretive domains (rows 1–10), the four routed identity/access entries (rows 11–14),
and the six evidence-supported additions (rows 15–20) — each carried as an explicit
routed item, none silently inherited. The boundary is evidence-complete: AD-14-UL-3
(doctrine), D11/D12 DEFERRED/MISSING cells (evidence), WTW-10-B (Authority
determination) and this matrix agree item-for-item.
