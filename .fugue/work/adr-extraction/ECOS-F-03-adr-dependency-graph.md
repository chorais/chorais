# Output 3 — ECOS-F ADR Dependency Graph

Dependency structure across the candidate register, classified into **Foundational / Dependent / Optional / Future** tiers, intended as the basis for an authoring sequence (formalised in Output 4).

## Notation

Two dependency strengths are distinguished, because several register dependencies point "forward" in the recommended authoring order:

- **Blocking** — the dependency must exist (or be co-authored) before the dependent ADR can be ratified. The upstream ADR defines semantics the downstream ADR consumes.
- **Alignment** — the dependency names a concept already established at vocabulary level by CAND-0115 (the ontology establishes all artefact classes, stewardship boundaries and governance concepts). The upstream ADR refines the detail; the downstream ADR authors against the established vocabulary and must remain consistent with it. These do not force reordering, but the downstream ADR should be reviewed against the upstream ADR once both are ratified.

---

## 1. Tier Classification

### Foundational ADRs

| ADR | Title | Role |
|---|---|---|
| CAND-0115 | Knowledge Ontology and Stewardship Foundations | Root. Every other candidate consumes its vocabulary. |
| CAND-0117 | Knowledge Assertion Model | Primary data model of the fabric; all artefact ADRs align to assertion-grade metadata. |
| CAND-0119 | Relationship Model (Synaptic) | Second primary data model; stewardship split underpins Synaptic-owned ADRs. |
| CAND-0122 | Perspective and Lens Registry Model | Establishes the Lens/Perspective registry family consumed by Understanding and Discovery. |
| CAND-0123 | Engram Model | Establishes the understanding-artefact class consumed by Discovery, Exchange, Operations. |
| CAND-0124 | Understanding Model | Establishes the process boundary and the Understanding Input contract consumed by Discovery and Exchange. |
| CAND-0126 | Governance Stewardship Model | Cross-cutting foundational: consumed by nearly every dependent ADR (acceptance, visibility, challenge, policy). |

### Dependent ADRs

| ADR | Title | Blocked by (Blocking deps) | Aligned with |
|---|---|---|---|
| CAND-0118 | Fact Status and Behaviour Profiles | 0117, 0126 | 0115 |
| CAND-0120 | Layered Relationship Vocabulary | 0119, 0126 | 0122 |
| CAND-0128 | Collection Model | 0117, 0119, 0123, 0126 | 0122 |
| CAND-0130 | Discovery Model and Boundary | 0128, 0124 (Understanding Input contract) | 0117, 0119, 0123, 0126 |
| CAND-0131 | Discovery Context Model | 0130 | 0126 (physical-pruning governance), Lattice persistence |
| CAND-0132 | Discovery Ranking Strategy Model | 0130 | 0117/0119/0123/0128 metadata surfaces |
| CAND-0134 | Distributed Discovery Model | 0126, 0127, 0128 (ratified discovery stack) | F:10 consumed by reference (unratified — dependency on DF-A); blocks 0137/0143/0144 |
| CAND-0135 | Federated Discovery Exchange Model | 0126, 0127, 0128 | F:11 consumed by reference (unratified); blocks 0137; F9-FC3 delivery portion routed to 0144 |
| CAND-0136 | Discovery Analytics Model | 0126, 0127, 0128 | future analytics consumers |
| CAND-0137 | Mesh Re-Evaluation and Contradiction | 0119, 0123, 0126, 0127, 0128, 0134, 0135 | 0139 (import re-evaluation); next commission |
| CAND-0139 | Exchange Modes and Agreements | 0126, 0128, 0137 | member artefact models |
| CAND-0140 | Federation Trust and Governance Alignment | 0139, 0126 | — |
| CAND-0141 | Bridge Lattice Pattern | 0139, 0140 | — |
| CAND-0143 | Knowledge Lifecycle and Storage Tiering | 0126, 0117, 0123 | F:12 final positions |
| CAND-0144 | Preservation, Snapshot, Backup and Recovery | 0143, 0139 (exchange snapshot layer) | 0115 (Iceberg stewardship) |
| CAND-0145 | Operational Governance and Knowledge Health | 0143, 0126 | — |

### Displaced Distributed Fabric Concerns (Register Reconciliation Act 2026-01)

Tracked independently of the Discovery family; the historical Group DF chain 0134 → 0135 → 0136 → 0137 is recorded as historical and superseded (Determination 5). All attached F10-OQ items are Unassigned pending explicit recommissioning (Determination 4).

| Concern | Title | Dependencies (independent track) | Status |
|---|---|---|---|
| DF-A | Distributed Fabric Foundations | 0115, 0117, 0126 (self-contained assertions, governance consistency); fabric contracts | Awaiting candidate-number assignment |
| DF-B | Node and Mesh Membership Model | DF-A, DF-C (alignment), RegistryHub/Governance | Awaiting candidate-number assignment |
| DF-C | Placement Policy Framework | DF-A, DF-B (alignment), 0126 (governance policy precedence) | Awaiting candidate-number assignment |

### Optional ADRs (authorable without dependency blockers)

| ADR | Title | Depends on |
|---|---|---|
| CAND-0116 | Declaration, Storage and Execution Independence (Chord) | 0115 (vocabulary); 0128 (registry discovery of declared artefacts) |
| CAND-0121 | Relationship Storage Representation and Aggregates | 0119; persistence treatment from 0143/0144 |
| (un-numbered) | Chord Knowledge Representation | 0116 + per-artefact-family ADRs |
| (un-numbered) | Collection Subscription and Eventing | 0128; pair with exchange event taxonomy (F11-OQ5) from 0139 |
| (un-numbered) | RegistryHub Shared Ecosystem Fabric | 0122/0124 artefact classes; ownership model unresolved |
| (un-numbered) | Governance Framework Implementation Form | 0126 (F:7-D1) |

### Future ADRs (deferred by the source documents)

All entries from the register's Future-Concern table — GOV formal models, relationship governance/reasoning, discovery recommendations, multi-lattice governance, federated reasoning, distributed understanding meshes, paradigms, persona/scena integration, autonomous lifecycle, knowledge marketplaces, specialised node classes, and so on. None is authorable now; each is triggered by a recorded programme or maturity condition.

---

## 2. Diagram — Foundational Chain

```mermaid
graph TD
    O115["CAND-0115<br/>Ontology & Stewardship (root)"]
    O117["CAND-0117<br/>Knowledge Assertion Model"]
    O119["CAND-0119<br/>Relationship Model"]
    O122["CAND-0122<br/>Perspective & Lens Registry"]
    O123["CAND-0123<br/>Engram Model"]
    O124["CAND-0124<br/>Understanding Model"]
    O126["CAND-0126<br/>Governance Stewardship"]

    O115 --> O117
    O117 --> O119
    O119 --> O122
    O122 --> O123
    O123 --> O124
    O115 --> O126
    O126 -.governance acceptance/authority.-> O117
    O126 -.acceptance.-> O119
    O124 -.understanding events produce engrams.-> O123
```

**Note on the chain:** 0117→0119→0122→0123→0124 is the *authoring* order (matching the user's priority sequence). Where the register records 0117 depending on 0119/0122 (linkage and interpretation semantics), those are **Alignment** dependencies: the Assertion ADR authors the linkage fields against ontology vocabulary, and the Relationship/Perspective ADRs define what populates them. 0123↔0124 are mutually referencing (engrams are understanding outputs and understanding inputs); they are best co-authored after 0122.

## 3. Diagram — Dependent and Downstream ADRs

```mermaid
graph TD
    subgraph Foundational
        O117["0117 Assertions"]
        O119["0119 Relationships"]
        O122["0122 Perspectives"]
        O123["0123 Engrams"]
        O124["0124 Understanding"]
        O126["0126 Governance"]
    end

    O128["0128 Collections"]
    O130["0130 Discovery Model"]
    O131["0131 Discovery Context"]
    O132["0132 Discovery Ranking"]
    O134["0134 Distributed Discovery"]
    O135["0135 Federated Discovery Exchange"]
    O136["0136 Discovery Analytics"]
    O137["0137 Re-Evaluation & Contradiction"]
    O139["0139 Exchange Modes"]
    O140["0140 Trust & Alignment"]
    O141["0141 Bridge Lattices"]
    O143["0143 Lifecycle & Tiering"]
    O144["0144 Preservation & Recovery"]
    O145["0145 Operational Governance"]

    O117 --> O128
    O119 --> O128
    O123 --> O128
    O126 --> O128
    O128 --> O130
    O124 --> O130
    O130 --> O131
    O130 --> O132
    O126 --> O134
    O126 --> O135
    O126 --> O136
    O119 --> O137
    O123 --> O137
    O126 --> O137
    O134 --> O137
    O135 --> O137
    O126 --> O139
    O128 --> O139
    O137 --> O139
    O139 --> O140
    O139 --> O141
    O140 --> O141
    O126 --> O143
    O134 --> O143
    O117 --> O143
    O123 --> O143
    O143 --> O144
    O139 --> O144
    O143 --> O145
    O126 --> O145
```

---

## 4. Structural Observations

1. **CAND-0115 is the single root.** Every tier-1 and tier-2 ADR consumes its ontology and stewardship boundaries; it has no upstream dependency.
2. **CAND-0126 (Governance) is cross-cutting, not sequential.** It sits after the understanding cluster in the priority order but is consumed by the knowledge, relationship, collection, discovery, distributed and operational ADRs. Practically, its *stewardship model* must be drafted early enough that its consumers can author against it — the recommended resolution is co-drafting its scope sections during the foundational wave, with the full ADR ratified at its sequence position (the formal governance mechanisms remain a future GOV-programme set regardless).
3. **The Discovery cluster fans out from 0130** and does not feed back into the foundational chain — Discovery is a consumer of artefact models and the Understanding Input contract.
4. **The Discovery family fans out post-discovery (reconciled by the Register Reconciliation Act 2026-01, Determination 5).** CAND-0134, CAND-0135 and CAND-0136 are Discovery-layer candidates consuming the ratified discovery stack (ADR-0126/0127/0128); CAND-0137 — the confirmed next commission — depends on 0134 and 0135 plus the relationship and engram models, because contradiction and engram review are re-evaluation outcomes. The historical Group DF ordering 0134 → 0135 → 0136 → 0137 is recorded as historical and superseded; the displaced concerns (DF-A/DF-B/DF-C) are tracked independently.
5. **Exchange cannot precede Collections and Re-Evaluation.** Collection visibility gating (F:11.4/11.14) and import re-evaluation (F:11.10) are load-bearing for exchange semantics.
6. **Operations is terminal** in the dependency sense: lifecycle (0143) consumes governance review and artefact models; preservation (0144) consumes lifecycle and exchange (the exchange snapshot layer); operational governance (0145) consumes lifecycle signals and governance automation.
7. **Optional ADRs attach at the edges** (0116 after the ontology; 0121 after the relationship model with persistence treatment deferred to operations) and can be scheduled opportunistically without disturbing the main sequence.
8. **Displaced (Register Reconciliation Act 2026-01).** The former CAND-0135 ↔ CAND-0136 placement/membership interplay belonged to the Group DF candidates; those concerns are displaced to DF-B and DF-C and tracked independently in the Distributed Fabric track. No cycle exists in the current Discovery-family graph: 0134 and 0135 both feed 0137, and 0136 feeds future analytics consumers only.
