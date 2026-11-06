# ECOS-I Concern Record — ECOS-I-CR-004

| Field | Value |
|---|---|
| Concern ID | ECOS-I-CR-004 |
| Origin | ECOS-E:1 (AI Provider Landscape Assessment) |
| Source | AE-4 (Architecture Escalation Register, Classification Report §10) |
| Status | OPEN |
| Disposition | ROUTED TO ECOS-I (conditional — ECOS-E:2 confirmation first) |
| Authority | None |
| Architecture Change | Not Authorised |
| Recorded | 2026-11-05 |

## Concern

Deployment-Gated Capability Semantics

## Summary

Declared capability vs reachable capability can diverge at deployment level:

- vLLM: embeddings are a separate pooling model class, deployment-exclusive
  per server instance
- Exo: image generation gated behind `EXO_ENABLE_IMAGE_MODELS` (default false)

A capability declaration alone does not capture under what configuration a
capability is reachable. ADR-0103 §9 availability states may already cover
this divergence within the accepted baseline.

**This concern is conditional by design**: it escalates only if ECOS-E:2
confirms the existing availability-state model is insufficient. It is a
confirmation task first, an architecture question second. This record exists
so the condition is tracked explicitly and never silently dropped.

## Evidence

- D-6 (Classification Report §7.2)
- CED-8 (Contract Evolution Delta Ledger §4.1) — deferred question
- AE-4 (Classification Report §10)
- Classification Report §5.1 (Capability Matrix), §6
- ADR-0103 §9 (Availability States) — read-only baseline reference
- `ECOS-E-1-EVIDENCE-A.md`, `ECOS-E-1-EVIDENCE-B.md`

## Action

- Record
- Track
- Confirm ADR-0103 §9 sufficiency during ECOS-E:2 (read-only baseline
  consumption)
- Revisit During ECOS-I only if the baseline is confirmed insufficient

## Explicit Non-Decision

ECOS-E does not authorise:

- New Metadata
- New Contracts
- ADR Changes
- Architecture Changes

The concern is recorded only.

## Consumer

ECOS-I (conditional)

Secondary consumer: ECOS-E:2 (confirmation task owner).

## Closure Condition

Either: ECOS-E:2 confirms ADR-0103 §9 availability states suffice → concern
retired with citation; or: insufficiency confirmed → reviewed by ECOS-I and
dispositioned — Retired, Adopted, Deferred, or Ratified.

---

## ECOS-E:2 Review (2026-11-05) — AE-4 CONFIRMATION COMPLETED

**Outcome: baseline sufficient with declaration-level conditions; no ADR
change required. Retirement recommended subject to ECOS-E:6 validation.**

Determination (Object Model v1 §9, full text):

1. ADR-0103 §9.2 availability states are outcome vocabulary (Available /
   Unavailable / Unknown / Degraded) describing whether an observed Resource
   may currently be used — necessary, but they cannot express the gating
   *conditions* observed in ECOS-E:1.
2. The observed gating phenomena (env-flag, model-class, deployment-
   exclusive) are conditions, not outcomes. §9.2 can state *that* embeddings
   are unavailable on an instance; it cannot state *under what condition*
   they become available.
3. ADR-0103 §9.3 explicitly defers Registry Object runtime states (Topic 5)
   — not adoptable by ECOS-E.
4. The object model represents gating as **capability conditions**
   (model / configuration / deployment scopes) — declaration content within
   the ADR-0101 §5.3 reservation. Availability *evaluation* continues to
   consume ADR-0103 §9.2 states and §7.3 unknown semantics.

Conclusion: accepted baseline + declaration-level condition metadata fully
represents the observed gating. **No architecture change required.** Closure
condition's first branch is satisfied at the modelling level: confirmation
recorded with this citation; formal retirement recommended subject to
ECOS-E:6 validation.

Consumer: `ECOS-E-2-AI-PROVIDER-OBJECT-MODEL-V1.md` §9, §11.