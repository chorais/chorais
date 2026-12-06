# AUTHORITY-ECOS-F-15-WS-D-COMMISSION-01

**ADDENDUM-03 — Real LLM Validation & Prompt Discipline**

- **Authority:** ECOS Authority
- **Parent Workstream:** WS-D Understanding Generation Realisation
- **Status:** ACTIVE ADDENDUM

## 1. Purpose

The Authority determines that synthetic, mocked and deterministic validation alone is insufficient for WS‑D.

Understanding Generation ultimately depends upon execution against:

- **Real Foundation Models**
- **Real Language Models**
- **Real Provider Behaviour**

and therefore requires explicit validation against those systems.

This addendum establishes:

- **Real-LLM Validation**
- **Prompt Quality Requirements**
- **Structured Response Requirements**

for WS‑D.

## 2. Execution Hold

The Authority directs:

**No Real-LLM validation may commence automatically.**

Real-LLM testing requires:

**Explicit Authority Confirmation**

immediately before execution.

This requirement exists because:

- **Cost**
- **Model Drift**
- **Provider Variation**
- **Operational Risk**

must be reviewed at execution time rather than assumed.

## 3. Milestone Dependency

Real-LLM testing shall be treated as:

**A validation activity** — not **a development activity.**

It shall occur only after:

- **WS-D behaviour**
- **Replay**
- **Attribution**
- **Audit**
- **Generation**

have first passed deterministic and local verification.

## 4. Prompt Discipline

All prompts used for Understanding Generation validation shall be reviewed before use.

Prompts shall optimise for:

- **Structure**
- **Determinism**
- **Traceability**
- **Attribution**
- **Generation Fidelity**

rather than conversational quality.

## 5. Prompt Review Requirement

Before Real-LLM execution, every prompt shall be evaluated against:

- **PD-1 Clarity** — Can a third party determine exactly what is being requested?
- **PD-2 Reconstructability** — Can the input be reconstructed later for replay and audit?
- **PD-3 Determinism** — Does the wording minimise unnecessary response variation?
- **PD-4 Structured Output Bias** — Does the prompt encourage structured responses?
- **PD-5 Generation Utility** — Does the output support Understanding Results, Derived Assertions and Engram Candidates without extensive repair?

## 6. Structured Response Requirement

The Authority expects prompts to favour structured outputs.

Where possible, prompts should guide outputs toward:

- **Sections**
- **Objects**
- **Fields**
- **Enumerated Findings**
- **Evidence Statements**
- **Attributable Reasoning**

rather than free-form prose.

## 7. Understanding Result Readiness

Prompts shall be assessed against:

- **UR-1** — Can the response be transformed into an Understanding Result?
- **UR-2** — Can the response support Derived Assertion Proposal extraction?
- **UR-3** — Can the response support Engram Candidate construction?
- **UR-4** — Can replay explain why this response was produced?

## 8. Prompt Correction Pass

Before any Real-LLM validation run:

**Every validation prompt shall undergo a correction pass.**

The correction pass shall:

- **Reduce ambiguity**
- **Remove contradictory instructions**
- **Improve structure**
- **Increase replayability**
- **Increase attribution fidelity**

without changing intended meaning.

## 9. Real-LLM Validation Evidence

Produce:

- **WS-D-LLM-D1** — Prompt Review Matrix
- **WS-D-LLM-D2** — Prompt Correction Report
- **WS-D-LLM-D3** — Structured Response Assessment
- **WS-D-LLM-D4** — Understanding Result Suitability Report
- **WS-D-LLM-D5** — Provider Behaviour Assessment

for every validation batch.

## 10. Acceptance Criteria

Real-LLM validation may only be considered successful when:

- **AC-LLM-1** — Prompts reviewed.
- **AC-LLM-2** — Prompt corrections documented.
- **AC-LLM-3** — Structured outputs achieved.
- **AC-LLM-4** — Understanding Results derivable.
- **AC-LLM-5** — Derived Assertion Proposals derivable.
- **AC-LLM-6** — Engram Candidates constructable.
- **AC-LLM-7** — Replay explanation possible.

## 11. Failure Conditions

The validation automatically fails if:

- Outputs cannot be converted into Understanding Results.
- Outputs require ad-hoc repair.
- Prompt corrections are undocumented.
- Replayability cannot be demonstrated.

## 12. Authority Intent

The objective of Real-LLM validation is not to prove that a language model can generate text.

The objective is to prove that:

**Prompt → Understanding Result → Derived Assertion Proposal → Engram Candidate**

can operate as a coherent, attributable and replayable chain.

Accordingly, prompt quality is considered a first-class engineering concern and not merely a testing concern.

The Authority directs that all Real-LLM validation activity be **paused pending explicit confirmation immediately prior to execution.**
