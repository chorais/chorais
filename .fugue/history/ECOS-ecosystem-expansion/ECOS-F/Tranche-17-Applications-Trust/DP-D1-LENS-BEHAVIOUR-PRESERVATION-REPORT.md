# DP-D1 — Lens Behaviour Preservation Report

> Commission: AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-PRESERVATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-12 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-PRESERVATION-01-DISPOSITION-01)

## 1. Question of record

Does the user-facing documentation corpus accurately preserve the accepted Lens Behaviour model — lens definition and construction, lens materialisation, lens conditioning, perspective interaction, multi-perspective behaviour, conflict-resolution behaviour, runtime invocation, replay and validation, and the mandatory Reference-versus-Operational distinction — without unsupported behavioural claims, and with every accepted Lens Behaviour determination traceable to a canonical documentation location (DP1-AC1..AC3)?

## 2. Method

The DP source map for Lens Behaviour was verified against the repository before any documentation edit. Canonical sources consulted: accepted Lens Validation determinations (LRV2 instrument set under `chorais/.fugue/history/.../ECOS-F/`), MPV acceptance evidence (`LRV2-MPV-RL1/run-01/RESULTS-NOTE.md`, 9/9 PASS), the RL2 lens ledger (`lattice/tests/results/ECOS/ECOS-F/Tranche-16-Operationalisation-Validation/LRV2-RL2/run-01/llv/llv-evidence-ledger.json`), LV02 digest evidence, realised runtime implementation (`lattice/internal/lens/`: `conditioning.go`, `execute.go`, `carriage.go`, `conflict.go`), WSG-C3 (operator and SDK acceptance review, the accepted canonical location for the Reference/Operational distinction), and ADR-0121. The review target was the user-facing corpus `website/lattice/custom/*.html` (hand-authored, editable) with generated pages assessed for graph-regeneration routing only (not edited).

## 3. Findings by area

### 3.1 Lens definition versus lens behaviour

**Finding.** The custom pages already carry the mandatory distinction for the flagship material: `lens-scenarios.html` and `multi-perspective.html` are post-realisation, evidence-anchored pages that present recorded runs, and `capability-map.html` links them. The generated concept pages (`generated/**`: lens, perspective-execution, lens-chain-execution, lrv, understanding-*) predate the LRV2/MPV dispositions (graph regeneration 2026-11-30) and carry zero LRV2/MPV/perspective-set mentions — classified INCOMPLETE, routed to graph regeneration, not hand-edited.

**Evidence.** RL2 ledger content (23-arm corpus, replay entries present); `LRV2-MPV-RL1/run-01/RESULTS-NOTE.md` L28 ("9/9 PASS", re-executed); generated corpus grep showing no LRV2/MPV tokens; generation timestamp 2026-11-30 vs dispositions 2026-12-10.

**Determination.** DP1-AC1 satisfied for the hand-authored corpus. Generated-side incompleteness is a regeneration-timing issue, not a doctrine loss; recorded as FUTURE-DOC concern (see DP-D10).

**Implication.** No hand edit required for the flagship pages; the regeneration route is the sanctioned correction path for `generated/**`.

### 3.2 Conditioning

**Finding.** Conditioning — the declared Purpose/Scope/GovernanceRules/Vocabulary surfaces resolving into conditioning carriage with a lens conditioning digest — was absent from the hand-authored guides entirely. This was the largest DP-1/DP-2 gap: a realised, evidenced runtime behaviour invisible to users.

**Evidence.** `lattice/internal/lens/conditioning.go` (declared-surface resolution, CONDITIONING FAILURE fail-closed refusals, "consumed exactly as declared, never repaired or coerced"); `synthesis_test.go` (`LensConditioningDigest` as the explainable divergence pin); LV02 journals carrying conditioning digests.

**Determination.** Supplemented. `perspectives-and-lenses.html` now carries a dedicated "Conditioning: how a lens is put to work" section (DP2-AC1 coverage in the guide corpus); `understanding-engine.html` now notes the conditioning digest on the event trace and the replay-drift refusal.

**Implication.** Every change recorded in DP-D8; conditioning concept node creation for the generated graph remains a routed future concern (DP-D10).

### 3.3 Multi-perspective and conflict resolution

**Finding.** `multi-perspective.html` and the conflict pages cover multi-perspective behaviour and dissonance handling consistent with accepted MPV evidence. The closed working-set effect set (Include/Exclude/Prioritise, first-applicable-rule-wins; Weight deliberately absent and refused) was, however, contradicted by an unsupported "weighted blends" claim in `emerging-understanding.html` — classified CONFLICTING and corrected (see DP-D9 item DP-UC-01).

**Evidence.** `lattice/internal/perspective/workingset.go` (closed effect set, no Weight effect); conditioning.go conflict resolution (first applicable declared rule wins).

**Determination.** Corrected; DP1-AC2 (no unsupported behavioural claim remains unqualified) satisfied after the register of corrections in DP-D9.

**Implication.** Weight refusal is doctrine-confirmed; the correction does not amend doctrine, it aligns prose to it.

### 3.4 Runtime invocation, replay and validation

**Finding.** `determinism-and-replay.html` described byte-replay accurately but omitted the typed replay-drift refusal (`execute.go` L252–262: replayed lens execution not reproducing the pinned execution is an ET-1 replay-drift refusal; "no fabricated replay state is produced") and the Reference-versus-Operational distinction that exists only inside WS-G companion deliverables (WSG-C3 §0, C4 §5, C5 §6).

**Evidence.** `internal/lens/execute.go`; WSG-C3/C4/C5 sections of record.

**Determination.** Supplemented. `determinism-and-replay.html` now carries a "When replay disagrees, it refuses" section and an explicit Reference Runtime / Operational Runtime distinction paragraph. DP1-AC3 (protected LRV behaviour accurately represented) holds: no LRV behaviour was modified; the supplement describes it.

**Implication.** WSG-C3 remains the canonical internal location; the user-facing page now restates the distinction in user terms without altering either runtime.

### 3.5 Not-exercised surfaces

**Finding.** Lens surfaces that exist as descriptors but were not operationally exercised in accepted runs remain un-upgraded in the documentation — no page claims operational status for them. This posture was checked explicitly because upgrading not-exercised surfaces is the classic DP-1 failure mode.

**Evidence.** Page-by-page review of lens/conditioning/multi-perspective prose against accepted run evidence.

**Determination.** Holds. No change required; the posture is preserved by this review.

## 4. Traceability (DP1 rows of DP-D7)

| Accepted determination | Canonical doc location | Runtime evidence | Status |
|---|---|---|---|
| Lens chain execution, declared-version resolution, fail-closed absence | `custom/lens-scenarios.html`, `custom/perspectives-and-lenses.html` | `internal/lens/execute.go` (declared chain steps must resolve), RL2 ledger | CURRENT |
| Lens conditioning (carriage + digest) | `custom/perspectives-and-lenses.html` (new section), `custom/understanding-engine.html` | `internal/lens/conditioning.go`, `synthesis_test.go` (LensConditioningDigest) | was MISSING → supplemented |
| Multi-perspective behaviour (MPV) | `custom/multi-perspective.html` | `LRV2-MPV-RL1/run-01/RESULTS-NOTE.md` (9/9 PASS) | CURRENT |
| Replay-drift refusal | `custom/determinism-and-replay.html` (new section) | `internal/lens/execute.go` L252–262 | was MISSING → supplemented |
| Reference vs Operational distinction | `custom/determinism-and-replay.html` (new paragraph); canonical internal: WSG-C3 §0 | WSG-C3, C4 §5, C5 §6 | was MISSING in user corpus → supplemented |
| Generated concept pages (lens, perspective-execution, lens-chain-execution, lrv) | `generated/**` | graph output 2026-11-30 | INCOMPLETE → routed to regeneration (DP-D10) |

## 5. Acceptance criteria assessment

| Criterion | Verdict | Note |
|---|---|---|
| DP1-AC1 — every accepted Lens Behaviour determination has a traceable canonical documentation location | PASS | Table §4; generated-side gap routed, not silently dropped |
| DP1-AC2 — no unsupported behavioural claim remains unqualified | PASS | "weighted blends" corrected; "first attempt"/"253 of 253" corrected (DP-D9) |
| DP1-AC3 — protected LRV behaviour remains accurately represented | PASS | No LRV behaviour modified; supplements describe accepted evidence only |

## 6. Determination

**DP-1 Lens Behaviour Documentation Preservation: EXECUTED.** The accepted Lens Behaviour model is preserved in the hand-authored corpus, corrected where prose conflicted with accepted runtime behaviour, supplemented where realised behaviour was undocumented, and the generated-side incompleteness is explicitly routed to graph regeneration as a future concern. No LRV behaviour, no ADR, and no accepted doctrine was amended.
