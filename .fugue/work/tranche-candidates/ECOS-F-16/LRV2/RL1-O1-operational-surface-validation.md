# RL1-O1 — Operational Surface Validation

**Programme:** ECOS-F:16 — Operationalisation, Applications & Successor Validation (Tranche-16)
**Workstream:** T16-W2 — LRV2, Operational Understanding Validation
**Commission of record:** AUTHORITY-ECOS-F-16-LRV2-LENS-REALISATION-01-RL1
**Addendum of record:** AUTHORITY-ECOS-F-16-LRV2-LENS-REALISATION-01-ADDENDUM-01 (§6 Non-LRV Validation Requirement; §7 Operational Surface Test; §8 AC-RL-8..14)
**Status: CANDIDATE — awaiting Authority disposition. Executor deliverable; never self-ACCEPTED.**
**Date:** 2026-12-10
**Execution posture:** four-arm operational-command-surface differential against one shared estate. Lattice HEAD: `c071e980`.

---

## 1. Purpose

ADDENDUM-01 §6 prohibits validating RL-1 solely through `cmd/lrv`; §7 requires an evidenced
answer to: **"If cmd/lrv disappeared, would lens behaviour survive?"**

## 2. Design Of Record

- **Surface:** `cmd/lattice understand` — the Operational Command Surface, sharing no code
  path with the cmd/lrv validation harness.
- **Estate:** `LRV2-RL1/run-01/rl1-o1/estate/` — crafted once by a plain cmd/lrv run with
  `-lenses lens-governance,lens-operational,lens-preservation`. The harness's only role was
  **record declaration**: one FA-PERSPECTIVE (`fa-perspective-lrv-ex-k1-harness`) and three
  FA-LENS records, each carrying its `Vocabulary` section (`target_class: FA-LENS-VOCABULARY`
  entries). Craft journal sha256 `6f0bf21f…3dc8ff6e` (harness digest `0ea1f38a…8ce8db4`).
- **Four arms** against the SAME estate, same perspective, same question, same evidence ids,
  same `-confidence 0.86,0.75,0.91` — only `-lenses` differs.
- **Evidence ids:** 7 declared FA-ASSERTION references, deliberately vocabulary-term-bearing
  (`asrt-lrv-authority-approval-01`, `asrt-lrv-stewardship-lineage-01`,
  `asrt-lrv-restart-failure-01`, `asrt-lrv-availability-observability-01`,
  `asrt-lrv-archive-snapshot-01`, `asrt-lrv-retention-continuity-01`,
  `asrt-lrv-neutral-posture-01`). Declared-reference posture: consumed verbatim, no estate
  existence check (posture of record, disclosed).
- **Why lens behaviour survives cmd/lrv's absence:** `lattice understand` loads lens records
  from the estate via `lens.Load`, resolves vocabulary semantics via `internal/lens`
  (`lens.ResolveVocabulary`), and influences understanding formation via `internal/generation`
  conditioning (echo.go `executeConditioned`, gated inside `len(cond.LensVocabularies) > 0`).
  Only record *declaration* ever lived in the harness — any operational surface can declare
  records.

## 3. Observed Behaviour (captures in `run-01/rl1-o1/`)

| Arm | Capture sha256 | PI-2 | LV-1 carriage | Notices |
|---|---|---|---|---|
| nolens | `c99f59f4…706e4c1c` | `empty-chain Serial posture` | none | none |
| governance | `e89ce872…030912ff` | `chain lens-governance` | `(authority, stewardship, approval, challenge, review, lineage)` | `lens-governance:authority\|approval` on `…authority-approval-01`; `lens-governance:stewardship\|lineage` on `…stewardship-lineage-01` |
| operational | `b08a5ab8…1521ae478` | `chain lens-operational` | `(recovery, availability, restart, failure, observability)` | `lens-operational:restart\|failure` on `…restart-failure-01`; `lens-operational:availability\|observability` on `…availability-observability-01` |
| preservation | `98d5453c…592c45ea` | `chain lens-preservation` | `(archive, snapshot, retention, recovery, continuity)` | `lens-preservation:archive\|snapshot` on `…archive-snapshot-01`; `lens-preservation:retention\|continuity` on `…retention-continuity-01` |

- Matched notices appear **in both findings and proposals** (`through lens vocabulary notice
  <lens>:<term>|<term>`), covering all seven items in every lens arm — unmatched items carry
  explicit **absence disclosure** ("no declared lens vocabulary match (absence disclosed)").
- The no-lens arm shows no carriage line and no notices: lens influence is additive disclosure,
  never fabricated.

## 4. Stage Digests — The Pure Differential

Because all four arms share ONE perspective record, the descriptor-run naming artefact
(RL1-D4 §5) is absent here:

| Stage | Across arms |
|---|---|
| Goal digest | **identical** — `f14b1e5f…acc339c` |
| Strategy digest | **identical** — `cf51d6f3…9dbad7` |
| Working set digest | **identical** — `2c7105e5…a2adc65` |
| Result digest | **differs per arm** — nolens `fd1c3620…fe886`, gov `72d297a9…70c37`, op `ca5abc32…be444`, pres `d1817cdb…56cc` |
| Document digest | **differs per arm** — nolens `82c522e5…02b0e5a`, gov `b6c1657f…0405ac`, op `98326341…f762be`, pres `43350a5d…2e94c7` |

Full values in `run-01/rl1-o1/operational-surface-analysis.yaml`. **Every delta on this
surface is purely lens-attributable**: identical perspective, identical goal, identical
strategy, identical working set — only the lens chain differs, and the understanding result and
document diverge accordingly.

## 5. Findings

| # | Finding | AC |
|---|---|---|
| RL1-O1-F1 | Lens behaviour survives entirely outside cmd/lrv: persisted FA-LENS records → `lens.Load` → `internal/lens` vocabulary resolution → `internal/generation` influence. | AC-RL-8, AC-RL-10 |
| RL1-O1-F2 | With perspective held byte-identical, Goal/Strategy/Working-Set digests are identical and Result/Document digests differ per arm — every delta is purely lens-attributable. | AC-RL-1, AC-RL-2, AC-RL-12 |
| RL1-O1-F3 | Statement-level evidence: notices in findings and proposals, absence disclosed on all unmatched items; perspective conditioning text likewise visible verbatim outside cmd/lrv. | AC-RL-7, AC-RL-9, AC-RL-13, AC-RL-14 |
| RL1-O1-F4 | Empty chain honestly reported (no carriage, no notices) — lens influence is additive disclosure, never fabricated. | AC-RL-5 (auditable) |

## 6. Realisation Boundary (RB-2 gate)

- **No Go implementation was created or modified during or after the evidence runs** within
  this deliverable. The estate was crafted with the amended, verified code (D-L3 amendment
  provenance in RL1-D3 and RL1-D4 §7). HEAD unchanged: `c071e980`.
- Architecture protection: replay/recovery/governance/lineage doctrine untouched.

## 7. Determination (proposed, for Authority ratification)

**"If cmd/lrv disappeared, would lens behaviour survive?" — YES.** The same estate, consumed
by an operational surface sharing no code path with the harness, produced lens-dependent,
vocabulary-attributable, absence-disclosed understanding formation. AC-RL-8..14 are evidenced
at the operational surface.

## 8. Traceability

Companions: RL1-D4 (descriptor differential), RL1-D3 (realisation + placement review),
RL1-D1/D2/P1/L1 (investigation set), RL1-D6 (AC assessment), RL1-D5 (RTM/CEM/LRV2-D9 rows).
