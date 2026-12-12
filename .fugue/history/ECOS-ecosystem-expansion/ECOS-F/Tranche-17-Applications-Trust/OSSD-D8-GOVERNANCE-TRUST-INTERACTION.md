# OSSD-D8 — Governance and Trust Interaction

> Commission: AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01-DISPOSITION-01)

## 1. Question of record

Would service realisation create dependency upon Identity, Authentication, Authorisation, RBAC, Service Trust or Federation — and how are those dependencies classified (OSSD-8)?

## 2. Dependency analysis by surface class

| Dependency | Created by P3 surfaces (CLI/SDK, local) | Created by P5 surfaces (services) |
|---|---|---|
| Identity | None — operators are the person at the terminal; no identity contract exists or is needed | **Yes** — every service caller needs a principal identity |
| Authentication | None | **Yes** — the transport boundary must authenticate callers before any governed or authoritative disclosure |
| Authorisation | None (governance happens inside the runtime: SP-3 write plane, B-7 visibility, authority consultation) | **Yes** — which callers may invoke which contracts, especially write and discover contracts |
| RBAC | None | **Yes** — role mapping onto contract families (read family vs write family vs administrative) |
| Service Trust | None | **Yes** — service-to-service calls (e.g. Chorais service calling a Registry service) require trust posture between services |
| Federation | None | **Conditional** — only when services span organisational/trust domains (WS-S Federated Trust scope, reserved Tranche 18/ECOS-I) |

## 3. Key structural finding

Governance today is **in-band and doctrine-internal**: the governed write plane (SP-3), discovery's authority consultation and B-7 visibility (rrv7 legs), and registry fail-closed behaviour (SP-5) all operate inside the runtime process with no external principal concept. Service realisation does not *remove* that governance — it adds an **out-of-band principal layer** (who is calling?) that in-band governance never needed. That layer is precisely WS-S scope:

```text
Governance answers: What decisions should exist?
WS-S answers:       Who may make them?
                    (GOVERNANCE-REALISATION-RESCOPING-DISPOSITION-01)
```

Therefore: P3 realisation creates zero trust dependencies; P5 realisation creates all six, with Federation conditional.

## 4. Interaction with accepted doctrine

- **Governance Realisation is WS-S-routed** (RESCOPING-DISPOSITION-01). Service surfaces that expose governance-adjacent behaviour (discover's authority consultation, write-plane admission) would drag Governance Stewardship into WS-G — contradicting the accepted routing. Classification: **blocking dependency**.
- **P5 is AG-4-gated** (TRANCHE-BOUNDARY-DISPOSITION-01). The AG-4 gate and the dependency table above coincide (OSSD-D5 §5). Classification: **binding gate**.
- **Tension advisory integrity** (TI-5A; PT-1..PT-6). A service boundary adds a caller class; if tension disclosure became a callable contract, pressure would arise to act on it at the boundary (routing, filtering). Doctrine rejects tension as a decision input anywhere. Classification: **doctrine-preserving constraint** — S-6 rejected (OSSD-D6).

## 5. Determinations

```text
OSSD-D8-A  P3 surfaces create no trust dependencies; this is why P3 may
           proceed immediately.
OSSD-D8-B  P5 surfaces create dependencies on all six trust elements;
           Federation is conditional on cross-domain service posture.
OSSD-D8-C  Service realisation would create a dependency upon Governance
           Stewardship realisation (WS-S-routed) — an additional, less
           obvious coupling beyond the AG-4 gate itself.
OSSD-D8-D  The dependency structure confirms the accepted routing: services
           and governance realisation belong to the same future tranche.
```

## 6. Traceability

```text
Finding:      In-band governance needs no principal; service boundaries do.
Evidence:     SP-3 governed write plane; rrv7 governance-filter disclosure; RESCOPING clause.
Determination: The principal layer is the missing trust element, and it is entirely WS-S scope.
Implication:  P5 realisation sequencing must follow WS-S trust fabric, not precede it.
```
