# OSSD-D4 — P3 vs P5 Classification Matrix

> Commission: AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01-DISPOSITION-01)

## 1. Definitions of record (OSSD-4)

- **P3 Operator Surface**: human-facing, operational, diagnostic, administrative, inspection surfaces — CLI commands, explain, trace, read-plane visibility, replay visibility.
- **P5 Service Interface**: programmatic, inter-process, network, service-to-service, external consumption surfaces — REST, RPC, gRPC, network APIs, service contracts.

This is the primary objective of the commission. The matrix below is the authoritative recommendation.

## 2. Commission-named surfaces

| Surface | P3 Operator Surface | P5 Service Interface | Future Work | Notes |
|---|---|---|---|---|
| Registry Resolve | **P3 (realised)** | Future (post-WS-S) | P5 contract: `Resolve` | CLI + SDK realised; deterministic and replayable; network exposure is TR-3. |
| Pathfinder Discover | **P3 (realised)** | Future (post-WS-S, Authority act required) | P5 contract: `Discover` | Already governance-coupled (B-7, authority consultation); network exposure TR-3; CF-PFR-2 reopening conditions apply to semantic change. |
| Synthesis Formulate | **P3 (realised as `synthesis run` / `understand` / SDK `Understand`)** | Future (post-WS-S) | P5 contract: `Formulate` | Deterministic, replayable; perspective invocation is authorisation-relevant once external. |
| Synaptic Explain | **P3 (realised as `synaptic relationship-explain`, `explain`)** | Future (post-WS-S) | P5 contract: `Explain` | Read-only lineage disclosure; TR-2 local, TR-3 networked. |
| Synaptic Trace | **P3 (realised as `synaptic relationship-trace`, `trace`)** | Future (post-WS-S) | P5 contract: `Trace` | As Explain. |
| Tension Assess | **P3 (realised as advisory disclosure: `synthesis run -tension`, SDK derivation)** | **Never (as standalone service)** | — | ADR-0160: derived, recreatable, advisory-only; a tension service would imply ownership and invite governance coupling (PT-5). Exposure is through derivation surfaces; that is terminal. |

## 3. Full P3 inventory of record (realised surfaces)

CLI read-plane and diagnostic surfaces, all P3, all realised:

- Registry: `resolve`, `query`, `enumerate`, `search`, `validate`, `audit`, `reconcile`, `export`, `families`
- Pathfinder: `discover`, `traverse`, `explore`, `collections`, `relationships`, `explain`, `differential`
- Synthesis: `run`, `compare`, `explain`, `refresh` (+ `synthesise`, `condition`)
- Synaptic: `relationship-explain`, `relationship-trace`, `relationship-impact`, `contradictions`, `supports`, `corroborates`
- Operator: `trace`, `verify`, `inspect`, `explain`, `diagnostics`, `doctor`, `status`, `capabilities`, `topology`
- TI-5A advisory tension disclosure within `synthesis run -tension` (read-plane, non-decisional)

CLI write-plane surfaces (`registry create/update/remove`, `synaptic relate`, `persist`, `import`) are **P3 operational surfaces over the governed write plane** — human/automation operation of the SP-3 plane. They are P3; the SP-3 governance of the underlying plane is doctrine, not surface classification.

## 4. Full P5 candidate inventory (all Future Work, post-WS-S)

`Resolve`, `Discover`, `Formulate`, `Explain`, `Trace`, `Formulate`/`Understand` (Synthesis), `Query`, `Enumerate`, `Persist` (governed write contract), `Exchange` (manifest transfer). Catalogue with Justified/Premature/Rejected determinations: OSSD-D6.

## 5. Determinations (OSSD-D11-C/D/E/F preview)

```text
OSSD-D4-A  P3 = CLI + SDK operator, diagnostic, inspection and advisory surfaces
           (realised, complete-in-substance; completion scope in OSSD-D9).
OSSD-D4-B  P5 = programmatic/network service contracts — all Future Work, all
           gated on WS-S (AG-4), none justified by a current consumer of record.
OSSD-D4-C  Registry Resolve is the single strongest future P5 contract
           (deterministic, replayable, stateless read plane) and the natural
           first service contract post-WS-S — but not before trust fabric.
OSSD-D4-D  Tension Assess is permanently excluded from P5; its exposure is
           derivation-surface disclosure only (ADR-0160 ownership doctrine).
```

## 6. Traceability

```text
Finding:      Every commission-named surface already exists as a P3 surface;
              none exists as a P5 surface.
Evidence:     CLI inventory (OSSD-D1 §2); SDK inventory (OSSD-D1 §RM-B); zero listeners.
Determination: The P3/P5 boundary is not a backlog of missing surfaces — it is a
              classification of what already exists plus a gated future set.
Implication:  P3 completion (per TRANCHE-BOUNDARY-DISPOSITION-01) is consolidation
              and gap-closure within realised surfaces, not new surface classes.
```
