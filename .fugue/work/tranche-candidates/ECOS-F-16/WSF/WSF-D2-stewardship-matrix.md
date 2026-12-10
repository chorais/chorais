# WSF-D2 — Stewardship Matrix

**Programme:** ECOS-F:16 · **Workstream:** T16-W1 WS-F · **Phase:** WSF-P1 (second output)
**Commission:** AUTHORITY-ECOS-F-16-WS-F-COMMISSION-01 §6 WSF-P1 · **Addendum:** AUTHORITY-ECOS-F-16-WS-F-ADDENDUM-01 §4
**Status:** CANDIDATE — executor deliverable, awaiting Authority disposition
**Inputs:** WSF-D1 (same directory); NOM §§2–14; DFM §3, §4; KEM §3, §4; ADD §4 — locators as in WSF-D1 §2.

## 1. Purpose

The ADDENDUM (§4) requires the service model to answer, without ambiguity, four questions per capability:

```
Who owns a capability?
Who governs a capability?
Who may evolve a capability?
Who consumes a capability?
```

This matrix answers all four for every stewardship boundary of record (WSF-D1 §3), separates stewardship boundaries from governance boundaries (NOM §1: "A stewardship boundary represents ownership of a conceptual concern rather than an implementation technology"), and records the stewardship relationship pairs (NOM §10).

## 2. Stewardship Matrix

Columns: **Owner** (stewardship boundary), **Governs** (what constrains it), **Evolves** (who may change its model), **Consumers** (who legitimately depends on it), **Owns / Does-NOT-own** (NOM ownership principles).

| Service | Owner of | Governed by | Evolved by | Consumers | Owns | Does NOT own |
|---|---|---|---|---|---|---|
| Lattice (Knowledge Stewardship) | Assertions · Relationships (storage) · Engrams (storage) · Collections · Knowledge lifecycle · Provenance · Fact status · Knowledge classification | Governance Framework (authority, visibility, classification) | Tranche-15 accepted foundations + recorded authority acts (mutation discipline) | Synaptic · Pathfinder · Synthesis · Iceberg · Chorais · exchange partners (governed) | Knowledge; persistence; authority metadata | Meaning between knowledge; understanding generation; preservation operations |
| Synaptic | Relationship formation · discovery · classification · confidence · strength · decay · contradiction · lifecycle | Governance Framework; Lattice lifecycle constraints | Tranche-15 foundations (Knowledge Evolution, Contradiction Preservation) + recorded authority | Pathfinder · Synthesis · Iceberg · Mesh Re-Evaluation | Meaning between knowledge; relationship confidence/decay | Knowledge content; understanding; authoritative facts |
| Pathfinder | Discovery sessions · traversal · navigation · exploration · candidate identification · discovery context | Governance Framework (cross-boundary discovery gate) | Tranche-15 foundations (Discovery model) + recorded authority | Synthesis · Chorais · exchange partners (governed cross-lattice) | Discovery context and candidate sets (Tier 3) | Knowledge creation; understanding; relationship truth |
| Synthesis | Understanding · perspective evaluation · lens evaluation · reasoning · engram generation/refresh · understanding provenance | Governance Framework (understanding ≠ authority) | Tranche-15 foundations (Perspective Conditioning, Confidence Families, Interpretation) + recorded authority | Chorais · applications · users · exchange (engram export) | Understanding artefacts and their provenance | Authoritative facts; knowledge content; decision authority |
| Iceberg | Snapshots · archives · backups · recovery · rehydration · retention · dark tier · preservation catalogues | Governance Framework (destructive operations, retention policy) | OPM operational model + recorded authority | Lattice · Synaptic · Synthesis (restoration consumers) · operators | Preservation state through time | Knowledge semantics; knowledge governance decisions |
| RegistryHub | Perspectives · lenses · goals · strategies · capabilities · registrations · definitions | Governance Framework (registration ingress) | Recorded authority acts (registration is governed) | Synthesis · Pathfinder · all services (canonical definitions) | Canonical definitions | Knowledge; understanding; runtime behaviour |
| Governance Framework | Trust · RBAC · classification · retention policies · exchange policies · federation policies · governance decisions | ECOS Authority (programme governance) | Authority acts only | All services and fabrics | What may occur | How it occurs (service implementation) |
| Mesh Re-Evaluation | Re-evaluation outcomes · contradiction relationships · confidence reassessment · escalation routing | Governance Framework (escalation receiver) | DFM §6 candidate model + recorded authority | Lattice · Synaptic · Synthesis (review suggestions) | Re-evaluation process and outcomes | Resolution authority (proposes, never decides) |

## 3. Ownership vs Governance vs Understanding responsibility (R-16-5 axis)

Summarised from WSF-D1 §4; recorded here as the standing justification matrix so acceptance of this pack ratifies the R-16-5 answers of record:

| Service | Knowledge stewarded | Governance responsibility | Understanding responsibility |
|---|---|---|---|
| Lattice | Authoritative artefacts (Tier 1) + engrams (Tier 2) | Governance metadata persistence; classification enforcement | Stores understanding; never generates it |
| Synaptic | Relationships + their epistemic state | Contradiction surfacing (never silent correction) | Supplies relational substrate |
| Pathfinder | Discovery context + candidates (Tier 3) | Governed gatekeeper for cross-boundary traversal | Feeds candidate substrate to understanding |
| Synthesis | Understanding artefacts (Tier 2) | Understanding provenance; provider-governance boundary | Generates and refreshes understanding |
| Iceberg | Preservation estate (snapshots/archives/backups) | Destructive-operation gate; dark-tier proof of deletion | Preserves understanding across interruption |
| RegistryHub | Canonical definitions | Registration ingress authority | Supplies interpretation vocabulary |
| Governance Framework | Governance decisions and policies | Total (what may occur) | None (constrains understanding exchange) |
| Mesh Re-Evaluation | Re-evaluation outcomes | Escalation routing (governance review) | Suggests engram review; reassesses confidence |

## 4. Stewardship Relationship Pairs (NOM §10)

| Fabric | Pair | Nature |
|---|---|---|
| Knowledge Fabric | Lattice ↔ Synaptic | Knowledge and meaning (NOM §10) |
| Discovery Fabric | Pathfinder ↔ Lattice · Pathfinder ↔ Synaptic · Pathfinder ↔ Synthesis | Knowledge discovery and navigation |
| Understanding Fabric | Synthesis ↔ Lattice · Synthesis ↔ Synaptic · Synthesis ↔ RegistryHub | Knowledge interpretation and engram creation |
| Preservation Fabric | Iceberg ↔ Lattice · Iceberg ↔ Synaptic · Iceberg ↔ Synthesis | Knowledge preservation and recovery |

Ecosystem-level peers (DFM §3 F:10.1): Lattice ↔ Chorais (consumable through agreed fabric contracts), Lattice ↔ Abyss (content), Lattice ↔ Surarti (mesh cooperation), all fabrics ↑ Governance Framework and ↑ RegistryHub.

## 5. Stewardship Boundary Rules

1. **Conceptual, not technological** — a stewardship boundary is "ownership of a conceptual concern rather than an implementation technology" (NOM §1). Boundaries survive re-deployment; they do not imply separate processes (NOM §14 Finding N:3).
2. **Every artefact has exactly one stewardship owner** — the Lattice/Synaptic split means content and meaning never share an owner; identity and addressability of artefacts remain Lattice's (KEM §5 F:11.3: artefacts remain independently addressable; exchange preserves identity).
3. **Governance is always external to stewardship** — no service governs itself; "Governance determines what may occur. Services determine how it occurs" (NOM §9). This rule is the operational form of the Tranche-15 foundation *understanding distinct from authority*.
4. **Consumption is governed** — connectivity never implies rights (KEM §4 Exchange Rule); every consumer relationship in §2 is subject to governance alignment before exchange (KEM §15 alignment levels).
5. **Evolution follows mutation discipline** — a steward evolves its model only under recorded authority (Fugue work-model §8; commission acts supersede charters). No steward mutates accepted Tranche-15 foundations (R-16-1).

## 6. Boundary Non-Goals (ADDENDUM §10 honouring)

- No service boundary is introduced for infrastructure optimisation, performance tuning or deployment convenience.
- Distribution and microservice decomposition are **non-goals in themselves** (ADDENDUM §10; commission §10); boundaries exist only where stewardship (§2) or knowledge-flow (§4 pairs) requires them — the operative test for AC-WSF-14.

## 7. AC Traceability (contributions)

- AC-WSF-2 (stewardship responsibilities defined) — §2 Owns/Does-NOT-own columns.
- AC-WSF-3 (governance responsibilities defined) — §2 Governed-by column; §3.
- AC-WSF-11 (every service has a named steward) — §2, every row.
- AC-WSF-12 (every service has a named governance model) — §2 Governed-by; WSF-D1 §6.
- AC-WSF-13/14 (justified existence; no tech-decomposition-only) — §3 R-16-5 axis; §6.
- AC-WSF-9 groundwork (understanding survives boundaries) — Synthesis/Iceberg/Lattice understanding columns.
