# LRV-PE-D5 Perspective Difference Report

**Status: CANDIDATE — awaiting Authority disposition.**

Parent Commission: AUTHORITY-ECOS-F-15-LRV-PERSPECTIVE-EXECUTION-01 (§8: comparative report requirements).
Report artefacts of record (executor-emitted, on disk):

- Execution leg: `lattice/tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/LRV-H1/journal-exk1-perspectives.yaml` — SHA-256 `042f05224b2dc2a0b30ea11ebe3238ca76f72b5bcfad82a1a6701392a134e945`
- Replay leg: `lattice/tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/LRV-H1/journal-exk1-replay-perspectives.yaml` — SHA-256 `0a37f1fad0df486236963b36cc0a797c0976e5fd632aac1e914237a93454a1c3`

Executor: Zed.

---

## 1. Comparative Outcomes (commission §8 estates)

| Compared Estate | Verdict | Basis |
| --- | --- | --- |
| Perspective Execution | **Different** | digest equality over 3 perspective executions |
| Understanding Result | **Different** | digest equality over 3 perspective executions |
| Proposal Estate | **Different** | digest equality over 3 perspective executions |
| Candidate Estate | **Different** | digest equality over 3 perspective executions |
| Governance Intake | **Different** | digest equality over 3 perspective executions |

Per-estate recorded digests (from the report of record):

| Estate | `observational` | `historical-interpretation` | `modern-scientific-interpretation` |
| --- | --- | --- | --- |
| Perspective Digest | `bb82fc82…1f3f` | `f61784c3…c50a` | `baed548c…c4fb` |
| Understanding Result Digest | `ca9508de…14ff` | `64a776cd…32a5` | `a20d2a48…4e75` |
| Proposal Estate Digest | `1664d47c…861d` | `6f382f80…9c15` | `7faf9753…6314` |
| Candidate Estate Digest | `022200aa…2119` | `31165b27…abca` | `cd816a27…d0599` |
| Governance Intake Digest | `afabaa7e…3697` | `a95db2f3…8e053` | `4a8c6e34…8b486` |

(Full 64-hex digests are in the report artefacts and in LRV-PE-D3 §3; abbreviated here for legibility.)

## 2. Honest Reading of the Difference — Executor Observation

All five estates compare **Different at digest level**, and the executor records why without embellishment: the declared perspective enters the lineage at exactly one point — the perspective-record identity — and that identity propagates through the realised digest chain (perspective execution → working set → weighted evaluation → lens → interpretive synthesis → goal digest → strategy → provider → proposals → candidates → governance). Every downstream digest therefore covers perspective-bound lineage. **The difference is lineage-level and provable; it is not fabricated** (AC-PE-9).

Equally recorded: the estates are **structurally parallel in content shape**. Each perspective produced 4 findings · 4 proposed assertions · 0 proposed relationships · 4 proposals · 4 candidates · 0 raised citations · 11/11 replay entries Reproduced. The report includes these counts precisely so an independent reviewer can see both facts at once: perspective identity provably diverges the lineage, while the declared evidence corpus drives a parallel estate shape. Whether "perspective-specific outputs differ" (AC-K1-11) is satisfied by lineage-level divergence — or requires content-level divergence, which the current deterministic provider posture does not produce — **is the Authority's determination, not the executor's**. Both readings are evidenced; neither is narrated into a conclusion.

## 3. Verdict Vocabulary Discipline

- `Identical` / `Different` — derived purely from recorded digest equality (R6 of PE-D2).
- `Contradictory` — **reserved and never emitted here.** It requires a recorded contradiction surface; the journal of record exposes relationship counts only (no relationship classes). Deriving Contradictory from count-only data would fabricate a contradiction — prohibited by AC-PE-9. Disclosed in every report emitted.
- No verdict was narrated, overridden or reconciled. The descriptor's `contradictions_visible: true` expectation is carried by the runtime's candidate estate (parallel candidates, none merged) — the same posture accepted at S4 for EK-4.

## 4. Independent Reviewer Accessibility

The report is a standalone YAML artefact. From it alone, without runtime, source or re-execution, a reviewer can answer: which perspectives executed (§ Declared Perspectives / Perspective Records), what each produced (per-estate digests and counts), what governance received (Governance Intake Digests; boundary recorded in each journal), whether the executions replay (Replay Reproduced/Diverged counts), and on what basis each verdict was derived (Basis lines). IR-1..IR-10 remain answerable per perspective journal.
