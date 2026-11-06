# ECOS-I Concern Record — ECOS-I-CR-005

| Field | Value |
|---|---|
| Concern ID | ECOS-I-CR-005 |
| Origin | ECOS-E:1 (AI Provider Landscape Assessment) |
| Source | AE-5 (Architecture Escalation Register, Classification Report §10) |
| Status | OPEN |
| Disposition | ROUTED TO ECOS-I |
| Authority | None |
| Architecture Change | Not Authorised |
| Recorded | 2026-11-05 |

## Concern

Authentication Posture Metadata

## Summary

Observed auth posture varies in ways with governance consequences:

- Ollama: none locally; Bearer for cloud
- llama.cpp: opt-in (`--api-key`/`--api-key-file`, SSL)
- vLLM: opt-in with a documented gap (`--api-key` covers `/v1`, `/v2`,
  `/inference` only; `/invocations` unauthenticated); multi-node internal
  traffic documented as unencrypted
- Exo, Unsloth: not documented (UNKNOWN)

Trust-relevant metadata is observed but has no accepted declaration concept.
Trust architecture is reserved: ADR-0102 §17A BC-3 (Trust Boundary) reserves
trust; findings are recorded only and no governance or trust policy is
redefined by this record.

## Evidence

- D-5 (Classification Report §7.2)
- CED-2 (Contract Evolution Delta Ledger §4.1) — missing metadata
- AE-5 (Classification Report §10)
- Classification Report §5.3 (Protocol Matrix, auth posture row)
- `ECOS-E-1-EVIDENCE-A.md`, `ECOS-E-1-EVIDENCE-B.md`

## Action

- Record
- Track
- Revisit During ECOS-I
- Surface as ECOS-H (Identity & Trust) input via governance findings

## Explicit Non-Decision

ECOS-E does not authorise:

- New Metadata
- New Contracts
- ADR Changes
- Architecture Changes
- Trust Architecture Redefinition

The concern is recorded only.

## Consumer

ECOS-I

Secondary consumer: ECOS-H (Identity & Trust) — trust architecture is
reserved; this record contributes findings only.

## Closure Condition

Reviewed by ECOS-I; dispositioned — Retired, Adopted, Deferred, or Ratified.

---

## ECOS-E:2 Review (2026-11-05)

**Outcome: declaration home recorded; concern REMAINS ROUTED (trust
reserved).**

ECOS-E:2 (AI Provider Object Model v1, §4.2, §4.8) records the declaration
home for authentication posture: a **per-surface `auth-posture` attribute**
(none / bearer / api-key / unknown + notes), descriptive only, plus
operational constraint notes (e.g. vLLM partial coverage,
`/invocations` gap, unencrypted multi-node traffic) as governance metadata.
No trust semantics, no trust evaluation, no identity correlation — the
trust architecture remains reserved (BC-3), and ECOS-H territory was not
entered.

The *existence of a declaration home* does not settle the concern's actual
question — whether auth posture becomes **contract metadata**. That
adoption decision remains with ECOS-I / ECOS-H. This record REMAINS ROUTED
TO ECOS-I with unchanged disposition, now carrying the modelling position as
findings input. CED-2 disposition: POSITION RECORDED; still ROUTED.

Consumer: `ECOS-E-2-AI-PROVIDER-OBJECT-MODEL-V1.md` §4.2, §4.8, §11.