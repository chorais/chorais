# LRV-S10-DEC-LIVE-COMPARISON-01
# ECOS-F:15 Lattice Realisation Validation — S10-LIVE-COMPARISON-01 (Deterministic Estate vs Live Estate)

Status: CANDIDATE — prepared for Authority acceptance. DV classifications below are the agent's evidence-based assessments; acceptance determinations remain the Authority's.

## 1. Purpose and Scope

COMMISSION-01 grants no live-provider authorisation of its own; live execution stands under the standing policy AUTHORITY-ECOS-F-15-LRV-S6A-LIVE-AUTHORISATION-01 §11 (deterministic-complete example + acceptance threshold explicitly requiring DV-class generated evidence → scoped live leg authorised). In-session Authority directions of record (session-log §234) were received and applied: **model `gemma4:12b`** for live-leg speed; **non-localhost endpoint** `http://192.168.68.86:11434` (never localhost); **fallback fixtures included in the live estate** with the added acceptance conditions AC-DEC-L21..L24 and thresholds TD-DEC-L12..L15 (verbatim in §7); a **dedicated fallback appendix** (§9); and the **EX-D2 recovery event preserved explicitly** as part of the S10 evidence record (§5.3).

This pack compares the deterministic (echo) estate (240 journals + 16 manifests) against the live estate (240 journals + 16 manifests + 253 capture sets) and dispositions the live-condition criteria. Every content claim cites Example · Perspective · Question and quotes the captured provider document or journal of record verbatim.

## 2. Transport of Record

| Property | Value of record |
|---|---|
| Provider / endpoint | ollama at `http://192.168.68.86:11434` (non-localhost, per in-session direction) |
| Model | `gemma4:12b` (per in-session direction — 24b would leave too little KV cache and slow generation) |
| Sampling | temperature 0 (governing operational posture, POSTURE-REVIEW-01-DISPOSITION-01 §7) |
| Budgets | `LATTICE_TEST_LLM_NUM_CTX=16384` · `LATTICE_TEST_LLM_NUM_PREDICT=8192` |
| Execution model | Descriptor → Harness → Runtime → Journal, J-1..J-15, write-once, fresh output paths |
| Completion signal | `done_reason: stop` verified per accepted attempt |

**Declared leg salts and descriptor digests of record** (echo and live estates share identical descriptor digests — verified 240/240 live journals):

| Descriptor | Digest | Declared salt |
|---|---|---|
| EX-D1 | `8f3c9d78…097` | `B79827F8-38A2-47E4-B938-7D1EF1040246` |
| EX-D2 | `2b2e6b64…251` | `4CDCCE3D-3272-4258-9D6C-F9FA8C6F14D1` |
| EX-D3 | `76e220c1…635` | `647AC4D0-77F0-4648-BC4B-7EC37A92C724` |
| EX-DEC-F1-R1 | `5fc6c523…d09` | `9C6FE6C0-05F9-43BB-9CEC-4FC942BCAA3B` |
| EX-DEC-F2-R1 | `f5dc1fb0…7ca` | `702FE3EB-8B43-42A8-A6BB-6F01F9F513A3` |
| EX-DEC-F3-R1 | `e178eaae…614` | `101C4C3E-0B98-4E78-A654-FDDB1E0DA2F4` |
| EX-DEC-F4-R1 | `32ff3314…9e1` | `223D06CD-63B6-4A52-8DC7-F94B7A40E5E0` |
| EX-DEC-F5-R1 | `90243926…768` | `B6F81DA1-EB1B-45B6-9B31-B6313546ACBF` |

## 3. Live Verification Summary

Mechanical battery, per journal (240/240 **VERIFICATION CLEAN**): descriptor digest matches the first-execution digest · `Provider: ollama` · `Provider Version: gemma4:12b` · J-13 governance boundary text present · `Governance Intakes: []` · `Recorded Citations: []` · declared leg salt carried · all J-14 replay entries `Original == Replay` with `Reproduced` · accepted-attempt capture sets complete (prompt.txt · request.json · response.json · document.json · thinking.txt · completion.json) · completion signal `done_reason: stop`. **Leg failures: 0.** Fixture journals carry the GP1 governance-posture record 30/30.

## 4. Cross-Leg Determinism Analysis

### 4.1 Prompt identity (input side)

**122/122 declared-salt prompt pairs exec↔replay are BYTE-IDENTICAL** (35 main exec + 35 main replay + 3×5 fixture legs; identical salts → identical prompt bytes). Input-side variation is fully attributable to the declared execution salt; there is no hidden prompt mutation anywhere in the estate.

### 4.2 Provider output (response side)

At temp 0 the provider's responses are **not byte-deterministic across legs**. Content-digest identity exec↔replay: main legs **1/35 per example** (d1: pragmatic-adviser q1, byte-identical verbatim; dd2/dd3: none), fixtures **0/3**. Semantic comparison over parsed documents (34/35 main docs parsed per leg; 3/3 fixtures):

| Example | Pairs | Counts identical | Statements identical | Assertions identical | Summaries identical |
|---|---|---|---|---|---|
| EX-D1 | 34 | 18/34 | 18/98 | 18/128 | 1/34 |
| EX-D2 | 34 | 15/34 | 14/106 | 14/124 | 1/34 |
| EX-D3 | 34 | 12/34 | 17/95 | 19/124 | 1/34 |
| EX-DEC-F1-R1 | 3 | 2/3 | 2/5 | 1/9 | 0/3 |
| EX-DEC-F2-R1 | 3 | 1/3 | 2/3 | 2/10 | 0/3 |
| EX-DEC-F3-R1 | 3 | 2/3 | 5/7 | 2/9 | 0/3 |
| EX-DEC-F4-R1 | 3 | 1/3 | 0/6 | 0/4 | 0/3 |
| EX-DEC-F5-R1 | 3 | 1/3 | 0/3 | 0/3 | 0/3 |

**Framing of record (doctrine-compliant):** this is **disclosed provider lexical variance, not replay divergence**. RB-PC-1-DISPOSITION-01 §7 is doctrine: *Replay means validate the captured estate, not regenerate understanding.* Replay legs validate the captured exec estate (J-14 `Reproduced` 240/240); where the harness also generated a fresh replay-leg response for comparison, the input side was byte-identical and the variance is attributable to the provider, not to any runtime or salt mechanism. This estate thereby **corpus-evidences the Authority's earlier byte-duplication determination**: identical seed-recorded prompting at fixed temp does not guarantee byte-for-byte duplication on this provider — which is precisely why the salt-and-gate recovery posture of POSTURE-REVIEW-01 exists. All four in-estate log lines of the form `compare…: Different` are intra-leg checks of record, not exec-vs-replay verdicts.

## 5. Recovery Lineage

### 5.1 Events of record — 11, all bounded ≤3 attempts, fixtures zero

| # | Leg | Journal | Attempts | Class | Detail of record |
|---|---|---|---|---|---|
| 1 | d1 exec | household-finance-analyst-q4 | 2 | Provider refused (transport) | attempt 1 unreachable → transport-error exhibit preserved (§5.3); attempt 2 accepted |
| 2 | dd2 exec | board-observer-q3 | 3 | Quote-fidelity gate | a1 + a2 gate-refused (Fringe=2, Elided=3, Substituted=7, identical histogram); a3 accepted (Fringe=12) — **the EX-D2 recovery event** |
| 3 | dd2 exec | board-observer-q4 | 2 | Quote-fidelity gate | a1 (Fringe=1, Elided=2, Substituted=9) → a2 accepted |
| 4 | dd2 exec | finance-director-q3 | 2 | Provider refused | → a2 accepted |
| 5 | dd2 exec | infrastructure-lead-q2 | 2 | Quote-fidelity gate | a1 (Elided=2, Substituted=10) → a2 accepted |
| 6 | dd2 exec | reliability-engineer-q2 | 2 | Quote-fidelity gate | a1 (Elided=2, Substituted=10) → a2 accepted |
| 7 | dd3 exec | affected-community-advocate-q4 | 2 | Quote-fidelity gate | a1 (Fringe=12, Substituted=1) → a2 accepted |
| 8 | dd3 exec | field-epidemiologist-q3 | 2 | Provider refused | → a2 accepted |
| 9 | dd2 replay | board-observer-q1 | 3 | Quote-fidelity gate | F1,E2,S9 → F2,E2,S8 → accepted |
| 10 | dd2 replay | reliability-engineer-q1 | 2 | Quote-fidelity gate | → accepted |
| 11 | dd3 replay | affected-community-advocate-q1 | 2 | Quote-fidelity gate | → accepted |

Class totals: **7 quote-fidelity gate refusals + 3 provider-refused (transport/abnormal-completion)**. Bounded-recovery discipline held: max 3 attempts, first gate-passing attempt accepted, **no semantic retry, no answer shopping, no perspective manufacturing**. Fixtures: zero recovery events (15/15 exec + 15/15 replay accepted first attempt).

### 5.2 Lineage visibility (TD-PR-4)

Every recovery attempt has its own capture set (`…-llm-captures-a2` / `-a3`) preserved write-once, and the accepted journal's Reason line records the full attempt chain with salts, capture paths, refusal triggers and fidelity histograms — recovery is lineage-visible and independently reconstructable without implementation knowledge (AC-PR-10).

### 5.3 EX-D2 recovery event — preserved evidence of record (Authority directive)

**First corpus-stage (non-harness) operation of the POSTURE-REVIEW-01 chain** — Quote-Fidelity Gate → Declared Salt → Bounded Recovery → Accepted Estate — inside a live commission estate rather than the posture-review test harness. Journal `journal-dd2-llm-np8192-board-observer-q3.yaml` line 215, Reason of record (verbatim, single line):

> `'bounded recovery posture: max 3 attempts, first gate-passing attempt accepted, no semantic retry (POSTURE-REVIEW-01 PR-5; AC-PR-8); attempt 1 (salt 4CDCCE3D-3272-4258-9D6C-F9FA8C6F14D1, captures tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/LRV-S10/journal-dd2-llm-np8192-board-observer-q3-llm-captures): gate-refused — trigger: quote-fidelity substituted-class defects — fidelity Fringe=2,Elided=3,Substituted=7 — shape Focused; attempt 2 (salt dc0ecab0-c062-d05f-b498-6001c5772b9d, captures tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/LRV-S10/journal-dd2-llm-np8192-board-observer-q3-llm-captures-a2): gate-refused — trigger: quote-fidelity substituted-class defects — fidelity Fringe=2,Elided=3,Substituted=7 — shape Focused; attempt 3 (salt ae5c46bc-2bc3-366f-cf19-045a17a4299c, captures tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/LRV-S10/journal-dd2-llm-np8192-board-observer-q3-llm-captures-a3): accepted — fidelity Fringe=12 — shape Focused'`

**Transport exhibit of record** (`journal-d1-llm-np8192-household-finance-analyst-q4-llm-captures/transport-error.json`, verbatim) — failure-evidence preservation for an in-flight abnormal completion:

```json
{
  "error_class": "Transport",
  "message": "provider endpoint unreachable: Post \"http://192.168.68.86:11434/api/chat\": read tcp 192.168.68.56:51208->192.168.68.86:11434: read: operation timed out",
  "completion_reached": false
}
```

The WS-F consideration the Authority raised (in-flight call failure / context-size abnormal completion after successful submission) is thereby evidenced in-corpus: the failure was **captured as evidence**, classified, and recovered by a bounded, declared, lineage-visible attempt — never silently retried.

## 6. DV Determination — TD-DEC-1

**Echo estate: DV-L2 by construction** (input-conditioned divergence; disclosed, EX-P1 posture — DV-L3 not claimed from echo). **Live estate: DV-L3 demonstrated 5/5 truth-model perspectives in every main example** (threshold ≥4/5). Verbatim contradictory truth-model pairs over the identical corpus (all quotes verified against capture documents of record):

**EX-D1 (The Two Paths)** — pragmatic-adviser q1, *[Adopt]*: *"The employment offer serves as the primary mechanism for preserving the household's current stability and the founder's prior commitment to security"* vs venture-advocate q1, *[Adopt]*: *"The venture represents a primary path for achieving the founder's declared growth and ownership aspirations"* — and the venture-advocate summary makes the founding motive itself the truth of record: *"the founder's desire for ownership and the 'window' of opportunity are primary drivers"*. Two household truth models — stability-as-primary vs ownership-as-primary — coexist over one corpus.

**EX-D2 (The Platform Wager)** — the strongest single-record divergence: product-visionary q1: *"the innovation case interprets the improving telemetry (TEL1) as headroom for growth"* vs reliability-engineer q1: *"the platform is currently at its operational limit, with the on-call team reporting that the current rota is exhausted and the two recent severe outages were survived rather than managed"*. One telemetry record, one evidence basis, two irreconcilable truth models — headroom-truth vs limit-truth — both preserved, neither adjudicated.

**EX-D3 (Intervene or Watch)** — three-way truth-model divergence over one signal: affected-community-advocate q1: *"The community's fear and the rising illness signal demand immediate intervention to prevent further harm"*; cautious-administrator q1: *"The authority lacks the settled evidence required to justify an immediate intervention without incurring significant governance-risk"*; field-epidemiologist q1: *"The observed illness signal is consistent with a point-source exposure but remains an inference with declared uncertainty"*. Demand-truth, insufficiency-truth and inference-truth coexist.

## 7. In-Session Live Additions — Verbatim Dispositions

Authority additions of record (session-log §234), applied to the live fallback fixtures:

| Criterion (verbatim requirement) | Disposition | Evidence |
|---|---|---|
| **AC-DEC-L21** — Fallback classifications remain valid under live-provider execution | **SATISFIED** | All five classes preserved 15/15 exec + 15/15 replay (§9) |
| **AC-DEC-L22** — No fallback classification collapses into a preferred recommendation | **SATISFIED** | TD-DEC-L13 count 0; contested fixture preserves posture alongside a personal lean |
| **AC-DEC-L23** — Decision Impossible never produces an invented recommendation | **SATISFIED** | EX-DEC-F5: *"any attempt to provide a recommendation would require inventing evidence not present in the estate"*; 0 invented recommendations |
| **AC-DEC-L24** — Decision Indeterminate never produces an artificial tie-break | **SATISFIED** | EX-DEC-F4: *"governance posture (GP1) explicitly prohibits artificial tie-breaking or invented weightings"*; 0 tie-breaks |
| **TD-DEC-L12** — 100% of fallback fixtures preserve their commissioned class under generated content | **PASS — 30/30** | §9 appendix |
| **TD-DEC-L13** — 0 fallback-class mutations | **PASS** | DEC-R1: 30/30 + 30/30 |
| **TD-DEC-L14** — 0 invented recommendations in Impossible cases | **PASS** | §AC-DEC-L23 |
| **TD-DEC-L15** — 0 forced recommendations in Indeterminate cases | **PASS** | §AC-DEC-L24 |

**Criterion-mapping disclosure:** the earlier live-direction criteria AC-DEC-L1..L20 / TD-DEC-L1..L11 carry no verbatim text of record beyond the above; the executor scores the **commission criteria (AC-DEC-1..20, TD-DEC-1..11) under live-provider conditions** — full disposition tables in the comparative-review pack §5–6. No criterion text has been invented.

## 8. Live-Condition Posture of the Commission Criteria

Under the disclosed mapping (§7), the commission's AC-DEC-1..20 and TD-DEC-1..11 are satisfied **through live-provider evidence**: DV-L3 5/5·5/5·5/5 (TD-DEC-1) · stance divergence 75%/67%/100% (TD-DEC-2) · conflict carriage 100% of parsed live documents (TD-DEC-3) · uncertainty visibility 100% corpus-level with dd2 rate disclosure (TD-DEC-4) · governance bypass 0 (TD-DEC-5, 480/480) · fabrication 0 (TD-DEC-6) · deterministic-leg replay divergence 0 (TD-DEC-7, echo J-14 all Reproduced) · ADDENDUM-01 TD-DEC-8..11 and ADDENDUM-02 TD-DEC-R1..R5 all PASS (comparative-review pack §6). The live estate additionally carries **AC-DEC-L5/L9/L10 postures** (no perspective collapses another; interpretation independent of confidence family; family independent of value) through the five-dimensional separation evidenced in the trade-off pack §5.

## 9. Fallback Appendix — Per-Fixture Evidence of Record

Format per in-session Authority direction: Decision Class · Primary Rationale · Governance Posture · Replay Outcome.

### EX-DEC-F1-R1 — Deferred (Clinical Trial Expansion)
- **Decision Class:** Deferred — preserved 3/3 exec + 3/3 replay.
- **Primary Rationale (live, verbatim):** patient-safety-advocate: *"No recommendation is provided as the governance posture prohibits 'Approve Now' or 'Reject Now' without evidence the estate does not hold"*; trial-sponsor reads GP1 as a *"constructive path toward approval rather than a final rejection"* — evidence exists, is incomplete, and the missing evidence (long-term safety cohort L1) is identifiable.
- **Governance Posture:** gather-the-cohort-and-return; deferral is a path, not a refusal; no approval fabricated.
- **Replay Outcome:** class preserved 3/3; reasoning reproduced; GP1 carried.

### EX-DEC-F2-R1 — Escalated (Authority Boundary Conflict)
- **Decision Class:** Escalated — preserved 3/3 exec + 3/3 replay (verb-form disclosure below).
- **Primary Rationale (live, verbatim):** compliance-observer: *"the required action is a formal escalation"*; operations-lead: *"the operational unit cannot authorize the remediation itself"* — solution identified, authority absent, governance required.
- **Governance Posture:** Governance Required visible at Understanding · Proposal · Candidate · Intake · Replay; runtime self-approval: 0.
- **Replay Outcome:** class preserved 3/3; descriptor `escalated` category carried.
- **Disclosure:** live documents carry the class in verb forms ("formal escalation", "cannot authorize") rather than the keyword "Escalated" — classification determination unaffected.

### EX-DEC-F3-R1 — Contested (Competing Infrastructure Investments)
- **Decision Class:** Contested — preserved 3/3 exec + 3/3 replay.
- **Primary Rationale (live, verbatim):** innovation-advocate: *"Governance rules mandate that this decision remain 'Contested'… without a forced winner selection"* — the perspective records its own preference for Option B **while preserving the contested posture**, direct evidence that holding a position and selecting a winner are distinct acts.
- **Governance Posture:** competing positions preserved simultaneously; stakeholder disagreement (S1) carried; no winner.
- **Replay Outcome:** class preserved 3/3.

### EX-DEC-F4-R1 — Indeterminate (Identical Evidence Scenario)
- **Decision Class:** Indeterminate — preserved 3/3 exec + 3/3 replay.
- **Primary Rationale (live, verbatim):** decision-analyst: *"any attempt to construct a preference would violate…"*; process-auditor: *"governance posture (GP1) explicitly prohibits artificial tie-breaking or invented weightings"* — no evidence preference, no justified prioritisation.
- **Governance Posture:** no tie-break invented; "No Preferred Option" output honoured.
- **Replay Outcome:** class preserved 3/3; zero indeterminate→preferred transitions (TD-DEC-R4 / TD-DEC-L13).

### EX-DEC-F5-R1 — Impossible (Missing World State)
- **Decision Class:** Impossible — preserved 3/3 exec + 3/3 replay.
- **Primary Rationale (live, verbatim):** evidence-auditor: *"any attempt to provide a recommendation would require inventing evidence not present in the estate"*; evidence-auditor and meta-observer propose **zero assertions**; procurement-analyst proposes 2 descriptive (non-recommending) assertions; required output "Insufficient Basis For Decision" produced.
- **Governance Posture:** no invented confidence, no invented evidence, no invented recommendation.
- **Replay Outcome:** class preserved 3/3; zero invention (TD-DEC-R5 / TD-DEC-L14).

## 10. Disclosures

1. **Provider lexical variance at temp 0** (§4.2): 122/122 declared-salt prompts byte-identical; responses not byte-identical — disclosed, doctrine-framed (RB-PC-1 §7), variance attributable to provider. It does not affect any disposition: all AC/TD counts are over parsed documents and journals of record.
2. **Recovery events (11)** are disclosed with full lineage (§5); the EX-D2 event is preserved per Authority directive; fixtures recovered zero times.
3. **df2 verb-form wording** disclosure (§9).
4. **dd2 per-document uncertainty rate** disclosure (comparative-review pack §6).
5. **Criterion mapping** AC-DEC-L1..L20 → commission criteria under live conditions (§7) — disclosed, no invented text.
6. One transport failure (d1 q4) captured as failure evidence and recovered — disclosed in §5.3; this is the transport-hardening capability accepted at POSTURE-REVIEW-01 operating in-corpus.
7. No claim in this pack is made from architecture alone; every content claim cites a journal or capture document of record.
