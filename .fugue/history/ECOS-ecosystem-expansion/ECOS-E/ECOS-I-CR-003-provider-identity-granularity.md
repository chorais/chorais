# ECOS-I Concern Record — ECOS-I-CR-003

| Field | Value |
|---|---|
| Concern ID | ECOS-I-CR-003 |
| Origin | ECOS-E:1 (AI Provider Landscape Assessment) |
| Source | AE-3 (Architecture Escalation Register, Classification Report §10) |
| Status | OPEN |
| Disposition | ROUTED TO ECOS-I |
| Authority | None |
| Architecture Change | Not Authorised |
| Recorded | 2026-11-05 |

## Concern

Provider Identity Granularity Under Multi-Protocol Surfaces

## Summary

One provider object may expose multiple protocol shapes simultaneously:

- Exo: OpenAI-compatible + Anthropic-compatible + Ollama-compatible surfaces
  at the same client edge
- llama.cpp: OpenAI + Anthropic + native HTTP + WebSocket realtime from one
  engine
- vLLM: OpenAI-compatible + Anthropic Messages + gRPC + offline Python API

If protocol is declared per-provider, the declaration granularity may be
wrong; per-protocol-surface modelling may be required. This stresses whether
an ADR-0101 manifest/identity is per-provider or per-protocol-surface.

## Evidence

- D-3 (Classification Report §7.2)
- CED-7 (Contract Evolution Delta Ledger §4.1) — escalation (deferred
  question)
- AE-3 (Classification Report §10)
- Classification Report §5.3 (Protocol Matrix)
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

Secondary consumer: ECOS-E:2 (object model discovery — granularity is an
object-model question before it is an architecture question).

## Closure Condition

Reviewed by ECOS-I; dispositioned — Retired, Adopted, Deferred, or Ratified.

---

## ECOS-E:2 Review (2026-11-05)

**Outcome: modelling position recorded — retirement candidate pending
validation.**

ECOS-E:2 (AI Provider Object Model v1, §4.1) records the identity position:
**identity is per provider** (ADR-0101 composed Plugin + Registration
identity); **protocol surfaces are per-surface declarations without
independent identity** (manifest content per ADR-0101 §5.3); provider
instances are identified by observation (ADR-0103 §7.2 source/time), not
registry identity. Rationale: selection targets capabilities, governance
targets the provider, invocation targets (provider, surface) pairs — no
discovery question demands addressing a surface as an entity.

This position sits **within ADR-0101** — no manifest granularity change is
required by the evidence so far. Disposition remains ROUTED TO ECOS-I.
Recommended by ECOS-E:2: retire subject to ECOS-E:6 validation. Evidence
chain: D-3 → CED-7 (POSITION RECORDED) → this record.

Consumer: `ECOS-E-2-AI-PROVIDER-OBJECT-MODEL-V1.md` §4.1, §11.