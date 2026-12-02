# ECOS-F:12 Charter — Authority Review Draft 01

**Programme:** ECOS (ECOS-ecosystem-expansion)
**Tranche:** ECOS-F:12 — Topology and Knowledge-System Architecture
**Document:** ECOS-F-12-CHARTER-DRAFT-01 — Charter Draft for Authority Review
**Date:** 2026-12-01
**Classification:** Review-ready **DRAFT**. This is a proposed charter for Authority discussion and amendment. **It is not an approved charter.** It defines no doctrine, approves no architecture, lifts no pause, mutates no Register, commissions no implementation, and exercises no F:12 authority beyond producing this review-ready draft. Every determination named below remains subject to separate Authority act.

**Drafting basis.** Prepared under the Authority's ECOS-F:12 Charter Draft Commission (SD-12-A-2 discharge, following Authority review of the ECOS-F:12:A analysis estate). Grounded in the completed F:12 analysis estate (D-1..D-6) and in fresh evidence review of four source estates: the Registry/Topology ADR corpus (ADR-0129..0144, ADR-0151..0159), the shared-understanding estate (F:1..F:12 series + stewardship nomenclature), the Implementation Architecture estate (IA-01..IA-09), and the platform-decision estate (PSU-001..008 + the four November pre-concern analyses). All ADR conclusions were evaluated, not assumed authoritative; evidence citations below are verbatim-anchored.

**Naming note.** "F:12" appears in two unrelated spaces: this tranche (ECOS-F:12, opened by AUTHORITY-ECOS-F-12-OPENING-01) and the completed source-corpus document `operational-model.md` ("F:12 — Operational Model", whose open registers are cited in ADR-0136..0138 as F12-OQ/F12-FC). This charter disambiguates by always writing **F:12 (tranche)** for the tranche and **"the operational model (source F:12)"** for the corpus document. The same discipline applies to the word homonyms registered in Annex D.

---

## 1. Executive Summary

**Why F:12 exists.** The programme has completed eight tranches of capability definition, realisation, verification, certification and independent validation — most recently F:11, which established repository operations authority over the certified Store seam and achieved M-11 ("The Repository Is Manageable"). But every completed tranche has been deliberately single-estate: one repository, one register, one lattice, one node posture, typed refusals wherever a capability would require topology. The estate now contains a large, coherent, **unconsummated** architecture corpus — fabric foundations, membership, placement, federated exchange, trust, bridge lattices, registry identity/addressability/resolution, registry families — that was ratified *around* a deliberate reservation: ADR-0142 "authors no membership doctrine, no placement policy and **no topology selection**," and ADR-0159 closes the registry side of the sub-lattice question only *negatively* ("a Family forms NEITHER a lattice NOR a sub-lattice; the estate's only adopted sub-lattice model remains the ADDR-01 Fabric Scope Clarification"). F:12 (tranche) is the designed consumer of that reservation. Its opening act (AUTHORITY-ECOS-F-12-OPENING-01) opened it as an architectural review tranche with fourteen review themes and a deliberate two-act split so that scope would be decided only after the review the tranche was opened to perform had completed.

**Why F:11 was insufficient.** F:11 delivered manageability of the *repository* — mutation, retirement, enumeration, indexing, pagination, registry mode — under Registry Mode as a constraining posture. It did not and could not determine how independently-governed knowledge spaces are identified, separated, addressed, discovered and related. Its own exclusions (OP-7..OP-11 routed to F:12 review; F12-RFC-REG-01 — Federated Registry Architecture — deferred by AD-11-3-R7 and re-routed by SD-CLOSE-2) record that gap. F:11's invariant estate (single-node posture, repository truth, no register mutation) presupposes a bounded estate; it does not define the boundary.

**Why F:13 cannot absorb this work.** PROGRAMME-COMPLETION-PATH-01 §2 makes F:11 → F:13 ordering mandatory and gives F:13 a conformance mandate: whole-register integration, hardening, and CP-F programme certification against the certified corpus. The boundary criterion (D-5 §2) is **determination vs conformance**: F:13 does not decide architecture; it certifies the architecture F:12 leaves. Four F:13-adjacent analyses independently confirm the necessity: the November pre-concern analyses refused to make the topology/addressing/family determinations themselves because no venue owned them; the IA estate carries formally open items (IA-03-O4/O5, IA-07-O5, IA-08-O4, IA-09-O4/O5/O10/O11) that its own reconciliation notes route to a topology determination; and PATH-01 §3 forbids F:12 from being silently omitted — it must end in one of three terminal states (materialise, skip-with-record, no dangling reference). A conformance tranche cannot inherit an estate whose shape is undetermined: certification of an undefined architecture is not certification.

**What this charter proposes.** A seven-work-unit review tranche (§5) that determines, in dependency order: the topology model; the sub-lattice determination; the addressing and discovery determination; the registry architecture review; the collaboration boundary; the mesh and federation disposition; and the Lattice 1.0 completeness and terminal-state determination. The charter thesis (§2) is a tightened version of the Authority's draft thesis, justified by evidence in §2 and stress-tested in Annex A against nine working assumptions.

---

## 2. Architectural Thesis

**Adopted draft thesis (refined from the Authority's draft, refinements evidence-justified below):**

> **F:12 (tranche) determines the topology, boundary, authority and discovery model of Lattice 1.0.**
>
> It determines how independently-governed knowledge spaces are identified, separated, addressed, discovered and related — and it determines that relatedness by **authority boundary**, not by deployment shape: the ratified corpus already holds that "Authority boundaries are the only architectural topology; hub, mesh, bridge and proxy are implementation-class shapes" (ADR-0155), and "Fabric routes. Fabric does not decide" (ADR-0142).
>
> It determines which of these capabilities belong to Lattice 1.0, which are explicitly deferred, and which are recorded as unnecessary — leaving **no dangling architectural reference** (PATH-01 §3).
>
> **F:13 certifies whatever architecture F:12 leaves behind.**

**Refinements to the Authority's draft thesis, with evidence:**

1. *"authority"* added to the determination list. The strongest ratified principle in the entire corpus is that topology constructs confer nothing: "registry posture never grants authority" (RM-5), "Records carry state. Records never confer authority" (ADR-0141 AF-04), "The topology PRESENTS the nesting; it must not INVENT authority by nesting" (nested-lattice analysis C-3). A topology model that does not simultaneously fix where authority does *not* live is not a determination — it is a diagram. The live contradiction IA-01 §1.1 ("Lattice is Record Authoritative") vs IA-09 §1.4 ("Authority belongs to the Fabric… The Mesh remains authoritative") makes this the single most consequential adjudication F:12 must make.
2. *"no dangling architectural reference"* made explicit. PATH-01 §3 already forbids leaving F:12 (tranche) undecided; the thesis should carry that obligation forward as the tranche's completion shape.
3. The final sentence is retained verbatim. It is the D-5 boundary criterion (determination vs conformance) compressed, and it matches the F:11 precedent exactly.

---

## 3. Scope

F:12 (tranche) scope is **determination work over the deferred, routed and dormant architecture estate**, allocated per D-5 §3. Specifically, F:12 determines:

**S-1. The topology model (GA-9).** The node vocabulary of Lattice 1.0 — what may appear as a topology node (evidence: ownership domains, runtime boundaries, registry categories — per the node test "it would still exist after any reasonable change of implementation"; RegistryHub fails that test), what the fabric identity model is (ADR-0142 Fabric Id / Node Id / Mesh / Location), and how the single-node posture reduces from the general model (ADR-0129's degenerate single-node case as anchor). Includes disposition of "topology-agnostic" (source F:10.10) and the two topological vocabularies (fabric-instance vs authority-boundary).

**S-2. The sub-lattice determination (GA-3).** Whether "sub-lattice" is a Lattice 1.0 capability at all; if so, which reading applies (runtime boundary / ownership domain / locality partition — per the nested-lattice analysis's three readings) and under what conditions (C-1/C-2/C-3). Includes resolution of the estate's sharpest internal contradiction: "a collection is an independently governed body of knowledge" (source F:2.2) vs collections as "governance-aware views over the Knowledge Fabric" (source F:8.5).

**S-3. The addressing and discovery determination (GA-6).** Ownership of the identifier/locator/discovery-expression boundary for registry and knowledge addressing; the canonical addressing posture (ownership-in-address vs opaque location-independent identity); cross-space reference semantics (resolvable identifier vs provenance note across a lattice boundary); cross-space discovery disambiguation (source F:9 candidate-set discovery vs space/node discovery — unrelated mechanisms sharing a word). Includes the digest-depth statement obligation (FL-C-1) in any addressing determination.

**S-4. The registry architecture review (F12-RFC-REG-01).** Individual disposition of each deferred-concern capability area — registry families, taxonomy architecture, registry federation, authority delegation, Lattice ↔ Chorais registry interoperability — against Registry Mode doctrine (RM-5/RM-6/RM-12) and CR-8 additive-evolution governance. Includes the adoption posture for the ratified registry ADR strand (ADR-0151..0159) and the family-taxonomy ownership determination.

**S-5. The collaboration boundary determination (GA-7).** What Lattice exposes to, consumes from, and may mutate in Chorais — determined, not defaulted. Includes the stewardship-boundary map ratification posture (service-nomenclature estate), the governance-as-shared-capability position (source F:7-D1), and the SP-4 observability posture determination (structural absence as 1.0 characteristic vs a populated SP-4-conformant surface — FL-11-1 / AD-11-4-R4 obligation).

**S-6. The mesh and federation disposition.** Adjudication of the IA-09 premises (single-fabric semantics, mesh authority, registry families as unified capability) against the single-node posture — deferred, degenerate (mesh = the single node), or grounds for a posture lift; disposition of the distributed ADR corpus (ADR-0129/0143/0144) as invariants under F:12 review with mechanics routed to F:13; explicit answer to the AD-12-OPEN-3 hypothesis ("Mesh semantics should first be explainable within a single Lattice before they are projected across a mesh"); mapping of the two trust models (ADR-0134 fabric-trust, ADR-0157 registry trust) without merging them.

**S-7. The Lattice 1.0 completeness and terminal-state determination.** Disposition of unknowns U-1..U-4; assembly of the determined 1.0 shape; the F12-C terminal-state determination (materialise / skip-with-record / no dangling reference per PATH-01 §3); scope disposition of the Stimulus Surface (PSU-008.19) and other candidate 1.0 surfaces.

**Scope of evidence, not just decisions.** F:12 also reviews and dispositions the four source estates as evidence — the ADR corpus, the shared-understanding estate, the IA estate, and the PSU estate — including the specific reinforcement/conflict/obligation analysis recorded in Annex B. F:12 evaluates; it does not adopt by default.

---

## 4. Explicit Non-Scope

The following remain **outside** F:12 (tranche):

- **NS-1. Anything requiring a standing-pause lift.** Thirteen pauses UNLIFTED; routing ≠ lift; lift is a separate Authority act. Pause-gated capability *review* is in scope; pause-gated capability *realisation* is not (D-5 §4).
- **NS-2. Distributed execution, agent coordination, workflow orchestration, Chorais-side capability** — mandate §5 explicit sub-lattice non-scope; §6: mesh reasoning ≠ mesh execution.
- **NS-3. F:13's certification work** — whole-register conformance, integration, hardening, CP-F, M-9. F:13 certifies; F:12 determines.
- **NS-4. Register mutation.** No operation of F:12 mutates the Register (RM-12; Revision 14 unchanged). Registry architecture review dispositions concepts; it does not re-register them.
- **NS-5. Realisation of any F:12-determined capability** without a separate, subsequent Authority commission (B-R-1 mitigation). F:12 produces determinations and — only if separately authorised — narrowly-scoped foundational realisation (F12-A/F12-B per the mandate), never wholesale implementation.
- **NS-6. ECOS-G/H/I.** Dormant and unopened; PATH-01 exclusion stands.
- **NS-7. Doctrine adoption by review.** Every review conclusion remains recommendation-grade until separately authorised (AD-12-OPEN-4; F12-RISK-1 mitigation). The ADR corpus is evaluated, not assumed authoritative.
- **NS-8. DP-1/DP-V-4 `ecos/platform` registration.** Kept separable as a routine Register-governance decision (D-1 DC-2; B-R-3 mitigation) — not bundled into architectural review.
- **NS-9. Store-contract modification** outside CR-8; restart-chain (RC-11-1..RC-11-3) remains binding on any Store-semantics change wherever it occurs in the programme.

---

## 5. Work Units

### 5.1 Evaluation of the recommended structure

The Authority's draft commission recommended seven work units (Topology; Sub-Lattice; Addressing & Discovery; Registry Architecture Review; Collaboration Boundary; Mesh & Federation; 1.0 Completeness). The D-6 analysis recommendation proposed a six-unit shape that merged sub-lattice with addressing and added a dedicated F12-C terminal-state unit.

**Evidence-based evaluation:**

- **Separate Sub-Lattice from Addressing (retain the commission's split; reject D-6's merge).** D-6 merged them on the assumption that "addressing derives from topology." The evidence review contradicts the degree of coupling: the addressing question has its own open space that topology does not settle — the identifier/locator/discovery-expression boundary is unowned *for registry addressing* regardless of topology (RIA framing: "the BOUNDARY between the owned concepts is unowned for registry addressing… no record currently owns that decision"); the identity-vs-ownership-in-address tension (PSU-002 opaque identity / PSU-007.10 location-transparency vs RIA-05 ownership-containing addresses) is orthogonal to topology; and no shared-understanding document supplies an identifier scheme despite six documents asserting global addressability. Sub-lattice and addressing each have enough determinations to warrant a unit; merging them would hide the addressing gap behind the topology debate.
- **Merge the F12-C terminal-state determination into the 1.0 Completeness unit (retain the commission's seven; reject D-6's separate :12:4).** PATH-01 §3 makes a terminal state mandatory and inseparable from completeness: the terminal state *is* the completeness determination's output form (materialise / skip-with-record / no dangling reference). A separate unit would duplicate the gate.
- **Keep Collaboration Boundary before Mesh & Federation (reorder relative to the commission's list).** The estate's evidence converges: ADR-0155 (federation is authority-boundary crossing), ADR-0135 (bridges are not topology constructs), the stewardship map (boundary model precedes exchange), and source F:11 ("Topology alone never grants access"). The collaboration boundary frames what federation would even be *for*; the mesh/federation disposition then adjudicates the IA-09 premises and the distributed corpus against it. Sequencing 5 before 6 follows the evidence; the work units themselves are retained.
- **Keep Topology first (retain).** ADR-0142 deliberately reserved topology selection; the whole spine (D-3 §2) hangs from it; and :12:1 owns the first review question (the AD-12-OPEN-3 hypothesis) whose answer shapes everything downstream.

### 5.2 Recommended tranche shape (seven work units)

| # | Work unit | Determinations owned | Evidence base | Gate |
|---|---|---|---|---|
| **:12:1** | **Topology Determination** | Node vocabulary + node test; fabric identity model composition (ADR-0142); single-node reduction doctrine (ADR-0129 degenerate case as anchor); disposition of "topology-agnostic" and the two topological vocabularies; location-semantics grade disambiguation (ADR-0142 D-4 vs ADR-0152 L3); **explicit answer to the AD-12-OPEN-3 hypothesis as the unit's first review question** | ADR-0142, ADR-0129, ADR-0143; registryhub-topology analysis; source F:10; D-3/D-4 GA-9 | Review + Authority determination before :12:2 |
| **:12:2** | **Sub-Lattice Determination** | In/out for 1.0; if in: which reading (runtime boundary / ownership domain / locality partition) per relationship-class; C-1/C-2/C-3 as acceptance tests; adoption of ADR-0152 D-F addressing-scope model vs origination of a new construct (subject to ADR-0140 Inventory-Closed-By-Derivation); resolution of source F:2.2 vs F:8.5 | ADR-0159 D-2, ADR-0152 D-F, ADR-0135 negations, ADR-0136 lattice-separation rationale; nested-lattice analysis; source F:2/F:8 | Review + Authority determination |
| **:12:3** | **Addressing and Discovery Determination** | Ownership of the identifier/locator/discovery-expression boundary; canonical addressing posture selection; cross-space reference semantics (resolvable vs provenance-note; source F:11 §9 no-runtime-dependency constraint); identity-issuance determination (ADR-0142 D-4 reservation vs PSU-004 Lattice Identifier requirement); discovery disambiguation (source F:9 vs space discovery); digest-depth statement (FL-C-1) | registry-identity-addressability analysis (RIA-01..RIA-10); IA-02/IA-03; PSU-002/PSU-007; ADR-0151/0152; source F:9 | Review + Authority determination |
| **:12:4** | **Registry Architecture Review** | Individual disposition of each F12-RFC-REG-01 area (families, taxonomy, federation, delegation, interoperability) against RM doctrine and CR-8; adoption posture for ADR-0151..0159; family-taxonomy ownership determination (the estate's weakest-evidence item — Authority determination required); exchange-mode gap record (F11-OQ2 — boundary discipline without ratified mechanism vocabulary); DP-1 kept separable | F12-RFC-REG-01; ADR-0151..0159; registry-families pre-concern analysis; PSU-005/PSU-006; D-1 DC-1/DC-2 | Review; no Register mutation without Authority act |
| **:12:5** | **Collaboration Boundary Determination** | Lattice ↔ Chorais boundary (exposes / consumes / may mutate); stewardship-map ratification posture; governance-as-shared-capability position (source F:7-D1); the PSU-006 vs RA-02 taxonomy-ownership contradiction (resolved jointly with :12:4); SP-4 observability posture determination | service-nomenclature estate; source F:7/F:10.1; ADR-0142 peer-fabric doctrine; PSU-005/PSU-006; D-4 GA-7/GA-5 | Review + Authority determination |
| **:12:6** | **Mesh and Federation Determination** | IA-09 adjudication (deferred / degenerate / lift) — the authority-locus contradiction IA-01 vs IA-09 is the pivot; disposition of ADR-0129/0143/0144 (invariants → review subjects; mechanics → F:13); two-trust-model mapping (ADR-0134 / ADR-0157 — parallel vocabularies, never merged); federation = authority-boundary-crossing reconciliation with the topology model; cross-lattice mesh deferral posture | IA-09, IA-01, IA-03-O4/O5, IA-07-O5, IA-08-O4; ADR-0129/0130/0132/0134/0135/0143/0144/0155; ADR-0157; AD-12-OPEN-3 answer from :12:1 | Review + Authority determination; any posture lift is a separate act |
| **:12:7** | **Lattice 1.0 Completeness and Terminal-State Determination** | Disposition U-1..U-4; spine completeness check (every D-3 item carries a determination); Stimulus Surface scope (PSU-008.19); F12-C terminal-state determination (materialise / skip-with-record / no dangling reference); assembly of the determined 1.0 shape record; F:13 entry estate (§9) | D-3/D-4; PATH-01 §3; PSU-008; all prior :12:x outputs | Authority determination of record |

### 5.3 Sequencing and gates

:12:1 → :12:2 → :12:3 are strictly ordered (topology → sub-lattice → addressing; each consumes the prior unit's determination). :12:4 and :12:5 may begin after :12:2 (registry and collaboration review depend on the sub-lattice answer, not on the addressing syntax). :12:6 requires :12:1's hypothesis answer and :12:5's boundary frame. :12:7 closes the tranche and is the only unit that may declare a terminal state. Each work unit produces review-grade findings; **no determination is effective until the corresponding Authority act accepts it.**

---

## 6. Dependencies

**Primary spine** (evidence: D-3 §2, confirmed and sharpened by the estate review):

```
Topology (:12:1)
   └─> Sub-Lattices (:12:2)
          └─> Addressing (:12:3)
                 └─> Discovery (in :12:3)
                        └─> Registry Architecture (:12:4)
                               └─> Federation ┐
                                              ├─> Mesh (:12:6)
   Collaboration Boundary (:12:5) ────────────┘
          └─> Lattice ↔ Chorais alignment (:12:5)
   Completeness & Terminal State (:12:7) <── all of the above
```

**Dependency determinations refined by evidence** (each of the Authority's draft dependency orderings was challenged; dispositions in Annex A):

1. **Topology → sub-lattices:** retained. ADR-0159 D-2's negative determination means any sub-lattice construct must be either the ADR-0152 D-F addressing scope or newly originated under :12:1's node vocabulary. A sub-lattice determination without a topology model has no vocabulary to be stated in.
2. **Addressing derives from topology — partially.** *At the locator layer only.* ADR-0152 L3 makes the authority designation the locator's anchor and D-F makes fabric scope a locator-layer participant; but identity itself must remain location-independent (PSU-002 "Opaque… Locally generatable"; PSU-007.10; ADR-0151 D-2 "Ownership never enters identity"). Addressing derives from topology where it is locator; it must *not* derive from topology where it is identity.
3. **Discovery derives from addressing — retained, with visibility preceding it.** ADR-0156: "visibility precedes discoverability; visibility is necessary but not sufficient." Discovery expressions are the L4 layer of the four-layer addressability model.
4. **Federation derives from discovery — rejected as definitional, retained as sequencing.** Definitionally, "federation is determined by authority boundary crossing, not topology, transport, runtime shape or storage arrangement" (ADR-0155 Not-Federation Clarification). Operationally, discovery of what exists beyond the estate is a prerequisite for *exercising* federation (D-6 Q8). F:12 should determine federation's definition from authority boundaries and its enablement from discovery.
5. **Mesh derives from federation — rejected for intra-fabric mesh, retained for cross-lattice mesh.** ADR-0142/0143 define a complete single-fabric mesh model requiring no federation; only cross-lattice mesh presupposes it (D-6 Q9). This is precisely the shape of the AD-12-OPEN-3 hypothesis.
6. **Registry architecture downstream of topology — retained with a correction.** The registry estate already exists (Register Revision 14, RegistryHub implementation, ADR-0151..0159 ratified). F:12 does not *derive* registry architecture from topology; it **aligns** the topology model with the already-ratified registry architecture and dispositions the F12-RFC-REG-01 areas against it. Where they conflict (e.g. the two topological vocabularies), the ratified registry doctrine constrains the topology model, not vice versa.
7. **Collaboration boundaries more fundamental than federation — retained.** The stewardship map defines the ecosystem's boundary model before any exchange semantics; ADR-0142 fixes Lattice as a peer fabric ("not a subsystem of Chorais") with consumability by agreement; source F:11:12 "Knowledge Exchange is governed before it is connected."
8. **Chorais and Lattice remain separate knowledge systems — retained, but upgraded from default to determination.** Today the separation is "separate by default, not by determination" (GA-7/U-4). :12:5 must determine the boundary affirmatively so that F:13 can certify against a determined estate.
9. **Procedural dependencies:** any Store-semantics change anywhere in the spine triggers RC-11-1..RC-11-3 (mandatory restart-chain re-execution, never assumed). Any new record class proposed by :12:2/:12:4 must satisfy ADR-0140's Inventory-Closed-By-Derivation rule. Any future observability surface adopts the SP-4 non-assessment pattern (FL-11-1/AD-11-4-R4).

---

## 7. Risks

| # | Risk | Evidence | Mitigation built into this charter |
|---|---|---|---|
| **F12-CR-1** | **Premature architecture adoption** — the ratified corpus is large and confident; review could slide into adopting it wholesale as 1.0 doctrine | F12-RISK-1 lineage; ADR corpus contains records premised on states that do not exist (ADR-0144 entirely multi-node; ADR-0136 premised on operational scale; distributed ADR-0131) | §4 NS-7 (evaluation, not adoption); :12:6 explicitly splits *invariants* (review subjects) from *mechanics* (F:13); every unit gates on an Authority act |
| **F12-CR-2** | **Hidden federation assumptions** — the IA estate assumes registry federation and mesh participation affirmatively *inside* one logical fabric while the implemented estate is single-node with typed refusals | IA-09 §3.1 "Registry Federation enables Registry Families to operate as a unified ecosystem capability"; IA-09 §1.4 "The Mesh remains authoritative"; no IA contract asserts single-node except as one equivalent case; RA-01: the flattened-mirror posture is "an assumption about a future mesh posture, not evidenced behaviour" | :12:6 owns the IA-09 adjudication explicitly (deferred / degenerate / lift) before any IA contract may be treated as complete; RA-01's flattening assumption formally retired in :12:4 |
| **F12-CR-3** | **Topology lock-in** — determining a topology model that forecloses 2.0 trajectories or entrenches one implementation | Mandate L2-R-1..L2-R-4; RIA-03 "every ownership reorganisation becomes an identity migration" (address depth = migration exposure); registryhub-topology G-1 "constructs placed at topology level acquire governance weight" | Node test adopted ("would still exist after any reasonable change of implementation"); implementation types excluded from topology vocabulary; address-depth commitment made only with W-1 migration-exposure record |
| **F12-CR-4** | **Chorais coupling** — alignment work collapsing the peer-fabric boundary or adopting Chorais-internal constructs as Lattice doctrine | ADR-0142 "Lattice is not a subsystem of Chorais"; IA-06 §1.3 Lattice-scope principle; U-4 (Chorais participation scope undetermined); PSU-006-vs-RA-02 ownership contradiction pulls the other way | :12:5 determines the boundary affirmatively *as a Lattice determination*; Chorais-side participation is an Authority decision, not an executor assumption; the taxonomy-ownership contradiction is dispositioned jointly in :12:4/:12:5 with the weaker evidence (RA-02's unrecorded act-statement) explicitly flagged |
| **F12-CR-5** | **F:13 inheritance risk** — F:13 chartering against an undetermined or internally contradictory estate | D-5 B-R-4; the IA estate's own history of needing authority determinations to stay coherent (ACA-07 D-2/D-6 reconciliations) | :12:7 completeness gate: every spine item determined, every unknown dispositioned, contradiction register (Annex C) fully dispositioned, F:13 entry estate (§9) assembled as a completion deliverable |
| **F12-CR-6** | **Pause-gated capability leakage** — review conclusions drifting into realisation of pause-gated capabilities (concurrency/sharding/distribution mechanics) without lift | F11-R-3 lineage; F12-RISK-4; D-5 §4 | §4 NS-1/NS-5; :12:6's disposition options never include silent realisation; PATH-01 §3 materialise path requires a separate Authority act |
| **F12-CR-7** | **Terminology drift** — "topology" (3 senses), "discovery" (2 mechanisms), "membership" (3 models), "family" (2 constructs), "F:12" (2 spaces) colliding within one charter and into F:13 | Annex D inventory, all verbatim-sourced | Terminology disambiguation table is a :12:1 first deliverable and a F:13 entry-estate item |
| **F12-CR-8** | **Trust-model conflation** — merging the fabric-trust and registry-trust vocabularies into one pseudo-doctrine | ADR-0134 (Trust Posture Records, capability confidence) vs ADR-0157 (local evaluation of authority claims / capability exercise) — same principle, different trust objects, record classes and evaluation points | :12:6 maps them as parallel, non-interchangeable vocabularies; conflation recorded as a named failure mode |

---

## 8. Success Criteria

F:12 (tranche) is complete when **all** of the following hold:

1. **Spine complete.** Every primary-spine item (§6) carries an explicit, Authority-accepted determination — including explicit *deferred* and *unnecessary* determinations (a determination that something is out of 1.0 is a determination).
2. **Hypothesis answered.** The AD-12-OPEN-3 hypothesis ("mesh semantics first explainable within a single Lattice") has been reviewed, challenged, and explicitly accepted, amended or rejected by the Authority — never silently retained.
3. **Unknowns dispositioned.** U-1 (mesh reduction), U-2 (F12-C 1.0-or-2.0), U-3 (no 1.0 acceptance model exists), U-4 (Chorais scope) each carry a recorded disposition.
4. **Contradictions dispositioned.** Every entry in the contradiction register (Annex C) — including the authority-locus contradiction (IA-01 vs IA-09), the taxonomy-ownership contradiction (PSU-006 vs RA-02), the identity-posture tension (opaque vs ownership-in-address), and the collections contradiction (source F:2.2 vs F:8.5) — is resolved, deferred-with-record, or accepted-as-tension with reasons.
5. **Terminal state reached.** One of PATH-01 §3's three terminal states is declared by :12:7 and accepted: **materialise**, **skip-with-record**, or **no dangling reference**.
6. **No undetermined architecture leaves the tranche.** Every IA-estate open item that its own reconciliation notes route to a topology determination (IA-03-O4/O5, IA-07-O5, IA-08-O4, IA-09-O4/O5/O10/O11) carries a disposition; every IA contract is classified BLOCKED-ON-F:12 / PARTIALLY-BLOCKED / INDEPENDENT with the blockers discharged or deferred-with-record.
7. **Estate evaluation complete.** The four source estates carry the Annex B disposition (reinforce / conflict / obligation / F:13-route / mature-review-subject) for every reviewed document — ADR conclusions evaluated, none adopted by default.
8. **F:13 entry estate assembled** (§9) and confirmed consistent with PATH-01 §1/§2.
9. **Constitutional integrity preserved:** thirteen pauses UNLIFTED; Register Revision unchanged absent a separate Authority act; no Store-contract modification outside CR-8; restart chain binding and executed wherever Store semantics changed; "Implemented ≠ Validated" maintained for anything realised.
10. **Achievement model established.** An M-12 (or successor) acceptance-model structure is *proposed* — following the M-11 precedent of proposal → ratification — with achievement determination remaining future work.

---

## 9. F:13 Entry Estate

F:13 (Integration, Hardening & Certification — CP-F against the corpus) shall inherit exactly:

**E-1. The determined 1.0 shape record.** The assembled output of :12:7 — the topology model, sub-lattice determination, addressing/discovery determination, registry architecture disposition, collaboration boundary, mesh/federation disposition, and the per-capability in/deferred/unnecessary table. This is the architecture F:13 certifies; nothing in it may be undetermined.

**E-2. The dispositioned contradiction and assumption registers.** Annex C and Annex A as accepted, with :12:7's dispositions applied — so F:13 does not re-litigate or silently inherit unresolved tensions.

**E-3. The terminology disambiguation table** (Annex D, as ratified) — binding on F:13 records.

**E-4. The reviewed-and-classified IA estate.** Each IA contract with its F:12-disposition (complete / complete-modulo-deferred-items / deferred) — so F:13's conformance work knows exactly which contracts are certifiable surfaces and which carry recorded deferrals.

**E-5. The F:13 backlog** (recommendation-grade, from D-6 §3, to be confirmed by :12:7): whole-register conformance estate; integration and hardening of the realised estate including provider-equivalence continuation; certification of any SP-4-conformant observability surface if :12:5 determines one should exist; digest-depth assurance scoping (FL-C-1 / POST-1.0 routing); M-9 acceptance-model proposal; CP-F assembly against the certified corpus.

**E-6. The conformance-debt inventory** surfaced by the estate review, for F:13 remediation scoping: RegistryHub R4 abyss silent version fabrication and R5 envelope regime non-conformance (ADR-0153); classified-rendering adoption (ADR-0152 D-B); Canonical Contract Register production; CRI-LT-1 empirical validation; ADR-MESH-01 (registry mesh participation — still unauthored); lease/advertisement/placement runtime mechanics under the distributed seam ("reserved, not missing"); exchange-mode ratification (F11-OQ2 — unowned at venue level).

**E-7. Binding procedural obligations:** the restart chain (RC-11-1..RC-11-3) wherever Store semantics change; CR-8 governance for any schema-level retirement-marker standardisation (AD-11-3-R2 lineage); SP-4 non-assessment pattern for any populated record surface.

**E-8. Explicitly *not* inherited:** any determination F:12 did not make; any pause lift; any Register mutation; any milestone achievement. F:13 certifies the estate as left; it does not complete it.

---

## 10. Open Questions (requiring Authority determination)

| # | Question | Where it lands |
|---|---|---|
| OQ-1 | Is "sub-lattice" a Lattice 1.0 capability at all — and if yes, which reading (runtime boundary / ownership domain / locality partition) applies, per relationship class? | :12:2 |
| OQ-2 | Does the ADR-0152 D-F addressing-scope model suffice as the *whole* of the ratified sub-lattice concept, or is a new structural construct originated (requiring a ratified responsibility table under ADR-0140)? | :12:2 |
| OQ-3 | Which canonical addressing posture: ownership always / optionally / never in the address — and what maximum stable address depth is committed (W-1 migration-exposure trade)? | :12:3 |
| OQ-4 | Who issues identity — resolution of the ADR-0142 D-4 reservation vs PSU-004's "every lattice shall possess a globally unique Lattice Identifier," including whether family-scoped namespaces (chorais://, lattice://) are identity-issuance acts | :12:3 + :12:4 |
| OQ-5 | Which family owns which registry taxonomy — the PSU-006 (all four in Lattice) vs RA-02 (Perspectives/Lenses → Chorais) contradiction; adopted knowing RA-02's inventory "was not located in any repository artefact" | :12:4 + :12:5 |
| OQ-6 | Is the IA-09 mesh-authority principle ("Authority belongs to the Fabric… The Mesh remains authoritative") deferred, reinterpreted degenerately (mesh = the single node, authority remaining record-authoritative per IA-01), or grounds for a posture lift? | :12:6 |
| OQ-7 | Is the AD-12-OPEN-3 hypothesis accepted as the F:12 architecture-shaping principle? | :12:1 (first review question) |
| OQ-8 | Are exchange modes ratifiable within F:12 (closing F11-OQ2), or does the boundary-without-mechanism posture hold through 1.0? | :12:4 + :12:6 |
| OQ-9 | What is the F12-C terminal state: materialise, skip-with-record, or no dangling reference? | :12:7 |
| OQ-10 | Is the Stimulus Surface (PSU-008.19) in the 1.0 shape — and if so, where does it live given the surface/home dangling requirement? | :12:7 |
| OQ-11 | Does Chorais participate in the collaboration-boundary review, and with what authority (U-4)? | Authority decision preceding :12:5 |
| OQ-12 | Are the two trust vocabularies (ADR-0134 / ADR-0157) unified, aligned, or formally kept separate — and does the trust estate's thinness (all sources defer it) cap what 1.0 can claim about trust? | :12:6 |
| OQ-13 | Is discovery of *spaces* (beyond the single estate) a 1.0 capability at all, given the single-node refusal posture — or is cross-space discovery recorded as deferred with the boundary named? | :12:3 + :12:6 |

---

## Annex A — Working-Assumption Dispositions

Each of the Authority's nine working assumptions was reviewed, challenged, and dispositioned on evidence. None is treated as established.

| # | Assumption | Disposition | Evidence |
|---|---|---|---|
| A-1 | Topology is the root architectural concern | **RETAIN as sequencing; REJECT as sole root.** Topology is first in dependency order, but the corpus holds that authority boundaries — not topological shape — are the primary architectural fact ("Authority boundaries are the only architectural topology," ADR-0155; "Fabric routes. Fabric does not decide," ADR-0142). The charter therefore determines topology *and* authority together (§2 refinement 1) and sequences topology first only because its vocabulary is needed by everything downstream. | ADR-0155; ADR-0142; IA-01 vs IA-09 contradiction |
| A-2 | Addressing derives from topology | **PARTIALLY RETAIN — locator layer only.** Identity must not derive from topology ("Ownership never enters identity," ADR-0151 D-2; PSU-002 opaque locally-generatable identity; PSU-007.10 location-transparency). Fabric scope participates at the locator layer only (ADR-0152 D-F). | ADR-0151/0152; PSU-002/007; RIA-05 tension |
| A-3 | Discovery derives from addressing | **RETAIN, with visibility first.** Discovery expressions are the L4 layer; "visibility precedes discoverability" (ADR-0156). Also disambiguated: candidate-set discovery (source F:9) vs space/node discovery are different mechanisms. | ADR-0156; IA-02/03/04; source F:9 |
| A-4 | Federation derives from discovery | **REJECT as definition; RETAIN as sequencing.** Federation is defined by authority-boundary crossing (ADR-0155), not by discovery; discovery of the beyond-estate is the operational prerequisite (D-6 Q8). | ADR-0155; D-6 Q8 |
| A-5 | Mesh derives from federation | **REJECT for intra-fabric mesh; RETAIN for cross-lattice mesh.** ADR-0142/0143 define a complete single-fabric mesh requiring no federation. | ADR-0142/0143; D-6 Q9 |
| A-6 | Mesh concerns reducible to sub-lattice concerns lifted across trust boundaries | **UNPROVEN — first review question, not premise.** The estate is consistent with the reduction but nothing demonstrates it (U-1). | AD-12-OPEN-3; U-1; IA-09-O4/O5 |
| A-7 | Registry architecture is downstream of topology | **RETAIN with correction: alignment, not derivation.** Registry architecture is already ratified (ADR-0151..0159) and implemented (Register Revision 14, RegistryHub); topology aligns to it where they conflict. | ADR-0151..0159; registryhub-topology analysis |
| A-8 | Collaboration boundaries are more fundamental than federation | **RETAIN.** Stewardship map, peer-fabric doctrine, "governed before it is connected." | ADR-0135/0142; source F:11.12; service-nomenclature |
| A-9 | Chorais and Lattice remain separate knowledge systems | **RETAIN — but upgraded from default to determination.** Today the separation is default, not determined (U-4/GA-7); :12:5 determines it affirmatively. | ADR-0142; mandate §5; source F:10.1 |

---

## Annex B — Estate Evidence Map (summary)

Full per-document analysis was performed in the charter-drafting evidence review; the operative conclusions:

**B-1. ADR corpus (24 records reviewed; conclusions evaluated, not assumed).**
- *Reinforce F:12 scope:* ADR-0142 (deliberately reserved topology selection — F:12 is the designed consumer, not a re-opener), ADR-0129 (single-node degenerate case as anchor; degrade-or-suspend), ADR-0133 (visibility as the ratified separation mechanism; three-instance composition), ADR-0155 (authority boundaries as the only topology), ADR-0159 D-2 (family ≠ sub-lattice negative determination), ADR-0141 (records never confer authority).
- *Conflict / tension with F:12 assumptions:* the two trust vocabularies (0134 vs 0157); three membership models (0143 node / 0155 authority-domain / 0158 family) sharing vocabulary with different referents; two topological vocabularies (0142 fabric-instance vs 0155 authority-boundary); location-semantics grade split (0142 D-4 vs 0152 L3); identity doctrine vs live RegistryHub rendering (0151 vs implementation, resolved doctrinally by 0152 D-B, remediation = F:13).
- *Create additional review obligations:* exchange modes unratified (F11-OQ2, preserved by ADR-0140 AD-06 — boundary discipline without mechanism vocabulary); ADR-0129 must be read as a pair with ADR-0143 (advertisement+availability conjunction); "lattice separation" (ADR-0136) is a ratified *motivation* for sub-lattices that confers no structure.
- *Imply F:13 work:* ADR-0144 placement mechanics; ADR-0136 lifecycle/tiering mechanics; distributed ADR-0131 observation workloads; RegistryHub conformance remediation; lease/advertisement runtime.
- *Mature first-class review subjects (verbatim-citable):* Discovery Partition identity + degrade-or-suspend (0129); XB-1..XB-6 (0130); visibility three-instance composition + most-restrictive resolution (0133); Trust Posture Record + Not-Transitive (0134); bridge four-leg posture graph + eight negations (0135); fabric identity model + "Fabric routes. Fabric does not decide." (0142); membership four-concept model (0143); four-layer addressability + D-F fabric-scope sub-lattice addressing (0152); RG-1..RG-5 (0153); FED-4 test (0155); six-element provenance chain (0157); family sub-lattice negative determination (0159).
- *Weakest record:* ADR-0131 (thinnest in either strand; not load-bearing for this charter).

**B-2. Shared-understanding estate (13 documents).** Chorais-ecosystem-native numbered interview series F:1..F:12 + stewardship nomenclature. Aligns with Lattice: knowledge-ontology (vocabulary substrate), engram-model, understanding-model, synaptic-model (stewardship split already decided — confirm, don't re-open), operational-model (orthogonal; constrains addressing via archive/rehydrate identity stability). Requires F:12 topology decisions: knowledge-foundations F:2.2 ("independently governed body of knowledge") vs collection-model F:8.5 ("governance-aware views") — the sharpest contradiction; distributed-fabric-model (topology-agnosticism, mesh membership); knowledge-exchange-model (three boundary models — Model 3 inter-mesh federation and Bridge Lattices almost certainly deferred for 1.0). Requires addressing decisions: six documents assert global/independent addressability, **none supplies a scheme** — the strongest evidence that addressing is the most underdetermined axis. Requires registry decisions: F8-D9 ("Collection Discovery is primarily a Registry concern"), F10-OQ1 (RegistryHub: Chorais capability vs shared ecosystem fabric — raised by three documents independently), F9-OQ1. Requires collaboration-boundary decisions: F:7-D1 (governance as shared ecosystem capability — tentatively accepted), stewardship map (the estate's boundary reference), F:9.7 Discovery→Understanding input contract (already drafted). Explicitly outside 1.0 scope (record, don't re-derive): inter-mesh federation and Bridge Lattice deployment; cross-organisational exchange machinery; Chord as canonical declaration language; RegistryHub-as-shared-fabric evolution; distributed governance integration; multi-lattice organisational topologies.

**B-3. IA estate (9 contracts; all "Implementation Architecture Candidate," none ratified).** F:12 dependency classification: **BLOCKED-ON-F:12** — IA-09 (its fabric/mesh/authority/federation premises *are* the topology determination; formally open O4/O5/O10/O11). **PARTIALLY-BLOCKED** — IA-01 (placement/sharding model vs topology boundary; excludes cross-lattice persistence and consensus), IA-02 (locator taxonomy presupposes remote-lattice/mesh categories; locator schemas IA-09-owned), IA-03 (node/sub-node/RegistryHub hierarchy; lattice-qualified reference examples; O4/O5 routed to IA-09), IA-07 (cross-node evolution unresolved O5), IA-08 (cross-node maturity evaluation unresolved O4). **INDEPENDENT** — IA-05 (execution model), IA-06 (explicitly Lattice-scoped; FC1 future convergence). Critical finding: **the estate implicitly assumes registry federation and mesh participation — affirmatively — inside one logical fabric, while explicitly de-scoping cross-lattice semantics**; and the authority-locus contradiction (IA-01 record-authoritative vs IA-09 mesh-authoritative) is unreconciled anywhere. No IA contract asserts single-node posture except as one equivalent case.

**B-4. PSU estate (7 decisions + 4 November analyses + 1 closed analysis).** Maturity: settled *inside its self-declared boundary* (single Core, single instance — PSU-002/004/005/006/007/008; PSU-002 and PSU-006 hardened by ACA-10 reconciliation), uniformly immature at exactly the edges F:12 exists to determine — federation, mesh, cross-family identity, trust (all explicitly fenced: ED-29/ED-30, F10-OQ1/FC8, F11-FC12). The November analyses form a coherent emerging topology model: **topology nodes are ownership domains, runtime boundaries and registry categories; locality and implementation are invisible in topology; a locator-only federation joins sovereign registry families; "what is federated is exactly 'where', what is local is exactly 'meaning and authority'" (RA-06); topology presents nesting and confers nothing.** Adoptable as review starting points: the node test; sub-lattice conditions C-1/C-2/C-3; the RA-06 boundary sentence; the identifier/locator/discovery-expression trichotomy with wildcard=discovery rule (RIA-07); layered resolution responsibility (RIA-08); the two-plane fail-closed/degradation doctrine (settled — do not re-litigate). Must remain open: everything in §10. Known evidence gap: the family-ownership inventory has the weakest trail in the estate (an unrecorded act statement) — flag, don't adopt silently. Trust is the thinnest raw material: the entire PSU estate defers it.

---

## Annex C — Contradiction Register (to be dispositioned by :12:7)

| # | Contradiction | Parties | Disposition route |
|---|---|---|---|
| C-1 | Sub-lattice has no ratified first-class structural construct; only adopted model is an addressing scope | ADR-0159 D-2 / ADR-0152 D-F / mandate vs ADR-0135, ADR-0136 | :12:2 (OQ-1/OQ-2) |
| C-2 | Collections: independently governed bodies vs governance-aware views | source F:2.2 vs source F:8.5 | :12:2 |
| C-3 | Authority locus: record-authoritative vs mesh-authoritative | IA-01 §1.1 vs IA-09 §1.4 (vs constitution) | :12:6 (OQ-6) |
| C-4 | Registry taxonomy ownership: all four classes in Lattice vs Perspectives/Lenses owned by Chorais | PSU-006 vs RA-02 | :12:4 + :12:5 (OQ-5) |
| C-5 | Contract Registry ownership: Core-owned vs family-owned | PSU-001 vs RA-02 / nested-lattice W-6 | :12:4 |
| C-6 | Identity posture: opaque location-independent vs ownership-in-address | PSU-002/PSU-007.10 vs RIA-05 | :12:3 (OQ-3) |
| C-7 | Identity issuance: reserved vs required | ADR-0142 D-4 vs PSU-004 | :12:3 (OQ-4) |
| C-8 | Weak references to candidate sets vs one-canonical-entry-per-meaning | PSU-007.2 vs Registry-Owns-Meaning lineage | :12:3 |
| C-9 | Flattened-mirror assumption vs fenced RegistryHub posture | prior planning material vs RA-01/RA-03 | :12:4 (formally retire) |
| C-10 | Two trust vocabularies | ADR-0134 vs ADR-0157 | :12:6 (OQ-12) |
| C-11 | Two topological vocabularies | ADR-0142 vs ADR-0155 | :12:1 |
| C-12 | Lossy stimulus delivery vs evidence-derived maturity transitions | IA-06 §9 vs IA-08 evidence contract | :12:7 (OQ-10 adjacent) |
| C-13 | "F:12" tranche/corpus numbering collision; "discovery"/"topology"/"membership"/"family" homonyms | this charter vs corpus | Annex D; :12:1 first deliverable |

---

## Annex D — Terminology Disambiguation (first deliverable of :12:1, binding thereafter)

| Term | Sense 1 | Sense 2 | Discipline |
|---|---|---|---|
| topology | deployment/topology-agnosticism (source F:10.10) | architectural topology = authority boundaries (ADR-0155) | :12:1 fixes which sense governs each theme |
| discovery | candidate-set construction within a fabric (source F:9; ADR-0126/0156) | space/node discovery — finding meshes, nodes, lattices (F10-OQ2; F:12 themes) | never conflated; "space discovery" used for sense 2 |
| membership | node membership in a fabric instance (ADR-0143) | authority-domain participation (ADR-0155) / family membership (ADR-0158) | scope-qualified in every use |
| family | Family (Governance) — declared governance grouping (ADR-0158) | Family (Taxonomy) — classification holdings | disjoint per ADR-0158; construct named explicitly |
| F:12 | ECOS-F:12 (tranche) | operational model (source corpus F:12) | this charter's convention; binding on F:13 records |
| location | fabric identity-and-location construct (ADR-0142 D-4) | locator-layer operational context, non-semantic (ADR-0152 L3) | grade named per use |

---

## Closing posture

This draft: defines no doctrine, approves no architecture (federation, topology, sub-lattices, mesh, registry families all remain review subjects), lifts no pause, mutates no Register, commissions no implementation, and claims no F:12 authority beyond producing this review-ready draft. Lattice `56e0536` clean; Register Revision 14; thirteen standing pauses UNLIFTED. The draft is submitted for Authority discussion and amendment; it becomes the tranche charter only upon Authority acceptance.

*End of ECOS-F-12-CHARTER-DRAFT-01 — review-ready draft; not an approved charter.*
