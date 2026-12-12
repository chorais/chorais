# OSSD-D3 — Client Inventory

> Commission: AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01-DISPOSITION-01)

## 1. Question of record

Who consumes the realised capabilities — today and prospectively — and through which surface? For each client class, the required surface posture is determined.

## 2. Client classes

| Client | Current? | Future? | Required? | Consumed surface | Notes |
|---|---|---|---|---|---|
| **CLI (operators, automation scripts)** | Yes | Yes | Yes | `cmd/lattice` — full domain coverage | The exercised surface of record: every evidence programme (estates, batteries) runs through the governed CLI write plane and read-plane commands. |
| **Go SDK (embedded consumers)** | Yes | Yes | Yes | `sdk.Session` + `Registry` view + `Understand` | Process-local library consumption; CLI↔SDK parity discipline proven (TestSDKRegistryResolveCLIParity). This is the surface a Chorais integration would embed. |
| **Chorais** | No | Yes | Conditional | Go SDK embedding first (RM-B); service contracts only post-WS-S | Chorais is the future host application; embedding the lattice runtime as a library preserves determinism and replay without network boundaries. |
| **External applications** | No | Yes | No (not yet justified) | P5 service contracts, post-WS-S | No external consumer of record exists; network exposure would be speculative surface area under AG-4. |
| **Automation / CI evidence pipelines** | Yes | Yes | Yes | CLI scripts; SDK in harnesses | scripts-rr/ and test harnesses are realised automation clients. |
| **Future services (ECOS runtime services)** | No | Conditional | No (post-WS-S) | P5 contracts | Would themselves be clients of the library layer; nothing of record requires them now. |
| **Trust Fabric (WS-S)** | No | Yes | Yes (post-WS-S) | Consumes governance posture; later feeds authorisation decisions on service boundaries | WS-S is simultaneously a *future client* (identity/authorisation inputs) and the *gate* on P5. |

## 3. Client-by-capability requirements

| Capability | Current consumers | Future consumers | Required consumers |
|---|---|---|---|
| RegistryHub (resolve/query/enumerate/validate/audit/reconcile/export) | CLI, Go SDK, automation | Chorais (embedded), Trust Fabric governance reads | CLI, Go SDK |
| Pathfinder (discover/traverse/explore/explain/differential) | CLI, Go SDK, harness batteries | Chorais (embedded) | CLI, Go SDK |
| Synthesis (run/compare/explain/refresh/condition; Understand) | CLI, Go SDK | Chorais (embedded understanding formation) | CLI, Go SDK |
| Synaptic (relate/contradictions/relationship-explain/relationship-trace/relationship-impact) | CLI, Go SDK | Chorais (embedded stewardship) | CLI, Go SDK |
| Tension (derived, advisory) | Synaptic (derivation), CLI `synthesis run -tension` disclosure | Chorais prompt-materialisation disclosure | Derivation surfaces only — no direct external client is required or desired |

## 4. Determinations

```text
OSSD-D3-A  The required consumer set today is exactly: CLI, Go SDK, automation.
           Every realised capability already serves all three.
OSSD-D3-B  Chorais integration is served by SDK embedding (RM-B), not by
           services — no P5 contract is required for Chorais onboarding.
OSSD-D3-C  External applications have no consumer of record; building P5
           surfaces for them now would be speculative (rejected for T17).
OSSD-D3-D  Tension deliberately has no external client class; its consumer
           set is its derivation surfaces, per ADR-0160 ownership doctrine.
```

## 5. Traceability

```text
Finding:      Every evidence programme operates through CLI and, in-repo, SDK.
Evidence:     scripts-rr/*; cmd/lattice golden tests; sdk tests; parity test.
Determination: Required consumers are fully served by the realised surfaces.
Implication:  No P5 gap exists against the required consumer set — the P3/P5
              boundary (OSSD-D4) is a trust-scope decision, not a consumer gap.
```
