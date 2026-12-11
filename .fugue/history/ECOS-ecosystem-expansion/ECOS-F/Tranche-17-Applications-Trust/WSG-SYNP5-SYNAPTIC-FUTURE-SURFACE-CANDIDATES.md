# WSG-SYNP5 — Synaptic Future Surface Candidates

Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-04 (Synaptic)
Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations
Workstream: T17-W1 (WS-G)
Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-05-DISPOSITION-01)
Classification: Stewardship Service Design Review — Surface Classification (Design Only)

## 1. Purpose And Explicit Boundary

Delivers commission §10: classification of the authorised candidate surfaces — `relate`, `contradictions`, `supports`, `corroborates`, `relationship-explain`, `relationship-trace`, `relationship-impact` — for future implementation review.

**Explicit boundary (commission §2):** this is DESIGN, not IMPLEMENTATION. No service code is authorised, no command creation is authorised, no runtime modification is authorised. The purpose is classification, not delivery. Nothing in this report authorises a surface to exist; every classification below is an input to a future implementation commission (IMPLEMENTATION-05 or successor) subject to its own acceptance gates.

## 2. Classification Model

Surfaces are classified against three axes:

- **Stewardship fit:** does the surface execute, expose or propose within Synaptic's owned concern set (NOM §4)?
- **Governance shape:** is the surface read-only (exposure), proposal-shaped (candidate formation), or mutation-shaped (lifecycle state change)?
- **Precedent alignment:** does an accepted surface pattern of the same shape already exist in the realised services (RegistryHub read-plane; Pathfinder discovery/explanation surfaces; Synthesis understand/explain chain)?

## 3. Surface Classifications

| Candidate | Shape | Stewardship Fit | Classification | Grounding |
|---|---|---|---|---|
| `relate` | Mutation-shaped (relationship formation) | Core: Relationship Formation (NOM §4) | **Natural Synaptic Surface — governance-gated.** Creation of relationship candidates is Synaptic's first owned concern; but "Correlation exists. / Meaning may still be uncertain." (F:3 §5) — a user- or service-invoked `relate` must produce *candidates*, never accepted relationships, and must route through the acceptance model (ADR-0124 Det 3). Blocked on the relationship write-authorisation gap (WSG-SYNP6 §7, Inference) and acceptance policy (A.2). | F:3 §4/§5; NOM §4; ADR-0124 Det 3 |
| `contradictions` | Read/exposure | Core: Relationship Contradiction (NOM §4) | **Natural Synaptic Surface — exposure of the contradiction model.** Contradiction is modelled, never resolved (F:3 §11; F:10 "Contradictions are not deletion events"). The surface would expose contradiction relationships and pressure as stewardship state. Surfacing mechanism is doctrine-open (A.4) — classification stands, mechanism design routes to Implementation-05. | F:3 §11; F:10 Contradiction Relationship Model; A.4 |
| `supports` | Read/exposure (vocabulary-filtered) | Core vocabulary (F:3 §9) | **Natural Synaptic Surface — vocabulary-filtered relationship exposure.** Read-plane query of supports-class relationships with confidence/strength/lifecycle state. Aligns with the RegistryHub read-plane precedent. | F:3 §7/§9 |
| `corroborates` | Read/exposure (vocabulary-filtered) | Candidate vocabulary (F:10) | **Natural Synaptic Surface — vocabulary-filtered relationship exposure.** Same shape as `supports`; note the vocabulary-alignment openness (Corroborates is in the fabric candidate set but not the F:3 §9 core list; A.3) — the surface is classifiable now, its vocabulary grounding should be harmonised before implementation. | F:10 candidate set; F:3 §9; A.3 |
| `relationship-explain` | Read/explanation | Core: relationship classification/state | **Natural Synaptic Surface — explanation.** Mirrors the accepted explanation-versioning precedent (Pathfinder PF-EV explanation surface, WSG-PFR1/PF-DIFF arm reporting). Answers SG-1/SG-2-shaped questions: why this relationship exists, how it was classified, what its state is. | synaptic-model §10; WSG-PFR3 arm reporting precedent |
| `relationship-trace` | Read/lineage | Cross-cutting lineage | **Natural Synaptic Surface — lineage inspection.** Exposes relationship provenance (Content-Derived/Understanding-Derived/Synaptic-Derived/User Created — Addendum B provenance classes) and lifecycle history. Must respect the relationship provenance model openness (A.7). Aligns with WSF-D3 §4.1 provenance-extension invariant. | Addendum B; A.7; WSF-D3 §4.1 |
| `relationship-impact` | Read/analysis | Cross-service (Synaptic state → Synthesis formation) | **Conditional Synaptic Surface — influence analysis.** Grounded in the accepted Relationship Influence determination (DEMONSTRATED, PF-DIFF-002): the surface would expose how relationship context affects candidate sets and understanding outcomes. Cross-service by nature (relationship state consumed at L-3); classification is sound, but its measurement semantics should inherit the differential-instrument discipline rather than invent new semantics. | WSG-PFR3 §5; WSG-SYN3 L-3; SERVICE-REALISATION-02-DISPOSITION-01 §5 |

## 4. Cross-Cutting Observations

1. **No surface is governance-shaped.** None of the seven candidates decides anything; the mutation-shaped candidate (`relate`) is proposal-shaped at the acceptance model. This is consistent with the programme-wide rule that engines propose and Governance decides (ADR-0124 Det 3).
2. **Four of seven are pure read-plane.** `contradictions`, `supports`, `corroborates`, and the explanation/trace pair fit the read-plane precedent set by RegistryHub Phase-1 (AUTHORITY-…-01-DISPOSITION-01) and Pathfinder's explanation surfaces — the lowest-risk realisation class.
3. **Every surface depends on state that Synaptic owns but doctrine has not fully specified.** Contradiction surfacing (A.4), acceptance policy (A.2), vocabulary governance (A.3), provenance model (A.7) and persistence placement (A.6) are all routed to Implementation-05 in WSG-SYNP6 §7. Classification of the surfaces does not depend on resolving them; realisation does.

## 5. Threshold Contribution

- TD-WSG-SYNP-2 (100% of relationship capability classes classified): the seven mandated surfaces are classified, each mapped to its owned concern and doctrine ground — satisfied.
- TD-WSG-SYNP-4 (0 unattributed relationship responsibilities): every surface names its executing steward (Synaptic) and its governance shape — satisfied.

## 6. Source Register

- NOM §4, §7; synaptic-model.md §3, §4, §5, §7, §9, §10, §11, Addendum A (A.2–A.7), Addendum B (F:3)
- distributed-fabric-model.md Contradiction Relationship Model (F:10)
- docs/adr/ADR-0124-governance-stewardship-model.md Determination 3
- WSG-PFR3 §2/§5 (explanation-versioning and differential precedent); AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-01-DISPOSITION-01 (read-plane precedent); WSF-D3 §4.1; WSG-SYN3 L-3
