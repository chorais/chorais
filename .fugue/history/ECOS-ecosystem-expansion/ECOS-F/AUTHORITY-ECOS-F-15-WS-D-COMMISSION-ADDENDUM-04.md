# AUTHORITY-ECOS-F-15-WS-D-COMMISSION-01

**ADDENDUM-04 — Understanding Result Structure & LLM Output Contract**

- **Authority:** ECOS Authority
- **Parent Workstream:** WS-D Understanding Generation Realisation
- **Status:** ACTIVE ADDENDUM

## 1. Purpose

The Authority determines that WS‑D requires a canonical:

**Understanding Result**

structure before substantial generation implementation begins.

The objective is:

**Provider Output → Understanding Result → Derived Assertion Proposal → Derived Assertion Candidate → Engram Candidate**

with minimal interpretation loss between stages.

## 2. Execution Hold

The Authority directs:

**No Real-LLM Validation**

until:

- **Understanding Result Structure**
- **Provider Output Contract**
- **Structured Prompt Discipline**

have been reviewed and accepted.

This supplements the existing Real‑LLM hold established in WS‑D ADDENDUM‑03.

## 3. Required Deliverable

Produce:

**WS-D-UR-01 — Understanding Result Structure Review**

before any real-provider validation activity.

## 4. Core Review Questions

- **UR-1** — What fields constitute an Understanding Result?
- **UR-2** — Which fields come directly from provider output?
- **UR-3** — Which fields are runtime-derived?
- **UR-4** — Which fields map directly to Engram Candidate content?
- **UR-5** — Which fields support Derived Assertion extraction?

## 5. Structured Output Requirements

The review shall define a structured output contract capable of carrying:

- **Summary**
- **Findings**
- **Evidence References**
- **Reasoning Trace**
- **Proposed Assertions**
- **Proposed Relationships**
- **Confidence Recommendations**
- **Explanation**

without requiring ad-hoc parsing.

## 6. Prompt Quality Requirements

The review shall assess prompt structures against:

- **Replayability**
- **Auditability**
- **Determinism**
- **Understanding Extraction**
- **Candidate Extraction**
- **Engram Construction**

requirements.

## 7. Provider Contract Categories

Every Understanding Result field shall be classified as:

- **Provider-Supplied**
- **Runtime-Supplied**
- **Derived**
- **Governance-Supplied**

## 8. Candidate Mapping Matrix

Produce:

**Understanding Result Field → Derived Assertion Candidate Field → Engram Candidate Field**

showing the complete transform chain.

## 9. Acceptance Criteria

- **AC-UR-1** — Every Understanding Result field has an owner.
- **AC-UR-2** — Every Understanding Result field has replay semantics.
- **AC-UR-3** — Every Understanding Result field maps to downstream artefacts or is explicitly temporary.
- **AC-UR-4** — Provider output supports automated candidate extraction.
- **AC-UR-5** — Provider output supports Engram construction.
- **AC-UR-6** — Prompts are reviewed and corrected before Real‑LLM execution.

## 10. Authority Intent

The WS‑D runtime should not rely on:

**Unstructured prose**

as its primary generation format.

The Authority expects Zed to define a structure that maximises:

**Replayability · Auditability · Candidate Generation · Engram Generation**

before large-scale generation implementation begins.
