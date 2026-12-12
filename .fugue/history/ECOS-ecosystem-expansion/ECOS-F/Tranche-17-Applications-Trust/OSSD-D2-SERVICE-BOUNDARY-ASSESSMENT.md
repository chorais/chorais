# OSSD-D2 — Service Boundary Assessment

> Commission: AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01-DISPOSITION-01)

## 1. Question of record

For each realised capability: Library Only, Local Service, Remote Service, or Cluster Service? Each capability is assessed individually, per OSSD-2.

## 2. Capability assessments

### RegistryHub (internal/registry + internal/repository + store)

**Library Only (now); Local Service (conditional, post-WS-S); Remote/Cluster (rejected for Tranche 17).**

The registry read plane is stateless, deterministic and replayable (SP-2; RR-PD-2/3) — technically the strongest service candidate. But resolution is authoritative *disclosure of registry truth*; a network-exposed Resolve becomes an identity-sensitive trust surface the moment it is reachable by unauthenticated callers. RegistryHub's own fail-closed doctrine (SP-5) is preserved by refusing to expose it without trust. The governed write plane (SP-3) is trust-dependent by definition.

### Pathfinder (internal/pathfinder)

**Library Only (now); Remote/Cluster (rejected); Local Service (rejected for Tranche 17).**

Discovery consults per-class authority and runs B-7 visibility evaluation — it is already governance-coupled (rrv7 legs). Network exposure would place governance decisions on an unauthenticated boundary: TR-3 without exception. Additionally, CF-PFR-2 doctrine (`Discovery Influence: NOT ESTABLISHED`) prescribes that discovery semantics change only under FR-1..FR-4 reopening conditions; introducing a service surface would be a material semantic change requiring explicit Authority act, not a by-product of an exposure programme.

### Synthesis (internal/synthesis + understand)

**Library Only (now); Local Service (conditional, post-WS-S); Remote/Cluster (rejected for Tranche 17).**

Understanding formation is deterministic and replayable (replay.go; TIT battery) and its TI-5A tension disclosure is advisory-only. A formulation service is a plausible post-WS-S P5 contract (consumer submits question + evidence, receives understanding + disclosed tension context). Premature now: perspective conditioning and corpus selection are trust-relevant once callers are external (which perspective set a caller may invoke is an authorisation question).

### Synaptic (internal/synaptic)

**Library Only (now); Local Service (conditional, post-WS-S); Remote/Cluster (rejected for Tranche 17).**

Relationship stewardship operates the governed relationship write plane (admission, promotion, vocabulary governance) — the write side is TR-3. The explain/trace read surfaces are strong future P5 explainability contracts, but they disclose relationship lineage and contradiction posture: read-only, non-authoritative — TR-2 locally, TR-3 networked.

### Tension (internal/tension)

**Library Only — permanently, as a derived primitive; never a standalone service.**

The ratified doctrine (ADR-0160; TDI-PD-5; TI-D5 disposition) holds: Tension is derived, recreatable, non-authoritative, advisory-only; services act as *derivation surfaces*, never owners. A "Tension Service" would imply ownership, persistence posture and a network contract for an advisory signal — a standing invitation to governance coupling (PT-5) and to authoritative reification. Tension is exposed through its derivation surfaces (Synaptic relationship tension via `synthesis run -tension`; read-only posture disclosure) and that is its correct exposure for the foreseeable programme horizon.

## 3. Boundary matrix

| Capability | Library Only | Local Service | Remote Service | Cluster Service |
|---|---|---|---|---|
| RegistryHub | **Now (realised)** | Conditional, post-WS-S | Rejected (T17) | Rejected (T17) |
| Pathfinder | **Now (realised)** | Rejected (T17) | Rejected (T17) | Rejected (T17) |
| Synthesis | **Now (realised)** | Conditional, post-WS-S | Rejected (T17) | Rejected (T17) |
| Synaptic | **Now (realised)** | Conditional, post-WS-S | Rejected (T17) | Rejected (T17) |
| Tension | **Permanently** | Rejected (doctrine) | Rejected (doctrine) | Rejected (doctrine) |

## 4. Determinations

```text
OSSD-D2-A  All five capabilities are Library Only today; this is the correct
           current posture, not a gap.
OSSD-D2-B  Local services are conditionally justified for RegistryHub,
           Synthesis and Synaptic read planes — only after WS-S.
OSSD-D2-C  Pathfinder service exposure is rejected for Tranche 17 on both
           trust grounds (B-7/authority coupling) and CF-PFR-2 preservation
           grounds.
OSSD-D2-D  Tension shall never become a standalone service of any kind;
           derivation-surface exposure is its terminal form.
```

## 5. Traceability

```text
Finding:      Read planes are deterministic and replayable; write planes are governed.
Evidence:     RR-PD-2/3; SP-3; rrv6 zero-mutation; TIT determinism battery.
Determination: Technical service-readiness exists; trust-readiness does not.
Implication:  The binding constraint on service realisation is trust, not capability — OSSD-D5.

Finding:      Discovery is already governance-coupled (authority consultation, B-7 visibility).
Evidence:     rrv7-01/03 governance-filter stage disclosure.
Determination: Pathfinder network exposure is TR-3 without exception.
Implication:  Discovery service contracts are WS-S-gated (OSSD-D5).
```
