# RL3-D2A — Composition Assessment

**Commission:** AUTHORITY-ECOS-F-16-LRV2-LENS-REALISATION-03 · RL3-D2 Realisation Assessment (COMMISSIONED)
**Executor filing:** CANDIDATE — 2026-12-10 · lattice HEAD `c071e980`, working tree carries accepted RL-1 + RL-2 realisations (disclosed per G-11/G-12; no commits)
**Scope:** RL3-X2 (Multi-Lens Composition) and RL3-X1 (Single Lens Baseline) — classification of composition behaviour with runtime evidence, per the D2 act §2/§10.

---

## 1. Classification of Record

**Composition: ALREADY REALISED.** Validation-dominant, the same posture RL-1 held and RL3-D1 predicted (RL3-D1 §F-8). No runtime modification was performed; every claim below is derived from executed runtime behaviour over persisted evidence.

## 2. Evidence of Record

Evidence tree: `lattice/tests/results/ECOS/ECOS-F/Tranche-16-Operationalisation-Validation/LRV2-RL3/run-01/`
Verification of record: `verify/rl3-d2-verification.py` → `verify/verify-output.txt` — **89 checks, 0 failures, exit 0**, re-deriving every claim below from persisted evidence (journals + surface captures + descriptor files) only.
sha256 inventory: `verify/sha256-inventory.txt` (descriptor family + all evidence files).

Four DV arms execute composition over the byte-identical LV-1 corpus (`EX-LV1-*` descriptors reused unchanged; 12 new `EX-RL3-*` descriptors carry deterministic predictions of record, all VERIFIED):

| Arm | Descriptor | Understanding | Proposal | Candidate | Governance |
|---|---|---|---|---|---|
| singles/gov (baseline) | EX-LV1-GOV | `018c553a5fb2f5a8…` | `efc3467099f61fe2…` | `ade63a7080eea647…` | `ae949cb141a7beeb…` |
| singles/op (baseline) | EX-LV1-OP | `8b1106abc716f04d…` | `7c1530c90c2acfae…` | `f861649990bb39b6…` | `19ab4de7c42cee15…` |
| structure/govop | EX-RL3-C-GOVOP | `d99f4f73efcac1d7…` | `def8b6423cd8cab6…` | `5695c20c82b9c550…` | `508fa6ffcf8f42fa…` |
| structure/opgov | EX-RL3-O-OPGOV | `0118eff45c422e97…` | `dd03af6e8d1fb851…` | `edea02103fccbe57…` | `006f414d14f49a5b…` |

(16-prefix digests; full values in each arm's `journal-perspectives.yaml`. All 16 arms across the RL-3 run produce mutually distinct Understanding/Proposal/Candidate/Governance digests — R2 of the verification record.)

## 3. Composition Behaviour — What Lens B Changed

**Composition over the disjoint LV-1 corpus is additive, not synergistic — and this is the predicted, disclosed result.** The LV-1 corpus declares each record in exactly one lens vocabulary class, so no item matches both declared lenses. The govp/opgov composition arms therefore produce **per-item salience sequences byte-equal to the ordering-pair counterpart** (`rl3-o1/understand-govop.txt` vs `understand-opgov.txt`, 8 extracted per-item salience sequences, byte-equal — R6 of the verification record), while **all four estate digests differ** from both single-lens baselines and from each other (R2/R3).

What the second lens demonstrably changed:

1. **Carriage** — the LV-1/LV-2 carriage lines render **both** lenses with per-lens vocabulary and per-lens conditioning (`understand-govop.txt` trace lines; `internal/generation/echo.go:217–221, 262–263, 304–305`).
2. **Digest lineage** — the order-sensitive `ConditioningDigest` (`internal/lens/conditioning.go:155–164`) enters Understanding, Proposal, Candidate and Governance digests; every composed estate is a distinct lineage object (digest table above).
3. **Replay** — every composed arm reproduces 11/11 replay entries with 0 divergence (R1 of the verification record), so composition is replayable as executed.
4. **Governance visibility** — composed candidates disclose `Lens Conditioning Digest` carriage into governance intake with the RS-15 boundary unchanged (0 governance-bypass influences across all 16 arms — TD-RL3-6).

## 4. Composition Synergy Is Demonstrated — on the Contested Corpus

Additivity on the disjoint corpus is a property of the corpus, not a ceiling of the runtime. The conflict corpus (`EX-RL3-CON-*`, contested assertion `asrt-lrv-approval-restart-failure-01` matching both lens vocabularies) demonstrates **genuine synergy**: items match multiple lens vocabularies and the per-item notice **fuses attributions from both lenses** (`lens-governance:approval; lens-operational:restart|failure` — dual attribution in one notice, ranked by matched-concept count). Full analysis and evidence: RL3-D2C.

**Composition is therefore demonstrated at both postures:** additive where vocabularies are disjoint, synergistic where they overlap — with the mechanism (per-item matched-count ranking over per-lens entries, `internal/generation/echo.go:366–374`) identical and disclosed in both.

## 5. MI-1..MI-5 — Materialisation Questions (composition)

| Question | Answer of record | Evidence |
|---|---|---|
| MI-1 Understanding | Composition changes understanding: distinct Result digests per composition arm; dual-lens carriage lines; dual attribution on contested items | R2 digests; `understand-govop.txt` traces; D2C captures |
| MI-2 Proposals | Composition changes proposals: distinct Proposal Estate digests vs both parents and vs ordering counterpart | R2/R3 digest tables |
| MI-3 Candidates | Composition changes candidates: distinct Candidate Estate digests, `Lens Conditioning Digest` carriage carried | R2 digests; `candidate.go:111–118, 175–181, 372–382, 447–453` |
| MI-4 Governance visibility | Governance intake digests distinct per composition; conditioning remains a condition, never a governance surface; 0 bypasses | R2 digests; RS-15 posture screens (D2C §6) |
| MI-5 Replay | Composed stacks replay 11/11 per arm, 0 diverged — replay carries the full stack | R1 verification record, all 16 arms |

## 6. Stop-Condition Screen

- *Stack order ignored* — not triggered (order is digest-visible; D2B).
- *Untraceable influence* — not triggered: per-lens attribution + order-sensitive digest on every surface.
- *Replay mismatch* — not triggered: 0 diverged across all arms.
- *Governance bypass* — not triggered.

## 7. Claims Boundary

This deliverable proves **Lens Structure Interaction (composition dimension)** under the binding claims boundary: *RL-2 proves Lens Influence · RL-3 proves Lens Structure Interaction · LENS-VALIDATION-02 proves Lens Coverage*. No live-LLM claim is made here; live E4 evidence belongs to LENS-VALIDATION-02.
