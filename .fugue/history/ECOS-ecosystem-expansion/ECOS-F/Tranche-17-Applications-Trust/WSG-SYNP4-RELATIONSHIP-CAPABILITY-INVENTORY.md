# WSG-SYNP4 — Relationship Capability Inventory

Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-04 (Synaptic)
Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations
Workstream: T17-W1 (WS-G)
Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-05-DISPOSITION-01)
Classification: Stewardship Service Design Review — Relationship Capability Inventory

## 1. Purpose

Delivers commission §8: ownership determination for the relationship capability classes — Supports, Contradicts, Corroborates, Challenges, Derives, Supersedes, Related-To and Future Relationship Classes — answering for each: who owns it, who interprets it, who governs it, who preserves it.

## 2. Vocabulary Of Record

The Synaptic core relationship vocabulary (Fact, synaptic-model §9): supports, contradicts, contains, references, governs, depends_on, supersedes, related_to. The fabric contradiction-model candidate set (Fact, distributed-fabric-model): Contradicts, Challenges, Supports, Corroborates, Supersedes, Refines, Derived From. Extended vocabulary is domain-supplied ("Collections / Perspectives / Governance / Plugins", synaptic-model §9); Emergent types are AI-discovered and "enter as candidates requiring classification and acceptance" (synaptic-model §9).

**Alignment note (Fact, recorded):** Challenges appears in the fabric candidate set (distributed-fabric-model) but not in the Synaptic §9 core list; Related-To appears in the core list while Corroborates appears in the candidate set but not the core list. Vocabulary harmonisation is doctrine-open (Addendum A.3) and routed to Implementation-05 — this inventory classifies each capability by its accepted doctrinal home without inventing a merged list.

## 3. Capability Ownership Matrix

Required answers per capability: Owner / Interpreter / Governor / Preserver.

| Capability | Owner (steward of the concern) | Interpreter (assigns meaning/weight in use) | Governor (decides acceptance/outcome) | Preserver (retains through time) | Doctrine Ground |
|---|---|---|---|---|---|
| **Supports** | Synaptic | Synaptic maintains confidence/strength; consumers (Synthesis, Pathfinder) interpret admissibility in declared context | Governance decides acceptance of supports candidates | Iceberg (temporal), Lattice (Tier 1 persistence) | F:3 §9 (core); F:10 candidate types; PF-DIFF-002 (the one admissible hop was type Supports) |
| **Contradicts** | Synaptic | Synaptic models; contradiction pressure is relationship state (§7) | Governance decides outcomes; Synaptic never resolves ("does not necessarily resolve contradiction", F:3 §11) | Iceberg/Lattice; contradiction preservation is a WS-F lineage invariant; "Contradictions are not deletion events" (F:10) | F:3 §11; F:10 Contradiction Relationship Model; F:1.9 (engram conflict ≠ assertion conflict) |
| **Corroborates** | Synaptic | Synaptic (correlation engine, F:3 §3) maintains evidence-count/strength state | Governance decides acceptance | Iceberg/Lattice | F:10 candidate set; F:3 §7 (Evidence Count, Supporting/Contradictory Relationships as state) |
| **Challenges** | Synaptic | Synaptic (relationship state); softer-than-contradiction pressure model | Governance decides acceptance | Iceberg/Lattice | F:10 candidate set; core-vocabulary alignment open (A.3) |
| **Derives** | Synaptic proposes the derived-assertion seam; Lattice owns the resulting assertion | Synaptic (relationship evidence); Lattice (assertion content once admitted) | Governance decides admission via certified pipeline | Lattice (assertion), Iceberg (both records) | F:3 §8 ("Synaptic may cause new Assertions to emerge… The newly created Assertion becomes a Lattice concern"); F:10 Derived From |
| **Supersedes** | Synaptic (relationship lifecycle) | Synaptic (lifecycle state: Superseded) | Governance decides supersession outcomes | Iceberg (history), Lattice (both records) | F:3 §6 (relationships "may … Be Superseded" without assertion mutation); F:3 §9 (core supersedes); F:10 |
| **Related-To** | Synaptic | Synaptic; weakest-typing class, correlation-grade meaning | Governance decides acceptance | Iceberg/Lattice | F:3 §9 (core related_to) |
| **Future classes (Extended)** | Synaptic applies; supplying sources (Collections/Perspectives/Governance/Plugins) declare vocabulary | Synaptic classifies against declared vocabulary | Governance governs vocabulary and acceptance | Iceberg/Lattice per class | F:3 §9 (Extended — "domain terms … supplied by Collections/Perspectives/Governance/Plugins") |
| **Future classes (Emergent)** | Synaptic discovers and proposes as candidates | Synaptic (AI-assisted discovery) | Governance classifies and accepts before vocabulary admission | n/a until accepted (candidates are not preserved artefacts) | F:3 §9 (Emergent — "AI-assisted discovery of previously unknown relationship types … enter as candidates requiring classification and acceptance"); A.3 open |

## 4. Cross-Cutting Interpretation Rules

1. **Ownership is uniform; vocabulary is not.** Every capability class is owned by Synaptic (NOM §4 owns Relationship Formation/Classification/Confidence/Strength/Decay/Contradiction/Lifecycle across all classes). What varies by class is the *mechanism* (state model, escalation path), never the owner.
2. **Interpretation is two-layered.** Synaptic interprets at the state layer (confidence, strength, evidence, contradiction pressure — F:3 §7); consuming services interpret at the use layer under declared scope and gates (R-3). Neither layer transfers ownership.
3. **Governance is uniform in authority, open in policy.** For every class, the deciding authority is Governance ("Understanding, Lattice and Synaptic may propose. / Governance decides." ADR-0124 Det 3). The per-class acceptance *policy* is doctrine-open (A.1/A.2/F3-FC1) — routed, not resolved.
4. **Preservation is uniform in ownership, split in mechanism.** Lattice persists Tier 1 relationship records (operational-model §4); Iceberg owns temporal preservation (NOM §7, WSF-D1 §7). Candidates are not preserved artefacts — "Correlation exists. / Meaning may still be uncertain." (F:3 §5).
5. **Engram-level relationships are a distinct plane.** F:1.10 engram-level relationships (agreement/contradiction/reinforcement/dissonance) are modelled between Engrams as fabric artefacts (F:3 §15, F:3.12 Engrams are first-class participants), but remain under the same ownership answer — Synaptic stewards them; engram conflict stays distinct from assertion conflict (F:1.9).

## 5. Threshold Contribution

- TD-WSG-SYNP-2 (100% of relationship capability classes classified): all seven mandated classes plus Extended and Emergent future classes are classified across owner/interpreter/governor/preserver — satisfied.
- TD-WSG-SYNP-3/TD-WSG-SYNP-4: every cell cites doctrine; the single recorded alignment gap (Challenges/Corroborates vocabulary placement, A.3) is an open classification *policy* item with a routed destination, not an ownership ambiguity.

## 6. Source Register

- synaptic-model.md §3, §5, §6, §7, §8, §9, §11, §15, F:3.12, F:3.13, Addendum A (A.1–A.3), Addendum B (shared-understanding/F:3)
- distributed-fabric-model.md Contradiction Relationship Model + candidate types (F:10)
- knowledge-ontology.md §10, F:1.9, F:1.10 (F:1); operational-model.md §4 Tier 1, §10 (F:12)
- NOM §4, §7; docs/adr/ADR-0124-governance-stewardship-model.md Determination 3
- WSG-PFR3 §2 (PF-DIFF-002 Supports-hop evidence); WSF-D3 §4.1 (contradiction preservation invariant); WSF-D1 §7
