# LRV-H1-D3 — Digest & Replay Specification

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Acts: AUTHORITY-ECOS-F-15-LRV-ADDENDUM-03 (§4 hash requirements, §5 replay requirements) + AUTHORITY-ECOS-F-15-LRV-S3B-COMMISSION-01 (§6 digest model, §7 replay requirements, §11 AC-H1-2/6/8) -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 LRV · **Stage:** S3b — deliverable LRV-H1-D3
- **Status:** CANDIDATE — executed 2026-12-07; commission receipt at session-log §191; execution receipt at §192
- **Convention:** every digest is a 64-character lowercase hex SHA-256. Envelope-derived digests use the established runtime convention (SHA-256 over canonical `key\x00value\x00` digest lines in fixed order). Malformed digests are refused at the setter **and** re-checked at build (RAT-H1-F2).

---

## 1. The §4 Digest Floor — Derivation Surfaces

| Digest (ADDENDUM-03 §4) | Derivation Surface | Source Record | Runtime Stage |
|---|---|---|---|
| **Event Digest** | SHA-256 over `RenderEnvelope(evt, 18)` — the understanding-event envelope of record | event completion (RS-12) | Understanding Event |
| **Perspective Digest** | `perspective.Execution.Digest` | perspective admission | RS-3 |
| **Lens Digest** | `lens.LensExecution.Digest` | lens chain execution | RS-5 |
| **Result Digest** | `UnderstandingResult.Digest` | provider execution → result | RS-9 → RS-10 |
| **Proposal Digest** | proposal estate `.Digest` | RS-11 estate | Proposal Estate |
| **Candidate Digest** | candidate estate `.Digest` | RS-13 estate | Candidate Estate |
| **Engram Digest** | engram estate `.Digest` | RS-14 estate | Engram Candidate |
| **Governance Digest** | `generation.GovernanceHandoff` digest | RS-15 handoff | Governance Handoff |

Supporting digests carried in the journal beyond the §4 floor: Working Set Digest (RS-4), Weighted Evaluation Digest (RS-4), Interpretive Eligibility Set Digest + Interpretive Synthesis Digest (RS-5/RS-6), Reasoning Goal Digest (RS-7), Understanding Strategy Digest (RS-8).

## 2. Journal Digest Derivation

The journal's own digest is derived over the **canonical digest lines** of the journal (fixed order, `key\x00value\x00` concatenation, SHA-256):

- **Excluded from derivation:** the J-3 execution timestamp (AC-H1-6 determinism) and the journal digest itself.
- **Included:** schema (`lattice.journal/v1`), J-1 identity, J-2 corpus version, J-4 records + working-set digest, J-5 perspective block, J-6 lens block incl. per-stage tuples, J-7/J-8 goal and strategy, J-9 result block incl. counts tuple, J-10/J-11/J-12 estate digests + counts, J-13 governance block incl. intake and citation tuples, J-14 every replay tuple, J-15 behaviour posture incl. mandatory reasons, and every disclosed optional-stage disposition.

### AC-H1-6 evidence — live determinism

Two harness executions at different `-executed-at` timestamps (`2026-12-07T00:00:00Z` and `2026-12-07T23:59:59Z`) produced the **identical journal digest**:

```
adc6fa95e634c199a3a1012f65eeb17f113dad510cf44179155a262bf4dff835
```

The rendered YAML differs only on the J-3 timestamp line — the digest is timestamp-blind by construction. Golden test `TestG6DeterministicGeneration` asserts the same property in-suite.

## 3. Replay Model

| Element | Rule |
|---|---|
| Recorded triple | every replayable artefact records **Original Digest · Replay Digest · Replay Result** — never implicit equality, never narrative confirmation (commission §7) |
| Result vocabulary | closed two-value set: `Reproduced` · `Diverged` |
| Divergence handling | a divergence is recorded as evidence and disclosed, never corrected and never fatal to the journal (mirrors RO-2 discipline) |
| Replayable set | 11 closed stages (RS-3..RS-15 minus observed stages) — enforced: `SetReplay` refuses any stage outside the vocabulary (RAT-H1-F3) |
| Observed stages | Interpretive Synthesis (RS-6), Understanding Event (RS-12), Behaviour Plane — no Replay twins exist; replay claims against them are **refused**, the absence is structural and disclosed |
| Fail-closed floor | a replayable stage without a replay entry, or an entry with empty digests, refuses the build (RAT-H1-F4) |

## 4. Harness Live Evidence

| Run | Journal | Digest | Shape |
|---|---|---|---|
| base | `[L]tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/LRV-H1/journal-exk1-harness.yaml` | `adc6fa95e634c199a3a1012f65eeb17f113dad510cf44179155a262bf4dff835` | 11 replay entries · 3 proposals · 3 candidates · 0 raised citations |
| lens | `[L]tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/LRV-H1/journal-exk1-harness-lens.yaml` | `474868683f36e15b0b3d15349c4d7e32f882bd2d6287c5159141ddd6f58d15ca` | lens chain (`lens-iv-elevate` v1, Production participation) + understanding confidence 0.86 disclosed as Present |

(The lens run's digest changed from the earlier same-session run `c4dd6f6e…` because a `LensStage.Version` carriage defect was found and fixed during D2 mapping review; the base digest is unchanged — it carries no lens stages. Both regenerated files re-verified via `journal.Verify` before write.)

## 5. Acceptance Mapping

- AC-H1-2 (all required digests recorded): RAT-H1-G3; F2 refusal battery.
- AC-H1-6 (deterministic generation): §2 above + G6.
- AC-H1-8 (no digest omission): fail-closed at setter and build.
- Commission §7 (no implicit equality / narrative confirmation): replay triple + closed result vocabulary.

*End of LRV-H1-D3.*
