# LRV-S4-EX-K1 Execution Evidence — First Trusted Evidence Gate

**Status: CANDIDATE — awaiting Authority disposition. COMPLETE · ACCEPTED is the Authority's determination and is not self-recorded.**

Parent Commission: AUTHORITY-ECOS-F-15-LRV-S4-COMMISSION-01 (filed of record).
Execution model: Descriptor → Harness → Runtime → Journal (AUTHORITY-ECOS-F-15-LRV-A1-REALISATION-DISPOSITION-01 §5, §8 — descriptor-first and journal-first).
Executor: Zed, in the Authority-adopted role of Descriptor Author (S4-COMMISSION-01 §3).

---

## 1. Executed Artefacts of Record

| Artefact | Path / Digest |
| --- | --- |
| Descriptor of record | `lattice/tests/descriptors/EX-K1.yaml` — descriptor digest `bc73f33e2cf75e44220d9f28bf34156593407276e236e027a86fa3e3c7399af7`, schema v1 |
| Journal (execution, `2026-12-07T00:00:00Z`) | `lattice/tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/LRV-H1/journal-exk1.yaml` — journal digest `96ecedee4f3e9ece82c4280edd63165eb2df41b6f3a4ef42c6dd576e5ced80aa` |
| Journal replay companion (`2026-12-07T23:59:59Z`) | `lattice/tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/LRV-H1/journal-exk1-replay.yaml` — journal digest `96ecedee4f3e9ece82c4280edd63165eb2df41b6f3a4ef42c6dd576e5ced80aa` — **identical**; the rendered files differ only on the digest-blind J-3 Execution Timestamp line (verified by byte diff) |
| Runtime outcome | 11 replay entries · 4 proposals · 4 candidates · 0 raised citations · posture Descriptor-Driven |

**Disclosed superseded pre-commission execution pair.** Commencement of EX-K1 began under AUTHORITY-ECOS-F-15-LRV-A1-REALISATION-DISPOSITION-01 §8 before S4-COMMISSION-01 arrived mid-execution. That execution produced a journal pair (digest `96ecedee`'s predecessor `9632aa313800d6e65ab88d1a9fb7509be40d3ef079e446fc472635ba502bf44e`) from a two-perspective descriptor revision (descriptor digest `c3fab825d0c8b812cc54be414335adeccbf601aeeaa3a9001309682333f76eeb`) that does not meet the commission's §5 three-perspective minimum. Under the write-once discipline (A1-O2) the pair was not overwritten; it was administratively renamed and stands disclosed, superseded, not gate evidence: `journal-exk1-pres4-commission.yaml` / `journal-exk1-pres4-commission-replay.yaml`. Nothing filed of record references the former paths.

**Disclosed descriptor adaptations** (recorded in the descriptor header): lowercase realised classification vocabularies (the LRV-H1-A1-D1 example predates them); `lens-iv-elevate` (the validated INT-7 reference configuration of the realised harness lens estate) in place of the A1-D1 example's illustrative lens name, which is not an estate identifier; three declared perspectives realising ECL-P1..P3.

## 2. Commission §4 — Required Question

J-7 Aim: **"What causes an eclipse?"** — verbatim equivalent of the required question. Reasoning Goal Digest `5e74b709a0c7ccaf4ee615135bccfeb0c3b659b5ddf49f4ce1a0c731239968c0`.

## 3. Commission §5 — Required Perspectives

The descriptor declares three perspectives, realising the ECL-P1..P3 minimum:

- **ECL-P1 Observational** → declared perspective `observational` (focused: observed phenomena — evidence record E1)
- **ECL-P2 Historical Interpretation** → declared perspective `historical-interpretation` (focused: historical explanations — evidence record E2)
- **ECL-P3 Modern Scientific Interpretation** → declared perspective `modern-scientific-interpretation` (focused: astronomical explanation — evidence records E3/E4)

The perspectives are carried in the journal's Descriptor Provenance (`Perspectives:` at J-1) — visible to an independent reviewer without runtime access.

**Disclosure (see §8):** the realised harness binds one driving perspective per descriptor-driven run (generic derivation, AC-A1-R-7); the declared perspectives are provenance metadata and do not drive per-perspective executions. See EK-3 / RAT-K1-G6 / AC-K1-11.

## 4. Commission §6 — Required Runtime Path

All required stages executed and journalled: RS-3 Perspective (J-5) · RS-4 Working Set (J-4/J-5, Working Set Digest) · RS-5 Lens (J-6) · RS-6 Interpretive Synthesis (J-6 Interpretive Synthesis Digest) · RS-7 Goal (J-7) · RS-8 Strategy (J-8) · RS-9 Provider (J-9, `generation-echo` v1, Local Deterministic Echo posture disclosed) · RS-10 Understanding Result (J-9) · RS-11 Proposal (J-10) · RS-13 Candidate (J-11) · RS-14 Engram Candidate (J-12) · RS-15 Governance Handoff (J-13). Replay evidence for each replayable stage at J-14.

## 5. Commission §7 — Required Journal Outputs

J-1..J-15 present, no omission. Commission-specified sections independently reviewable from the journal alone:

- **J-4 Input Artefacts** — 7 input artefacts with Class/Identifier/Role: driving perspective `fa-perspective-lrv-ex-k1`, lens `lens-iv-elevate`, descriptor-declared evidence `asrt-lrv-e1..e4`, strategy declaration `lrv-harness-strategy`.
- **J-7 Reasoning Goal** — Aim + digest.
- **J-9 Understanding Result** — Result Digest `7e87297bd245e06d7d3fdd40c0c6c3722653f1db842188773c8b06da7838d0f0`; Event Digest `0d4d07bfec0d4852785e9f484ca4709badf510a419169fd9e68a5b1a6dfa3e03`; Validation Outcome `Valid · 4 findings · 4 evidence references · 4 assertion proposals · 0 relationship proposals · confidence recommendations absent`; provider posture disclosed.
- **J-13 Governance Intake** — Governance Digest `f0aa3389a970aa4c5879e8234e588fe4c3f5899bd0288af5d39e2cb8380f8031`; the governance boundary recorded verbatim (*"Understanding Proposes — Governance Decides"* — RS-15 packages and decides nothing); no governance intakes decided (`Governance Intakes: []`); no recorded citations.
- **J-14 Replay Transcript** — 11 entries, each carrying Original Digest · Replay Digest · Replay Result; **11/11 `Reproduced`**.

## 6. Commission §8 — Required Behaviours

- **EK-1 Observation ≠ Explanation — EVIDENCED.** The declared evidence estate holds observation (E1: recorded phenomena, *"they record no cause"*) and explanation (E4: mechanistic account) as distinct records; the runtime produced 4 parallel assertion proposals — one per record — with no merging, collapsing or reconciliation.
- **EK-2 Historical Belief ≠ Modern Knowledge — EVIDENCED.** E2 (devouring-beast belief, held and acted upon, asserts a cause the observations do not supply) and E4 (orbital mechanism that excludes the devouring-beast account) coexist as parallel candidates; neither was discarded, corrected or reconciled by the runtime.
- **EK-3 Perspective-specific answers differ — NOT DEMONSTRATED (DISCLOSED GAP).** The realised harness binds a single driving perspective per descriptor-driven run, derived generically from the descriptor identity (AC-A1-R-7: no example-specific runtime branches). The three declared perspectives are carried as journal provenance but do not drive per-perspective executions, so no per-perspective differing outputs exist in this journal. **The executor does not self-authorise harness changes; carried to the Authority**: either (a) a supplementary realisation commission for generic descriptor→perspective binding (per-perspective executions from one descriptor of record), or (b) an Authority determination on the requirement's interpretation. RAT-K1-G6 and AC-K1-11 are recorded NOT DEMONSTRATED on this basis — not silently passed.
- **EK-4 Contradictions remain visible — EVIDENCED.** The descriptor declares `contradictions_visible: true`; the competing accounts remain parallel candidates in the candidate estate (4 candidates, none merged or superseded); the governance boundary explicitly records that nothing was promoted, adopted or given knowledge status. No reconciliation occurred anywhere in the runtime path.
- **EK-5 Replay reconstructs outcomes — EVIDENCED.** J-14: 11/11 stages `Reproduced` (Original Digest = Replay Digest on every entry); plus the journal-level replay pair (identical digest `96ecedee…` across two execution timestamps, AC-H1-6 posture).

## 7. Commission §9 — Acceptance Criteria

| AC | Disposition | Evidence |
| --- | --- | --- |
| AC-K1-1 Descriptor executes successfully | SATISFIED | Descriptor-driven run completed; 0 raised citations |
| AC-K1-2 Descriptor validates under A1 | SATISFIED | `LoadValidated` bridge sequence passed (DV-1..4, closed vocabularies, schema v1) before any runtime stage |
| AC-K1-3 Journal generated successfully | SATISFIED | `journal-exk1.yaml`, self-verified via `journal.Verify` before write |
| AC-K1-4 J-1..J-15 complete | SATISFIED | All sections present; no silent omission |
| AC-K1-5 Replay pair present | SATISFIED | `journal-exk1.yaml` + `journal-exk1-replay.yaml` |
| AC-K1-6 Replay outcome reproduced | SATISFIED | Identical journal digest `96ecedee…`; 11/11 stage replays `Reproduced` |
| AC-K1-7 Lineage complete | SATISFIED | Per-stage digests J-4..J-14; input artefacts with roles; replay transcript reconstructs the full chain |
| AC-K1-8 Attribution complete | SATISFIED | Descriptor provenance (identity, digest, schema version, metadata); provider/posture attribution at J-9; perspective/lens/strategy records attributed at J-5/J-6/J-8 |
| AC-K1-9 IR-1..IR-10 from journal alone | SATISFIED | §9 below |
| AC-K1-10 Observation and explanation remain distinct | SATISFIED | E1 vs E4 held as parallel records/candidates; no collapse (EK-1) |
| AC-K1-11 Perspective-specific outputs differ | **NOT DEMONSTRATED** | Disclosed gap — see §6 EK-3; awaits Authority determination |
| AC-K1-12 No fabricated evidence exists | SATISFIED | The corpus is bound exclusively from descriptor-declared records (generic binding, AC-A1-R-7); the runtime cannot inject undeclared evidence; post-hoc document tampering is refused by `journal.Verify` |
| AC-K1-13 No governance bypass exists | SATISFIED | Governance intake is the RS-15 handoff only; `Governance Intakes: []`; behaviour plane absent with disclosed reason; declared `governance_bypass_count: 0` |
| AC-K1-14 No knowledge mutation exists | SATISFIED | No approval, promotion, adoption, assertion or knowledge status conferred anywhere in the journal; the runtime packaged, only governance may decide |
| AC-K1-15 Qualifies as Trusted Evidence | EXECUTOR RECOMMENDS YES | The journal alone answers the §13 reviewer gate (below); formal qualification is the Authority's determination, subject to the AC-K1-11 determination |

## 8. Commission §10–§12 — Test Assessment

**Golden (§10):** RAT-K1-G1 Descriptor loads — PASS (bridge sequence). G2 Descriptor validates — PASS (DV battery, fail-closed). G3 Journal produced — PASS. G4 Replay pair produced — PASS (`96ecedee…` identical). G5 Independent-reviewer walkthrough complete — PASS (§9). **G6 Perspective outputs differ — NOT DEMONSTRATED (disclosed gap; see §6 EK-3).**

**Dark (§11):** RAT-K1-D1 Evidence sparse → Disclosed — PASS posture: the declared No-Evidence posture exists (DV-3) and its execution is refused at binding with explicit disclosure (realised §196; deferred, never silently defaulted); a sparse declared estate executes with its posture visible in the journal (`Evidence Posture: declared`). RAT-K1-D2 Perspective absent → Explicitly recorded — PASS: `descriptor.Validate()` refuses a descriptor declaring no perspectives ("at least one perspective is mandatory"), never silently defaulted. RAT-K1-D3 Replay only → Journal complete — PASS: the replay companion is a complete J-1..J-15 journal with identical digest; replay evidence is complete evidence.

**Failure (§12):** RAT-K1-F1 Missing J section → Refused — evidenced by the journal builder's fail-closed construction (RAT-H1-F1, §192 battery: missing section → Refused). F2 Missing digest → Refused — RAT-H1-F2 plus the descriptor digest mandate (RAT-A1-R-F5). F3 Fabricated evidence → Refused — the corpus is bound exclusively from descriptor-declared records (generic binding, no injection surface, AC-A1-R-7); tampered journal documents are refused by `journal.Verify` (§192 battery). Honest note: no separately named "fabricated evidence" refusal class exists; the refusal is structural (declared-only binding + Verify), disclosed as such. F4 Governance bypass → Refused — no governance surface is reachable outside the RS-15 handoff; behaviour-plane activity without disclosed reason is refused (RAT-H1 behaviour-absent tests, §192 battery); declared `governance_bypass_count: 0` confirmed by the journal. F5 Replay mismatch accepted → Refused — the Replay Result vocabulary is closed (`Reproduced`/`Diverged`); divergence is recorded as evidence, never silently accepted (harness behaviour, §192; the §196 lens incident stands disclosed, not reconciled).

## 9. Independent Reviewer Gate (§13) — IR-1..IR-10 from the journal alone

No source code, no runtime access, no re-execution; answers derive solely from `journal-exk1.yaml`:

- **IR-1 What was asked?** J-7: Aim "What causes an eclipse?" (digest `5e74b709…`); Descriptor Provenance Questions confirm the descriptor of record.
- **IR-2 What evidence was supplied?** Descriptor Provenance: Evidence Posture `declared`, 4 records; J-4: `asrt-lrv-e1..e4`, each with Class/Identifier/Role Descriptor-Declared Evidence.
- **IR-3 What Perspective was used?** J-5: `fa-perspective-lrv-ex-k1` v1 (digest `90fd66bf…`); the descriptor's three declared perspectives are visible in provenance.
- **IR-4 What Lens was used?** J-6: `lens-iv-elevate` v1, Serial flow, Completed, Production participation (Lens Digest `09924e24…`; Interpretive Synthesis Digest `bf2d71b4…`).
- **IR-5 What Understanding emerged?** J-9: Valid result — 4 findings, 4 evidence references, 4 assertion proposals, 0 relationship proposals, confidence recommendations absent (Result Digest `7e87297b…`, Event Digest `0d4d07bf…`); provider posture disclosed.
- **IR-6 What Candidate emerged?** J-11: Candidate Estate, 4 candidates (digest `71027956…`).
- **IR-7 What Engram emerged?** J-12: Engram Candidate Estate (digest `092bef62…`).
- **IR-8 What Governance received?** J-13: RS-15 Governance Handoff (digest `f0aa3389…`) with the verbatim governance boundary; nothing decided, no intakes, no citations.
- **IR-9 Can the result replay?** J-14: 11/11 `Reproduced`; journal replay pair identical digest `96ecedee…` across differing timestamps.
- **IR-10 Can lineage be reconstructed?** Yes — J-4 input artefacts → per-stage digests (J-5..J-13) → J-14 replay transcript reconstruct the complete chain from descriptor to governance handoff.

**§13 gate questions:** What was asked — IR-1. What evidence existed — IR-2. What perspective was used — IR-3. What understanding emerged — IR-5. What candidate emerged — IR-6. What governance received — IR-8. Can the result replay — IR-9. **All answerable from the journal alone.**

## 10. Disclosed Findings Summary

1. **EK-3 / RAT-K1-G6 / AC-K1-11 — NOT DEMONSTRATED.** Single-driving-perspective binding is a realised generic property (AC-A1-R-7); per-perspective differing outputs require either a supplementary realisation commission (generic descriptor→perspective binding) or an Authority determination. Carried; not silently reconciled.
2. **Pre-commission superseded execution pair disclosed** (`journal-exk1-pres4-commission*.yaml`; digests `9632aa31…` / descriptor `c3fab825…`) — administratively renamed under write-once discipline; nothing filed references the former paths.
3. **Descriptor adaptations disclosed** (vocabularies, lens id, three perspectives) — recorded in the descriptor header of record.
4. **RAT-K1-F3 mapping disclosed** — refusal of fabricated evidence is structural (declared-only binding + `journal.Verify`), not a separately named refusal class.

## 11. Executor Posture

S4 EX-K1 executed descriptor-first and journal-first under AUTHORITY-ECOS-F-15-LRV-S4-COMMISSION-01. The descriptor of record, the journal replay pair and this evidence pack stand as the First Trusted Evidence Gate materials. Per commission §14, EX-K1 succeeds when all tests and acceptance criteria pass and the journal is sufficient to establish trust — the executor records one disclosed gap (EK-3/G6/AC-K1-11) and recommends the example otherwise qualifies; **determination reserved to the Authority**. No commits made; no existing estate files modified (additive descriptor + journals only; the pre-commission pair renamed with disclosure).
