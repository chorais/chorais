# M.5.4.C — D-Tranche Decision Package (Workstream C8)

| Field | Value |
| --- | --- |
| Authority | fig (figurativelycthulhu, tech lead) |
| Executor | Zed (GC) |
| Date | 2026-10-02 |
| Tranche | HITL-3 / Batch M — M.5.4.C (analysis only) |
| Status | RATIFIED 2026-10-02 (R-C1..R-C9, session log §27.6) — authoritative implementation baseline for M.5.4.D; subject to R-C2/R-C3 amendments |

## 1. Purpose

Convert the M.5.4.C evidence into decision packages for tech-lead ruling.
Each DP lists options, the evidence that bears on it, and what M.5.4.D would
need to scope if ruled. **No option is executed by this tranche.** Where
evidence is insufficient, the DP says so.

## Ratification Record (tech lead, 2026-10-02)

M.5.4.C ACCEPTED and CLOSED. DP-C1..DP-C5 accepted as the authoritative
basis for M.5.4.D scoping, subject to the rulings below (full text in
session log §27.6):

- **R-C1** Ownership model ratified (Engine-Owned / LLM-Owned / Shared
  Contract / Declared-Only / Deferred) as the normative framework.
- **R-C2** Classification amendment: `transformation_rules` Optional →
  **Desirable** (applied in `m5s4c-surface-classification.md`).
- **R-C3** Tier model ratified with terminology change: Full / Balanced /
  Lean / **Compressed**; *Minimum* retired; Compressed = constrained
  fallback, not the normal execution baseline.
- **R-C4** Balanced = primary validation target; Full remains baseline until
  validation.
- **R-C5 (new)** Materialisation traceability: `materialisation_tier` /
  `materialisation_version` / `materialisation_hash` (or equivalent) shall be
  **host-generated execution metadata**; the LLM is not the authority.
  Implementation belongs to M.5.4.D.
- **R-C6** Promotion priority ratified: **P3 → P1 → P2 → P4**; P5 deferred.
- **R-C7** §16.25.2 deferrals stand (no activation of `authority_model`,
  `aggregation_modes`, `consensus_behaviour`).
- **R-C8** Inheritance findings accepted (build-time graph semantics, not
  runtime behavioural inheritance).
- **R-C9** D-tranche boundary: M.5.4.D determines HOW; M.5.4.B evidence and
  M.5.4.C conclusions may not be revisited without contradiction or new
  evidence.

---

## DP-C1 — Surface Classification Ratification

**Question:** adopt the Essential / Desirable / Optional / Logistical
classification (`m5s4c-surface-classification.md`) as the reference model for
future materialisation decisions?

| Option | Consequence | Evidence strength |
|---|---|---|
| 1. Ratify classification as-is | Future tranches cite one shared model | 31/31 surfaces evidence-backed; caveats recorded (weak lexical proxies, §16.25.2 dependencies) |
| 2. Ratify with amendments | Tech lead adjusts specific bands | Same evidence; amendments would be authority calls, not evidence calls |
| 3. Defer | Next analysis repeats the work | Weak: no counter-evidence exists |

**Bearing evidence:** classification table; C1 inventory (31 families, 460
leaf paths, uniform grammar); C4 lexicalisation tiers.

---

## DP-C2 — Ownership Model

**Question:** adopt the ownership matrix
(`m5s4c-ownership-matrix.md`) — Engine-Owned (5 operations), Shared Contract
(io/memory/metadata surfaces), LLM-Owned (declared-only interpretation), with
§16.25.2-deferred surfaces explicitly marked **declared-only/unowned today**?

| Option | Consequence |
|---|---|
| 1. Adopt matrix as reference | Establishes "engine-owned means executed; LLM-owned means interpreted; shared means both" as the allocation rule for M.5.4.D |
| 2. Adopt + promote specific surfaces | E.g. rule `weights.dynamic_rules` as engine-owned-to-be (see DP-C5-P1) |
| 3. Defer ownership model | Risks: F-8 duplication and zero-consumer projection persist into further tranches |

**Bearing evidence:** code consumption table (§2 of ownership doc);
`dynamic_rules` zero-consumer proof (`chord_adapter.py:57`); consensus-surface
zero-consumer proofs; corpus lexicalisation.

**Constraint:** §16.25.2 surfaces (aggregation/authority/consensus/
interaction-rights enforcement) stay deferred regardless of option — no
activation is proposed.

---

## DP-C3 — Tier Design Adoption

**Question:** adopt a tiered materialisation model
(`m5s4c-tier-design.md`) and select the execution default?

| Option | Consequence | Evidence |
|---|---|---|
| 1. Ratify tier definitions, keep **Full** as execution default | Tiers exist as design; no execution change until validated | Honest: no ablation proof yet |
| 2. Ratify tiers + select **Balanced** as future execution default, gated on an M.5.4.B-style validation corpus (future authorisation) |Balanced removes ≈389 est. tokens (15.0%) of zero-consumer surfaces | Cost-plus-weak-evidence inference; validation is mandatory before adoption |
| 3. Reject tiering | Keeps 15.6% Optional-band cost in every prompt (R-C2 amended) | No counter-evidence that the cost helps |

**Bearing evidence:** Optional-band cost (C3 §5); truncation evidence (F-B-8:
60/160 at 512-token output budget); CF-5 (budget-vs-benefit first-class);
tier doc §5 validation requirement.

---

## DP-C4 — Output Strategy

**Question:** adopt a response-extraction expectation for future runtime
consumption, within C-2/R-2 (observational, no deterministic enforcement)?

| Option | Consequence | Evidence |
|---|---|---|
| 1. Separator/label-first extraction order (label → embedded JSON → fenced JSON), annotation-only | Matches measured reality (labels in 61.3% of responses; 86.2% of present fields extracted via separator) | Strong |
| 2. Strict JSON-first expectation | Would contradict measured behaviour at the 512-token budget; likely worsens F-B-8 | Weak (contradicted) |
| 3. Add YAML expectations | No corpus evidence; contract change outside M.5.4.C scope | None (recorded as gap) |

**Bearing evidence:** C6 shape distribution; conformance `via` channels;
truncation cross-tab; C-2/R-2 standing rulings.

**Companion (evidence, not ruling):** the strongest anti-truncation lever is
output budget, not contract redesign (32/44 absent fields were truncation
casualties). Any budget change is a provider-runtime authority question and
belongs to a future DP-5-conformant tranche, not to materialisation.

---

## DP-C5 — Operational Promotion Candidates

Promotion means moving a declared-only surface into engine consumption — an
**implementation** decision for M.5.4.D, listed here as candidates only.

| # | Candidate | Evidence for | Evidence against / gaps |
|---|---|---|---|
| P1 | **Engine consumption of `weights.dynamic_rules`** (evaluate declared rules when composing effective weights) | Largest zero-consumer cost (≈304.1 chars ≈ 86 est. tokens ≈ 3.3% of every prompt); declared per persona; rules reference context keys the engine already computes (`user_intent`, `cluster_type`, `risk_level`) | No behavioural evidence that consuming them changes outputs (never tested); composition semantics need an ADR-grade ruling; interacts with R-2 determinism (rules are deterministic — favourable) |
| P2 | **Behaviour-trigger promotion** (make declared triggers evaluate) | F-2: `triggered_modes` = 0.0 across the whole accepted corpus — declared trigger machinery is inert; modes otherwise engine-executed and behaviourally visible | Trigger semantics (threshold types, `argument_received`) need definition; risk of changing persona behaviour mid-programme |
| P3 | **Single-source metadata surface** (resolve F-8 duplication: `config.metadata_requirements` vs `io_contract.metadata_expectations`; `io_multiplicity` vs `declared_multiplicity`) | Both representations carried in every prompt; recorded disagreement (F-4/F-8); a tier-level dedup exists in the Compressed design (renamed per R-C3) | Consolidation touches the materialiser contract — needs A-2-style regression validation; no behavioural risk expected (same information) |
| P4 | **Deproject zero-value surfaces from execution tiers** (tier lever, not engine work) | Optional band ≈15.6% of prompt (R-C2 amended) with weakest evidence | No ablation proof; requires DP-C3 + validation corpus |
| P5 | Consensus/authority/inheritance activation | **None** — explicitly out of scope | §16.25.2 deferral stands (standing ruling); DP-2 deferred arbiter; no owner semantics defined |

**Recommended M.5.4.D scoping priority (evidence-ranked, not authorised):**
P3 (duplication, lowest risk) → P1 (largest zero-consumer cost, deterministic)
→ P2 (needs semantic ruling first) → P4 (needs validation corpus).
P5 remains deferred.

---

## 2. Insufficiency Statements (special instruction compliance)

- No ablation corpus exists; **no surface-removal or promotion claim is
  behaviourally proven**. All DP options that change prompts or engines
  require the M.5.4.B-style validation pattern before replacing the accepted
  baseline.
- YAML suitability: no evidence (unmeasured).
- Per-surface causality: not derivable from this corpus.
- §16.25.2 post-deferral value of consensus-adjacent surfaces: not evidenced.

## 3. Tranche Boundary

This package proposes; it does not implement. M.5.4.D, if authorised, scopes
**how** ruled changes are implemented (mutation plan, validation plan,
rollback plan) — per the standing split: *M.5.4.C determines what should
change; M.5.4.D determines how those changes are implemented.*

---

**Prepared By:** Zed (GC)
**For:** fig (figurativelycthulhu, tech lead)
**Scope:** HITL-3 Batch M — Grammar Unification & Cognition Engine Integration