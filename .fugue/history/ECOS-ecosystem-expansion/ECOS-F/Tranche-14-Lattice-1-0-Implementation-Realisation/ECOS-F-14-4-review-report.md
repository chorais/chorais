# ECOS-F:14:4 Review Report — AUTHORITY-ECOS-F-14-4-REVIEW-01

Act: AUTHORITY-ECOS-F-14-4-REVIEW-01 (Lattice 1.0 Integration, Understanding and Capability Validation Review)
Commission under review: AUTHORITY-ECOS-F-14-4-COMMISSION-01
Related acts: AUTHORITY-ECOS-F-14-4-DECISION-01 · ADDENDUM-01 · ADDENDUM-02 · ADDENDUM-03
Review executed: 2026-12-02 · Lattice HEAD `4cc637f` · Chorais HEAD `074b1877` · Register Revision 14

Status: REVIEW EXECUTED — RECOMMENDATION ONLY — INEFFECTIVE UNTIL AUTHORITY DISPOSITION

Reviewer standing instruction (act §8): optimise for accuracy, evidence and honesty; no finding downgraded to improve closure prospects.

---

## Section 1 — Executive Summary

ECOS-F:14:4 executed the tranche-level "walk-the-walk" validation and produced a
twelve-deliverable estate (D1–D10 plus the Authority-requested D11 and D12) grounded
entirely in executable evidence: 60+ transcript commands across seven capability
scenarios with verbatim exit codes and retained negative outcomes, four corpus
reconciliation matrices (152 ADR claims, 47 shared-understanding concepts, 8 platform
decisions, IA-01..IA-09 + feasibility), two boundary matrices (D11 capability, D12
behaviour), and corroborating gates (absencecheck, fidelitycheck, audit/validate/
diagnostics/doctor — all PASS).

**The review answer to the Authority question — Can Lattice walk the walk? — is:**
**YES on infrastructure; NOT YET on interpretation.** The realised implementation
performs every capability its governing architecture promises of an infrastructure
substrate (WTW-10-A domains, all gate- and scenario-evidenced), and none of the
interpretive capabilities its doctrine promises of an understanding layer (WTW-10-B
domains, all bounded by executable negatives). The Understanding Layer is defined,
stored, addressable, registry-governed and verifiable — and behaviourally dormant.

**What class of system Lattice currently is (act §7):** an **Infrastructure Substrate
with a defined but behaviourally unrealised Understanding Layer** — not yet an
Understanding Platform, and not "Both". "Both" is the design intent, not the realised
state. This is WTW-10, and the review **confirms** it.

No Critical findings. Three Major-class items (WTW-1, WTW-2, WTW-10), all routed or
boundary-classified rather than defect-classified. One register-hygiene gap recorded
honestly: **WTW-9 does not exist** — no finding was ever filed under that identifier
(see Section 5).

**Recommended Authority disposition: PASS WITH CONDITIONS** (Section 10).

## Section 2 — Review Questions RQ-1..RQ-7

**RQ-1 — Can the realised implementation perform the capabilities promised by its governing architecture?**
Yes for the infrastructure promises (ADR-0145..0150 infrastructure convergence:
registry, addressability, discovery, topology, lifecycle, verification, provider
abstraction, operator surface — each gate- and scenario-evidenced). No for the
interpretive promises (perspective influence, lens weighting, understanding
generation, engram production/maturity, re-evaluation, confidence-aware retrieval —
each bounded by an executable negative: identical ordering digests LS-1/3/7, UPS-9
refusals, B-7 withholding, echo producer, placeholder `fa-understanding-event-000`,
zero re-evaluation sessions). The promises were never architecturally abandoned —
they are unexecuted, and the boundary is now explicit (WTW-10).

**RQ-2 — Fully realised:** the ten WTW-10-A domains (Registry; Addressing; Topology;
Discovery; Resolution; Lifecycle; Verification; Provider Abstraction; CLI
Operability; Object Addressability), plus: assertion lifecycle and UPS-2 evolution;
authority/visibility semantics (classification-driven delivery and denial — the only
interpretive-adjacent behaviour that works); the DM-1 discovery mechanism itself
(deterministic, monotonic, fail-closed); trust-at-use within the understanding path;
45-class object addressability with mechanical register-authority verification.

**RQ-3 — Partially realised:** Understanding (artefact admitted/retrieved via the
demonstration path; process replays echo-pinned outputs; no evolution); Engram
(first-class record; production is operator craft; no maturity); Confidence
(recorded/validated everywhere; invariant in retrieval and discovery); Relationship
(typed storage and validation; carried as data; no behavioural effect); Trust (at-use
evaluation in-path; "authority conferred: zero"); Chorais integration (CLI-only
boundary; no programmatic surface); Authority model (classification-driven; no
roles/permissions).

**RQ-4 — Unrealised:** the ten WTW-10-B interpretive domains; record-path identity,
roles, permissions, attribution (PSU-004 divergence); a programmatic integration
surface; a Signal record class (IR-1); retired-content retrieval (content plane);
perspective/lens/engram content visibility operators (B-7 posture confirmation
outstanding).

**RQ-5 — Alignment with programme intent:** substantial, with disclosed divergences
and zero architectural drift. 152 ADR claims: 78 IMPLEMENTED / 22 PARTIAL / 2 MISSING
(mesh machinery, authorised-absent under F14-ARCH-1 Option B + ADR-0150) / **0
DRIFTED** / 47 N/A-DEF (D1). 47 shared-understanding concepts: 12/15/8/3-DRIFTED —
the three drifts are documentation-class (collections containment, corpus
nomenclature, stale deferral notes) (D2). Platform decisions: 7 of 8 match; **PSU-004
DIVERGED** (anonymous record mutation) (D3). IA-01..IA-09: declared divergences
(IA-01 concurrency remainder, IA-05 echo demonstrator EXEC-confirmed, IA-06
superseded, IA-09 incomplete) (D4). Feasibility report: substance confirmed;
Python-first and DF-A superseded by recorded decisions; "trust vestigial" drifted
upward (D4). The implementation matches the system the programme believes it is
building — at the infrastructure layer exactly, and at the understanding layer as a
built-but-dormant substrate.

**RQ-6 — Does the evidence support WTW-10?** Yes, directly. D11 answers *what
exists* (every understanding concept at least Defined; most Stored and Addressable);
D12 answers *what changes because it exists* (no understanding concept changes any
behaviour; the behavioural concepts are authority, classification, estate state and
the discovery mechanism — all infrastructure semantics). The seam is not asserted;
it is digest-proven and refusal-proven.

**RQ-7 — Can F:14 close without realising the interpretive layer?** Yes — under
AD-14-UL-2 (F:14 is infrastructure realisation), AD-01 §7 ("F:14 shall not be failed
because the entire Understanding Layer is not yet realised"), and AD-03 Option A.
Closure is compatible **with conditions**: the boundary must be formally adopted by
the Authority, the interpretive backlog must be explicitly routed (no silent
closure), PSU-004 must be dispositioned, and Lattice 1.0 release-candidate positioning
must state the infrastructure-realised / understanding-defined posture (IL-5: Stored
Engram ≠ Realised Understanding Layer). F:14 Closure ≠ Lattice Programme Completion
(AD-01 §7).

## Section 3 — Infrastructure Assessment (Checklist Section A)

| Item | Result | Evidence |
|---|---|---|
| Registry operational | PASS | F:14-1 accepted (create/update/remove/enumerate/search/query/validate/reconcile/export/audit; families; lineage); Reg Rev 14 in force |
| Addressing operational | PASS | `assertion://`/`perspective://`/`lens://`/`engram://` resolution; `ADDRESS: VERIFY PASS`; 45-class mapping (F:14-2B accepted) |
| Topology operational | PASS | F:14-2 accepted (families, instances, sub-lattices, boundaries, separation, discovery, verification; DT-6 single authority domain) |
| Discovery operational | PASS | DM-1 six-stage chain end-to-end, deterministic, persisted requests, monotonic narrowing; fail-closed on estate inconsistency (LS-2) |
| Resolution operational | PASS | RunChain resolution matching CLI; dark ET-2 refusal; NO-AUTHORITY for `plugins://` |
| Lifecycle operational | PASS | UPS-2 succession, retire/tombstone, import/export round-trips across three providers (F:14-3/3B gates) |
| Verification operational | PASS | verify/validate/audit/diagnostics/doctor green over live estates; golden/dark/integration suites |
| Provider abstraction operational | PASS | Filesystem/SQLite/Postgres configurable and demonstrated; behavioural equivalence (F:14-3B AC-B3-7..9, CG-C-9) |
| CLI operability operational | PASS | Full command estate incl. doctor/inspect/status/explain; operator workflows U-1..U-8 (F:14-3 accepted) |
| Object addressability operational | PASS | 45 declared classes mechanically verified against register authority (AC-21..26) |

**Section A disposition: PASS.**

## Section 4 — Understanding Layer Assessment (Checklist Section B, against D11/D12)

Binary PASS/FAIL cannot honestly hold every cell; per act §8 (accuracy over format),
**PARTIAL** is recorded where the binary would misrepresent. Deviation noted.

| Concept | Defined | Stored | Addressable | Behavioural | Evolvable |
|---|---|---|---|---|---|
| Perspective | PASS | PASS | PASS | **FAIL** (digest-proven zero effect; D12) | **FAIL** (UPS-9; DEFERRED route) |
| Lens | PASS | PASS | PASS | **FAIL** (no input surface) | **FAIL** (UPS-9) |
| Understanding | PASS | PARTIAL (demonstration path only) | PARTIAL (path-scoped identity, not CLI) | PARTIAL (echo replay; no interpretation) | **FAIL** (no re-evaluation; DEFERRED) |
| Engram | PASS | PASS | PASS | **FAIL** (content withheld; production is operator craft) | **FAIL** (no maturity; DEFERRED) |
| Confidence | PASS | PASS | PARTIAL (field, not object) | **FAIL** (invariant retrieval/discovery) | PARTIAL (rides UPS-2 succession) |
| Relationship | PASS | PASS | PARTIAL (embedded references) | **FAIL** (carried as data) | **FAIL** (binds to owning record) |

**Section B disposition: PASS as infrastructure objects (Defined/Stored/Addressable);
FAIL as behavioural capabilities (Behavioural/Evolvable).** This two-sided result
*is* the WTW-10 boundary — it validates AD-14-UL-C rather than contradicting the
commission.

## Section 5 — WTW Findings Register (Checklist Section C)

| Finding | Review determination | Basis |
|---|---|---|
| WTW-1 Understanding layer non-operational (Major) | **CONFIRMED** (refined by WTW-10) | D11/D12; digest, refusal and echo evidence |
| WTW-2 PSU-004 divergence (Major) | **CONFIRMED** (disposition in Section 7) | D3; `store.Persist([]byte)`; craft.go placeholders |
| WTW-3 VG-2 fail-closed content withholding (Moderate) | **CONFIRMED** | B-7 disclosures across both estates |
| WTW-4 Discovery scope excludes FA-PERSPECTIVE/FA-LENS (Moderate) | **CONFIRMED** | Content-free ECOS-F:6 denials |
| WTW-5 CLI-only integration boundary (Moderate) | **CONFIRMED** | D5; no programmatic surface exists |
| WTW-6 Documentation/register staleness (Minor) | **CONFIRMED** | D2 drifts; OP-3/OP-5 |
| WTW-7 Mesh machinery authorised-absent (Informational) | **CONFIRMED** | F14-ARCH-1 Option B; ADR-0150; absencecheck AB-1..7 |
| WTW-8 IA-05 echo demonstrator (Minor) | **CONFIRMED** | `cmd/understanding` echo producer |
| **WTW-9** | **NOT PRESENT IN RECORD** — no finding was ever filed under this identifier by execution or Authority; the checklist's WTW-1..10 range contains a numbering gap. Recorded honestly per act §8; no finding fabricated to fill it. Register hygiene observation **RV-1 (Minor)**. | Full-corpus grep of the tranche directory: zero occurrences |
| WTW-10 Infrastructure/Interpretation boundary (Major, programme-shaping) | **CONFIRMED** — Authority-recorded; review verification in Section 8 | D11+D12; AD-03 |

## Section 6 — D11/D12 Interpretation

Both matrices are **accepted as accurate, evidence-grounded and uninflated**:

- Every D11 cell cites contract anchors, transcript lines, digests, typed refusals or
  test assertions; DEFERRED is used only for AD-14-UL-3-routed capabilities; the
  FA-ENGRAM vs AD-14-ENGRAM-1 field-coverage table correctly discloses the Derived
  Assertions / Lenses / Evidence References gaps rather than claiming conformance.
- Every D12 row correctly concludes **zero behavioural effect** for understanding
  concepts and correctly credits authority/classification/estate-state/mechanism as
  the only behaviour-changing concepts. IBM-1..IBM-5 are answered from evidence, not
  narrative.
- Precision observations (non-blocking): **RV-2 (Minor)** — Understanding Services
  (WTW-10-B / AD-14-UL-3) has no dedicated D11 row; it folds under Understanding
  Generation / ECOS-UNDERSTANDING operability and should be named explicitly in the
  F:15 backlog. **RV-1 (Minor)** — the WTW-9 numbering gap (Section 5).
- D11+D12 jointly satisfy the AD-01/AD-02 bridge prerequisite. The AD-01 required
  determination is answerable from them: **all understanding concepts exist as
  infrastructure objects; none exists as a behavioural capability.**

## Section 7 — PSU-004 Divergence Assessment (Checklist Section D)

Posture assessed: **Identity** — absent on the record path (`store.Persist(document
[]byte)`, no identity on `CreateRequest`); **Roles** — absent (G-8); **Permissions** —
absent (classification-driven only); **Attribution** — placeholder Provenance/
Attribution at `craft.go` L192-196/L296-300; **Ownership** — registry authority
association realised at the admin plane (AUTH-1..9, 14 admin actions) but not on the
record path.

**Determination: NON-BLOCKING — ROUTED.**

Rationale: (1) F:14 is bounded by AD-14-UL-2 to infrastructure realisation — record-
path identity is not a commissioned F:14 deliverable; (2) the divergence is against a
platform decision, not against an ADR — zero ADR drift is recorded (D1); (3) the
divergence was disclosed by execution (D3/WTW-2) rather than discovered by review —
the truth-seeking instruction worked; (4) precedent exists for tracked
continuation obligations (F:13 CC-2/CC-3). It must **not** be silently closed: it
requires explicit Authority disposition — routed to F:15 commissioning (identity and
attribution underpin interpretive services and IL-1 confidence evaluation) or to a
dedicated decision act. Blocking F:14 closure on it would conflate an infrastructure
tranche with a programme-wide identity decision.

## Section 8 — WTW-10 Determination (Checklist Section E + act §5)

**Checklist Section E disposition: CONFIRMED** — WTW-10-A confirmed, WTW-10-B
confirmed, WTW-10-C confirmed ("Understanding Layer Defined but not Behaviourally
Realised" adopted; "Understanding Layer Missing" rejected — the layer is contract-
declared, registry-governed, addressable and verifiable).

- **WTW-10-R1 (infrastructure realised):** the ten WTW-10-A domains, item-for-item
  (Section 3 evidence table). These match the Authority's own WTW-10-A list exactly.
- **WTW-10-R2 (interpretive unrealised):** the ten WTW-10-B domains, item-for-item,
  each bounded by a named executable negative (D12 §2; Section 4 table).
- **WTW-10-R3 (proposed F:15 boundary):** all ten WTW-10-B items — Perspective
  Execution, Lens Execution, Interpretive Discovery, Understanding Generation,
  Understanding Services, Engram Production, Engram Maturity, Derived Assertions,
  Confidence-Aware Retrieval, Re-Evaluation — exactly matching AD-14-UL-3's
  provisional boundary. Recommended additions to carry alongside (from WTW-2, D11
  gaps and corpus negatives): record-path identity/attribution (PSU-004), roles/
  permissions posture, perspective/lens/engram content-visibility confirmation
  (WTW-3), Signal class disposition (IR-1), retired-content plane (G-3),
  programmatic integration surface (WTW-5). Each addition is a routed governance
  item, not silently inherited scope.
- **WTW-10-R4 (closure compatibility):** Yes — **Option A** of AD-03 §7 ("F:14
  Complete · F:15 Scope Boundary, with no further F:14 action") is compatible with
  the realised baseline and consistent with AD-14-UL-2 and AD-01 §7, **subject to
  the conditions in Section 10**. Option B (commissioning interpretive implementation
  into F:14) is available to the Authority but is not supported by the commissioned
  scope: no F:14 commission authored interpretive deliverables, and AD-14-UL-3
  already provisionally assigns the interpretive domains to F:15.

## Section 9 — F:14 Programme Implications

1. **F:14 can proceed to closure activities** on the infrastructure baseline: the
   realised estate satisfies the WTW-10-A scope; EC-14 criteria that reference mesh/
   federation/collaboration remain authorised-absent (F14-ARCH-1 Option B) and
   criteria referencing understanding operability must be read through the WTW-10
   boundary, not silently marked satisfied.
2. **Lattice 1.0 release-candidate positioning** must state: infrastructure-realised,
   understanding-defined — a human-operable addressable knowledge substrate whose
   understanding layer is built as objects and awaits behavioural realisation
   (IL-5). Anything else would overstate the release.
3. **The F:15 boundary is now evidence-complete:** AD-14-UL-3 (doctrine) + D11/D12
   DEFERRED/MISSING cells (evidence) + WTW-10-B (Authority determination) agree
   item-for-item. The F:15 opening commission can be drafted directly from D11/D12
   without further discovery work.
4. **The ECOS-F-14-DS scenario corpus** (review separately pending under
   AUTHORITY-ECOS-F-14-D-SCENARIOS-REVIEW-01) corroborates this report's evidence
   base and should be read as the behavioural reference for both the realised and
   the intended layers.
5. **Tracked-item register** for closure: WTW-1..WTW-10 (with WTW-9 gap noted),
   PSU-004 route, G-register items from the DS corpus, WTW-3/WTW-4 posture
   confirmations. No tracked item may be silently closed (F:13 CC-3 precedent).

## Section 10 — Recommended Authority Disposition

**Recommendation: PASS WITH CONDITIONS.**

Basis: all commissioned deliverables (D1–D12) exist and are evidence-grounded; the
commission's acceptance criteria AC-D-1..AC-D-10 are met or honestly bounded
(AC-D-7/8/9 PARTIAL with disclosed causes); all corroborating gates pass; zero ADR
drift; no Critical findings; governance discipline maintained throughout; and the
review's truth-seeking mandate produced a programme-shaping boundary (WTW-10) rather
than a defect. A straight PASS would understate the two Major items (WTW-2 PSU-004
divergence; WTW-1/WTW-10 interpretive boundary); RETURN FOR AMENDMENT is not
warranted — nothing filed is inaccurate or incomplete for its purpose.

**Proposed conditions:**

- **COND-A (PSU-004):** The Authority formally dispositions the PSU-004 divergence
  (route to F:15 commissioning or a dedicated identity decision). No silent closure.
- **COND-B (WTW-10):** The Authority selects Option A or Option B of AD-03 §7. If
  Option A, the F:15 scope boundary is formalised from AD-14-UL-3 + D11/D12 +
  WTW-10-B, including the Section 8 R3 additions as explicit routed items.
- **COND-C (tracking):** The WTW register (WTW-1..WTW-10, WTW-9 gap noted), the DS
  G-register and all posture-confirmations (WTW-3, WTW-4) remain explicitly tracked
  into F:14 closure artefacts; no tracked concern silently closed.
- **COND-D (release positioning):** Any F:14 release-candidate packaging states the
  WTW-10-C posture — infrastructure-realised, understanding-defined — and does not
  represent the Understanding Layer as behaviourally realised.

*End of ECOS-F:14:4 review report.*
