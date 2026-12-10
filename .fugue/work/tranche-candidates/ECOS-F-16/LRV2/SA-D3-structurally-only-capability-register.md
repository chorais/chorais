# SA-D3 — Structurally-Only Capability Register (SR-2)

**Programme:** ECOS-F:16 (Tranche-16) · **Workstream:** T16-W2 (LRV2)
**Commission of record:** AUTHORITY-ECOS-F-16-LRV2-COVERAGE-ENRICHMENT-02 §4 (SR-2: Implemented · Executed · Influence uncertain) and §4 (SR-4/SR-5 handling)
**Status: CANDIDATE — awaiting Authority disposition. Executor deliverable; never self-ACCEPTED.**
**Date:** 2026-12-10 · lattice HEAD `559619a` · G-11/G-12 preserved

---

## 1. Register — SR-2 (Implemented · Executed · Influence uncertain)

Two mandatory areas execute in the operational corpus but lack the **influence differential** that SR-1 requires (Structure → Influence → Evidence, all three links demonstrated):

| # | Capability | Structure (verified) | Execution (verified) | Missing link | Nearest-pattern analogy |
|---|---|---|---|---|---|
| SO-1 | **Discovery / Pathfinder runtime** | `internal/discovery` (3 importers: cmd/lattice, addressing, restart) | OUV-1 Phase B `FD-DISCOVERY-RESULT-RECORDS` (`disc-restart-002.yaml`, `disc-repro-002.yaml` — verified in fs-estate-baseline); OUV-5 pf-1..4 pathfinder evidence (OA-D1) | No differential demonstrates that **formation** changes because discovery surfaced records — discovery is proven to *execute*, not proven to *influence understanding* | Lens pre-RL-1: structure present, influence undemonstrated |
| SO-2 | **Relationship Behaviour** | `internal/behaviour/relationship.go` (relationshipCreate/Transition/AcceptanceMove/Challenge) | `FA-RELATIONSHIP` estate records in OUV-1 Phase B (`fa-relationship-001.yaml`, `fa-relationship-det-001.yaml`, `fa-relationship-layered-001.yaml` — verified); CAN-10 (disagreement); LLM-DARK-D3 (conflict handling) | No operational differential demonstrates that relationship semantics **change formation or proposal outcomes** — relationships are recorded and carried, influence-on-formation unproven | Lens pre-RL-1 (same shape) |

Neither row is SR-1: the commission's §6 standard forbids "Fully Exercised" without a demonstrated influence link. Neither row is SR-3: both demonstrably execute in operational estates. **SR-2 is exactly right for both.**

## 2. Relationship to CE-D1 / LV-D5

- CE-D1 classified all 11 execution-plane concerns; Discovery sat inside a "Fully Exercised" band at the **execution** layer. This audit's stricter Structure→Influence→Evidence standard re-cuts Discovery and Relationship to SR-2. This is not a contradiction of CE-D1 — it is the lens lesson applied at record level: *executes* is weaker than *influences*.
- LV-D5 gap G-1 (synaptic/discovery lenses had no conflict arms) is related: the LV-02 corpus exercised relationship/discovery *vocabulary* live (CAN-L corpus), which strengthens the vocabulary link but does not by itself supply the formation-influence differential for the runtime capabilities.

## 3. SR-4 (Inert) Handling — None Claimed

**No capability is classified SR-4 in this audit.** Reasoning, per commission §6 discipline: classifying a capability Inert asserts "implemented · no observable effect", which is an evidence-of-absence claim over the entire programme record. The audit's evidence sweep covers Tranche-14/15/16 corpora (`tests/results/ECOS/ECOS-F/` holds only Tranche-14/15/16), the import graph, and the canonical/CEM estates — sufficient to justify SR-3 (Dormant) for the zero-importer packages (`platform`, `record`, `contract`, `behaviourgen`, `certify`) because earlier tranches exercised or retained them, but **not** sufficient to justify asserting global inertness for anything. The honest classification boundary is recorded rather than overstated.

## 4. SR-5 (Not Evaluated) Register

| # | Capability | Basis for SR-5 |
|---|---|---|
| NE-1 | **Ontology** | No runtime surface exists in the platform of record — zero code hits anywhere (verified). Prose-only in evidence documents. Commission §5 lists it as a mandatory area; the honest finding is that there is nothing implemented to evaluate. WS-G documentation naming note raised (SA-D5 R7). |
| NE-2 | **Trust Fabric** | Not implemented. WS-S scope per OUV-4 ADDENDUM-02 §11 boundary of record. The AuthorityTrust mandatory area is therefore split (SA-D1 M17a/M17b): Authority (implemented, WS-B-3 chain) is SR-1; Trust fabric is SR-5. |

## 5. Coverage Statement

All SR-2 candidates are registered with the exact missing link named (AC-SA-4, AC-SA-5). Differentials for SO-1 and SO-2 are recommended (SA-D5 R2, R3); whether to commission them, fold them into a future corpus, or accept the influence-uncertain classification is the Authority's disposition.
