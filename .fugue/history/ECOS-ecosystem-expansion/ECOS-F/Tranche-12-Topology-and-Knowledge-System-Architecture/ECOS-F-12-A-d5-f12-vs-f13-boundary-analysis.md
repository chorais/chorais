# ECOS-F:12:A — D-5: F:12-vs-F:13 Boundary Analysis

**Tranche:** ECOS-F:12 — Topology and Knowledge-System Architecture
**Work unit:** ECOS-F:12:A — Deferred Concern and Future-Scope Analysis
**Commissioned by:** AUTHORITY-ECOS-F-12-ANALYSIS-COMMISSION-01 (AD-12-A-1)
**Deliverable:** D-5 of D-1..D-6 (commission §4)
**Date:** 2026-12-01
**Classification:** Recommendation-grade discovery artefact — NOT doctrine, NOT architecture approval, NOT a tranche charter (commission §7 restrictions observed)

---

## 0. Purpose

Commission §5 directs the analysis to determine **what belongs in F:12,
what must not belong in F:12, and what must be deferred to F:13**. This
document performs that separation against the completion model of record,
PROGRAMME-COMPLETION-PATH-01 (`ECOS-F/POST-7-RESTART/PROGRAMME-COMPLETION-PATH-01.md`,
verified) and the mandate revision. The boundary drawn here is
recommendation-grade; the Authority determines the charter (SD-12-A-2).

---

## 1. The two tranches as the completion model defines them

### 1.1 ECOS-F:12 — PATH-01 §1 (verified verbatim)

> "ECOS-F:12 — Deferred / Pause-Lifted Capabilities (UNCHANGED) —
> (PAUSE-GATED — conditional; see §3)"

Plus the mandate revision's re-frame: F:12 is the **Foundational
Completion Review Domain** (mandate §7 strategic finding: F:12 should no
longer be viewed solely as [the pause-lift tranche]). The opening act
(AUTHORITY-ECOS-F-12-OPENING-01) opened F:12 as an **architectural review
tranche** — review themes, no approvals (AD-12-OPEN-4).

PATH-01 §3 gives F:12 three terminal states: **materialise** (open and
execute), **skip-with-record** (close with a recorded determination that
the gated capabilities are not needed), or **no dangling reference** (the
path may not leave F:12 undecided). F:12 cannot be silently omitted.

### 1.2 ECOS-F:13 — PATH-01 §1 (verified verbatim)

> "ECOS-F:13 — Integration, Hardening & Certification (SUBSTANTIAL REVISION
> — CP-F against the corpus)"

Mandatory per PATH-01 §2 (F:11 → F:13 ordering — "repository-operations
authority posture before whole-register conformance"). F:13's milestone is
M-9 (ECOS-F completion milestone lineage), converging at **CP-F** —
programme certification against the certified corpus.

---

## 2. The boundary criterion

Analysis finding: the natural boundary is **determination vs conformance**.

- **F:12 determines** — it is where the programme decides, on review
  evidence, which deferred/pause-gated capabilities exist in the 1.0 shape,
  which are explicitly deferred, and which are recorded as not needed.
  Its outputs are determinations, definitions, boundary decisions and —
  only if the Authority so directs — narrowly authorised realisation of
  *foundational* capabilities (F12-A/F12-B per the mandate).
- **F:13 conforms** — it integrates and hardens whatever estate exists
  after F:12 and certifies the whole against the corpus (CP-F). F:13 does
  not decide architecture; it certifies the architecture F:12 leaves.

This mirrors the F:11 precedent exactly: F:11 built repository operations
on the Store seam; F:13 will certify the register whole. F:12 is the last
point on the path where the 1.0 shape can change.

---

## 3. Allocation of the reviewed estate

| Item | Belongs in F:12 | Belongs in F:13 | Rationale (recorded basis) |
|---|---|---|---|
| Topology model determination (GA-9) | **Yes** | No | Architecture determination is the F:12 review domain's purpose (opening act §4) |
| Sub-lattice semantics in/out determination (GA-3) | **Yes** | No | Mandate F12-A/F12-B groups |
| Addressing scheme determination (GA-6) | **Yes** (determine; realise only if authorised) | No | Prerequisite of the spine (D-3) |
| Registry architecture / families / taxonomy review (D-1 DC-1, GA-4) | **Yes** | No | F12-RFC-REG-01 routed to F:12 review domain (SD-CLOSE-2) |
| Federation / mesh / delegation determinations | **Yes** (determine) | No | Mandate §6 distinction; AD-12-OPEN-3 hypothesis review |
| F12-C (concurrency, sharding, snapshot distribution, scale controls) | **Determination only** — materialise/skip-with-record posture | Realisation only if F:12 determines 1.0 needs them AND pauses are lifted by separate Authority act | PATH-01 §3 pause-gating; TA-01/IA-01 pauses UNLIFTED |
| Whole-register conformance | No | **Yes** | PATH-01 §2 mandatory ordering |
| Integration & hardening of the realised estate | No | **Yes** | F:13 title, PATH-01 §1 |
| CP-F programme certification against the corpus | No | **Yes** | PATH-01 §1 |
| M-9 milestone | No | **Yes** | F:13 completion milestone (PATH-01 lineage) |
| RC-11-1..RC-11-3 restart chain | **Inherited obligation wherever Store semantics change** — binds both tranches | same | M11-11 binding |
| DP-1/DP-V-4 `ecos/platform` registration | **Candidate** (separable Register decision; D-1 DC-2) | Possible — as part of whole-register conformance if deferred | Register governance, not architecture |
| Digest-depth assurance (FL-C-1) | State explicitly in any addressing determination | Assurance scope candidate | POST-1.0 routing lineage |
| SP-4 observability posture (GA-5) | Determination: structural-absence as 1.0 characteristic vs populated SP-4 surface | If populated surface determined, F:13 certifies it | AD-11-4-R4 obligation |

---

## 4. What must NOT belong in F:12

- **Anything requiring a pause lift** — thirteen pauses UNLIFTED; lift is a
  separate Authority act (routing ≠ lift; opening act AD-12-OPEN-4).
- **Distributed execution, agent coordination, workflow orchestration,
  Chorais-side capability** — mandate §5 explicit sub-lattice non-scope;
  §6 mesh ≠ distributed execution.
- **F:13's certification work** — whole-register conformance and CP-F stay
  in F:13 regardless of F:12 outcomes.
- **ECOS-G/H/I** — dormant and unopened; PATH-01 G/H/I exclusion stands.
- **Premature chartering** — the charter is drafted only after the
  Authority reviews this analysis estate (SD-12-A-1 → SD-12-A-2); the
  two-act split exists precisely to prevent scope being fixed before the
  review completes.
- **Register mutation** — no operation of this analysis mutates the
  Register (Revision 14 unchanged; RM-12 doctrine).

---

## 5. Boundary risks (recommendation-grade)

| Risk | Description | Mitigation recorded for D-6 |
|---|---|---|
| B-R-1 | F:12 scope creep into realisation without authorisation | Charter should separate *review work units* from any *realisation work unit*, the latter gated on a further Authority act |
| B-R-2 | F:12 becoming indefinite (no terminal state) | PATH-01 §3 already forbids dangling references; D-6 proposes charter success criteria that map to one of the three terminal states |
| B-R-3 | Bundling DP-1 registration into architectural review | Keep separable (D-1 DC-2) |
| B-R-4 | F:13 inheriting unresolved architecture | D-6 success criteria: F:12 leaves no undetermined spine item (D-3) |

---

*End of ECOS-F-12-A-d5-f12-vs-f13-boundary-analysis.md — recommendation-grade; awaiting Authority review per SD-12-A-1.*
