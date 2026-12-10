# RL1-L1 — Lens Trace Report

**Programme:** ECOS-F:16 — Operationalisation, Applications & Successor Validation (Tranche-16)
**Workstream:** T16-W2 — LRV2, Operational Understanding Validation
**Commission of record:** AUTHORITY-ECOS-F-16-LRV2-LENS-REALISATION-01-RL1 (§7)
**Addendum of record:** AUTHORITY-ECOS-F-16-LRV2-LENS-REALISATION-01-ADDENDUM-01 (§5 Lens Trace Report; boundary classification Structural Only / Operational / Operationally Influential)
**Status: CANDIDATE — awaiting Authority disposition. Executor deliverable; never self-ACCEPTED.**
**Date:** 2026-12-10
**Investigation posture:** read-only trace over the existing lens path. Lattice HEAD: `c071e980`.

---

## 1. Purpose

ADDENDUM-01 §5 requires a minimum trace path
**Descriptor → craftLens → internal/lens → generation.Conditioning →
Understanding → Proposal → Candidate → Governance** with each hop classified
**Structural Only**, **Operational**, or **Operationally Influential** —
identifying where lens behaviour lives and where it currently reaches
understanding formation (AC-RL-3, AC-RL-13).

## 2. Trace Of Record

Existing lens path (pre-realisation), using the descriptor-driven lens-chain
carriage of the accepted evidence chain construction:

| # | Hop | Location | Classification | Basis |
|---|---|---|---|---|
| 1 | Descriptor declares lens ids | `internal/descriptor/descriptor.go:212` (`Lenses []string`) | **Structural Only** | Ids only; no vocabulary carriage |
| 2 | `craftLens` crafts FA-LENS records | `cmd/lrv/main.go:1362–1389` | **Structural Only** | Every id → identical elevate posture (BS-1); lens identity is provenance, not behaviour |
| 3 | Lens load + validation | `internal/lens/lens.go` (`Load`, `Validate` incl. `Vocabulary` boundary preservation `:230–239`) | **Structural Only** | Vocabulary validated, never consumed (BS-2; disclosed gap `lens.go:63–64`) |
| 4 | RS-5 chain execution | `internal/lens/execute.go`, `stages.go` — IES posture accretion across six IA-05 §4.4 dimensions, governance threshold constraints after every stage | **Operational** | Real runtime execution; governance-gated; replay-pinned |
| 5 | Conflict handling | `internal/lens/conflict.go` (ADR-0123 D5) | **Operational** | Executes when conflicts arise; today's uniform posture minimises conflict surface |
| 6 | RS-6 interpretive synthesis | `internal/lens/synthesis.go:158` `Synthesise` | **Operational** | Forms the synthesis of record |
| 7 | Digest-mediated hand to generation | `internal/generation/goal.go:105` `ResolveReasoningGoal(s *lens.Synthesis)` | **Operational** (digest-level) | Lens execution state reaches generation only via synthesis digests |
| 8 | Conditioning carries lens chain | `internal/generation/provider.go:91` (`LensChain []string`) — constructed `cmd/lrv/main.go:889` | **Structural Only** | Ids only; no vocabulary/posture content (BS-3) |
| 9 | Conditioned document mentions lens chain | `internal/generation/echo.go` `executeConditioned` — `"PI-2 lens chain: chain X → Y"` id string in Reasoning Trace | **Structural Only** | Lens identity is *disclosed*, not *consumed*: document content does not vary with lens vocabulary |
| 10 | Proposals → Candidates → Governance handoff | `internal/generation` (`GenerateProposals`, `GenerateCandidates`, `GenerateGovernanceHandoff` — `cmd/lrv/main.go:1007–1022`) | **Operational** (downstream of any upstream influence) | Proposal/candidate/governance estates inherit whatever the understanding document carried |

## 3. Boundary Determination

- **Where lens behaviour lives:** `internal/lens` (runtime) — genuinely
  operational machinery with governance thresholds, conflict execution and
  replay pins.
- **Where lens behaviour currently stops:** hop 7/8/9. The synthesis digest is
  the sole influence channel into understanding; the conditioning bundle and
  the conditioned document carry lens *identity*, never lens *vocabulary*.
- **The influence gap (the RL-1 target):** hops 8–9 are where the lens
  analogue of PI-1..PI-5 must land — lens vocabulary carriage entering
  `generation.Conditioning` and being consumed by the conditioned document
  derivation — so that two lens executions differing only in declared
  vocabulary produce differing, attributable, replayable understanding
  (AC-RL-1, AC-RL-7).
- **Where lens behaviour does NOT live:** no operational surface outside
  `cmd/lrv` executes any understanding stage (BS-4) — addressed by the RL1-D2
  §5 `lattice understand` recommendation (RL1-O1).

## 4. Answer To ADDENDUM-01 §5

The lens path is **Operational through hop 7 and Structural Only from hop 8
onward**: lens execution is real, but lens *influence* on Understanding,
Proposal, Candidate and Governance Intake is currently mediated by digests
and id strings only. Lens semantics are **not** trapped in the harness —
they are trapped in the *machinery-lens boundary*: declared vocabulary exists
(FA-LENS `Vocabulary`) but no runtime consumption exists to carry it into
generation. That boundary is exactly what RL1-D3 realises (D-L1/D-L2
placements, RL1-D2 §3).

## 5. Traceability

Cross-references: RL1-D1 (BS-1..BS-5, §2 hop citations), RL1-D2 §3 (D-L1/D-L2
realisation placements), RL1-D3 (realisation targets hops 8–9), RL1-D4
(differential evidence across hops 9–10), RL1-D5 (LRV2-D9 crosswalk rows),
RL1-D6 (AC-RL-3/13 assessment).
