# F14-RC-D1 — Commission Coverage Matrix (F14-RC-D1)

> Work unit: **ECOS-F:14:5** — Lattice 1.0 Release Candidate Assessment
> Commission: AUTHORITY-ECOS-F-14-5-COMMISSION-01 (§6, RC-1/RC-2)
> Status: REVIEW-READY — INEFFECTIVE UNTIL AUTHORITY-ECOS-F-14-5-REVIEW-01.
> Assessment-only unit; no implementation performed.

## 1. Coverage method

For every commissioned act in the F:14 chain this matrix records what was commissioned,
what was delivered, what was reviewed, and how the outcome was preserved. Gaps are
recorded as gaps — nothing is promoted from not-commissioned to delivered.

## 2. Commission → delivery chain

| Act | Commissioned scope | Delivered | Review | Preservation |
|---|---|---|---|---|
| AUTHORITY-ECOS-F-14-1-COMMISSION-01 (WS-14-A Registry Realisation) | Registry core, families, query, validation, CLI surface, verification estate; charter F14-CHARTER-REGISTRY (EG-14-D/E discharged by AUTHORITY-ECOS-F-14-CHARTER-APPROVALS-01) | F14-1-D1 Registry Core, D2 Families, D3 Query System, D4 Validation, D5 CLI Surface, D6 Verification Estate (`ECOS-F-14-1-execution-record.md`) | AUTHORITY-ECOS-F-14-1-REVIEW-01 — PASS | lattice `62296fa` (WS-14-A implementation preservation) |
| AUTHORITY-ECOS-F-14-2-COMMISSION-01 (WS-14-B Topology & Addressing) | Topology core, addressing, discovery chain, node-test, topology CLI, verification estate (BL-T-1..5, BL-A-1..4/6..8) | F14-2-D1 Topology Core, D2 Addressing Core, D3 Discovery Realisation, D4 Node-Test Demonstration, D5 Topology CLI Surface, D6 Verification Estate (`ECOS-F-14-2-execution-record.md`) | AUTHORITY-ECOS-F-14-2-REVIEW-01 — PASS | Preservation granted in the review act; implementation estate preserved |
| AUTHORITY-ECOS-F-14-2-ADDENDUM-01 | Object-addressability expansion (BL-A-9; AC-21..AC-26; 45-class registry mapping) | F14-2B-D1 Object Addressability Model, D2 Registry Mapping Matrix, D3 Resolution Model, D4 Object Query Capability, D5 Verification Coverage (`ECOS-F-14-2B-object-addressability-specification.md`) | Covered by AUTHORITY-ECOS-F-14-2-REVIEW-01 — PASS (Section "Object Addressability Review": AC-21..26 PASS) | Same grant |
| AUTHORITY-ECOS-F-14-3-COMMISSION-01 + ADDENDA-01..05 (WS-14-C CLI & Operability) | CLI surface, operator workflows, usability programme (U-1..U-8), human testing report, CLI verification estate; addenda: provider independence (AC-CLI-7..15), scope boundaries, deliverable expansion (F14-3-D6..D10), execution gates CG-C-1..10, canonical E2E demonstration | F14-3-D1..D5 (charter) + F14-3-D6..D10 (addendum-03) (`ECOS-F-14-3-execution-record.md`); operator workflow log, 66 commands × 3 providers, all exit 0 | **Disclosure:** a WS-14-C review acceptance act was never filed in the tranche directory. Acceptance is evidenced by the Authority preservation grant ("ECOS-F-14-3 CLI and operability implementation") and the preserved lattice estate | lattice `4cc637f` (WS-14-C implementation preservation) |
| AUTHORITY-ECOS-F-14-3B-COMMISSION-01 (sub-commission) | Provider operations, assertion/perspective/lens/engram lifecycles, import/export, multi-provider equivalence (AC-B3-1..12) | F14-3B-D1..D9 (`ECOS-F-14-3-execution-record.md` §2) | Covered within the WS-14-C acceptance posture above | Same grant |
| AUTHORITY-ECOS-F-14-4-COMMISSION-01 (Capability Validation) + DECISION-01 + ADDENDA-01..03 | Walk-the-walk validation (Domains A–E, SM-14-D-1..7, matrices D1–D4, assessments D5–D6, demonstrations D7–D8, D9/D10); D11 Understanding Capability Matrix; D12 Interpretive Behaviour Matrix; WTW-1..WTW-10 | ECOS-F-14-4-d1..d10, F14-D4-D11, F14-D4-D12, `ECOS-F-14-4-execution-record.md`, `ECOS-F-14-4-review-report.md` | AUTHORITY-ECOS-F-14-4-REVIEW-01 → AUTHORITY-ECOS-F-14-4-REVIEW-DISPOSITION-01 — **PASS WITH CONDITIONS**; WTW-10 **Option A** adopted | Preservation granted in the disposition act (chorais `161d08e3`) |
| AUTHORITY-ECOS-F-14-D-SCENARIOS-COMMISSION-01 (Canonical Scenario Corpus) | LS-1..LS-7 scenario corpus, test matrix, runbooks, documentation examples, CLI scripts, automated validation suite, demonstration packs, walkthroughs | F14-DS-D1..D10 + `ECOS-F-14-DS-execution-record.md` + `ECOS-F-14-DS-review-report.md`; Mode A 7/7 PASS (`tests/scenarios_test.go`; `ECOS-F-14-DS-scenarios.log`) | AUTHORITY-ECOS-F-14-D-SCENARIOS-REVIEW-01 → AUTHORITY-ECOS-F-14-D-SCENARIOS-REVIEW-DISPOSITION-01 — **PASS WITH CONDITIONS**; corpus adopted as Official Demonstration/Onboarding/Acceptance-Reference/Behavioural-Validation/Regression Corpus | Preservation granted in the disposition act (chorais `ce89fc21`) |
| AUTHORITY-ECOS-F-14-5-COMMISSION-01 (this unit) | Assessment only: F14-RC-D1..D6, RC-1..8, capability classification, RC-P-1..4, release statement, EC-14-A..M, F:15 boundary | F14-RC-D1..D6 + `ECOS-F-14-5-execution-record.md` | Awaiting AUTHORITY-ECOS-F-14-5-REVIEW-01 | No grant outstanding |

## 3. Chartered-but-never-commissioned tranche deliverables (disclosed)

The opening commission (§10) lists F14-D4 **Mesh Realisation** and F14-D5 **Federation
Realisation** as minimum tranche deliverables. **No F:14 workstream was ever commissioned
for either.** Their posture is **authorised-absent**, not forgotten:

- F14-ARCH-1 disposition (Option B) records the single-estate posture; mesh machinery
  reserved, never authorised for implementation (ADR-0149/ADR-0150).
- D-3 (cross-estate federation/collaboration/interoperability) remains standing-paused;
  AUTHORITY-ECOS-F-14-3-ADDENDUM-02 explicitly excluded cross-estate work from WS-14-C.
- Absence is **machine-verified**: boundary absence checks AB-1..AB-7 PASS (F:14:4 d9).

Consequence for closure: EC-14-E and EC-14-F cannot be marked SATISFIED as literal
realisation. See F14-RC-D5 §3 for the honest EC-14 assessment.

## 4. RC-1 / RC-2 answers

**RC-1 — What was commissioned?** Five executed work units — WS-14-A (Registry),
WS-14-B (+2B) (Topology & Addressing + Object Addressability), WS-14-C (+3B) (CLI &
Operability + Provider Independence + Lifecycle), F:14:4 (Capability Validation +
Understanding/Interpretive matrices + WTW register), F:14-DS (Canonical Scenario
Corpus) — plus this assessment unit. The opening commission's mesh/federation
deliverables were never commissioned into any workstream.

**RC-2 — What was delivered?** Every commissioned deliverable of the five executed
units exists, is evidence-grounded, and (where reviewed) was accepted: F14-1-D1..D6,
F14-2-D1..D6, F14-2B-D1..D5, F14-3-D1..D10, F14-3B-D1..D9, F14-D4-D1..D12, WTW-1..10,
F14-DS-D1..D10, LS-1..7, G-1..10. Not delivered (never commissioned): mesh and
federation realisation.
# F14-RC-D2 — Capability Coverage Matrix (F14-RC-D2)

> Work unit: **ECOS-F:14:5** — Lattice 1.0 Release Candidate Assessment
> Commission: AUTHORITY-ECOS-F-14-5-COMMISSION-01 (§7)
> Status: REVIEW-READY — INEFFECTIVE UNTIL AUTHORITY-ECOS-F-14-5-REVIEW-01.

## 1. Classification rules

Status values (commission §7): **IMPLEMENTED / PARTIAL / DEFERRED / ROUTED / MISSING**,
each with evidence. DEFERRED is used only where the absent capability is explicitly
routed to the adopted F:15 boundary (AD-14-UL-3 + COND-B of
AUTHORITY-ECOS-F-14-4-REVIEW-DISPOSITION-01). ROUTED is used where an Authority act
explicitly routed the concern (PSU-004 / COND-A; DS-RV-1 / COND-DS-A). No capability is
promoted beyond its executable evidence (F:14:4 standing instruction, inherited here).

## 2. The twenty mandatory categories

| # | Capability | Classification | Evidence (executable) |
|---|---|---|---|
| 1 | Registry | **IMPLEMENTED** | WS-14-A F14-1-D1..D6; ten registry operations + families; AUTHORITY-ECOS-F-14-1-REVIEW-01 PASS; golden/dark/integration estates; Register Revision 14 |
| 2 | Addressing | **IMPLEMENTED** | WS-14-B F14-2-D2; `address://` parse/resolve/verify/trace/explain/inspect; typed failure taxonomy (INVALID-ADDRESS / AUTHORITY-BOUNDARY / NO-AUTHORITY / UNRESOLVED / VISIBILITY-DENIED / ESTATE-INCONSISTENCY); AC-2..7 PASS |
| 3 | Topology | **IMPLEMENTED** | WS-14-B F14-2-D1; derived topology, seven boundaries, pairwise disjointness, `Validate` six checks; node-test executable; AUTHORITY-ECOS-F-14-2-REVIEW-01 PASS (Sections A–E) |
| 4 | Discovery | **IMPLEMENTED** (within ratified scope set) | DM-1 six-stage chain, deterministic, monotonic narrowing, fail-closed on estate inconsistency (LS-2, `TestLS2CorporateReorganisation`); **interpretive discovery (perspective/lens inputs) absent** — routed F:15 (G-1, WTW-4) |
| 5 | Resolution | **IMPLEMENTED** | `Resolver.Resolve` staged resolution for all 45 mapped classes; `RunChain` end-to-end; E2E-8b addressing chain over active estate (WS-14-C) |
| 6 | Lifecycle | **IMPLEMENTED** (with disclosed evolution boundary) | Full lifecycle for assertions (create/show/query/update/retire/export/import/verify) across three providers; create/show/query/list/retire/verify (+export/import) for perspectives/lenses/engrams (F14-3B-D3..D7). **Mutation (update) is lawful only for assertions** — UPS-9 typed refusals elsewhere (G-6); evolution beyond assertions routed F:15 |
| 7 | Verification | **IMPLEMENTED** | Golden + dark + integration + E2E estates per workstream; `tests/scenarios_test.go` Mode A 7/7 PASS (Canonical Behavioural Regression Assets per COND-DS-C); CG-C-1..10 gates recorded in `ECOS-F-14-3-execution-record.md` |
| 8 | Provider Abstraction | **IMPLEMENTED** | Filesystem / SQLite / Postgres configurable by configuration only (AC-CLI-7/8, AC-B3-7/8); provider list/use/show/verify; behavioural-equivalence tests (`tests/lifecycle_integration_test.go`); E2E scenarios A/B/C |
| 9 | CLI | **IMPLEMENTED** | `cmd/lattice` dispatch: registry/topology/address/node/operator/provider/lifecycle/export/import commands; U-1..U-8 usability walkthroughs; 66-command operator workflow, all exit 0 |
| 10 | Object Addressability | **IMPLEMENTED** | 45-class mechanically derived registry mapping (`gen.ContractClassIDs()`, REG-17); AC-21..26 evidenced; AUTHORITY-ECOS-F-14-2-REVIEW-01 object-addressability section PASS |
| 11 | Understanding | **PARTIAL** | Defined (`f-ecos-understanding.yaml:56`); stored/addressable via the demonstration path only (`cmd/understanding` ADMIT/INSPECT; no operator CLI surface); execution is an **echo producer** (IA-05/WTW-8); no discovery participation; generation/services routed F:15 (D11 row: Understanding) |
| 12 | Perspective | **PARTIAL** | Record plane IMPLEMENTED (defined/stored/addressable/verifiable; immutable UPS-9); content withheld on all CLI surfaces (B-7, G-7); **execution proven absent** by identical ordering digests (LS-1 `9d8dd600…`, LS-3 `e929d81a…`, LS-7 `4c12e5f7…`) → Perspective Execution routed F:15 (DS-RV-1) |
| 13 | Lens | **PARTIAL** | Record plane IMPLEMENTED; no lens input surface on `discover`; execution routed F:15 (D11/D12; WTW-10-B) |
| 14 | Engram | **PARTIAL** | Defined/stored/addressable/verified in LS-1/6/7 estates; content withheld (G-7); **production is operator craft** over placeholder `fa-understanding-event-000` (`internal/operator/craft.go:296`, G-2); no maturity machinery → Engram Production / Maturity routed F:15; AD-14-ENGRAM-1 field gaps disclosed in D11 §4 |
| 15 | Confidence | **PARTIAL** | Canonical Confidence / PCP / Engram Confidence stored and validated (LS-4 CC 0.55/0.80 asserted); confidence **invariant** in retrieval and discovery ordering (G-5); evolves only by riding UPS-2 succession (0.60→0.72→0.84, LS-5) → Confidence-Aware Retrieval routed F:15 |
| 16 | Identity | **PARTIAL / ROUTED** | Admin-plane authentication AUTH-1..9 on 14 admin actions IMPLEMENTED (F:14:4 d6); **record-path identity, attribution, principals ABSENT** — anonymous mutation (PSU-004, WTW-2; G-9) → routed per COND-A (non-blocking F:14; blocking multi-actor) |
| 17 | Roles | **MISSING / ROUTED** | No role model exists (d9: "Roles/permissions ABSENT"); visibility is classification-driven only (Standard delivers; Mesh denied) (G-8, SM-14-D-7) → routed with PSU-004 posture per COND-A |
| 18 | Permissions | **MISSING / ROUTED** | No permission model exists; only B-7/VG-2 classification gates operate (d9; WTW-3) → routed with PSU-004 posture per COND-A |
| 19 | Re-Evaluation | **DEFERRED** | FD-RE-EVALUATION-TRIGGER-AND-OUTCOME-RECORDS declared (`fd-discovery-exchange.yaml:1195`; `ff-evolution-maturity-dissonance.yaml`) but **never materialised**; `re_evaluation_executed: false`; no executable loop (D11/D12) → F:15 (AD-14-UL-3) |
| 20 | Derived Assertions | **DEFERRED** | Doctrine-defined (UD-2 output); carried structurally as Understanding Results/Candidates (`internal/understanding/admission.go:314-316`); **no derived-assertion record ever materialised**; echo producer returns pinned results only → F:15 (AD-14-UL-3) |

## 3. Coverage profile

- **IMPLEMENTED (10):** Registry, Addressing, Topology, Discovery (scoped), Resolution,
  Lifecycle (assertion-plane evolution disclosed), Verification, Provider Abstraction,
  CLI, Object Addressability — exactly the WTW-10-A domain list.
- **PARTIAL (6):** Understanding, Perspective, Lens, Engram, Confidence, Identity —
  all "defined/stored/addressable, not behavioural", per D11/D12.
- **MISSING with routing (2):** Roles, Permissions (PSU-004 posture; COND-A).
- **DEFERRED (2):** Re-Evaluation, Derived Assertions (F:15 boundary, AD-14-UL-3).

## 4. Classification integrity note

No category was promoted from PARTIAL to IMPLEMENTED without executable evidence, and
no routed/deferred capability is presented as a defect (commission §14). The two-sided
result for the understanding concepts (infrastructure objects IMPLEMENTED-as-objects,
behaviour DEFERRED/absent) **is** the WTW-10 boundary and is recorded as such, not as
defect.
# F14-RC-D3 — Deferred and Routed Matrix (F14-RC-D3)

> Work unit: **ECOS-F:14:5** — Lattice 1.0 Release Candidate Assessment
> Commission: AUTHORITY-ECOS-F-14-5-COMMISSION-01 (§6, RC-3/RC-4)
> Status: REVIEW-READY — INEFFECTIVE UNTIL AUTHORITY-ECOS-F-14-5-REVIEW-01.

## 1. Deferred (explicitly routed to the adopted F:15 boundary)

The ten AD-14-UL-3 domains, adopted as F:15 scope by COND-B of
AUTHORITY-ECOS-F-14-4-REVIEW-DISPOSITION-01. None is a defect; each is bounded by a
named executable negative.

| Deferred capability | Bounding executable negative | Source |
|---|---|---|
| Perspective Execution | Ordering digest identical before/after perspective creation — LS-1 `9d8dd600…`, LS-3 `e929d81a…`, LS-7 `4c12e5f7…` | D12; DS G-1 |
| Lens Execution | `discover` exposes no lens input surface (F:14:4 D-3 transcript) | D12 |
| Interpretive Discovery | FA-PERSPECTIVE/FA-LENS outside ratified discovery scope set (content-free ECOS-F:6 denial) | WTW-4; DS G-1 |
| Understanding Generation | Echo producer — `cmd/understanding` returns pinned results (IA-05/WTW-8) | D11/D12 |
| Understanding Services | No operator-invokable generation/service surface (G-2); named explicitly per RV-2 | D11; RV-2 |
| Engram Production | Engram creation is operator craft over placeholder `fa-understanding-event-000` (`internal/operator/craft.go:296`) | G-2; D12 |
| Engram Maturity | Preservation Mode declares Mutable-with-history (ADR-0122 D-6) but no executable maturity/decay machinery | D12 |
| Derived Assertions | Echo producer returns pinned results; no derived-assertion record ever materialised | D11 |
| Confidence-Aware Retrieval | Discovery ordering confidence-invariant (digest evidence LS-4/LS-7); no retrieval operator (G-5) | D12 |
| Re-Evaluation | FD-RE-EVALUATION-TRIGGER-AND-OUTCOME-RECORDS declared, `re_evaluation_executed: false`, zero sessions | D11/D12 |

## 2. Routed (tracked concerns with recorded destinations)

| Concern | Route / destination | Authority basis |
|---|---|---|
| PSU-004 divergence (record-path identity, attribution, roles, permissions) | F:15 candidate scope (mandatory entries, commission §11); **non-blocking for F:14; blocking for a future multi-actor understanding platform**; remains tracked until formally commissioned or dispositioned | COND-A of AUTHORITY-ECOS-F-14-4-REVIEW-DISPOSITION-01 |
| G-1 Perspective-scoped discovery | F:15 scope (Perspective Execution / Lens Execution / Interpretive Discovery); corpus continues to demonstrate as NOT YET DEMONSTRABLE | DS-RV-1 / COND-DS-A |
| G-3 Retired-content posture | Behavioural posture requiring future Authority disposition; tracked (COND-DS-B) | AUTHORITY-ECOS-F-14-D-SCENARIOS-REVIEW-DISPOSITION-01 DS-RV-2 |
| G-5 Confidence retrieval posture | Behavioural posture; tracked (COND-DS-B); capability routed F:15 as Confidence-Aware Retrieval | DS-RV-2 / COND-DS-B |
| G-7 Understanding-content visibility posture | Behavioural posture; tracked (COND-DS-B) | DS-RV-2 / COND-DS-B |
| WTW-3 VG-2 fail-closed withholding posture | Posture confirmation tracked into closure artefacts | COND-C |
| WTW-4 Discovery scope exclusion (FA-PERSPECTIVE/FA-LENS) | Posture confirmation tracked; interpretive discovery routed F:15 | COND-C; WTW-10-R3 |
| Signal record class disposition (IR-1) | Routed alongside F:15 (corpus G-4: `lattice lookup -class SIGNAL` → `UNRESOLVED (IR-1)`) | WTW-10-R3 additions |
| Retired-content plane (G-3 capability) | Routed alongside F:15 | WTW-10-R3 additions |
| Programmatic integration surface (CLI-only boundary) | Routed alongside F:15 | WTW-5 / WTW-10-R3 additions |
| Mesh machinery | Authorised-absent — F14-ARCH-1 Option B; ADR-0149/ADR-0150; D-3 standing pause; absence machine-verified (AB-1..7) | F14-ARCH-1-DISPOSITION-01 |
| WTW-9 numbering gap | Register-hygiene observation RV-1 — no finding was ever filed under WTW-9; none fabricated | AUTHORITY-ECOS-F-14-4-REVIEW-01 Section 5 |

## 3. RC-3 / RC-4 answers

**RC-3 — What was deferred?** The ten AD-14-UL-3 interpretive domains (§1), adopted as
the F:15 boundary by COND-B. They are deferred scope, not defects.

**RC-4 — What was routed?** PSU-004 (identity/roles/permissions/attribution) to the F:15
candidate scope with COND-A conditions; G-1 to F:15; G-3/G-5/G-7 to tracked behavioural
postures; the WTW-10-R3 additions (Signal class, retired-content plane, content-visibility,
programmatic surface) alongside F:15; mesh/federation to authorised-absence.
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
# F14-RC-D5 — Release Candidate Assessment (F14-RC-D5)

> Work unit: **ECOS-F:14:5** — Lattice 1.0 Release Candidate Assessment
> Commission: AUTHORITY-ECOS-F-14-5-COMMISSION-01 (§8–§10, RC-6/RC-7)
> Status: REVIEW-READY — INEFFECTIVE UNTIL AUTHORITY-ECOS-F-14-5-REVIEW-01.

## 1. Release Candidate positioning

**RC-P-1 — What can a user do today?**

An operator can, today, through the CLI and without implementation knowledge:

- configure and switch providers (Filesystem / SQLite / Postgres) by configuration only;
- create, show, query, list, retire, verify, export and import assertions with full
  lifecycle and UPS-2 evolution (successor chains, tip authority, retained history);
- create, show, query, list, verify (and export/import) perspectives, lenses and engrams;
- derive and validate topology (lattice/family/sub-lattice/boundary), render the graph;
- assign, resolve, verify, trace and explain canonical `address://` identities for all
  45 mapped object classes; look up addresses by class/scheme;
- run the DM-1 discovery chain end-to-end with deterministic, monotonic, fail-closed
  behaviour, and receive honest content-free visibility denials where classification
  withholds;
- run the registry operations (create/update/remove/enumerate/search/query/validate/
  reconcile/export/audit/families);
- execute the seven canonical scenarios (LS-1..LS-7) as automated tests, CLI scripts or
  human walkthroughs with identical behaviour;
- run the three-provider canonical end-to-end workflow (ADDENDUM-05 Scenarios A/B/C).

The operator **cannot** today: retrieve perspective/lens/engram content (B-7 fail-closed
withholding); mutate perspectives/lenses/engrams (UPS-9); influence discovery by
perspective, lens or confidence; generate understanding or engrams through machinery
(echo producer / operator craft); re-evaluate knowledge; obtain roles/permissions or
record-path attribution; or integrate programmatically (CLI-only boundary).

**RC-P-2 — What understanding capabilities are deferred to F:15?**

Exactly the ten AD-14-UL-3 domains adopted under COND-B (see F14-RC-D3 §1), plus the
routed additions (PSU-004 identity/roles/permissions/attribution; Signal class;
retired-content plane; content-visibility posture; programmatic surface).

**RC-P-3 — What claims may legitimately be made about Lattice 1.0?**

- Lattice 1.0 Infrastructure is substantially realised: registry, addressing, topology,
  discovery, resolution, lifecycle, verification, provider abstraction, CLI operability,
  object addressability — all gate- and scenario-evidenced, reviewed and preserved.
- Lattice behaves differently from a conventional database in precisely the preservation
  senses the corpus demonstrates: competing understanding, historical lineage, contextual
  definitions, knowledge evolution, and explainable, content-free denials.
- The behavioural claims bounded by the Canonical Scenario Corpus (COND-DS-C) are the
  authoritative claim surface.

**RC-P-4 — What claims may not yet be made?**

- That Lattice is an Understanding Platform: no interpretive capability is realised
  (WTW-10-B).
- That discovery varies by perspective or lens (G-1 — digest-proven false today).
- That retrieval is confidence-aware (G-5).
- That understanding or engrams are machine-produced, matured or re-evaluated (G-2,
  WTW-8).
- That the platform supports multi-actor identity, roles, permissions or attribution
  (PSU-004).
- That cross-estate federation/collaboration exists (D-3 standing pause; authorised-absent).

## 2. Mandatory release statement — recommendation

> Lattice 1.0 Infrastructure is substantially realised.
> The Understanding Layer is defined, stored and addressable
> but not yet behaviourally realised.
> Interpretive behaviour remains F:15 scope.

**Recommendation: ACCEPT.**

Basis: the statement is a verbatim restatement of the position the Authority itself
adopted twice — COND-D (release positioning) of
AUTHORITY-ECOS-F-14-4-REVIEW-DISPOSITION-01 and §4–§7 of
AUTHORITY-ECOS-F-14-D-SCENARIOS-REVIEW-DISPOSITION-01 — and this assessment's
independent evidence pass (F14-RC-D2 capability classification, D11/D12, corpus Mode A
7/7 PASS) found nothing that contradicts it and nothing requiring modification. No
capability was found promotable beyond the statement's terms, and no implemented
capability was found overstated by it. MODIFY would require new evidence; none exists.
REJECT would contradict the Authority's own adopted record.

## 3. Closure readiness — EC-14-A..EC-14-M

Definitions per AUTHORITY-ECOS-F-14-OPENING-COMMISSION-01 §9. Impacted criteria are
issue-typed (Infrastructure / Interpretive / Governance) per commission §10.

| Criterion | Assessment | Issue type & disposition |
|---|---|---|
| EC-14-A All implementation workstreams complete | **SATISFIED** (as commissioned) — WS-14-A, WS-14-B (+2B), WS-14-C (+3B), F:14:4, F:14-DS all executed, reviewed/accepted, preserved. Mesh/federation were never commissioned into any workstream (authorised-absent, F14-ARCH-1 Option B) | Governance — closure review should record the never-commissioned posture explicitly |
| EC-14-B Registry implementation complete | **SATISFIED** | — F14-1-D1..D6; WS-14-A review PASS |
| EC-14-C Addressing implementation complete | **SATISFIED** | — F14-2-D2, F14-2B-D1..D5; WS-14-B review PASS; AC-21..26 |
| EC-14-D Topology implementation complete | **SATISFIED** | — F14-2-D1/D4/D5; WS-14-B review PASS |
| EC-14-E Mesh implementation complete | **PARTIAL** — not realised; machinery reserved, single-estate posture **machine-verified absent** (AB-1..7 PASS) | Governance — authorised-absent per F14-ARCH-1 Option B + ADR-0149/ADR-0150 + D-3 standing pause. **Not silently marked satisfied** (F:14:4 review §9 instruction); closure requires the Authority to ratify that authorised absence satisfies EC-14-E |
| EC-14-F Federation implementation complete | **PARTIAL** — same posture as EC-14-E | Governance — same disposition required |
| EC-14-G CLI implementation complete | **SATISFIED** | — F14-3-D1..D10, F14-3B-D1..D9; CG-C-1..10 gates |
| EC-14-H Human testing completed | **SATISFIED** | — U-1..U-8 walkthroughs; three-provider operator workflow (66 commands, all exit 0); DS walkthroughs |
| EC-14-I Usability review completed | **SATISFIED** | — F14-3-D3/D4; DS Operator Runbooks (F14-DS-D3) adopted |
| EC-14-J Verification suite green | **SATISFIED** — Mode A 7/7 PASS at DS execution; all workstream gates green at acceptance. Re-run at closure review recommended as confirmation, not as new discovery | — |
| EC-14-K No unresolved Critical findings | **SATISFIED** — zero Critical findings across all reviews; Majors are routed/boundary-classified (WTW-1/2/10), not defects | — |
| EC-14-L Lattice 1.0 release candidate assembled | **PARTIAL** — the preserved implementation baseline (lattice `62296fa` → … → `4cc637f`), the verification estate, the adopted Scenario Corpus, and the F14-RC-D1..D6 assessment estate together constitute the release-candidate record; final assembly confirmation is a closure-review act | Governance — the §9 release statement requires Authority adoption (this assessment recommends ACCEPT) |
| EC-14-M Authority review completed | **PARTIAL** — this commission is the pre-closure evidence base; AUTHORITY-ECOS-F-14-5-REVIEW-01 and the F:14 closure review remain outstanding | Governance — by design |

**RC-7 — Is F:14 closure supportable?** **Yes, under WTW-10 Option A**, subject to:
(i) closure review confirmation that all F:14 obligations are otherwise met; (ii) the
Authority ratifying authorised absence for EC-14-E/F; (iii) adoption of the §9 release
statement; (iv) all open findings (F14-RC-D4) carrying forward without silent closure.
Closure of F:14 and completion of the Lattice programme vision remain non-equivalent
(AD-14-UL boundary; AUTHORITY-ECOS-F-14-4-DECISION-01 §7).

## 4. RC-6 answer

**What is Release Candidate quality?** The infrastructure substrate (the ten WTW-10-A
domains) is release-candidate quality: reviewed, gate-proven, provider-equivalent,
regression-corpus-protected, and preserved. The understanding concepts are at
infrastructure-object quality only; their behavioural aspirations are out of the 1.0
release position by adopted Authority determination, not by omission.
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
