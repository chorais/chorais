# ECOS-F:10:0 — D-8: Authority Recommendation Package

> Deliverable of ECOS-F:10:0 — Platform Surface Definition Review
> (commission AUTHORITY-ECOS-F-10-0-COMMISSION-01 §4 D-8; review only).
> Executor: Fugue agent · Date: 2026-11-30 · Read-only: no lattice writes.
> Commission obligation: recommend specification sequence, work-unit
> structure, implementation sequence and certification structure
> (AC-10-0-9).

## 1. Answers to the governing questions (Q1..Q8 — consolidated)

| Q | Answer (by deliverable) |
|---|---|
| Q1 — What is a Platform Surface? | Operator-facing control point making the validated estate deployable/configurable/operable without modifying capability semantics; membership test D-1 §2; taxonomy PS-1..PS-8 (D-1 §3) |
| Q2 — Which surfaces does production operation require? | PS-1, PS-2, PS-4, PS-5, PS-7, PS-8 for all three estates, plus PS-3 (authentication) and PS-6 (distribution) per the estate table (D-1 §4; D-3 §3) |
| Q3 — What is explicitly outside F:10? | E-1..E-12 (D-2 §2); surface-level exclusions D-1 §5 |
| Q4 — Authentication vs Identity boundary | Platform authentication = operator legitimacy (F:10 PS-3); identity architecture = F:12 F12-A candidate; PB-3; facet split D-4 §2.1 |
| Q5 — Operational control vs Governance | Operational control acts on governance-created state; never creates governance state (D-2 §4); enforced via OB-1..OB-6 (D-5 §4) |
| Q6 — F:10 vs F:12 allocation | Classification matrix D-4 §2.7 — Identity, Snapshot Runtime, Sub-Lattice, Concurrency, Sharding, B-13 all F:12 (facet splits noted); none Future/Out-of-Scope |
| Q7 — Governing milestone | M-8 Platform Operational Readiness, refined wording proposed (D-7 §2), with refined M8-1..M8-10 + M8-11/M8-12 |
| Q8 — How to demonstrate readiness | Evidence map D-7 §4 + validator-target frame D-7 §5; dark-test estate X-1..X-9 as load-bearing negative verification |

## 2. Recommended work-unit structure for the remainder of F:10

Following the accepted F:9 pattern (boundary → specification →
realisation → certification → validation), with F:10's reduced
complexity relative to F:9 (no new capability semantics — surfaces
only):

| Work unit | Role | Status |
|---|---|---|
| :10:0 — Platform Surface Definition Review | This work unit — scope/boundary/milestone definition | EXECUTED — AWAITING AUTHORITY REVIEW |
| :10:1 — Boundary Ratification | Ratify the D-1..D-6 estate (PS taxonomy, PB constraints, C/S/X classes, operator model, risk register) into the governing F:10 boundary estate | PROPOSED — NOT OPENED |
| :10:2 — Platform Surface Specification | Normative specification of PS-1..PS-8 (including D-7's M8 refinement ratification) | PROPOSED — NOT OPENED |
| :10:3 — Surface Realisation | Implement the surfaces against the actual lattice estate (CLIs, configuration plane, packaging) | PROPOSED — NOT OPENED |
| :10:4 — Verification and Behavioural Evidence | Golden/dark/integration corpora incl. X-1..X-9 dark estate; evidence classes for certification | PROPOSED — NOT OPENED |
| :10:5 — Certification Assembly | Assemble the M-8 certification estate; validator-target matrix (VT-10-1..7) | PROPOSED — NOT OPENED |
| :10:V-01 — Independent Validation | Adversarial validation of the M-8 claims | PROPOSED — NOT OPENED |

**Sequencing recommendation:** :10:1 should be commissioned next
(AUTHORITY-ECOS-F-10-1-COMMISSION-01, as anticipated by the :10:0
commission's successor direction) so the ratified boundary estate
precedes specification, mirroring the F:9 :9:1 → :9:2 sequence that
produced a clean, reviewable specification estate.

## 3. Specification-sequence recommendation (within :10:2)

1. Configuration model first (PS-2) — it is the dependency root for
   deployment, secrets and operations.
2. Packaging/distribution second (PS-5/PS-6) — it consumes
   configuration and anchors reproducibility (OC-3).
3. Deployment third (PS-1) — consumes packaging.
4. Authentication/secrets fourth (PS-3/PS-4) — constrain the operator
   plane over deployed instances.
5. Operations/observability fifth (PS-7/PS-8) — largest surface, fewest
   unknowns once the above are fixed.

Rationale: each specification step consumes only previously specified
surfaces, keeping the dependency chain acyclic and reviewable.

## 4. Implementation-sequence recommendation (within :10:3)

Mirror §3 in the same order, with the invariant that **no surface is
implemented until its dark-test obligations (X-1..X-9 subset) are
written as failing specifications** — the T-DARK-first discipline that
the F:9 estate demonstrated (15/15 → 17/17 test estates with dark
corpora as first-class members).

## 5. Certification-structure recommendation (within :10:5)

- Certification consumes the behavioural-evidence classes produced at
  :10:4 (golden, dark, integration, progression-equivalent: "operational
  progression" of platform state).
- CP-4 floor: F:10 is CP-4 extension work through additional
  demonstrations (deployment/config/auth/packaging demonstrations over
  the certified estate) — **no new certification family; CP-5 DOES NOT
  EXIST** (reaffirmed; D-2 E-12).
- Certification must re-demonstrate CP4-C1..CP4-C8 continuity on the
  platform plane (especially C-replay and C-boundary components).
- The validator-target matrix VT-10-1..VT-10-7 (D-7 §5) constitutes the
  prepared validation estate for :10:V-01.

## 6. Handoff notes to F:12 (interaction identifications only)

Recorded per D-4 — not capability obligations, not realisations:

| Note | Concern | Content |
|---|---|---|
| HN-1 | Identity (F12-A) | Packaging/distribution may later need signed-artefact provenance — an identity-adjacent need; PS-6 is designed to admit it without foreclosing its design |
| HN-2 | Sub-Lattice (F12-B) | Distribution integrity records may later need estate-scoped naming; PS-5/PS-6 formats should not assume a singleton estate |
| HN-3 | Snapshot Runtime (F12-A) | Artefact reproducibility discipline (OC-3) preserves the future option of a snapshot runtime without prejudging its semantics |

## 7. Risks and observations for Authority attention

1. **F10-R-5 (packaging-truth divergence) is the highest-rated new
   risk** (MEDIUM-HIGH): the lattice repository currently carries the
   uncommitted F:9 realisation estate (~44 uncommitted entries). Until
   the F:9 estate is committed, F:10 packaging work must treat
   repository-commit state as a precondition. **Recommendation:** the
   Authority may wish to record estate-commit disposition as a
   programme-level consideration before :10:3 implementation begins.
   (Executor observation; no action taken — read-only posture.)
2. **M8-11/M8-12 additions** are executor-proposed; if adopted, the
   certification estate at :10:5 must include them from the start
   (retrofitting acceptance conditions after realisation is the F10-R-1
   pattern at certification scale).
3. **Namespace posture:** no new namespace registration is recommended
   at this stage. If :10:3 produces executable surface machinery, a
   namespace recommendation (candidate: `ecos/platform`) may arise at
   :10:4/:10:5 — deferred to evidence, per the F:9 precedent that
   namespace registration follows demonstrated executable behaviour.
4. **No CR-3 route proposed.** No conflict with the Register, CP-4
   floor, SI-1, or any standing pause was identified in this review.

## 8. Recommended next Authority actions

1. **AUTHORITY-ECOS-F-10-0-REVIEW-01** — submission review of this
   :10:0 estate (D-1..D-8 + execution record), disposing AC-10-0-1..10
   and SC-1..5, and determining the adoption questions raised in
   D-1 §6, D-2 §6, D-3 §5, D-4 §4, D-5 §5, D-6 §4, D-7 §6.
2. Subject to acceptance, **AUTHORITY-ECOS-F-10-1-COMMISSION-01** —
   Boundary Ratification (:10:1), per §2 above.

*End of D-8.*
