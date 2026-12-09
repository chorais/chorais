# LRV-POSTURE-REVIEW-PR-D3
# ECOS-F:15 — POSTURE-REVIEW-01 PR-D3: Execution Salt Evaluation

Status: CANDIDATE — prepared for Authority acceptance under AUTHORITY-ECOS-F-15-LRV-POSTURE-REVIEW-01 §10.

## 1. The Question the Salt Answers

The S9 estate proved that naive resubmission at temp 0 is futile for corrupted outputs: the EX-F4 exec↔replay legs were byte-identical 35/35 — the identical request deterministically reproduces the identical (corrupted) output path. The salt is the declared remedy: an **input-side** variation, ours not the LLM's, that nudges the generation pathway away from a corruptible outcome — "nudging the pinball" — while remaining fully declared, recorded and replayable. It is explicitly distinct from provider randomness, sampler randomness and temperature variance (commission §5): the sampler stays frozen at temperature 0 throughout; the salt is the only variance source and it is generated, recorded and disclosed by the runtime.

## 2. Design of Record (recap)

- UUID-shaped value minted from `crypto/rand` when the run declares none; the declared value of record otherwise (`-llm-salt`).
- Appended verbatim as the final prompt line (`EXECUTION SALT: <salt>`) — captured in `prompt.txt`, recorded in the attempt lineage and the journal `Provider Recovery` stage.
- Attempt 1 binds the declared (or minted) salt; every recovery attempt mints a fresh salt — the nudge differs per attempt by construction.
- A live provider without a declared or minted salt is refused (typed ET-1) — no unsalted live execution exists.

## 3. Evaluation Against the Commission's Constraints (§6)

| Constraint | Evaluation |
|---|---|
| Silent retry | Eliminated — every attempt is journaled with its salt, capture dir, outcome and trigger |
| Undisclosed prompt mutation | Eliminated — the salt is the *only* mutation, it is declared, and its bytes are captured in `prompt.txt` |
| Answer shopping | Eliminated — the loop accepts the first gate-passing attempt; no cross-attempt comparison, no selection among candidates |
| Semantic winner selection | Eliminated — retry triggers are mechanical (Substituted fidelity class; transport/completion refusals); shape is disclosure-only |
| Undocumented resubmission | Eliminated — the recovery posture, attempt count and salts are journal-carried |

## 4. What the Salt Does and Does Not Guarantee

**Does:** reproducible prompt bytes for a declared salt (demonstrated, §6); a changed generation pathway on retry (fresh salt per recovery attempt — demonstrated by the recovery lineage); a declared, auditable explanation for any output difference between attempts.

**Does not:** guarantee the corrected response is semantically better (the gate is a fidelity sensor, not a truth judge — AC-PR-8 is enforced by construction); guarantee byte-identical *responses* across independent same-salt invocations (temp-0 cross-invocation response identity is not a property of record for live legs — F-LLM-2 posture stands; the salt claim is about the *prompt path*, which is fully deterministic); replace the completion gate or fidelity gate (it feeds them a different input pathway to evaluate).

## 5. Model Posture Note (execution record)

The live legs of this programme were executed on both authorised models: the initial leg on `gemma4:26b` (4 gambler runs, each requiring 3 attempts — gate-refused Substituted-class defects on attempts 1–2, accepted attempt 3) was deliberately stopped when the Authority directed a switch to `gemma4:12b` for generation-speed reasons (26b KV-cache pressure). The 12b leg is the continuation estate of record. Both models are in the closed authorised set; the partial 26b estate stands preserved as write-once evidence of recovery behaviour under the heavier model. No prior workstream result is affected: this programme validates only the salting/recovery process (Authority direction of record).

## 6. Salt Replay Demonstration (TD-PR-5 posture)

The scoped same-salt pair (recorded in PR-D5 §5): two live runs over the same declared question with the identical declared salt produce **byte-identical prompts** — the declared input-side variation is fully replayable — while the responses are separately captured and disclosed. This is the exact property the Authority commissioned: the salt permits byte-for-byte replay of the input path when reused, and a genuine pathway change when varied.
