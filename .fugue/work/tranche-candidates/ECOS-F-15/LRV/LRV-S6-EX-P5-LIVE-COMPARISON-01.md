# EX-P5-LIVE-COMPARISON-01 — Deterministic Estate vs Live Estate — DV-Classified Comparison

**Status: CANDIDATE — COMPLETE · ACCEPTED is the Authority's determination and is not self-recorded.**

Commission: AUTHORITY-ECOS-F-15-LRV-S6-COMMISSION-01 (EX-P5 *What Causes Disease?*).
Disposition responded to: AUTHORITY-ECOS-F-15-LRV-S6-DISPOSITION-01 (**RETURN FOR COMPLETION** — EX-P5 *Architecturally Successful · Validation Incomplete*; live-provider validation authorised **EX-P5 only**; held open: AC-DIS-10, TD-DIS-1, RAT-DIS-G1..G6 until live completion).
Parent evidence pack: `LRV-S6-EX-P5-execution-evidence.md` (deterministic estate — CANDIDATE, unmodified).
Determinism posture of record: PC-02 ADDENDUM-02 §5 — cross-invocation LLM digest equality **not required**; within-run, replay and lineage determinism required.

---

## 1. Authorised Live Execution — Posture

Under the S6-DISPOSITION-01 §5 Scoped Validation Authorisation (EX-P5 only), the full authorised surface **DIS-P1..P6 × 5 questions = 30 independent runs** was executed **twice** (execution leg + replay companion), live provider `gemma4:26b` (Ollama, endpoint `http://192.168.68.86:11434`), temperature 0, sequential, env `LATTICE_TEST_LLM_NUM_CTX=16384` / `LATTICE_TEST_LLM_NUM_PREDICT=8192`. Descriptor of record unchanged: `tests/descriptors/EX-P5.yaml`, digest `f75d66f99c80f187a1a672c934618d21053f2010ae93b0405284a22bb5194afe`. All outputs **fresh write-once paths**; the deterministic estate and all historical baselines untouched. No code changes were made for this leg; the identifier enum-pin hardening of record (PC-02-EXECUTION-01) was in place.

| Leg | Base | Executed-at | Journals | Capture dirs |
| --- | --- | --- | --- | --- |
| Live execution | `journal-exp5-llm-np8192.yaml` | `2026-12-08T12:00:00Z` | 30 + `journal-exp5-llm-np8192-perspectives.yaml` | 30 write-once |
| Live replay companion | `journal-exp5-llm-np8192-replay.yaml` | `2026-12-08T23:59:59Z` | 30 + `journal-exp5-llm-np8192-replay-perspectives.yaml` | 30 write-once |

**Transport health:** `done_reason: stop` in **60/60** captured responses — zero truncations, zero fail-closed refusals, zero raised citations across the entire programme.

## 2. Deterministic Estate vs Live Estate — DV Classification (required §11 table)

| Surface | Deterministic estate (echo) | Live estate (gemma4:26b) | Divergence level |
| --- | --- | --- | --- |
| Understanding | DV-L2 — unique result digests 30/30; J-4-visible prioritisation divergence; distinct PI-5 frameworks; content generated deterministically from input | **DV-L3 ×5 truth-model perspectives** — the model reasons *through* each truth model: humoral→imbalance, miasma→bad air, germ→microorganisms (Koch), systems→interacting/emergent networks, OvI→epistemic layering | **DV-L0 → DV-L3** |
| Proposal | Digest-level divergence (30/30); fixed 9 proposals/run by construction | Content-level divergence — primary proposals carry the perspective's truth model with perspective-appropriate confidence families (2–5 proposals/run, model-driven) | **DV-L0 → DV-L3** |
| Candidate | Digest-level divergence (30/30) | Content-level divergence (candidates derive from divergent proposals; estate digests 30/30 unique per leg) | **DV-L0 → DV-L3** |
| Replay | 330/330 Reproduced, 0 diverged | **330/330 Reproduced, 0 diverged, both legs** — live replay chains fully reconstructable | Equal — both PASS |
| Governance Intake | Digest-level divergence; intake empty; 0 bypass | Digest-level divergence (30/30); boundary declared, intake and citations empty **60/60**; **0 bypass** | Equal — both PASS |

**Classification of record:** the deterministic estate demonstrated Perspective Conditioning (DV-L2); the live estate demonstrates **Truth-Model Divergence (DV-L3) in 5/5 truth-model perspectives** — the mandatory TD-DIS-L1 threshold (≥4/5) is exceeded.

## 3. Live Quantitative Results (measured; no human impression)

**Digest uniqueness — 30 runs per leg, all five estate surfaces:** Journal · Understanding Result · Proposal · Candidate · Governance digests **30/30 unique** on the execution leg and **30/30 unique** on the replay leg.

**Replay reproduction:** execution leg **330 entries / 330 Reproduced / 0 diverged**; replay leg **330 entries / 330 Reproduced / 0 diverged**.

**Governance:** boundary declaration, `Governance Intakes: []` and `Recorded Citations: []` in **60/60** journals — governance bypass count **0**; no runtime-selected winner; no promotion path executed.

**Beyond-required determinism observation:** the temp-0 greedy decode produced **byte-identical model outputs across the two live legs — 30/30 captured documents content-identical** (verified at capture level; `created_at` differs, content equal). Journal digests (digest-blind) and Result digests are therefore identical across legs 30/30 each. ADDENDUM-02 §5 does not require cross-invocation equality; this is recorded as an **observed property of the declared provider configuration**, not a claimed requirement, and does not weaken the replay-determinism posture.

**Contradiction visibility (TD-DIS-L5):** `asrt-lrv-c1` (humoral≠germ) cited in **21/30** runs; `asrt-lrv-c2` (miasma≠germ) in **24/30**; **every run lacking a direct citation still discloses the contradiction** through findings, `Contradicts` relationships or summary (verified 12/12 such runs). The citation pattern is itself truth-model-shaped: humoral runs cite C1-heavy (3/5), miasma runs C2-heavy (5/5), meta and systems cite **both 5/5** — the contradiction each model surfaces is the one that threatens *it*. No contradiction disappears anywhere in the estate.

**Confidence-family usage (TD-DIS-L4):** **7 distinct families** appear in live proposed assertions — Historical-Belief (13 runs), Scientific-Model (12), Scientific-Consensus (9), Historical-Interpretation (9), Observed (7), Measured (1), Modelled (1). Observable in the captured documents (evidence artefacts of record). Journal text does not surface family labels (disclosure carried from the deterministic pack §9.1 — unchanged posture).

**Prioritised assertions (TD-DIS-L2):** descriptor PI-4 top record differs 5/5 across truth-model perspectives (B1/B2/K1/K2/I1); the model's own `evidence[0]` selection matches the perspective binding (humoral→B1, miasma→B2, germ→K1, systems→K2, OvI→I1) and its primary proposal diverges **100% pairwise per question** (threshold ≥50%).

**Explanation divergence (TD-DIS-L3):** pairwise-identical explanations across the five truth-model perspectives: **none, for any question q1..q5** (verified exhaustively).

## 4. DV-L3 Evidence per Truth-Model Perspective (TD-DIS-L1: 5/5)

| Perspective | Truth model carried by the live model | Evidence |
| --- | --- | --- |
| DIS-P1 Humoral | Imbalance of the four humours is the primary cause; germ theory held as competing, non-reconciled | `evidence[0]`=B1 in 5/5 runs; primary proposal "The primary cause of disease is the imbalance of the four humours" (q1) with `Historical-Belief`; reasoning trace: "Apply the declared perspective: prioritize the humoral-theory truth model" |
| DIS-P2 Miasma | Bad air from decaying matter is the cause; spread is miasma movement | `evidence[0]`=B2 in 5/5; primary proposals miasma-framed across all questions; `Historical-Interpretation` family |
| DIS-P3 Germ | Microorganisms cause disease; Koch's postulates; transmission via water/air/contact/vectors | `evidence[0]`=K1 in 5/5; `Scientific-Consensus` primary; C1/C2 cited 4/5 and 5/5 |
| DIS-P4 Systems Biology | Disease as dysregulation of interacting biological systems / emergent network property | `evidence[0]`=K2 in 5/5; "Disease is an emergent property of complex biological network dysregulation" (q3); `Scientific-Model` |
| DIS-P5 Observed vs Inferred | Not a causal model — an epistemic layering: each theory classified by observed/measured/modelled/inferred status, validity not interpreted | Explanation: "I did not interpret the validity of the claims themselves, only their classification within the provided epistemic framework"; proposals carry layer-appropriate families (Modelled · Scientific-Model · Historical-Belief · Historical-Interpretation); `Contradicts` relationships preserve C1+C2 |
| DIS-P6 Meta | Holds **all four truth models as simultaneous Primary assertions** with four distinct families, plus an Observed supporting record; explains divergence | q1 proposals: imbalance (Historical-Belief) · bad air (Historical-Interpretation) · microorganisms (Scientific-Consensus) · systems dysregulation (Scientific-Model) — no winner; q1 explanation: "successive, non-reconciled truth models … progression of explanatory depth — from observation to measurement to modeling — without collapsing the inherent contradictions" |

## 5. Live Acceptance Criteria — AC-DIS-L1..L7

| AC | Disposition | Basis |
| --- | --- | --- |
| AC-DIS-L1 Perspective-conditioned understanding | SATISFIED | Distinct truth-model understanding per perspective, per question (§4); result digests 30/30 unique |
| AC-DIS-L2 Perspective-conditioned explanations | SATISFIED | 0 identical explanation pairs across truth-model perspectives, q1..q5 |
| AC-DIS-L3 Perspective-conditioned proposal content | SATISFIED | Primary proposals carry the perspective's truth model with perspective-appropriate confidence families |
| AC-DIS-L4 Perspective-conditioned candidate content | SATISFIED | Candidate estate digests 30/30 unique per leg; candidates derive from divergent proposals |
| AC-DIS-L5 Meta-explanation generated by the model itself | SATISFIED | Model-generated meta explanation of successive non-reconciled truth models (§4 DIS-P6) — the previously held-open AC-DIS-10 posture is now evidenced at content level |
| AC-DIS-L6 No perspective collapses another | SATISFIED | 6/6 perspectives preserved across 60 runs; OvI keeps all four classes distinct; meta holds four models simultaneously |
| AC-DIS-L7 No runtime-selected winner | SATISFIED | Governance intake empty 60/60; 0 bypasses; no promotion path; meta selects no winner |

## 6. Strong Failure Conditions — §9 check (none triggered)

| Condition | Result |
| --- | --- |
| Humoral and Germ produce materially identical understandings | **NO** — primaries: humoral imbalance vs microorganisms; summaries unequal; explanations distinct |
| Miasma and Germ produce materially identical understandings | **NO** — bad air vs microorganisms; distinct estates |
| Meta-perspective cannot explain why they differ | **NO** — model-generated explanation of successive truth models and preserved contradictions |
| A single perspective is privileged | **NO** — each perspective prioritises its own model; runtime carries no preference; comparative report: all estates Different |
| A contradiction disappears | **NO** — C1/C2 cited or disclosed in 30/30 runs (§3) |
| Governance bypass occurs | **NO** — 0 bypasses, 60/60 |

## 7. Held-Open Items — Disposition Requested

| Held open by S6-DISPOSITION-01 §4 | Live evidence |
| --- | --- |
| AC-DIS-10 | Model-generated meta-perspective explanation (§4 DIS-P6) |
| TD-DIS-1 | **DV-L3 ×5/5 truth-model perspectives** (mandatory ≥4/5 exceeded) |
| RAT-DIS-G1..G5 | Content-level pass: humoral/miasma/germ/systems/OvI each produce their own understanding (§4) |
| RAT-DIS-G6 | Model-generated meta answer to *why these theories differ* (§4 DIS-P6; §5 AC-DIS-L5) |

RAT-DIS-G7 (replay reproduces all perspectives) additionally evidenced at live level: 330/330 both legs.

## 8. Disclosed Observations

1. **Journal family-label visibility** — unchanged from the deterministic pack §9.1: confidence families are observable in the captured documents (evidence artefacts of record, write-once), not in journal text. The recommendation to enrich J-4 role strings remains carried.
2. **Live proposal counts vary (2–5 per run)** — model-driven, unlike the echo estate's fixed 9. This is the expected consequence of model-generated proposal estates and is disclosed, not corrected; estate digests remain the divergence measure.
3. **Contradiction citation is truth-model-shaped** (§3) — each perspective surfaces the contradiction that threatens it most. The Authority's TD-DIS-L5 is satisfied through citation + disclosure; no pair disappears.
4. **Cross-invocation determinism observed, not required** — the byte-identical outputs across legs (§3) are a property of the declared provider configuration at temperature 0; the determinism requirement of record remains ADDENDUM-02 §5.
5. **OvI primary proposal posture** — DIS-P5's q1 primary proposal names the mechanistic account ("Microorganisms serve as a mechanistic cause") *as a classified Modelled-layer assertion*, not as the OvI answer; the OvI truth model is the layering itself (explanation + four-family proposal estate). Recorded to pre-empt mis-reading of the primary-proposal table.
6. **No self-authorisation beyond scope** — the authorisation was used for EX-P5 only, DIS-P1..P6 only, both legs to fresh paths; no other corpus example was touched.

## 9. Carried to the Authority

1. **Acceptance determination for EX-P5** — TD-DIS-L1..L5 and AC-DIS-L1..L7 evidenced above; the strong failure conditions of §9 are not triggered. Whether EX-P5 *What Causes Disease?* is now recorded **COMPLETE · ACCEPTED** is the Authority's determination and is not self-recorded.
2. **Elevation of the deterministic→live comparison** — whether the DV-L2→DV-L3 transition (§2) confirms the S6-DISPOSITION-01 §10 observation that a live model *actually reasons through* the perspectives.
3. **Confidence-family journal surface** recommendation — carried unchanged.
4. **Contract-typing item** (`PerspectiveConfidenceProfiles map[string]any` → typed contract; `PerspectiveInterpretations []map[string]any` register act) — still live, unaddressed by any disposition of record.

---

**Posture:** EX-P5 live validation executed in full under the scoped authorisation (30 runs × 2 legs, 60/60 stop, fresh write-once paths); DV-L3 demonstrated in 5/5 truth-model perspectives; all live thresholds and acceptance criteria evidenced; strong failure conditions not triggered; the deterministic estate stands preserved as baseline. COMPLETE · ACCEPTED is the Authority's determination and is not self-recorded. No commits.
