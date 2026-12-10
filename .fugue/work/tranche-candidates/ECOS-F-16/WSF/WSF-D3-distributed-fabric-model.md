# WSF-D3 — Distributed Fabric Model

**Programme:** ECOS-F:16 · **Workstream:** T16-W1 WS-F · **Phase:** WSF-P3 — Distributed Fabric Model
**Commission:** AUTHORITY-ECOS-F-16-WS-F-COMMISSION-01 §6 WSF-P3 · **Addendum:** AUTHORITY-ECOS-F-16-WS-F-ADDENDUM-01 §5
**Status:** CANDIDATE — executor deliverable, awaiting Authority disposition
**Inputs:** DFM (F:10) §3–§15; KEM (F:11) §3, §9, §10; WSF-D1/D2/D4 (same directory). Locators as in WSF-D1 §2.

## 1. Purpose

Answers the WSF-P3 core question — *How can understanding cross boundaries without losing lineage?* — by defining fabric topology, the fabric interaction matrix, and the cross-service lineage model. The Authority's long-term direction of record: not one runtime / one host / one process, but "Multiple Services, Multiple Contexts, Multiple Knowledge Sources, Federated Operation, Distributed Understanding" (ADDENDUM §5); WS-F is authorised to begin validating these assumptions (ADDENDUM §5).

## 2. Fabric Topology

### 2.1 Ecosystem topology (accepted of record)

```
Governance Framework   (Authority Fabric — what is permitted)
          ↑
RegistryHub            (Registry Fabric — what definitions exist)
          ↑
Abyss  ←→  Lattice  ←→  Chorais
          ↑
        Surarti         (Mesh Fabric — how distributed fabrics cooperate)
```
(DFM §3 F:10.1 Ecosystem Model.) Lattice is a peer fabric, deployable standalone while remaining consumable by Chorais through agreed fabric contracts (DFM §3 F:10.1 Finding).

### 2.2 Lattice-internal topology (capability-based, not role-based)

Nodes advertise one or more fabric capabilities; "Lattice Nodes advertise capabilities rather than roles" (DFM §4 F:10.2 Finding). Capability availability is discoverable throughout the mesh (DFM §4).

- **Standalone node** — typically hosts Knowledge Stewardship + Synaptic + Discovery + Understanding, "allowing complete local operation" (DFM §4 Standalone Node). This is the Tranche-15 realised configuration and remains valid.
- **Specialised nodes** — Stewardship Node, Discovery Node, Understanding Node, Re-Evaluation Node (DFM §4 Specialised Node). "Nodes are not required to expose every fabric capability. Mesh composition determines the complete behaviour of the lattice" (DFM §4 Capability Independence).

### 2.3 Lattice/lattice topology (boundary models — KEM §3 F:11.1)

| Model | Composition | Separates | Source |
|---|---|---|---|
| Model 1 — Intra-Mesh Multi-Lattice | One mesh, shared RegistryHub/Governance, multiple lattices with separate knowledge strata | Knowledge strata (security/operational/research/regulatory separation) | KEM §3 Model 1 |
| Model 2 — Multi-Surface Multi-Lattice | Multiple lattices with independent APIs/endpoints on shared infrastructure | Client access surfaces | KEM §3 Model 2 |
| Model 3 — Inter-Mesh Federation | Independent ecosystem deployments; separate meshes, governance, identities | Everything; "the strongest form of lattice separation" | KEM §3 Model 3; F:11.1 Principle |

Finding of record: "Lattice boundaries, mesh boundaries and governance boundaries are independent concerns" (KEM §3 F:11.1 Finding).

### 2.4 Mesh topology properties (DFM §8 F:10.10)

Topology is flexible and fabric-capability-driven (DFM §8 Flexibility Principle, Fabric Capability Principle); mesh membership and node lifecycle are defined of record (DFM §7 F:10.9: membership model, capability advertisement, lease model; §15 F:10.17 node lifecycle: Bootstrap → Join → Capability Advertisement → Operate → Suspend → Disconnect → Reconnect).

## 3. Fabric Interaction Matrix

Which capabilities interact, over what pathway, under which governance. Built from WSF-D1 §5 ownership and WSF-D4 §3 exchange.

| From ↓ / To → | Lattice (Stewardship) | Synaptic | Pathfinder | Synthesis | Iceberg | RegistryHub | Governance | Surarti | Chorais | Abyss | Peer Lattice |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Lattice | — | artefact + relationship lifecycle | discovery substrate | knowledge → understanding input | snapshot/restore substrate | definition consumption | classification/visibility enforcement | mesh membership | agreed fabric contracts | content addressability | governed exchange (WSF-D4 §3) |
| Synaptic | relationship CRUD on artefacts | — | traversal substrate | relational substrate for understanding | relationship snapshots | — | contradiction escalation | — | — | — | relationship exchange |
| Pathfinder | sessions/trees over artefacts | traversal over relationships | — | candidate delivery | — | collection navigation | cross-boundary discovery gate | cross-node discovery | — | content discovery | governed cross-lattice discovery (KEM §8) |
| Synthesis | engram write/persist | relationship consumption | candidate consumption | — | engram snapshots | perspective/lens/strategy consumption | understanding ≠ authority | — | execution of understanding strategies | — | engram export (governed) |
| Iceberg | snapshot/backup/restore/rehydrate | relationship snapshot component | — | engram snapshot component | — | — | destructive-operation gate | — | — | — | mirror (survivability, KEM §14) |
| RegistryHub | — | — | — | definition provision | — | — | registration ingress | — | — | — | shared definitions (Model 1/2) |
| Governance | policy application to all | — | — | — | retention/destructive policy | registration governance | — | federation policy | — | — | alignment levels (WSF-D4 §4.1) |
| Surarti | node/capability discovery | — | — | — | — | — | — | — | connectivity | — | inter-mesh discovery (Model 3) |
| Chorais | knowledge consumption via contracts | — | — | understanding execution | — | — | — | — | — | content sourcing | — |

Reading rule: every cell interaction is permitted only inside the governance alignment of the participating boundaries (KEM §4). The matrix is an interaction *map*, not a permission grant — "Knowledge exchange rights are determined by governance alignment rather than topology" (KEM §15 F:11.23 Finding).

## 4. Cross-Service Lineage Model

### 4.1 Lineage invariants (the answer to the core question)

Understanding crosses a boundary without losing lineage when every crossing preserves these invariants:

1. **Identity invariance** — artefact identity is preserved wherever practical on exchange (KEM §5 F:11.3); received artefacts remain independently addressable.
2. **Provenance extension** — imported artefacts extend provenance (originating lattice/mesh/author, confidence, evidence, governance metadata, lineage — KEM §10); provenance is never replaced (KEM §10 Exchange Rule) and is minimised/restricted only per explicit policy (KEM §17 F:11.14).
3. **Local governance re-admission** — every imported artefact re-enters through receiving-lattice trust/governance/review/re-evaluation (KEM §7; KEM §12); lineage therefore records both origin chain and local admission decisions.
4. **No remote runtime dependencies** — understanding is built on Known-As-At-Creation knowledge (KEM §9); lineage links to *imported copies and their provenance*, never to live remote references — keeping lineage durable when remotes fail (resilience benefit of record, KEM §9).
5. **Contradiction preservation across boundaries** — cross-boundary conflicts become contradiction relationships and governance escalations (DFM §6; KEM §12), never silent resolution — lineage preserves disagreement.
6. **Replay compatibility** — an exchanged estate remains replayable under the F:15 replay doctrine (validates captured estates rather than regenerating them — `LRV-S13-FRA-D6-final-realisation-report.md` FRA-1); snapshots/manifests carry dependency ordering so cross-service replay reconstructs lineage (OPM §6 Snapshot Manifest: dependency ordering, archive references).

### 4.2 Lineage record composition (per crossing)

```
Exchange Record =
  artefact identity
+ exchange mode (WSF-D4 §3)
+ governance alignment level + agreement reference (WSF-D4 §4)
+ provenance extension (origin chain + admission decision)
+ lifecycle position at crossing (WSF-D4 §5)
+ replay reference (snapshot/manifest locator)
```

### 4.3 Failure interaction (cross-service, of record)

Graceful degradation is the foundational principle: knowledge failure handling and Chorais integration failure behaviour are defined of record (DFM §11 F:10.13 Graceful Degradation Principle, Knowledge Failure Handling, Chorais Integration). Replication provides availability; snapshots preserve; archives retain; backups recover; governance preserves integrity (OPM §14 Core Principle). Failure paths are themselves auditable events (feeds WSF-D6).

## 5. Non-Goals Guard (commission §10; ADDENDUM §10)

No topology decision in this model is justified by performance, scale optimisation, infrastructure benchmarking or deployment automation. The topology exists to make governed knowledge flow possible across stewardship boundaries; R-16-5 remains the test for every boundary admitted in §2–§3.

## 6. Open Decisions

| ID | Decision | Options | Decision authority |
|---|---|---|---|
| WSF-D3-OD1 | Which boundary models (KEM §3 Models 1–3) the reference fabric (WSF-D7) exercises | (a) Model 1 only (minimal); (b) Model 1 + a Model 3 stub federation | ECOS Authority |
| WSF-D3-OD2 | Lease model parameters for mesh membership (DFM §7) — reference values only, not infrastructure tuning | (a) reference defaults; (b) defer to LRV2 operational validation | ECOS Authority |

## 7. AC Traceability (contributions)

- AC-WSF-5 (distributed-fabric interactions traceable) — §3 matrix + §4.2 exchange record.
- AC-WSF-6 (cross-service lineage preserved) — §4 lineage invariants and record composition.
- AC-WSF-9 groundwork (understanding survives boundaries) — §4.1.4–4.1.5.
- AC-WSF-F5/F6 (ADDENDUM set) — §3, §4.
