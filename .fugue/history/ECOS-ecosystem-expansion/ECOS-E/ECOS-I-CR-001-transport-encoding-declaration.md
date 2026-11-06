# ECOS-I Concern Record — ECOS-I-CR-001

| Field | Value |
|---|---|
| Concern ID | ECOS-I-CR-001 |
| Origin | ECOS-E:1 (AI Provider Landscape Assessment) |
| Source | AE-1 (Architecture Escalation Register, Classification Report §10) |
| Status | OPEN |
| Disposition | ROUTED TO ECOS-I |
| Authority | None |
| Architecture Change | Not Authorised |
| Recorded | 2026-11-05 |

## Concern

Transport / Encoding Declaration

## Summary

Observed provider surfaces expose:

- SSE
- NDJSON
- Named Event Streams
- WebSockets

for equivalent capabilities.

The current baseline has no obvious declaration home for transport encoding.
Capability, trait, and resource concepts (ADR-0102 §5, ADR-0103 §5) do not
naturally host "wire encoding"; whether this belongs to protocol modelling or
a transport declaration is an open architectural question.

## Evidence

- D-1 (Classification Report §7.2) — streaming transport/encoding variance
  has no declared home
- CED-1 (Contract Evolution Delta Ledger §4.1) — missing metadata
- AE-1 (Classification Report §10)
- `ECOS-E-1-EVIDENCE-A.md`, `ECOS-E-1-EVIDENCE-B.md` — Ollama NDJSON native
  vs convention SSE; Responses named-event SSE/WS; llama.cpp `/v1/realtime`
  WebSocket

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

## Closure Condition

Reviewed by ECOS-I; dispositioned — Retired, Adopted, Deferred, or Ratified.

---

## ECOS-E:2 Review (2026-11-05)

**Outcome: modelling position recorded — retirement candidate pending
validation.**

ECOS-E:2 (AI Provider Object Model v1, §4.2) found the declaration home for
transport/encoding: **surface-level `encodings` attributes** on protocol
surface declarations (sse / ndjson / named-events / websocket / none). This
is declaration content within the ADR-0101 §5.3 reservation — no new
metadata *concept*, contract, or ADR change required. Streaming was
explicitly rejected as a capability or trait (capability-inflation guard):
the evidence shows one capability carried over different encodings across
surfaces of the same product.

Disposition remains ROUTED TO ECOS-I. Recommended by ECOS-E:2: retire
subject to ECOS-E:6 validation. Evidence chain: D-1 → CED-1 (now
RESOLVED-WITHIN-BASELINE, modelling position) → this record.

Consumer: `ECOS-E-2-AI-PROVIDER-OBJECT-MODEL-V1.md` §4.2, §11.