# ECOS-F:9:6 — D-1: M-7 Traceability Matrix

> Work unit: ECOS-F:9:6 — Certification Assembly. Commission:
> AUTHORITY-ECOS-F-9-6-COMMISSION-01 (EFFECTUAL UPON ISSUE, received
> verbatim 2026-11-27, filed unmodified in this directory).
> Deliverable D-1. Executor: Fugue agent · 2026-11-27. ASSEMBLY
> grade — consumes accepted estates only; creates no capability, no
> behaviour, no validation, no doctrine (traceability shape follows
> CEM-9-3 / the :8:10 precedent).

## 1. Method

Each milestone claim M7-1..M7-10 (consumed verbatim from
AUTHORITY-M-7-DEFINITION-01) is mapped to its governing
specification, accepted implementation, produced evidence, committed
tests, repository references and the Authority determinations that
ratify them. Every cell references accepted records — nothing is
invented.

## 2. Traceability matrix

| Claim | Specification | Implementation | Evidence | Tests | Repository | Authority determination |
|---|---|---|---|---|---|---|
| **M7-1** Realised RE-EVALUATE capability exists | REQ-9-01..10 (:9:2 D-1; :9:2 review AD-2) | `internal/reeval` Engine — 4-stage pipeline (:9:4 D-1) | EV-9-B-1 live executions; EV-9-B-3 reproductions (:9:4) | reeval T-GOLD-1, T-INT-1/2 | `lattice/internal/reeval/` | :9:4 review RF-2/AD-6/AD-7 — S-1 at executable grade |
| **M7-2** Understanding consumable as re-evaluation input | RI-1; A-1..A-7 (:9:2 D-2); UCC-9-1..7 (:9:3 D-4) | Engine input classes; `integration.go` BuildRequest pinning (:9:5 D-5) | EV-9-B-2 understanding-consumption executions; EV-9-B-5 (:9:5) | reeval T-INT-1; lifecycle T-GOLD-2, T-INT-2 | `lattice/internal/reeval/inputs.go`, `internal/lifecycle/integration.go` | :9:4 RF-5; :9:5 RF-4/AD-11 |
| **M7-3** Deterministic outcomes for equivalent inputs | REQ-9-03; SCR-9-4; SCH-9-4 (:9:2 D-1; :9:3 D-2) | Engine determinism; machinery determinism | EV-9-B-3 deterministic reproductions (:9:4) | reeval T-GOLD-2; lifecycle T-PROG-2; byte-reproducible CLIs | `internal/reeval`, `internal/lifecycle` | :9:4 RF-8 (determinism); :9:5 RF-3/RF-6 |
| **M7-4** Provenance-traceable re-evaluation | REQ-9-02/06; NSR-4 (:9:2 D-5); SPR-9-2 (:9:3 D-3) | CR-5 lineage across engine + machinery records | EV-9-C-3 audit-chain evidence (:9:5); :9:4 provenance integration | reeval T-INT-4; lifecycle T-INT-4, T-PROG-1 | `internal/lifecycle/progression.go`, `review.go` | :9:4 RF-8 (provenance estate); :9:5 RF-3 |
| **M7-5** Never persists trust content | REQ-9-07; NSR-3; PO-3 (:9:2); UCC-9-5 (:9:3 D-4) | FF-10 use-point trust; no trust persistence anywhere | EV-9-C-2 trust-separation evidence (:9:4 partial + :9:5) | reeval T-DARK-3; lifecycle T-DARK-4 | `internal/reeval` trust gate, `internal/lifecycle/review.go` | :9:4 RF-8; :9:5 review AD-7 (open-review posture) |
| **M7-6** Replay doctrine respected | REQ-9-08 (:9:2); RP-1..RP-6/FM-1..FM-5 lineage | Fully pinned replay context; nil-resolver fail-closed | EV-9-B-3; replay evidence (carried == recomputed, match=true) | reeval T-DARK-2, T-INT-5; lifecycle T-INT-3 | `internal/reeval` replay estate | :9:4 RF-7 |
| **M7-7** Boundary doctrine respected | NSR-5 (:9:2 D-5); BPC-9-1..6 (:9:3 D-4); B-1..B-5 lineage | Boundary scans at carriage; typed refusals | EV-9-X-1..X-3 (:9:5); EV-9-X-4 (:9:4) | reeval T-DARK-4; lifecycle T-DARK-3/5 | `internal/lifecycle/integration.go`, `admission.go` | :9:4 RF-8/AD-11..12; :9:5 RF-3/AD-15..16 |
| **M7-8** Governed, auditable lifecycle progression | SPR-9-1..6; RST-9; RVW-9 (:9:3 D-3) | Five canonical stages; monotonic (non-decreasing) audit | EV-9-B-4 progression evidence; EV-9-C-3 audit evidence (:9:5) | lifecycle T-GOLD-3, T-PROG-1, T-PROG-2 | `internal/lifecycle/progression.go`, `review.go` | :9:5 RF-3/AD-12 — materially supported at implementation grade |
| **M7-9** No distributed execution required | NSR-6; REQ-9-09 (:9:2); A-6 | Single-node posture; governed consumption of distributedly-originating artefacts | Zero-machinery posture (CR-9 ΔR registers) | reeval T-DARK-4/5; lifecycle T-DARK-5 | whole-estate scans | :9:4 AD-11; :9:5 AD-15; RC-9-0-1 disposition |
| **M7-10** Independent validation confirms | CEM-9-5 (:9:3 D-5); D-7 of this work unit | — (validation stage) | EV-9-V-1..3 (**not yet produced**) | — | `.fugue/.../ECOS-F-9-6-d7-validation-package.md` | **PENDING :9:V-01** (:9:5 AD-14) |

## 3. Coverage statement

- M7-1..M7-9: every claim has specification, accepted implementation,
  produced evidence, committed passing tests and an Authority
  determination — full traceability chain present.
- M7-10: specification and target defined (:9:3 CEM-9-5; D-7 of this
  assembly); evidence deliberately absent pending :9:V-01 — the
  absence is a planned stage boundary, not a gap.

## 4. Finding

**F-9-6-D1-1.** All ten M-7 achievement conditions are traceable from
specification through implementation, evidence, tests and repository
references to Authority determinations. Nine conditions are fully
traceable at implemented grade; M7-10 is traceable to its validation
target. AC-9-6-2 served.

*End of D-1.*
