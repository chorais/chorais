# DP-D6 — Governed Runtime Behaviour Preservation Report

> Commission: AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-PRESERVATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-12 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-PRESERVATION-01-DISPOSITION-01)

## 1. Question of record

Does the user-facing documentation corpus preserve the accepted Governed Runtime Behaviour model — governance evaluation, classification, admissibility, decision logic, governed write planes, fail-closed behaviour, service boundaries, operator invocation, trust-seam design, and the authority-versus-runtime responsibility split — with governance decisions kept distinct from trust enforcement, existing in-process governance kept distinct from future WS-S Governance Stewardship realisation, and P5-D design kept distinct from P5-R realisation and WS-I integration (DP6-AC1..AC4)?

## 2. Method

Source map verified against the repository: `lattice/internal/authoritytrust/gate_test.go` (Layer-A admission gate), `lattice/internal/invocation` (fail-closed ErrNotRealised, zero-grant), `lattice/internal/stimulus/behaviour/execution.go` (GD-1..5 governed behaviour), ADR-0124 (governance) and ADR-0134 (trust), the SCD/P5-D determinations, and the AG-4 gating posture. Review target: `website/lattice/custom/*.html`, with generated pages assessed for routing only.

## 3. Findings

### 3.1 Governance and trust responsibilities documented separately

**Finding.** The hand-authored corpus carries the governance boundary strongly: "Understanding proposes, governance decides; the runtime never approves" (`understanding-engine.html`, `capability-map.html` Governance-boundary entry, `decision-support.html`). Trust enforcement appears only where the runtime actually enforces it — the Layer-A admission gate and fail-closed invocation — and is not conflated with governance evaluation. No hand-authored page claims trust-fabric behaviour.

**Evidence.** `internal/authoritytrust/gate_test.go`; `internal/invocation` zero-grant fail-closed posture; page-by-page review.

**Determination.** DP6-AC1 satisfied with no edit required in the hand-authored corpus. The distinction was preserved by correct authorship, and this review confirms it rather than merely asserting it.

**Implication.** The preservation risk here was drift, not error; the review closes the drift question for the current corpus.

### 3.2 No unimplemented security capability described as realised

**Finding.** Corpus-wide, no page claims realised encryption, key management, authentication, authorisation fabric, federation trust or mesh behaviour. Two generated-side exceptions were found and are routed rather than edited: `generated/trust.html` carries an "Implemented" badge on a federation-trust concept over `internal/authoritytrust` — a Layer-A admission gate presented as federation trust — and `generated/structural-absence.html` carries the exchange-exclusion wording with an incorrect LD-3.1 citation. Both are graph output and both touch accepted-doctrine framing; they are STOP items for Authority.

**Evidence.** `internal/authoritytrust` scope vs the badge claim; structural-absence citation vs LD-2.3/MD-1 exclusion sources; both pages under `generated/**` (graph regeneration route).

**Determination.** DP6-AC2 satisfied for the hand-authored corpus; the generated-side conflicts are recorded in DP-D9 (DP-UC-04, DP-UC-05) with STOP flags and routed to regeneration in DP-D10.

**Implication.** These are the two most consequential generated-corpus findings of this commission; they require Authority eyes precisely because correcting them implicates doctrine citation, which this commission may not amend (§12 of the commission).

### 3.3 P5-R remains explicitly AG-4 gated

**Finding.** No page describes P5-R service realisation. The capability map's new boundary sentence (executed under DP-4) states positively that service contracts exist as design artefacts and no network service realisation is claimed. The AG-4 gate itself is a governance instrument and is not user-facing vocabulary; its absence from user prose is correct — the operative user-facing statement is "not realised", which is what the site now says.

**Evidence.** SCD determinations; capability-map change C-03; absence of any P5-R claim corpus-wide.

**Determination.** DP6-AC3 satisfied.

**Implication.** None outstanding.

### 3.4 WS-S and WS-I ownership boundaries intact

**Finding.** The corpus correctly assigns federation/mesh/distributed behaviour to successor workstreams (`deployments.html`, the capability-map gaps section, `what-lattice-cannot-do.html`). The commission's edits did not transfer any WS-S or WS-I responsibility into user-facing WS-G prose: the recovery page's WS-S disclosure explicitly names the security workstream as the owner of the hardening, and the exchange entries explicitly disclaim federation.

**Evidence.** DP-D8 changes C-03, C-07; boundary prose review.

**Determination.** DP6-AC4 satisfied. DPT-7 (no documentation change transfers WS-S or WS-I responsibilities into WS-G) passes by construction: every executed change was checked against this rule (DP-D8 register).

**Implication.** None outstanding.

### 3.5 Governed write planes and fail-closed behaviour

**Finding.** Fail-closed behaviour is represented where the corpus speaks operationally: refusal pages (golden refusals, recovery), the new replay-drift refusal (DP-1), the conditioning fail-closed notes (DP-1/DP-2), and the exchange refusal-as-evidence framing (DP-4). Governed write planes are correctly implied by the promotion ladder prose (candidates never self-promote).

**Evidence.** Edits C-05, C-06, C-10; existing refusal prose.

**Determination.** Consistent; no correction required beyond those already registered.

**Implication.** The fail-closed narrative is now coherent across lens, replay, preservation and transfer pages.

## 4. Acceptance criteria assessment

| Criterion | Verdict | Note |
|---|---|---|
| DP6-AC1 — governance and trust responsibilities documented separately | PASS | §3.1 |
| DP6-AC2 — no unimplemented security capability described as realised | PASS for hand-authored corpus | §3.2 generated-side conflicts routed as STOP items |
| DP6-AC3 — P5-R remains explicitly AG-4 gated | PASS | §3.3 |
| DP6-AC4 — WS-S and WS-I ownership boundaries remain intact | PASS | §3.4 |

## 5. Determination

**DP-6 Governed Runtime Behaviour Documentation Preservation: EXECUTED.** The governed runtime model is preserved: governance and trust remain distinct in prose as in runtime, the design/realisation boundary is explicit, and the two generated-corpus conflicts that could blur these boundaries are routed to Authority with STOP flags rather than amended inside a documentation commission.
