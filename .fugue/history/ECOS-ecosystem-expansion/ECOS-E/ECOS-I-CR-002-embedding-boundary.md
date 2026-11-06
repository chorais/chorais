# ECOS-I Concern Record — ECOS-I-CR-002

| Field | Value |
|---|---|
| Concern ID | ECOS-I-CR-002 |
| Origin | ECOS-E:1 (AI Provider Landscape Assessment) |
| Source | AE-2 (Architecture Escalation Register, Classification Report §10) |
| Status | OPEN |
| Disposition | ROUTED TO ECOS-I |
| Authority | None |
| Architecture Change | Not Authorised |
| Recorded | 2026-11-05 |

## Concern

Embedding Boundary (AI / Memory / Knowledge)

## Summary

Observed embedding participation cannot be modelled as a boolean capability.
Four distinct gating models exist across the landscape:

- any-model (Ollama — native `/api/embed`, batch, L2-normalised)
- pooling-mode configuration (llama.cpp — `--pooling {none,mean,cls,last,rank}`)
- separate model class, deployment-exclusive (vLLM)
- absent from the surface (Exo)
- training-side only, serving UNKNOWN (Unsloth)

Additionally, embedding dimensionality is model-owned, not provider-owned
(OpenAI spec `dimensions` caveat; Exo reads limits from model card).

The relationship between AI Providers, Memory Providers, and future Knowledge
Providers with respect to embeddings, vectors, and retrieval is a genuine
cross-family modelling question (tranche risk R2).

## Evidence

- D-2 (Classification Report §7.2) — capability gating structure not
  expressible as a flat predicate
- CED-3 (Contract Evolution Delta Ledger §4.1)
- AE-2 (Classification Report §10)
- Classification Report §6 (Embedding Findings, DQ-5)
- `ECOS-E-1-EVIDENCE-A.md`, `ECOS-E-1-EVIDENCE-B.md`

## Action

- Record
- Track
- Revisit During ECOS-I

## Explicit Non-Decision

ECOS-E does not authorise:

- New Metadata
- New Contracts
- ADR Changes
- Architecture Changes

The concern is recorded only.

## Consumer

ECOS-I

Secondary consumers: ECOS-E Stream B (Memory Provider modelling), ECOS-F
(Knowledge & Content).

## Closure Condition

Reviewed by ECOS-I; dispositioned — Retired, Adopted, Deferred, or Ratified.

---

## ECOS-E:2 Review (2026-11-05)

**Outcome: AI-side representation recorded; cross-family question remains
OPEN and ROUTED.**

ECOS-E:2 (AI Provider Object Model v1, §4.3, §4.7) records the AI-side
representation: embedding gating is expressed as capability **condition
scopes** (model / configuration / deployment — covering any-model, pooling
mode, model-class-exclusive, and absent) and dimensionality is **model-scope**
fact (Model Profiles). This resolves the AI-representation half of the
pressure (CED-3 RESOLVED-WITHIN-BASELINE, modelling position).

The **cross-family AI/Memory/Knowledge boundary question is deliberately
untouched** by ECOS-E:2: it is a Stream B (Memory) and ECOS-F (Knowledge)
question, and trust in this record's original scope is preserved. This
record REMAINS ROUTED TO ECOS-I with unchanged disposition.

Consumer: `ECOS-E-2-AI-PROVIDER-OBJECT-MODEL-V1.md` §4.3, §4.7, §11.