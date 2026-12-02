# F14-RC-D4 — Open Findings Register (F14-RC-D4)

> Work unit: **ECOS-F:14:5** — Lattice 1.0 Release Candidate Assessment
> Commission: AUTHORITY-ECOS-F-14-5-COMMISSION-01 (§6, RC-5)
> Status: REVIEW-READY — INEFFECTIVE UNTIL AUTHORITY-ECOS-F-14-5-REVIEW-01.
> Standing rule (COND-C of AUTHORITY-ECOS-F-14-4-REVIEW-DISPOSITION-01): **no finding
> may be silently closed.** Future closure requires Disposition, Implementation, or
> Authority Routing.

## 1. WTW findings register (F:14:4)

| Finding | Summary | Severity | Status at RC assessment | Required closure route |
|---|---|---|---|---|
| WTW-1 | Understanding layer non-operational | Major | **OPEN** — confirmed, refined by WTW-10; infrastructure objects exist, behaviour deferred | Closes with F:15 realisation or Authority acceptance of the WTW-10 boundary at closure |
| WTW-2 | PSU-004 divergence (anonymous mutation, `store.Persist([]byte)`, craft.go placeholders) | Major | **OPEN** — routed per COND-A (non-blocking F:14; blocking multi-actor) | Formal commissioning or explicit Authority disposition |
| WTW-3 | VG-2 fail-closed content withholding | Moderate | **OPEN** — posture confirmation tracked (COND-C) | Authority posture disposition |
| WTW-4 | Discovery scope excludes FA-PERSPECTIVE/FA-LENS | Moderate | **OPEN** — posture confirmation tracked (COND-C) | Authority posture disposition / F:15 interpretive discovery |
| WTW-5 | CLI-only integration boundary | Moderate | **OPEN** — routed alongside F:15 (WTW-10-R3) | F:15 commissioning or Authority routing |
| WTW-6 | Documentation/register staleness | Minor | **OPEN** | Closure hygiene action or Authority acceptance |
| WTW-7 | Mesh machinery authorised-absent | Informational | **CLOSED-AS-DISCLOSED** — F14-ARCH-1 Option B; AB-1..7 machine-verified absence | None (recorded posture) |
| WTW-8 | IA-05 echo demonstrator | Minor | **OPEN** — bounded by Understanding Generation routing | F:15 realisation |
| WTW-9 | **Does not exist** — numbering gap, recorded as **RV-1** (Minor); no finding fabricated to fill it | — | Recorded gap only | None |
| WTW-10 | Infrastructure/Interpretation boundary — **Option A adopted** | Major (programme-shaping) | **ADOPTED** — WTW-10-A/B/C confirmed by review and independently corroborated by the DS corpus | Closes at F:14 closure review via Option A acceptance |

Precision observations from the review: **RV-1** (WTW-9 numbering gap) and **RV-2**
(Understanding Services lacks a dedicated D11 row; must be named explicitly in the F:15
backlog — honoured in F14-RC-D6).

## 2. DS corpus gap register (G-1..G-10)

| Gap | Summary | Status at RC assessment | Route |
|---|---|---|---|
| G-1 | Discovery is perspective-invariant | ROUTED to F:15 (DS-RV-1 / COND-DS-A); corpus demonstrates as NOT YET DEMONSTRABLE | F:15 |
| G-2 | Understanding→engram production is operator craft | OPEN; capability routed F:15 (Engram Production) | F:15 |
| G-3 | Retired content withheld; post-retirement discovery fail-closed | OPEN behavioural posture (COND-DS-B); capability plane routed alongside F:15 | Authority disposition |
| G-4 | No Signal record class (`UNRESOLVED (IR-1)`) | OPEN; routed alongside F:15 (WTW-10-R3) | F:15 commissioning |
| G-5 | No confidence-selective retrieval | OPEN behavioural posture (COND-DS-B); capability routed F:15 (Confidence-Aware Retrieval) | F:15 |
| G-6 | Knowledge evolution realised for assertions only (UPS-9 elsewhere) | OPEN; evolution beyond assertions is an F:15-scoped authority question (perspective/lens/engram mutability law) | F:15 / Authority |
| G-7 | Perspective/lens/engram content withheld on all CLI surfaces | OPEN behavioural posture (COND-DS-B) | Authority disposition |
| G-8 | No roles/permissions on visibility (classification-driven only) | OPEN; PSU-004 posture (COND-A) | F:15 candidate scope |
| G-9 | No identity attribution on mutation | OPEN; PSU-004 posture (COND-A) | F:15 candidate scope |
| G-10 | Successor-id derivation appends to tip id (`-2-2`) | DISCLOSED, uncorrected — pre-existing behaviour, recorded | Authority acceptance or future amendment |

## 3. Additional tracked items

| Item | Status | Route |
|---|---|---|
| WS-14-C review acceptance act not filed in tranche directory | DISCLOSED (F14-RC-D1 §2) — acceptance evidenced by execution record + preservation grant + lattice `4cc637f` | Authority may direct retrospective filing or accept the disclosed evidence chain |
| AD-14-ENGRAM-1 field gaps (Derived Assertions, Lenses, Evidence References absent from FA-ENGRAM fields) | OPEN — recorded in D11 §4 | F:15 Engram realisation (contract amendment requires Authority disposition) |
| INDEX refresh-numbering collision (159/160 claimed but never materialised; writes used 161/162) | DISCLOSED | Operational-state hygiene; next refresh number 163 |

## 4. RC-5 answer

**What remains open?** WTW-1, WTW-2 (routed), WTW-3, WTW-4, WTW-5, WTW-6, WTW-8,
WTW-10 (adopted, closes via Option A at closure review); G-2..G-9 (variously routed or
tracked); the AD-14-ENGRAM-1 field gaps; the disclosed WS-14-C review-act omission. No
finding has been silently closed. No Critical finding is open.
