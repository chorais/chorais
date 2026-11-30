# ECOS-F:10:1 — D-2: Reservation Disposition Package

> Deliverable of ECOS-F:10:1 — Boundary Ratification
> (commission AUTHORITY-ECOS-F-10-1-COMMISSION-01 §4 D-2; ratification
> scope only).
> Executor: Fugue agent · Date: 2026-11-30 · Read-only: no lattice writes.
> Commission obligation served: BQ-8 (AC-10-1-3).
> Subject: explicit Close / Carry / Strengthen disposition of the five
> standing reservations RV-1..RV-5 recorded by AUTHORITY-ECOS-F-10-0-
> REVIEW-01 §10.

## 1. Disposition summary

| Reservation | Subject | Disposition |
|---|---|---|
| RV-1 | M-8 not yet ratified | **CARRY** |
| RV-2 | F:12 claims remain deferred | **CARRY** |
| RV-3 | Packaging preconditions (repository-truth posture) | **STRENGTHEN** |
| RV-4 | Observability boundaries | **STRENGTHEN** |
| RV-5 | Single-node preservation | **CARRY** |

No reservation is CLOSED in this work unit: closing RV-1 would require
an Authority act (milestone ratification), and closing RV-2 would
require an F:12 determination — neither is available to a boundary-
ratification work unit. Both carryings are active, not passive: each
names exactly where and how the reservation completes.

## 2. RV-1 — M-8 not yet ratified — **CARRY**

- **Reservation content:** M-8 remains PROVISIONAL; although the
  Authority accepted the refinement direction (including M8-11/M8-12),
  the milestone does not become authoritative until formal boundary-
  ratification activity determines its final wording and acceptance
  model (:10:0 review RV-1).
- **Disposition: CARRY.** The boundary-ratification activity *is* the
  activity RV-1 anticipated, and its ratification half is now complete:
  D-3 produces the final candidate wording (adopted verbatim from the
  accepted :10:0 D-7 §2 — no modification) and D-4 produces the final
  acceptance model (M8-1..M8-12, all binding). What remains is the
  Authority's ratification act itself, which belongs to
  **AUTHORITY-ECOS-F-10-1-REVIEW-01**.
- **Completion condition:** RV-1 closes when the review ratifies the
  D-3 wording and D-4 acceptance model (or amends them). Until then,
  M-8 remains PROVISIONAL and no F:10 specification may cite M-8 as
  authoritative — only as "proposed, pending ratification at review".
- **Rationale against STRENGTHEN:** nothing can strengthen a pending
  Authority act; the work-unit side is complete.

## 3. RV-2 — F:12 claims remain deferred — **CARRY**

- **Reservation content:** nothing in :10:0 shall be interpreted as
  Identity / Snapshot Runtime / Sub-Lattice / Concurrency / Sharding /
  B-13 adoption; classification is not realisation; routing is not
  approval.
- **Disposition: CARRY.** The reservation is constitutional posture,
  not pending work: AUTHORITY-ECOS-F-12-MANDATE-REVISION-01 governs the
  review domain, and the tranche-opening act explicitly forbids lifting
  F:12 pauses. D-1 §8 reaffirms the classification matrix unchanged and
  the mesh/distributed-execution distinction verbatim.
- **Standing obligations this work unit adds:** (a) the ratified
  boundary estate must continue to treat every F:12-candidate interaction
  identification as a handoff note (HN-1..HN-3 posture); (b) no F:10
  specification may cite an F:12 candidate capability as a dependency.
- **Completion condition:** none within ECOS-F:10 — the reservation
  carries until the Authority opens F:12 review activity.

## 4. RV-3 — Packaging preconditions (repository-truth posture) — **STRENGTHEN**

- **Reservation content:** no disposition was made at :10:0, but
  platform packaging work must treat repository-truth posture as an
  explicit specification concern before :10:3 implementation activity
  begins (:10:0 review RV-3, responding to F10-R-5 and D-8 §7.1).
- **Factual advance (verified this session, read-only):** the lattice
  repository — which at :10:0 execution carried the uncommitted F:9
  realisation estate — is **clean at commit `ed01f50` ("ECOS-F-9
  changes"), with `go build ./...` PASS and REGENERATION GATE PASS
  (empty diff; Register Revision 14 unchanged)**. The concrete
  uncommitted-estate precondition named at :10:0 is **cleared at
  repository level**.
- **Disposition: STRENGTHEN.** The risk F10-R-5 (packaging-truth
  divergence, MEDIUM-HIGH) remains live as a *process* risk independent
  of commit state: packaged artefacts can still diverge from repository
  truth through stale builds, partial estates or unverified transports.
  The reservation is therefore strengthened from "executor observation"
  to a **normative specification precondition (SP-3)**:
  > **SP-3 — Repository-truth posture (packaging specification
  > precondition).** The :10:2 packaging specification (PS-5/PS-6) shall
  > include a repository-truth section defining: (a) the commit-state /
  > cleanliness posture a build must verify before packaging;
  > (b) mandatory recording of the REGENERATION GATE result and the
  > Register Revision identity in every package provenance record
  > (PB-12, OC-3); (c) the divergence-typed-failure behaviour when
  > packaged truth and repository truth diverge (fail-closed, PB-10).
- **Completion condition:** SP-3 discharges when the :10:2 packaging
  specification demonstrably includes the repository-truth section.

## 5. RV-4 — Observability boundaries — **STRENGTHEN**

- **Reservation content:** future observability specifications shall
  explicitly demonstrate that operational telemetry cannot become
  assessment input without Authority-ratified doctrine change (:10:0
  review RV-4, responding to F10-R-8).
- **Disposition: STRENGTHEN.** The reservation is elevated from review
  guidance to a **normative format-contract requirement (SP-4)**:
  > **SP-4 — Non-assessment marker (observability format-contract
  > requirement).** The :10:2 observability specification (PS-8) shall
  > define, in the record-format contract, an explicit non-assessment
  > marker carried by every operational/telemetry record, such that
  > consumption of a marked record as assessment, evaluation or
  > re-evaluation-triggering input by any estate is a detectable Class-X
  > violation (X-6) rather than an ambiguity. The dark test X-6 is the
  > enforcement surface; PB-11 is the doctrine anchor.
- **Rationale:** the drift risk is doctrine-sensitive (:10:0 RF-21); a
  documentation-level caution does not bound it. A typed, testable
  format contract converts the boundary from prose into evidence.
- **Completion condition:** SP-4 discharges when the :10:2 observability
  specification includes the marker in its format contract and the X-6
  dark-test obligation references it.

## 6. RV-5 — Single-node preservation — **CARRY**

- **Reservation content:** nothing adopted by :10:0 modifies SI-1;
  platform awareness of multiple estates remains distinct from
  distributed execution; the F:12 mandate-revision distinction remains
  binding.
- **Disposition: CARRY.** SI-1 is certified programme doctrine — a
  tranche work unit cannot and must not restate or re-ratify it; it
  carries as governing. The ratified estate already encodes the
  distinction at three levels: PB-7 (single-node posture, binding),
  AE-3 (addressing awareness permitted / execution awareness
  prohibited), and PB-10/PB-12 (fail-closed, no topology mutation).
- **Standing obligation this work unit adds:** the forthcoming
  evidence architecture (D-5) treats single-node preservation as a
  validation target surface (VT-10-8 posture: no F:10 artefact may
  introduce execution topology) — carried as validator-target
  framing, not as a new constraint.
- **Completion condition:** none within ECOS-F:10 — SI-1 governs
  until the Authority determines otherwise.

## 7. Disposition effects on the boundary estate

| Effect | Item | Where recorded |
|---|---|---|
| SP-3 normative precondition created | Repository-truth posture → :10:2 packaging spec | §4 |
| SP-4 normative format-contract requirement created | Non-assessment marker → :10:2 observability spec | §5 |
| Cornerstone designation | PB-2..PB-5 | D-1 §4.1 |
| Matrix reaffirmation | F:10/F:12 classification | D-1 §8 |
| M-8 final candidate produced (still PROVISIONAL) | D-3 | — |
| Acceptance model finalised (still pending ratification) | D-4 | — |

Both strengthened items (SP-3, SP-4) are **specification obligations**,
not implementation obligations: no executable surface is created by this
disposition package (commission §5 respected).

*End of D-2.*
