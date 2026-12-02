# ECOS-F-12-0-d5 — Tension Register
## Architectural Reconciliation Commission · ECOS-F:12:0

Tranche: ECOS-F:12 — Topology, Authority and Knowledge-System Architecture

Deliverable: D-5 of 7

Record class: **Commission analysis record.** This register is distinct from the Annex C contradiction register (AD-12-C-7). Contradictions are pairs of recorded positions that cannot both be canonical; **tensions** are open design pressures, evidence gaps, unproven hypotheses and governance exposures that do not take the contradiction form but materially shape determination work. Entries here are **analysis-grade**; routing is recommendation-grade for AUTHORITY-ECOS-F-12-0-REVIEW-01. Nothing here is closed, resolved or approved.

("Tension" is used in the programme sense throughout — see D-4 §2.2.)

---

## 2. Register

### TR-1 — Mesh-reduction hypothesis unproven

- **Subject:** working assumption A-6 — "mesh concerns may be reducible to sub-lattice concerns lifted across trust boundaries."
- **Evidence:** no topology model in the estate asserts or supports the reduction (D-2 §5.4); the mesh determination unit :12:7 exists partly because the A-3 evaluation found evidence that **intra-fabric mesh may exist without federation**, which cuts against a reduction-to-federation reading as well.
- **Status:** OPEN. Consequence if it stays unresolved: :12:7 must determine mesh independently, not as a derived view of sub-lattices.
- **Route:** :12:1 (hypothesis consummation) + :12:7 (independent determination).

### TR-2 — Intra-fabric mesh without federation

- **Subject:** the possibility that mesh semantics exist *inside* a single fabric, distinct from cross-boundary federation (the basis of the ratified A-3 split of :12:6/:12:7).
- **Evidence:** ADR-0129/0143 advertisement ∧ availability membership mechanics operate below any authority-boundary crossing; ADR-0155's federation test is authority-boundary crossing, not mesh shape.
- **Status:** OPEN — the two-posture split is ratified as structure, but the *content* boundary (what mesh is when no boundary is crossed) is undetermined.
- **Route:** :12:7.

### TR-3 — Registry architecture: alignment, not derivation

- **Subject:** assumption A-7 — "registry architecture is downstream of topology" is retained only as **alignment** (registry posture must align with the topology determination), not as derivation (registry design does not follow from topology alone).
- **Evidence:** RM-5 ("registry posture never grants authority"); RA-06 ("what is federated is exactly 'where', what is local is exactly 'meaning and authority'") — the registry carries meaning and authority locally, which topology does not determine.
- **Status:** OPEN as a standing discipline for :12:4.
- **Route:** :12:4.

### TR-4 — Discovery sequencing vs visibility-first posture

- **Subject:** assumption A-3 retained (discovery derives from addressing) while ADR-0156 records a **visibility model** that shapes what discovery can even see before addressing is exercised.
- **Evidence:** ADR-0133 visibility model; ADR-0156; the advertisement ∧ availability conjunction requires visibility state as an input to discovery mechanics.
- **Status:** OPEN — the :12:3 determination must place visibility explicitly in the addressing/discovery chain, or record why it is subordinate.
- **Route:** :12:3.

### TR-5 — Family-ownership evidence weakness

- **Subject:** the family-ownership inventory has **the weakest evidence trail in the estate** — an unrecorded act statement (charter Annex B-4: "flag, don't adopt silently").
- **Evidence:** registry-families pre-concern analysis lineage; auth-01 AUTH-01 finding that a historical contract-register ownership assertion exists but "verifying its authority basis remains open."
- **Status:** OPEN. Consequence: :12:4's ownership determinations (C-4, C-5) sit on the estate's thinnest evidence; the unit should attempt evidence recovery before determination, or record the gap explicitly.
- **Route:** :12:4 (+ :12:5 for cross-estate ownership).

### TR-6 — Trust is the thinnest raw material

- **Subject:** the entire PSU estate defers trust; the only mature trust records are the two ADR vocabularies (ADR-0134 fabric-trust; ADR-0157 registry-trust), which are parallel and non-interchangeable (C-10; F12-CR-8).
- **Status:** OPEN — :12:6/:12:7 must build their trust posture from two vocabularies over different objects, with no unified doctrine available or wanted.
- **Route:** :12:6 + :12:7 (joint mapping; route recorded in both).

### TR-7 — Protected concept Topology: no canonical definition, deferred authority workflow

- **Subject:** `concept:topology` has candidate owner wording only (TOP-01); no standalone canonical record; formal lexicon authority, topology stewardship, ownership act and promotion workflow **explicitly deferred** (TOP-02-C02, TOP-03-C01); all nine protected-concept semantic pairs Unresolved (topology-relationship-evidence-report).
- **Status:** OPEN — and **outside F:12's authority to resolve** (D-2 §4 quarantine; D-4 TD-1). The promotion workflow question is itself an open authority question.
- **Route:** none within F:12 — Annex D quarantine (TD-1) + flag for separate authority review (candidate OQ, D-6 §4).

### TR-8 — `concept:tension` Level-2 posture and preserved future-capability observation

- **Subject:** Level 2 (derived semantic construct) retained as working position; Level 3 not justified on present evidence; the future-capability observation (runtime identification/derivation of tension) is preserved but **no request is opened or approved**; interview closed with recorded unresolved outcomes; execution gate closed.
- **Status:** DORMANT-BY-RECORD — no F:12 action. Candidate F:13 backlog input only if a future capability request is separately commissioned.
- **Route:** F:13 backlog candidate (recommendation-grade).

### TR-9 — `concept:signal` unresolved and out of scope

- **Subject:** sig-01 interview open with ten responses pending; closure readiness not established; meaning, authority, contributing factors and recognition questions unanswered.
- **Status:** OPEN OUTSIDE F:12 — recorded to prevent absorption into :12:8's completeness determination. Signals relate to IA-06/IA-08 (C-12 adjacency) but the concept's semantic estate is not F:12 material.
- **Route:** none within F:12; separate documentation-discovery track.

### TR-10 — Positive authority-attribution gap

- **Subject:** the estate's authority doctrine is strong apophatically and weak cataphatically (D-3 §2/§7 AF-1): few positive records of *where authority lives*; auth-01 records ownership/review/approval/dispute-routing as Partially Answered or Unresolved under an active hold (AUTH-HOLD-01); delegation models exist but no applicable assignments are established.
- **Status:** OPEN. Consequence: determinations in :12:1/:12:3/:12:4/:12:5/:12:7 that require positive attribution may need layer-2 (Programme Authority) acts beyond the units' own determinations (D-3 §6/AF-7).
- **Route:** :12:5 (collaboration boundary) + :12:3 (issuance) + candidate OQ for Authority (D-6 §4).

### TR-11 — Lattice↔Chorais publication/authority boundary unknown

- **Subject:** the chorais documentation-discovery estate treats Lattice as a sibling corpus whose location "does not imply a shared deployment or implementation" (topology-evidence-report §Purpose); the chorais estate's own policy inputs are missing (G01, P0); publication readiness is staged at draft grade across the publication-review/staging estates; no authority boundary between the two estates' *published* surfaces is recorded anywhere.
- **Status:** OPEN — directly relevant to :12:5 (Collaboration Boundary Determination) and to the F12-RFC-REG-01 Lattice↔Chorais interoperability concern.
- **Route:** :12:5.

### TR-12 — O(n) read-path posture

- **Subject:** repository-state evaluation performs O(n) graph construction/traversal (AD-11-3-R6 lineage: accepted, SI-1-consistent, no optimisation required; future optimisation permitted through separately authorised derived-artifact work).
- **Status:** ACCEPTED-CARRIED — recorded so :12:8's completeness determination does not mistake the accepted posture for an unresolved gap.
- **Route:** :12:8 (posture acknowledgment) + F:13 if optimisation is ever commissioned.

### TR-13 — Digest-depth limitation carried into addressing work

- **Subject:** FL-C-1 (digest-depth limitation) binds any :12:3 addressing determination to carry the digest-depth statement obligation (charter §5.2).
- **Status:** CARRIED OBLIGATION — not new; listed so the register is the single open-item surface for :12:0's successor review.
- **Route:** :12:3.

---

## 3. Register Summary

| ID | Subject | Status | Route |
|---|---|---|---|
| TR-1 | Mesh-reduction unproven | OPEN | :12:1 + :12:7 |
| TR-2 | Intra-fabric mesh without federation | OPEN | :12:7 |
| TR-3 | Registry aligns with topology, not derived from it | OPEN (discipline) | :12:4 |
| TR-4 | Visibility-first vs addressing-derived discovery | OPEN | :12:3 |
| TR-5 | Family-ownership weakest evidence trail | OPEN | :12:4 (+ :12:5) |
| TR-6 | Trust thinnest raw material; two parallel vocabularies | OPEN | :12:6 + :12:7 |
| TR-7 | Protected concept Topology: definition and authority workflow deferred | OPEN — outside F:12 authority | Annex D quarantine; candidate OQ |
| TR-8 | `concept:tension` Level-2; future capability preserved, not requested | DORMANT-BY-RECORD | F:13 backlog candidate |
| TR-9 | `concept:signal` unresolved | OPEN OUTSIDE F:12 | none |
| TR-10 | Positive authority-attribution gap | OPEN | :12:5 + :12:3; candidate OQ |
| TR-11 | Lattice↔Chorais publication/authority boundary unknown | OPEN | :12:5 |
| TR-12 | O(n) read-path accepted posture | ACCEPTED-CARRIED | :12:8 acknowledgment |
| TR-13 | Digest-depth obligation | CARRIED OBLIGATION | :12:3 |

**Counts:** OPEN 8 · OUTSIDE-SCOPE/DORMANT 3 · CARRIED/ACCEPTED 2. No entry blocks the eight-unit shape (D-6).

---

## 4. Addendum (2026-12-01) — Interview-Corpus Deep Read

Following a full-depth re-inspection of the design-concerns interview corpus (topology session complete; tension session, closure record, TEN-R001/R002 and the level-2/3 analysis complete), three register entries gain recorded context. **No entry's status, route or substance changes.** Full context and citations: D-1 §6 (IA-1..IA-9, IB-1..IB-8).

- **TR-7 (context gain).** The topology interview records the concrete canonicalisation route the subject states is required before candidate wording may be treated as canonical — source-owner review; protected-concept review; lexicon inclusion or equivalent recorded authority act; discovery validation — with all remaining workflow details explicitly deferred (TOP-03/TOP-03-C01). The deferred workflow is now specified in outline but **unowned**, reinforcing the entry's outside-F:12-authority status and its intersection with candidate OQ-2.
- **TR-8 (context gain).** The tension closure record confirms: criteria A–D candidate necessary only; criterion E unresolved (P1 vs P2, no discriminating evidence); joint sufficiency unestablished; all four provenance-backed counterexamples Missing; no evidenced contribution mechanism; boundary distinctions (available vs achieved resolution; management vs resolution of shared applicability; absence vs non-increase) recorded as Draft; Level 3 deferred with recorded reconsideration triggers; execution gate closed with reopening only on materially new evidence. Status remains DORMANT-BY-RECORD; F:13 backlog candidacy unchanged.
- **TR-10 (second instance).** The tension closure record defers TEN-03 (review route) to a "governance workstream" **with no recorded recipient**, and TEN-02 records that no Tension-specific semantic authority has been identified. This is the second concrete instance of the positive-attribution gap (auth-01 was the first). A **candidate fourth OQ** — routing of the TEN-03 governance transfer — is flagged recommendation-grade for AUTHORITY-ECOS-F-12-0-REVIEW-01 (D-1 §6 IB-3); D-6's OQ set is unchanged pending the review act's decision.

---

## 5. Addendum (2026-12-01) — Website-Surface Inspection

At Programme Authority direction the `website` repository's Lattice surface was inspected (`website/lattice/`; website HEAD `e0da87e`, clean). One register entry gains recorded context. **No entry's status, route or substance changes.** Full inspection context: D-1 §7 (WA-1..WA-8).

- **TR-11 (context gain).** The published-surface question is no longer hypothetical: a generated Lattice documentation subsite exists at `website/lattice/generated/` (generator `docs-v1.1`, generated 2026-11-30, controlled by `website/lattice/publication-policy.json`), GitHub Pages-deployable at the `lattice/generated/` path within the existing Chorais site deployment, with an explicit separation record — *"The existing Chorais site and custom content are untouched. The deployable Lattice site is isolated under `lattice/generated/`."* The surface also implements publication-grade authority separation (owner/steward/review_owner/approval_authority as distinct nullable fields; "publication never promotes source authority"; AT-09/AT-15). TR-11 therefore now has an **implemented counterparty to review** under :12:5 rather than an abstract unknown: the boundary mechanism exists and operates, while the boundary's authority semantics remain undetermined — which is precisely the entry's open substance. Status remains OPEN; route :12:5 unchanged.
