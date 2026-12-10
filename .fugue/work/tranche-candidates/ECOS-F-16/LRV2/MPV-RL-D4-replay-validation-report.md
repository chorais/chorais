# MPV-RL-D4 — Replay Validation Report

**Programme:** ECOS-F:16 — Operationalisation, Applications & Successor Validation (Tranche-16)
**Workstream:** T16-W2 — LRV2, Operational Understanding Validation
**Commission of record:** AUTHORITY-ECOS-F-16-MPV-RL-1 (§3 MPV-RL-1D Replay Layer, §8 AC-MPV-RL-5/6, §9 TD-MPV-RL-6, §11 Architecture Protection)
**Status: CANDIDATE — awaiting Authority disposition. Executor deliverable; never self-ACCEPTED.**
**Date:** 2026-12-10
**Evidence posture:** as MPV-RL-D1. Evidence root `lattice/tests/results/ECOS/ECOS-F/Tranche-16-Operationalisation-Validation/LRV2-MPV-RL1/run-01/` (write-once; full sha256s in `mpv-rl-d4-evidence-ledger.json`).

---

## 1. Purpose

MPV-RL-D4 evidences the Replay Layer: the exact Perspective Set, ordering, weighting and explanations of every executed arm are replayable, and every replay reproduces the recorded formation. Commission §3 MPV-RL-1D: *"The exact Perspective Set, Ordering, Weighting must be replayable."*

## 2. Replay Totals of Record

| Family | Arms | Replay entries | Diverged |
|---|---|---|---|
| d4-differential (composition 4, ordering 3, conflict 6) | 13 | 143 | **0** |
| o1-operational estate craft | 8 | 88 | **0** |
| live-llm (R1–R5, I1–I3) | 8 | 88 | **0** |
| **Total** | **29** | **319** | **0** |

Every journal carries the J-14 replay transcript; every entry reads `Replayed: Reproduced`. **No replay mismatch exists anywhere in the corpus of record** (TD-MPV-RL-6: 100% of multi-perspective runs replayable).

## 3. What the Replays Carry (MPV-1 carriage)

Every replayed journal carries the full declared multi-perspective carriage verbatim, so a replay reproduces the *declared inputs*, not merely the output:

- **MPV-1** — `Declared Perspective Set Member` records, one per member in declared order, each with its declared weight (or disclosed absence) and its **declared explanation verbatim**.
- **MPV-2** — the declared conflict-strategy posture record.
- Full stage digests (perspective, working set, weighted evaluation, lens, interpretive synthesis, reasoning goal, understanding strategy, result, event, proposal, candidate, engram, governance, journal) and the **perspective-set digest carriage key** (TestMPV_SetDigestCarriageKey): the set digest is computed in `internal/generation` from the declared carriage, so any replay divergence in set content is digest-visible.

## 4. Deterministic Replay Structure

- **Fixed execution timestamp**: all `lrv` craft and differential runs declare `-executed-at 2026-12-10T00:00:00Z` (J-1 `Execution Timestamp` in every journal); the deterministic echo posture is salt-free — a deterministic function of declared inputs alone.
- **Commands of record**: every arm's executed command is captured byte-for-byte (`*.command.txt`, sha256-recorded) and re-executable via `sh -c "$(cat command.txt)"`.
- **Cross-family byte-identity**: the conflict/`visibility` journal and the composition/`set-visibility` journal — separately executed command families — are byte-identical (journal sha256 `7672c79b839a9d60…`, result digest `24b4881a750aff6e…`); conflict/`ordered` and ordering/`ordered-shr` likewise (`fa79006ceab4715f…` / `99afe289c110a109…`). Identical declared inputs reproduce identical journals across command families — determinism, not coincidence, is what the byte-identity evidences.
- **Shared pre-Result stages / divergent Results**: ordering and conflict families share identical pre-Result stage digests and diverge from Result onward per strategy — replay preserves this structure exactly (see MPV-RL-D2 §4).

## 5. Live Replay (provider ollama, model gemma4:12b)

Each live arm's journal carries `Provider: ollama`, `Provider Version: gemma4:12b`, the declared salt `EXECUTION-SALT-MPV-RL1-2026-12-10`, the MPV-1 member records with explanations verbatim, the MPV-2 posture, and **11 replay entries / 0 diverged**. The live replay reproduces the provider-pinned formation against the sha256-pinned LLM captures (`*-llm-captures/`: prompt.txt, request.json, response.json, completion.json, document.json, thinking.txt — 6 files per arm, digested in the ledger). The canary `MPV-1` was verified present in every arm's `prompt.txt` (8/8) before and after batching.

## 6. Attribution Replay

Attribution is a deterministic, disclosed function of the declared set, strategy and basis (MPV-RL-D3): re-executing any attribution arm's command of record reproduces the identical attribution wording (verifiable from the sha256-pinned commands and outputs; e.g. `attribution-r1-ordered-rhs` output sha256 `2f6d84a865dfef2a…`, command sha256 recorded). The declared explanations that drive attribution are carried verbatim in the journals' MPV-1 records, so attribution is replayable from journal + command alone.

## 7. Architecture Protection Verification (commission §11)

| Protected doctrine | Status in this run |
|---|---|
| Replay Doctrine | **Intact** — J-14 transcripts, 0 divergences across 319 entries |
| Recovery Doctrine | **Intact** — no recovery-path changes; refuse postures unchanged in discipline |
| Governance Doctrine | **Intact** — governance digests present on every estate craft run; multi-perspective posture is *a conditioning, never a governance surface* (declared on every formation) |
| Evidence Lineage Doctrine | **Intact** — write-once evidence root; commands of record byte-identical to executed commands; no post-capture modification |

No accepted Tranche-15, WS-F, LRV or LRV2 evidence was invalidated: this run used a fresh write-once root; prior roots were untouched.

## 8. Findings

1. **319 replay entries, 0 diverged** across deterministic, operational and live families — the strongest single replay posture in the programme to date (AC-MPV-RL-5; TD-MPV-RL-6).
2. **Replay carries the declared inputs**, not just outputs: set, order, weights, explanations, strategy and question are all journal-visible (MPV-1/MPV-2), making the set digest carriage key meaningful on replay.
3. **Cross-family byte-identity** demonstrates determinism at a strength beyond per-arm replay.

## 9. Limitations

- Live replay pins the formation against captured provider traffic of this run; a future re-execution with a different provider response would be a new run, not a divergence of record.
- Replay of the `lattice understand` surface is evidenced via sha256-pinned commands/outputs rather than a harness J-14 transcript (the surface emits stdout, not journals).

## 10. Acceptance Recommendation (executor, advisory)

The executor recommends the Authority record the **Replay Layer as Realised** (MPV-RL-1D) on the evidence of §2–§6, with Architecture Protection verified (§7). Determination remains the Authority's act.
