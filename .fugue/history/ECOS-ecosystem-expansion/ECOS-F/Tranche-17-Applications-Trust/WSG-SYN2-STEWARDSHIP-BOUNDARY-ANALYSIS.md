# WSG-SYN2 — Stewardship Boundary Analysis

Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-03
Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations
Workstream: T17-W1 (WS-G)
Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-03-DISPOSITION-01)
Classification: Stewardship Service Design Review — Boundary Analysis

## 1. Purpose

Delivers the mandatory boundary analysis of commission §5 for all six neighbouring stewardship domains, answers each mandated question with cited doctrine, and produces the Stewardship Boundary Matrix required by §8. Boundary doctrine of record: "A stewardship boundary represents ownership of a conceptual concern rather than an implementation technology" (service-nomenclature-and-stewardship-model §1).

## 2. RegistryHub — Why RegistryHub Is Not Responsible For Understanding

**Responsibility of record:** Registry Stewardship, Registry Meaning, Registry Resolution. RegistryHub owns "Perspectives / Lenses / Goals / Strategies / Capabilities / Registrations / Definitions" (NOM §8) and "provides canonical definitions consumed by Knowledge Fabric services."

**Answer:** RegistryHub is the *definition* steward; Synthesis is the *execution* steward. "Perspectives and Lenses are governed Registry Artefacts stewarded by RegistryHub, not Knowledge Fabric artefacts" (ADR-0115 Determination 3). If RegistryHub executed understanding, the steward of definitions would also be the consumer of its own definitions — collapsing the declaration/execution seam that makes conditioning governable, replayable and auditable. The operational realisation preserves this seam exactly: `lattice understand` loads declared FA-PERSPECTIVE/FA-LENS records (`internal/perspective`, `internal/lens`) and resolves declared vocabulary and conditioning (`lens.ResolveVocabulary`, `lens.ResolveConditioning`) — "the runtime reads, never invents."

**Post-RegistryHub-Phase-1 note:** the RegistryHub service realisation (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-01-DISPOSITION-01) accepted read-plane capabilities (discovery, inspection, query, family discovery, resolution, validation) — all read-only registry operations. Understanding formation is a governed write-adjacent process producing candidates; it is outside the accepted RegistryHub responsibility set.

## 3. Pathfinder — Why Pathfinder Is Not Responsible For Understanding Formation

**Responsibility of record:** Discovery, Traversal, Navigation; "Pathfinder finds knowledge. / Pathfinder does not create knowledge." (NOM §5).

**Answer:** ADR-0123 Determination 10 fixes the successor posture verbatim: "understanding consumes discovery outputs rather than performing discovery." The Understanding Input contract is the Pathfinder→Synthesis boundary (ADR-0123 Det 10 evidence basis). Three grounds:

1. **Doctrinal:** discovery and interpretation are distinct stewardship concerns (NOM §5 vs §6); collapsing them would remove the seam that lets the programme measure whether discovery influences understanding at all.
2. **Operational:** the Pathfinder Realisation established the influence instrument of record (WSG-PFR3): Relationship Influence = DEMONSTRATED, Discovery Influence = NOT ESTABLISHED (honest classification, instrument retained, CF-PFR-2). That measurement is only possible because discovery and understanding are separate arms.
3. **Structural:** the differential instrument feeds its discovery-enabled arm's candidates into the understanding chain as declared evidence (`internal/pathfinder/arms.go` → `runUnderstandingCore`) — candidate substrate crosses the seam; the discovery session does not.

## 4. Synaptic — How Synaptic Contributes To Synthesis Without Becoming Synthesis

**Responsibility of record:** Relationship Stewardship; "Synaptic owns meaning between knowledge. / Synaptic does not own knowledge." (NOM §4).

**Answer:** Synaptic contributes to Synthesis in three declared ways, none of which transfer ownership:

1. **Substrate:** relationship structures (supports/contradicts/corroborates/derives/challenges) are consumed as meaning-between-knowledge context during formation. The Relationship Influence finding (DEMONSTRATED, SERVICE-REALISATION-02-DISPOSITION-01 §5) proves this contribution materially changes understanding quality — the seam is load-bearing, not decorative.
2. **Correlation:** Synaptic is "A Relationship Stewardship Engine / and / an Understanding Correlation Engine" (synaptic-model §3) — it correlates understanding outputs back into the relationship fabric, including Understanding-Derived Relationships, which it then *stewards* (synaptic-model §4): "Understanding events may originate relationships; Synaptic stewards them."
3. **Confidence evolution:** "Synaptic evolves confidence. / Lattice stores resulting knowledge." (synaptic-model §8). Relationship-side confidence is Synaptic state; it conditions formation but is never authored by formation.

The boundary rule: Synthesis *consumes* meaning and *originates* relationship candidates; Synaptic *owns* relationship lifecycle, classification, strength, decay and confidence. If Synaptic became Synthesis, meaning between knowledge would author its own interpretation — erasing the distinction ADR-0124 Determination 1 ratifies ("Synaptic owns Meaning / Understanding owns Understanding").

## 5. Lattice — How Knowledge Becomes Understanding

**Responsibility of record:** Knowledge Stewardship; "Lattice owns knowledge. / Lattice does not own meaning between knowledge." (NOM §3).

**Answer:** Knowledge becomes understanding through the Synthesis formation chain, not through Lattice. Lattice's role in the chain is precisely bounded:

1. **Source:** assertions and records (declared as typed `gen.RecordReference` evidence, `cmd/lattice/understand.go:158-161`) are the input substrate. Assertions represent Knowledge; Relationships represent Meaning (understanding-model §2).
2. **Persistence sink:** Understanding Results may lead — through Proposal (RS-11) → Candidate (RS-13) → Governance — to *derived assertions*, which only Lattice's certified admission pipeline can persist ("Lattice stores resulting knowledge," synaptic-model §8). Proposal ≠ Candidate ≠ Assertion, no promotion path (RS-11).
3. **Tier-2 sink:** materialised understanding (Engrams, Understanding Provenance, Understanding Snapshots) persists as Lattice Tier-2 artefacts (operational-model, Tier 2; WSF-D1 §5 assigns "Engram persistence (Tier 2)" to Lattice + Iceberg).

The architectural guarantee: "Synthesis transforms knowledge into understanding. Synthesis does not create authoritative facts" (NOM §6) — "This separation is the architectural guarantee that understanding never masquerades as knowledge" (WSF-D1 §4.4).

## 6. Governance Framework — Why Governance Evaluates Understanding Without Producing It

**Responsibility of record:** Governance Stewardship — Trust, RBAC, Classification, Retention/Exchange/Federation Policies, Governance Decisions (NOM §9). "Governance determines what may occur. / Services determine how it occurs."

**Answer:** Four grounds:

1. **Identity split:** "Lattice owns Knowledge / Synaptic owns Meaning / Understanding owns Understanding / RegistryHub owns Definitions / Governance owns Trust" (ADR-0124 Determination 1). Producing and judging cannot share an owner without destroying reviewability.
2. **Acceptance model:** "Candidate → Admissibility (engines determine structural validity) → Governance Review (Review Authority) → Accepted (Acceptance Authority)" and "Understanding, Lattice and Synaptic may propose. / Governance decides." (ADR-0124 Determination 3).
3. **Execution ≠ governance:** "Understanding Events / execution is not governance (ADR-0123). / Events are executed under governance authorisation — they are not accepted as artefacts" (ADR-0124 Det 3). The runtime encodes this as the RS-15 handoff ("Understanding Proposes — Governance Decides"; "the runtime may package, and only governance may decide," GI-5) and as data-only governance routing with zero grant paths (`internal/reeval/governance.go`).
4. **Guarantor posture:** the "Understanding ≠ authority" boundary is Governance-owned as guarantor (WSF-D1 §6). Governance conflict resolution "never mutates Knowledge or Meaning" (ADR-0124 Determination 4).

## 7. Iceberg — Why Preservation Retains Understanding Rather Than Creating It

**Responsibility of record:** Preservation Stewardship — Snapshots, Archives, Backups, Recovery, Rehydration, Retention, Dark Tier, Preservation Catalogues; "Iceberg preserves knowledge through time. / Iceberg does not own knowledge semantics." (NOM §7).

**Answer:** Preservation is a temporal concern; understanding is a formation concern. If Iceberg created understanding, restored archives would re-derive semantics rather than retain them — violating "Iceberg does not own knowledge semantics." The accepted interaction is snapshot-shaped: Iceberg takes "engram snapshots" from the Synthesis estate (WSF-D3 §3 interaction matrix); Engram Rehydration appears in the runtime only as a declared lens-chain *flow type* (one of the closed six-type set, `internal/understandingevent` FlowTypes; `internal/lens/flows.go`) — i.e. rehydration is an input condition to formation, never an act of preservation creating understanding. WSF-D1 §5 assigns Engram persistence (Tier 2) to Lattice + Iceberg and Engram refresh to Synthesis: the temporal retention vs live refresh split is already doctrine. Iceberg remains, per WSF-D1 §7, an accepted conceptual boundary (not yet an independent service) — this does not alter the ownership analysis.

## 8. Stewardship Boundary Matrix (Commission §8)

Required columns: Stewardship Service | Inputs | Outputs | Boundaries.

| Stewardship Service | Inputs | Outputs | Boundaries |
|---|---|---|---|
| **Lattice** (Knowledge Stewardship) | Assertions, collections, lifecycle events, admitted candidates, provenance | Knowledge records (Tier 1), Tier-2 materialised understanding storage, persisted derived assertions post-governance | Does not own meaning between knowledge; cannot originate understanding; certified admission pipeline is the only persistence door. |
| **Synaptic** (Relationship Stewardship) | Understanding-derived relationship candidates, relationship events, confidence updates | Relationship structures (supports/contradicts/corroborates/derives/challenges), relationship confidence, relationship lifecycle state | Does not own knowledge; stewards meaning between knowledge; evolves confidence, stores nothing itself ("Lattice stores resulting knowledge"). |
| **Pathfinder** (Discovery Stewardship) | Goals, scopes, collections, filters, traversal constraints | Discovery sessions, candidate sets, traversal paths, explanations (versioned), failure/no-result classifications | Does not create knowledge; does not perform understanding; consumes discovery outputs into Synthesis only as declared candidate substrate (ADR-0123 Det 10). |
| **Synthesis** (Understanding Stewardship) | Knowledge substrate (Lattice), relationship context (Synaptic), candidate substrate (Pathfinder), definitions (RegistryHub: Perspectives, Lenses, Goals, Strategies), governance authorisation, AI-provider access (DFM §5) | Understanding Events (FA-UNDERSTANDING-EVENT), Understanding Results / Candidates / Signals (ACA-09 D-2), Derived Assertion Proposals/Candidates (RS-11/RS-13), Engram Candidates (RS-14), Governance Handoffs (RS-15), Understanding Provenance, reasoning traces and explanations | Does not create authoritative facts; holds no decision authority; does not perform discovery; does not steward definitions; does not persist (Lattice) or preserve (Iceberg); Real-LLM hold: deterministic/echo providers only. |
| **RegistryHub** (Registry Stewardship) | Registry revisions, definitions, families | Registry discovery/inspection/query/resolution/validation outcomes, canonical definitions consumed by all services | Read-plane per Phase-1; provides definitions, never executes them; authority does not flow backward through dissemination. |
| **Governance Framework** (Governance Stewardship) | Candidates (assertion/relationship/metadata/classification), handoffs, escalations, visibility requests | Governance decisions, accepted artefacts, trust postures, classifications | Determines what may occur, never how; never mutates Knowledge or Meaning; guarantor of "Understanding ≠ authority"; zero-grant routing only. |
| **Iceberg** (Preservation Stewardship) | Snapshot/archive requests over the persisted estate | Snapshots, archives, backups, recovery points, rehydrated states, preservation catalogues | Does not own knowledge semantics; retains, never creates or re-derives; accepted conceptual boundary per WSF-D1 §7. |

## 9. Cross-Boundary Lineage Invariants (Understanding In Motion)

When understanding (or its outputs) crosses a stewardship boundary, the accepted WS-F lineage invariants apply (WSF-D3 §4.1, verbatim set): identity invariance; provenance extension; local governance re-admission; **no remote runtime dependencies** ("understanding is built on Known-As-At-Creation knowledge"); contradiction preservation; replay compatibility. Reading rule of record (WSF-D3 §3): "every cell interaction is permitted only inside the governance alignment of the participating boundaries… The matrix is an interaction *map*, not a permission grant."

## 10. Threshold Contribution

- TD-WSG-SYN-1 (100% of stewardship services analysed): all six neighbouring services plus Synthesis analysed in §2–§8 — satisfied.
- TD-WSG-SYN-2 (100% of boundaries documented): every service carries an explicit Boundaries entry in §8 and a dedicated analysis in §2–§7 — satisfied.
- TD-WSG-SYN-4 (0 ownership ambiguities): two terminology collisions (RS-6 "interpretive synthesis"; the "synthesis" output noun) and one ownership gap (Engram Generation post-ACA-09) are explicitly resolved or flagged with a proposed reading in WSG-SYN1 §7 — recorded, not ambiguous.

## 11. Source Register

As WSG-SYN1 §9, plus: WSF-D3 §3/§4.1; NOM §3/§4/§5/§7/§8/§9; `internal/lens/flows.go`, `internal/reeval/governance.go`, `internal/understanding/boundary.go`, `cmd/lattice/understand.go`, `internal/pathfinder/arms.go` (runtime corroboration).
