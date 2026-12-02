# ECOS-F:12 — Session Log

> Tranche: ECOS-F:12 — Topology and Knowledge-System Architecture.
> Programme: ECOS (ECOS-ecosystem-expansion). Authority: Programme
> Authority — opening acts **AUTHORITY-ECOS-F-12-OPENING-01** (Tranche
> Opening Act; EFFECTUAL UPON ISSUE) and
> **AUTHORITY-ECOS-F-12-ANALYSIS-COMMISSION-01** (Discovery Commission;
> EFFECTUAL UPON ISSUE), received 2026-12-01. Opened 2026-12-01. This log
> is append-only during the tranche.
> **Charter-of-record note:** charter provenance is TIER-3 (no successor
> charter was left by ECOS-F:11 — lifecycle gap); this opening record
> serves as the charter-of-record for ECOS-F:12.

---

## 1. Tranche Identity & DECOR Anchor

| Field | Value |
|---|---|
| Tranche | ECOS-F:12 |
| Formal name | Topology and Knowledge-System Architecture (documentary formal title governs — act header) |
| Naming note | None required — the opening act names ECOS-F:12 "Topology and Knowledge-System Architecture"; the records directory `Tranche-12-Topology-and-Knowledge-System-Architecture/` follows the Tranche-N-<Name> precedent. Relationship to the standing mandate frame: AUTHORITY-ECOS-F-12-MANDATE-REVISION-01 records F:12 as the Foundational Completion Review Domain (reclassified from "Deferred / Pause-Lifted Capabilities"); the opening act establishes this tranche as the architectural review domain within which the mandate revision's concerns — together with the act §4 review themes — are reviewed. PROGRAMME-COMPLETION-PATH-01 §1/§3 pause-gating mechanics remain in force for capability materialisation; this opening exercises the review-domain pathway only (no pause lift — AD-12-OPEN-4). |
| Parent branch / sequence | ECOS-F — accepted sequence F:7 → F:8 → F:9 → F:10 → F:11 → **F:12** → F:13 → CP-F (PATH-01 §1; F:12 previously conditional, pause-gated — now OPENED as a review tranche by AUTHORITY-ECOS-F-12-OPENING-01) |
| Programme | ECOS (ECOS-ecosystem-expansion) — programme state OPEN · INTER-TRANCHE → **OPEN · ACTIVE-TRANCHE** |
| Tranche status posture | OPEN · REVIEW IN PROGRESS (act AD-12-OPEN-2) |
| Tech lead | figurativelycthulhu |
| Executor | Fugue agent (Zed) — analysis executor named by AD-12-A-2 |
| Mode | ECOS FM-M2/FM-M3 execution |
| Location (programme records) | `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-12-Topology-and-Knowledge-System-Architecture/` |
| Results location | `tests/results/ECOS/ECOS-F/Tranche-12-Topology-and-Knowledge-System-Architecture/` |
| Purpose | Determine what architectural capabilities must exist before Lattice may reasonably be considered a complete 1.0 knowledge platform (act §3). F:12 is not initially an implementation tranche; it begins as an architectural review tranche (act §3). First substantive work: the deferred-concern and future-scope analysis estate D-1..D-6 commissioned by AUTHORITY-ECOS-F-12-ANALYSIS-COMMISSION-01 (AD-12-A-1) — the review F:12 was opened to perform. |
| DECOR anchor | **DECOR-ECOS.F-12** (ECOS-F:12 Tranche Activation), following the DECOR-ECOS.* convention; DECOR at `DECOR.md` (this directory); staged copy at `.fugue/state/ecos/tranche-decor.md` |
| Charter provenance | **TIER-3** — AUTHORITY-ECOS-F-12-OPENING-01 is the mandate; this opening record is the charter-of-record. **Lifecycle gap note:** ECOS-F:11 closed without leaving a successor tranche charter (no SUCCESSOR_TRANCHE_CHARTER.md in the Tranche-11 records directory — verified by directory listing 2026-12-01); the TIER-3 path applies (same precedent as the ECOS-F:9, ECOS-F:10 and ECOS-F:11 openings). Documentary substitutes consumed as planning evidence: AUTHORITY-ECOS-F-12-MANDATE-REVISION-01 (Foundational Completion Review Domain; F12-A/F12-B/F12-C groups; risks L2-R-1..L2-R-4; Mesh Capability ≠ Distributed Execution; explicit no-pause-lift condition); PROGRAMME-COMPLETION-PATH-01 §1 (F:12 position), §2 (classification; mandatory F:11 → F:13 ordering) and §3 (pause-gating mechanics; three CP-F terminal states) + 2026-11-30 supersession note (pause-gating mechanics remain in force); F12-RFC-REG-01 (Federated Registry Architecture — IDENTIFIED · DEFERRED · NON-BLOCKING, F:12-routed); ECOS-F:11 estate (DECOR routed items, prior-tranche deferred concerns, ISR lineage). |
| Lineage | Predecessor ECOS-F:11 — CLOSED 2026-12-01 (CLOSED · COMPLETE · ARCHIVE READY · M-11 ACHIEVED; six work units ECOS-F:11:1..:11:6 COMPLETE · ACCEPTED; thirteen pauses UNLIFTED); closure evidence: `ECOS-F/Tranche-11-Advanced-Repository-Capabilities/AUTHORITY-ECOS-F-11-CLOSURE-REVIEW-01.md` §Final Determination (AD-CLOSE-6..AD-CLOSE-8); M-11 evidence: `AUTHORITY-ECOS-F-11-M11-REVIEW-01.md` (AD-M11-3/AD-M11-8); inter-tranche reference `.fugue/state/ecos/prior-tranche.md` |
| Successor batches | ECOS-F:13 (integration, hardening & certification — NOT OPENED; mandatory F:11 → F:13 ordering per PATH-01 §2; "repository-operations authority posture must exist before whole-register conformance"); CP-F (PATH-01 §3: F:12 must be materialised or formally dispositioned — never dangling) |

## 2. Governance Rulings (recorded at activation, binding)

No new ruling ID is minted by activation. Binding at activation — carried
rulings, reservations and act constraints:

- **R-1..R-7 (carried)**: prior ECOS-F programme rulings remain in force
  (POST-7-RESTART closure review §3 lineage). **Register Revision 14
  governs** (RC-1 CLOSED lineage).
- **F:12 mandate revision governs the review-domain frame**:
  AUTHORITY-ECOS-F-12-MANDATE-REVISION-01 (GOVERNING UPON ADOPTION) —
  F:12 as Foundational Completion Review Domain; Identity, Snapshot
  Runtime, Sub-Lattice Realisation, Concurrency Architecture, Sharding
  and B-13 as review-domain concerns; Mesh Capability remains distinct
  from Distributed Execution (L2-R-1..L2-R-4). F12-A/F12-B/F12-C are
  review inputs, not approved scope. Explicit act condition preserved:
  "This does not lift any standing pause and does not open F:12" — the
  opening itself was performed separately by AUTHORITY-ECOS-F-12-OPENING-01.
- **AD-12-OPEN-3 is a hypothesis, not doctrine**: "Mesh semantics should
  first be explainable within a single Lattice before they are projected
  across a mesh" — review hypothesis only, NOT adopted doctrine.
- **AD-12-OPEN-4 restrictions bind**: opening does not approve
  federation, topology, sub-lattices, mesh execution, registry families
  or registry federation — all remain review subjects.
- **Chartering ordering binds (SD-12-A-2)**: no tranche charter shall be
  drafted before completion of the commissioned analysis estate and its
  Authority review (SD-12-A-1). The user's stated rationale — keep F:12's
  scope decided only after the review F:12 was opened to perform — is
  recorded as the ordering rationale.
- **PATH-01 pause-gating mechanics remain in force** (PATH-01 §1/§3 +
  supersession note): capability materialisation requires recorded pause
  lifts; the three CP-F terminal states (materialise / skip-with-record /
  no dangling posture) remain the disposition frame.
- **ISR estate precedent-only**: AUTHORITY-ECOS-F-10-ISR-01 +
  ISR-REVIEW-01 consumed as the standing programme-guidance baseline
  (repository truth first; fail closed by default; verification before
  certification; Implemented ≠ Validated; SP-3/SP-4 precedent patterns;
  AD-ISR-2 standing effectiveness). No F:10 determination modified.
- **F:13 prerequisite carried**: F:11 → F:13 mandatory ordering (PATH-01
  §2); F:12's scope determination must respect this boundary.
- **CP4 floor carried**: CP4-C1..CP4-C8 preserved; no new certification
  family; CP-5 DOES NOT EXIST (F:9/:10/:11 lineage).
- **Restart obligation inherited (RC-11-1..RC-11-3)**: every
  Store-semantics change introduced by F:12 activity requires mandatory
  restart-chain re-execution with recorded discharge (M11-11 binding).
  Never assumed.
- **Act constraints bind as act constraints, not new rulings**: opening
  act §6 (AD-12-OPEN-4) and analysis commission §7 (no doctrine, no
  architecture approval, no implementation, no final charter drafting).

## 3. Entry Preconditions Disposition

Five-state taxonomy; observed 2026-12-01. No non-MET items existed; A3
decisions: none required.

| # | Precondition | State | Evidence (locator) |
|---|---|---|---|
| EP-1 | Predecessor tranche closed COMPLETE/ACCEPTED | **MET** | `ECOS-F/Tranche-11-Advanced-Repository-Capabilities/AUTHORITY-ECOS-F-11-CLOSURE-REVIEW-01.md` §Final Determination (ECOS-F:11 CLOSED · ARCHIVE READY · M-11 ACHIEVED; AD-CLOSE-6..AD-CLOSE-8); `.fugue/state/ecos/prior-tranche.md` §Closure Posture |
| EP-2 | Mandate, scope and non-goals available (TIER-3 substitute for charter) | **MET** | AUTHORITY-ECOS-F-12-OPENING-01 §2 (AD-12-OPEN-1/AD-12-OPEN-2), §3 (Tranche Purpose), §4 (Review Themes), §5 (AD-12-OPEN-3 hypothesis), §6 (AD-12-OPEN-4 restrictions), §7 (SD-12-OPEN-1); AUTHORITY-ECOS-F-12-ANALYSIS-COMMISSION-01 §1..§8 (first substantive work unit). Documentary substitutes consumed as planning evidence (MANDATE-REVISION-01; PATH-01 §1/§2/§3 + supersession note; F12-RFC-REG-01; ECOS-F:11 estate) |
| EP-3 | Opening authority acts issued and filed | **MET** | Both acts EFFECTUAL UPON ISSUE; filed verbatim this session at this directory (`AUTHORITY-ECOS-F-12-OPENING-01.md`, `AUTHORITY-ECOS-F-12-ANALYSIS-COMMISSION-01.md`); session-log header records receipt, bodies unmodified |
| EP-4 | Programme state domain clean for activation | **MET** | `.fugue/state/ecos/` contained no `active-tranche.md` prior to this session (retired at ECOS-F:11 closure; preserved verbatim at `ECOS-F/state/active-tranche-ECOS-F-11-closed.md`) and no `programme-dormancy.md` (verified 2026-12-01); `.fugue/programmes/INDEX.md` refresh-124 records ECOS OPEN · INTER-TRANCHE |
| EP-5 | Single-active-tranche rule satisfiable; planning baseline available | **MET** | No active tranche existed at activation (EP-4 evidence); planning baseline reconstructed from the two acts, MANDATE-REVISION-01, PATH-01 §1/§2/§3 + supersession note, F12-RFC-REG-01, and the ECOS-F:11 closure records |

**Documented startup-state substitution.** `.fugue/state/startup-report.md`
does **not** exist (verified 2026-12-01). Per the documented-substitution
precedent (ECOS-CORE opening; ECOS-F:8 opening §3; ECOS-F:9 opening §3;
ECOS-F:10 opening §3; ECOS-F:11 opening §3), current state was
reconstructed from `.fugue/state/ecos/tranche-map.md` (:11-closure
addendum + successor posture), `.fugue/state/ecos/prior-tranche.md`,
`.fugue/programmes/INDEX.md` (refresh 124, 2026-12-01), and the ECOS-F:11
closure records. The startup-agreement confidence signal is **not
claimed**. Substitution recorded here and in `tranche-open-report.md`.

## 4. Initial Scope & Non-Goals

**Scope at activation (mandated).** The opening act (AD-12-OPEN-1) opens
ECOS-F:12 and establishes an architectural review domain (act §3: purpose
is to determine what architectural capabilities must exist before Lattice
may reasonably be considered a complete 1.0 knowledge platform; F:12 is
not initially an implementation tranche). Fourteen review themes (act §4):
Topology; Knowledge-System Separation; Sub-Lattices; Addressing;
Discovery; Registry Architecture; Registry Families; Taxonomy Governance;
Federation; Mesh Participation; Cross-Estate Relationships; Authority
Boundaries; Knowledge-System Collaboration; Lattice ↔ Chorais Alignment.
The working hypothesis AD-12-OPEN-3 is recorded — review hypothesis only,
NOT adopted doctrine.

**First substantive work unit (ECOS-F:12:A, authorised by
AUTHORITY-ECOS-F-12-ANALYSIS-COMMISSION-01 AD-12-A-1).** The Authority
commissions Zed (AD-12-A-2) to assemble a complete review of all deferred,
routed, paused, candidate and future-facing concerns relevant to Lattice
1.0 completeness (commission §3): (A) deferred concerns — F12-RFC-REG-01,
DP-1, DP-V-4 and successors/descendants; (B) routed concerns from F:10,
F:11, pause reviews, authority reviews, validation findings, certification
findings; (C) future capability areas — fifteen named areas (Topology;
Sub-Lattices; Addressing; Discovery; Registry Architecture; Registry
Families; Taxonomy Architecture; Federation; Mesh Capability;
Cross-Lattice Communication; Cross-Lattice Governance; Authority
Delegation; Knowledge-System Discovery; Knowledge-System Collaboration;
Lattice ↔ Chorais Alignment); (D) structural gaps for a credible Lattice
1.0. Deliverables: D-1 deferred-concern catalogue; D-2 routed-concern
catalogue; D-3 future capability map; D-4 Lattice 1.0 gap analysis;
D-5 F:12-vs-F:13 boundary analysis; D-6 chartering recommendation.
Mandatory questions (commission §5) include the F:12-vs-F:13 boundary and
the dependency chain (discovery → federation → mesh participation; mesh
reduction to sub-lattice concerns). Required output (commission §6):
recommended F:12 charter, recommended F:13 backlog, recommended deferrals,
recommended future reviews. Work-unit convention (FM-M2): the commission
itself is the commissioned work unit — ECOS-F:12 has no separately
numbered :12:0 opening unit.

**Non-goals** (act §6 AD-12-OPEN-4, commission §7; binding): opening does
not approve federation, topology, sub-lattices, mesh execution, registry
families or registry federation; the analysis shall not define doctrine,
shall not approve architecture, shall not implement capability, shall not
draft the final tranche charter. Additionally carried: no standing-pause
lift (thirteen pauses UNLIFTED; routing ≠ lift); no F:12 capability
materialisation (PATH-01 §3 pause-gating mechanics remain in force); no
modification of the certified Store contract outside CR-8; no
modification of the ECOS-F:10/F:11 realised estates; no lattice writes
(review activity is documentation-only); D-CON-1 (CR-5 provenance
monotonicity; CR-8 versioned contract change only); Register Revision 14
unchanged; no register mutation (RM-12).

## 5. Opening Record

**A1 — standing-pause lift(s): none required.** No standing pause names
ECOS-F:12 or tranche-opening (`ECOS-F/state/ecos/programme-decor.md`
§Constraints P-CON-01 canonical thirteen; F:11 closure RF-CLOSE-10). The
opening act lifts no pause; AD-12-OPEN-4 restricts the tranche from
approving the very capability areas some pauses gate (federation,
topology, sub-lattices, mesh execution, registry families, registry
federation). Pause-gated F:11-routed concerns (OP-7 concurrency — IA-01;
OP-8/OP-9 snapshot/preservation — ADR-0137; OP-11 sharding — TA-01 D-7;
OP-10 replication — Fabric-era posture) enter F:12 as review subjects
only — routing ≠ lift. All thirteen pauses carried forward UNLIFTED.

**A2 — opening authorisation (verbatim, act AD-12-OPEN-1 + AD-12-OPEN-2
+ Final Determination):**

> "The Authority opens:
>
> ECOS-F:12
>
> Topology and Knowledge-System Architecture."

> "Status becomes:
>
> ECOS-F:12
>
> OPEN
>
> REVIEW IN PROGRESS."

> "The Authority opens:
>
> ECOS-F:12
>
> Topology and Knowledge-System Architecture.
>
>
> and establishes an architectural review domain for future Lattice
> evolution.
>
> AUTHORITY-ECOS-F-12-OPENING-01 ISSUED."

Header fields (verbatim): Authority: Programme Authority;
Classification: Tranche Opening; Effect: EFFECTUAL UPON ISSUE.

The commissioned first work unit is separately authorised (verbatim,
commission AD-12-A-1 + Final Determination):

> "The Authority commissions a complete review of all deferred, routed,
> paused, candidate and future-facing concerns relevant to:
>
> Lattice 1.0 completeness."

> "The Authority commissions a complete architectural discovery and
> deferred-concern analysis to establish the true scope of F:12, identify
> the boundary with F:13, and support future charter creation.
>
> The resulting analysis shall be the first substantive work of F:12.
>
> AUTHORITY-ECOS-F-12-ANALYSIS-COMMISSION-01 ISSUED."

**A3 — precondition decisions: none required.** All entry preconditions
observed MET with documentary evidence (§3); the Phase-2.5 queue was
empty.

---

## 6. Work-Unit Execution — ECOS-F:12:A Analysis (2026-12-01)

Executed under **AUTHORITY-ECOS-F-12-ANALYSIS-COMMISSION-01** (AD-12-A-1).
The analysis commission is the commissioned work unit (FM-M2 — no
separately numbered :12:0 opening unit); executor Zed per AD-12-A-2.
Commission §7 restrictions observed: no doctrine defined, no architecture
approved, no capability implemented, no final charter drafted. The F:12
charter was NOT drafted — SD-12-A-1 (review analysis with Authority) and
SD-12-A-2 (charter only after that review) are recorded as the binding
successor direction; D-6 is recommendation-grade only.

Deliverables filed (commission §4), all in this records directory:

| D | Deliverable | Content digest |
|---|---|---|
| D-1 | `ECOS-F-12-A-d1-deferred-concern-catalogue.md` | Deferred concerns DC-1..DC-12 with status/disposition/routing lineage: F12-RFC-REG-01 (anchor; AD-11-3-R7 → AD-M11-7 → AD-CLOSE-1 → SD-CLOSE-2 chain quoted), DP-1/DP-V-4 (`ecos/platform` registration — separable Register decision), FL-C-1 digest-depth (FCQR-9-01 lineage), FL-11-1 SP-4 obligation, FL-11-2/FL-11-3, RC-11-1..3 restart obligation, SIF/risks lineage; settled items NOT re-opened |
| D-2 | `ECOS-F-12-A-d2-routed-concern-catalogue.md` | Routed estate by source: mandate revision (F12-A/B/C groups, §5 non-scope, §6 Mesh ≠ Distributed Execution, L2-R-1..R-4); F:11 (OP-7..OP-11 identification-only, F12-RFC-REG-01, RC-11-1..3, FL-11-1, GE-13/RM-5/RM-6/RM-12/DEL-6 refusals); F:10 (HN-1..HN-3 identification-only with realised-surface refresh, FL-1..FL-5, ISR SRF lineage; VF-1..VF-4 confirmed routed to non-F:12 domains); thirteen standing pauses verified none names F:12; consolidated into four obligation classes |
| D-3 | `ECOS-F-12-A-d3-future-capability-map.md` | Fifteen commission §3.C areas mapped against F12-A/B/C + RFC areas + opening-act themes with prior-estate contact points; capability-spine / governance-spine / collaboration-spine dependency sketch (mermaid; hypothesis, not doctrine); partial answers to §5 dependency questions |
| D-4 | `ECOS-F-12-A-d4-lattice-1.0-gap-analysis.md` | Gap register GA-1..GA-9 by class (architectural/governance/capability/boundary) + unknowns U-1..U-4 (mesh-reduction unproven; F12-C 1.0-or-2.0; no 1.0 acceptance model exists; Chorais scope question); 1.0-materiality summary — GA-9 topology model highest |
| D-5 | `ECOS-F-12-A-d5-f12-vs-f13-boundary-analysis.md` | Boundary criterion determination vs conformance; PATH-01 §1 F:12/F:13 lines verified verbatim; §3 three terminal states (materialise / skip-with-record / no dangling); allocation table; non-scope list; boundary risks B-R-1..B-R-4 |
| D-6 | `ECOS-F-12-A-d6-chartering-recommendation.md` | All ten §5 mandatory questions answered (Q6..Q9 explicitly analysis-findings subject to Authority determination); recommended F:12 charter SHAPE (six work units :12:1..:12:6, restrictions, success criteria); recommended F:13 backlog (6 items); recommended deferrals; recommended future reviews — explicitly NOT the charter (SD-12-A-2) |

Execution posture: documentation-only — zero code files touched; lattice
untouched at `56e0536` clean; Register Revision 14; thirteen standing
pauses UNLIFTED (routing ≠ lift; no pause touched); no FCQR forwarding
required; no tranche charter drafted; AD-12-OPEN-3 recorded everywhere as
review hypothesis, never adopted doctrine. Locator spot-checks performed
before filing: F12-RFC-REG-01 record path, MANDATE-REVISION-01 §6 verbatim
range, PATH-01 §1 F:12/F:13 lines verbatim, HN-1..HN-3 (D-8 §6 + realised-
surface refresh D-7 §3), DP-1/DP-V-4 chain (:10:5 FL-5/RF-16 → :10:V-01
DP-V-4 → ISR RF-ISR-3 → F:11 RF-CLOSE-6).

Programme state after this work unit: ECOS-F:12 remains **OPEN · REVIEW IN
PROGRESS**; next eligible activity is Authority review of this analysis
estate (SD-12-A-1).

---

## 7. Work-Unit Execution — ECOS-F:12 Charter Draft (2026-12-01)

Executed under the **ECOS-F:12 Charter Draft Commission** (Authority
act; SD-12-A-2 discharge), received 2026-12-01. The commission's
governing inputs consume the analysis estate D-1..D-6; the commission's
issuance itself constitutes the Authority's review of that analysis
estate (SD-12-A-1 discharged by Authority act), clearing the chartering
ordering for a **draft** charter. Commission restrictions observed in
full: no doctrine defined; no architecture approved (topology,
federation, sub-lattices, mesh capability, registry families remain
review subjects); no pause lifted; no Register mutation; no
implementation commissioned; no lattice writes. The output is a
**review-ready DRAFT** — it is not an approved or ratified charter.

**Evidence base.** The four governing estates were reviewed as
commissioned (conclusions evaluated, not assumed authoritative):

- **ADR estate** (chorais `docs/adr/`: ADR-0129..0136, ADR-0140..0144,
  ADR-0151..0159): two coherent strands identified — the fabric strand
  (ADR-0129..0144, ECOS-F authority) and the registry strand
  (ADR-0151..0159, Tech Lead authority, live-code-anchored).
  ADR-0142 deliberately reserved topology selection — F:12 is the
  designed consumer of that reservation. ADR-0159 D-2 records that a
  registry family is not a sub-lattice (the only adopted sub-lattice
  model is ADR-0152 D-F addressing scope). Material routed to F:13:
  RegistryHub R4 abyss silent-version-fabrication, R5 envelope,
  classified rendering, CRI-LT-1, ADR-MESH-01 unauthored, F11-OQ2
  exchange modes unratified.
- **Shared-understanding estate** (13 documents — the numbered ECOS
  interview series F:1..F:12 plus stewardship nomenclature): sharpest
  contradiction found — F:2.2 "independently governed body of
  knowledge" vs F:8.5 "governance-aware views". Six documents assert
  global addressability and **none supplies a scheme** — addressing is
  the most underdetermined axis. Numbering collision noted: the corpus
  document `operational-model.md` is itself titled "F:12 — Operational
  Model" (source register F12-OQ/F12-FC), distinct from the tranche.
- **Implementation-architecture estate** (IA-01..IA-09): all nine
  contracts are "Candidate", none ratified. IA-09 is
  BLOCKED-ON-F:12; its mesh-authority posture ("The Mesh remains
  authoritative") vs IA-01's "Lattice is Record Authoritative" is an
  unreconciled authority-locus contradiction. The estate affirmatively
  assumes registry federation and mesh participation inside one
  logical fabric while de-scoping cross-lattice operation.
- **Platform-decision estate** (PSU-001..PSU-008 + four 2026-11
  analyses): mature inside its boundary, immature at exactly F:12's
  edges (federation, mesh, cross-family identity and trust all fenced
  via ED-29/ED-30, F10-OQ1/FC8, F11-FC12). Emerging topology model:
  nodes as ownership domains / runtime boundaries / registry
  categories; "what is federated is exactly 'where', what is local is
  exactly 'meaning and authority'" (RA-06). Weakest raw material:
  trust. Identified contradiction: RA-02 family-ownership inventory
  ("not located in any repository artefact") vs PSU-006 (all four
  registry classes in Lattice).

**Deliverable filed:** `ECOS-F-12-CHARTER-DRAFT-01.md` in this records
directory (~23 KB). Structure: document-control header (review-ready
DRAFT posture + restrictions + naming note) → §1 Executive Summary (why
F:12 exists; why F:11 was insufficient; why F:13 cannot absorb this
work — determination vs conformance) → §2 Architectural Thesis (refined
from the commission's draft thesis: F:12 determines the topology,
boundary, **authority** and discovery model of Lattice 1.0 — the
authority dimension added on ADR-0155/ADR-0142/IA-01-vs-IA-09 evidence;
no dangling architectural reference per PATH-01 §3) → §3 Scope (S-1..S-7)
→ §4 Explicit Non-Scope (NS-1..NS-9) → §5 Work Units (evidence-based
evaluation of the commission's recommended seven-unit structure: kept
seven units; kept Sub-Lattice separate from Addressing/Discovery —
rejecting the D-6 merge on ADR-0159 family≠sub-lattice evidence;
merged the F12-C terminal-state disposition into :12:7; reordered
Collaboration Boundary before Mesh/Federation) → §6 Dependencies
(spine + nine evidence-refined dependency determinations) → §7 Risks
(F12-CR-1..F12-CR-8, including premature-architecture-adoption, hidden
federation assumptions, topology lock-in, Chorais coupling, F:13
inheritance risk, pause-gated capability leakage) → §8 Success Criteria
(SC-1..SC-10) → §9 F:13 Entry Estate (E-1..E-8 including the
conformance-debt inventory) → §10 Open Questions (OQ-1..OQ-13 requiring
Authority determination) → Annex A (nine working-assumption
dispositions — each retained, amended or rejected on evidence) →
Annex B (estate evidence map) → Annex C (contradiction register
C-1..C-13) → Annex D (terminology disambiguation) → closing posture.

Execution posture: documentation-only — zero code files touched; lattice
untouched at `56e0536` clean; Register Revision 14; thirteen standing
pauses UNLIFTED; no Store-semantics change; no state transition. The
draft charter proposes determination *work units*, not determinations —
every work unit and every open question OQ-1..OQ-13 remains subject to
Authority review and amendment.

Programme state after this work unit: ECOS-F:12 remains **OPEN · REVIEW
IN PROGRESS**; next eligible activity is Authority review/amendment of
the charter draft, whose acceptance act would convert it into the
ratified ECOS-F:12 charter.

---

## 8. Work-Unit Execution — ECOS-F:12 Charter Draft 02 (Amendment
Package A-1..A-6) (2026-12-01)

Executed under the **Authority Review Amendment Package** for
ECOS-F-12-CHARTER-DRAFT-01 (Authority directive received 2026-12-01;
draft accepted in principle, six amendments directed, "no new scope
introduced"). The draft is NOT approved: this exercise produces the
final review draft intended to support charter ratification —
AUTHORITY-ECOS-F-12-CHARTER-01 is expressly not produced.

**Deliverable filed:** `ECOS-F-12-CHARTER-DRAFT-02.md` in this records
directory (Draft 01 retained unmodified; Draft 02 supersedes it).
Structure: document-control header (amendment basis + supersedes note)
→ **Amendment Disposition Log** (disposition table for A-1..A-6; the
A-3 evaluation; the A-4 evaluation; the recommended-final-shape summary)
→ the amended charter body (§1..§10 + Annexes A–D + closing posture).

**Amendment dispositions (all six dispositioned; none rejected):**

- **A-1 (contradiction-driven framing) — ACCEPTED, APPLIED.** §1 gains
  the "Reconciliation, not creation" paragraph (F:12 is primarily an
  architecture-reconciliation tranche; purpose is to reconcile,
  determine and disposition the contradictions, tensions, deferred
  concerns and unresolved assumptions remaining after F:11); §2 thesis
  gains the reconciliation clause; §3 introduction amended (the
  thirteen contradictions, D-1 deferred estate, D-2 routed obligations
  and IA/PSU topology assumptions are scope items in their own right);
  Annex C elevated to first-class tranche justification with a
  preamble. **No contradiction removed** — C-1..C-13 all retained.
- **A-2 (authority as core determination axis) — ACCEPTED, APPLIED.**
  §2 refinement 1 strengthened: authority is a first-class review
  subject alongside topology, boundary and discovery; a topology
  determination that does not also resolve the authority question is
  incomplete. The completeness test is built into :12:1's determination
  ownership (§5.2) and S-1 (§3).
- **A-3 (mesh/federation coupling review) — ACCEPTED FOR EVALUATION,
  RECOMMENDATION RECORDED.** Explicit evaluation added (front-matter
  disposition log + new §5.4): five separation-evidence points (independent
  definitional bases ADR-0155 vs ADR-0142/0143; mesh exists without
  federation; federation exists without mesh; the §6 spine's
  Federation→Mesh edge contradicts Annex A A-5 for intra-fabric mesh;
  different evidence estates) vs four coupling points (bundled IA-09
  adjudication, trust-vocabulary mapping across both, cross-lattice
  mesh presupposing federation, renumbering cost). **Recommendation:
  SEPARATE** into :12:6 Federation Determination and :12:7 Mesh
  Determination (:12:8 closes), with variant table, sequencing
  (:12:6 after :12:5; :12:7 after :12:1 + :12:5, consuming :12:6), and
  mechanical renumbering consequences (OQ-6→:12:7; OQ-12 split by
  trust object; OQ-8/OQ-13 secondaries; Annex C routes C-3/C-10; §6
  spine gains one node with Mesh parallel to Federation). Per the
  package instruction ("Do not change the charter yet"), the **operative
  shape remains seven units** pending Authority determination.
- **A-4 (tranche naming sufficiency) — ACCEPTED FOR EVALUATION,
  RECOMMENDATION RECORDED.** Title evaluated as accurate but
  incomplete (silent on the authority axis elevated by A-2). Three
  options considered (retain; additive rename; method-naming rename).
  **Recommendation: rename to "ECOS-F:12 — Topology, Authority and
  Knowledge-System Architecture"** upon charter acceptance, subject to
  Authority determination; retention is an acceptable default; no
  rename executed (formal title unchanged throughout Draft 02;
  records-directory name may remain under the documentary-formal-title
  precedent).
- **A-5 (OQ traceability) — ACCEPTED, APPLIED.** §10 table gains
  Primary Work Unit / Secondary Work Unit / Expected Determination Type
  columns for all thirteen OQs, with a typed vocabulary (Architecture ·
  Governance · Authority posture · Scope · Terminal-state) and A-3
  variant renumbering noted inline.
- **A-6 (determination-vs-conformance boundary) — ACCEPTED, APPLIED.**
  New dedicated subsection §4.1: "**F:12 determines. F:13 conforms.**"
  — recording that F:12 may leave capabilities deferred (a recorded
  deferral is a completed determination) and F:13 may not leave
  architecture undetermined (no authority to originate architectural
  determinations; E-8 updated accordingly).

Execution posture: documentation-only — zero code files touched; lattice
untouched at `56e0536` clean; Register Revision 14; thirteen standing
pauses UNLIFTED; no Store-semantics change; no state transition; no
charter ratification performed (AUTHORITY-ECOS-F-12-CHARTER-01
expressly not produced); A-3/A-4 executed as recommendations only — no
shape or name change effective.

Programme state after this work unit: ECOS-F:12 remains **OPEN · REVIEW
IN PROGRESS**; next eligible activity is Authority review and acceptance
of ECOS-F-12-CHARTER-DRAFT-02, whose acceptance act (with any A-3/A-4
determinations) would ratify the ECOS-F:12 charter.

---

## 9. Charter Ratification — AUTHORITY-ECOS-F-12-CHARTER-01 (2026-12-01)

**Acts received and filed verbatim (both EFFECTUAL UPON ISSUE):**
`AUTHORITY-ECOS-F-12-CHARTER-01.md` (Charter Ratification) and
`AUTHORITY-ECOS-F-12-0-COMMISSION-01.md` (Architectural Reconciliation
Commission, work unit ECOS-F:12:0), at this records directory.

**Ratification consequences (AD-12-C-1 .. AD-12-C-10, all effective):**

- **AD-12-C-1** — `ECOS-F-12-CHARTER-DRAFT-02` accepted as the governing
  charter baseline for ECOS-F:12. Draft 02 remains unmodified on disk; the
  act + Draft 02 together constitute the governing charter.
- **AD-12-C-2** — refined thesis adopted: *F:12 determines the topology,
  boundary, authority and discovery model of Lattice 1.0.*
- **AD-12-C-3** — reconciliation framing adopted: F:12 is formally an
  **architectural reconciliation and determination tranche**; its primary
  object is contradictions, tensions, deferred concerns, unresolved
  assumptions and architectural gaps — not architecture creation by default.
- **AD-12-C-4** — **Authority adopted as a first-class review axis**
  alongside topology, boundary and discovery; no topology determination is
  complete unless its authority implications are simultaneously determined.
- **AD-12-C-5** — the A-3 split is adopted; the tranche work structure is
  amended to **eight work units**: :12:1 Topology Determination → :12:2
  Sub-Lattice Determination → :12:3 Addressing and Discovery Determination →
  :12:4 Registry Architecture Review → :12:5 Collaboration Boundary
  Determination → :12:6 Federation Determination → :12:7 Mesh Determination →
  :12:8 Lattice 1.0 Completeness and Terminal-State Determination. The former
  combined Mesh-and-Federation unit is **retired before execution**.
  Renumbering consequences (recorded in the act): OQ-6→:12:7; OQ-12 split by
  trust object (registry-trust→:12:6, fabric-trust→:12:7); OQ-8/OQ-13
  secondaries; Annex C routes C-3→:12:7 and C-10→:12:6+:12:7; C-12→:12:8.
- **AD-12-C-6** — formal tranche title becomes **"ECOS-F:12 — Topology,
  Authority and Knowledge-System Architecture"**; the former title remains
  valid as programme history (records-directory name retained under the
  documentary-formal-title precedent).
- **AD-12-C-7** — Annex C (contradiction register) is a first-class
  tranche artefact and mandatory review surface; contradictions may be
  resolved, reclassified, deferred or accepted as tensions — never silently
  removed.
- **AD-12-C-8** — Annex D is the governing terminology-disambiguation
  baseline for the tranche.
- **AD-12-C-9** — determination-versus-conformance boundary reaffirmed:
  **F:12 determines. F:13 conforms.** F:13 inherits no authority to leave
  architecture undetermined.
- **AD-12-C-10** — before :12:1 execution, the Authority commissions an
  architectural reconciliation exercise; the contradiction and tension
  estate must be analysed before topology determination begins.

**Status:** ECOS-F:12 **CHARTER RATIFIED · ACTIVE** (Topology, Authority and
Knowledge-System Architecture); **ECOS-F:12:0 OPEN FOR EXECUTION**.

**Consequential posture note:** the ratified act declares CHARTER RATIFIED ·
ACTIVE; state-file posture lines retain the operational equivalent
(OPEN · REVIEW IN PROGRESS) until a state transition act alters them — the
act's declaration is recorded as the governing posture. This log's §1 header
table retains the opening-act documentary formal title as history per
AD-12-C-6; the ratified title governs from this section forward.

---

## 10. Work-Unit Execution — ECOS-F:12:0 Architectural Reconciliation (2026-12-01)

**Commission:** AUTHORITY-ECOS-F-12-0-COMMISSION-01 — classify and analyse
the contradiction, topology, authority and tension estate before :12:1
topology determination begins. Classification and analysis only (commission
§7): no topology/federation/mesh/sub-lattice determination, no architecture
approval, no contradiction closing, no charter amendment.

**Inputs consumed.** Annex C (C-1..C-13) and Annex D from the ratified
charter baseline; analysis estate D-1..D-6; both design-concerns estates.
Input-name mapping recorded in the execution record (§2.1): Topology review
material → `lattice/design-concerns/` topology interview estate
(topology-interview.json TOP-01..13, topology-candidate.md, topology-session.md,
topology-evidence-report.md, topology-relationship-evidence-report.md);
Tension review material → tension-preparation/ + tension session, responses
TEN-R001..R006 lineage, level-2/level-3 analysis, future-capability
observation, INTERVIEW-CLOSURE-TEN-01; Signal review material →
`lattice/design-concerns/candidates/sig-01/`; Authority review material →
`lattice/design-concerns/candidates/auth-01/` (AUTH-01..05, AUTH-HOLD-01);
Registry review material → registry pre-concern analyses already in the
charter evidence base; Documentation Interview Corpus → chorais-foundations-01
(interview-pack, foundations-session, chf-r001..r010, foundations.json);
Lattice Documentation Questions → question-research-packs/chf-01-10.md;
Topology Interview Questions → topology-interview.json; Review Findings →
authority-chorais publication-review (PR-01..10), publication-staging-review
(PSR-01..10), knowledge-graph-validation (KG-01..10), documentation-gap-register
(G01..G16). All named inputs resolved to real material; no input invented.

**Deliverables (all filed at this records directory):**

- `ECOS-F-12-0-d1-contradiction-classification.md` — C-1..C-13 all
  classified (primary + secondary classes). **True contradictions: C-2**
  (collections governance status; T-1, T-4 secondary) **and C-3** (authority
  locus record- vs mesh-authoritative; T-1, T-3 secondary — the estate's
  sharpest conflict). **Residual-true:** C-4, C-5 (authority-layer + scope
  differences carrying genuine ownership determinations), C-7 (issuance —
  T-4 primary provisional on chronology). **False contradictions:** C-9
  (formal retirement recommended at :12:4), C-10 (trust vocabulary mapping —
  same principle, different objects), C-11 partly (layer-distinct
  vocabularies), C-13 (Annex D discipline). Estate observations OBS-1..4
  recorded to prevent re-registration. No contradiction closed.
- `ECOS-F-12-0-d2-topology-model-analysis.md` — nine topology
  models/fragments (TM-1..TM-9) censused; **seven are layer-distinct and
  compatible; exactly one genuine model-level conflict (the authority-locus
  question, C-3)**; ADR-0155 authority-boundary vocabulary is the strongest
  candidate architectural vocabulary with ADR-0142 self-subordinating as
  mechanism ("Fabric routes. Fabric does not decide"); five-sense "topology"
  homonym quarantine established; protected concept `concept:topology`
  quarantined from :12:1 (no lexicon authority; definition and promotion
  workflow deferred per TOP-02-C02/TOP-03-C01); mesh-reduction (A-6) remains
  unproven.
- `ECOS-F-12-0-d3-authority-boundary-analysis.md` — authority estate mapped:
  doctrine is **strong apophatically** (RM-5, ADR-0141 AF-04, nested-C-3,
  ADR-0155 — "confers nothing" lineage) and **weak cataphatically** (few
  positive attribution records; IA-01 vs IA-09 is the one conflict; auth-01
  ownership/review/approval/dispute-routing Partially Answered or Unresolved
  under AUTH-HOLD-01); PSU fences coherent; trust thinnest raw material
  (two parallel non-interchangeable ADR vocabularies); platform-authority
  (layer 1) separated from programme-governance authority (layer 2); positive
  attribution may require layer-2 authority acts (AF-7).
- `ECOS-F-12-0-d4-terminology-reconciliation.md` — Annex D baseline carried
  forward unchanged; topology sense count raised three → five (protected
  concept / deployment / authority-boundary / documentation / programme);
  tension, signal, authority and level-label disciplines added; interview
  B-register distinctions reaffirmed with anchors; proposed Annex D v2
  additions TD-1..TD-6 (recommendation-grade for Authority adoption).
- `ECOS-F-12-0-d5-tension-register.md` — TR-1..TR-13 (OPEN 8 ·
  OUTSIDE-SCOPE/DORMANT 3 · CARRIED 2): mesh-reduction unproven; intra-fabric
  mesh without federation; registry alignment-not-derivation; visibility-first
  discovery; family-ownership weakest evidence trail; trust thinness;
  protected-concept topology deferral (outside F:12 authority); concept:tension
  Level-2 dormant-by-record; concept:signal out of scope; positive
  authority-attribution gap; Lattice↔Chorais publication/authority boundary
  unknown; O(n) accepted posture; digest-depth obligation.
- `ECOS-F-12-0-d6-work-unit-impact-assessment.md` — **no work unit requires
  structural modification**; the ratified eight-unit shape absorbs every
  outcome; renumbering confirmed and applied consistently; per-unit
  execution notes (Annex D v2 first deliverable of :12:1; :12:2 supersession
  check for C-2; :12:3 lifecycle check for C-7; :12:4 evidence-recovery note
  for TR-5; :12:5 published-surface authority boundary emphasis for TR-11);
  three candidate OQs offered for Authority (positive-authority attribution
  acts; lexicon-promotion workflow routing; family-ownership evidence
  recovery).
- `ECOS-F-12-0-execution-record.md` — commission basis, input mapping,
  deliverable digest, restrictions, successor.

**Headline for review:** the contradiction estate is largely reconcilable
without architecture creation — 4/13 false, 2/13 true, 3/13 residual-true;
no charter amendment identified as required at analysis grade; the strongest
topology candidate is already on the record and requires evaluation, not
re-derivation. Successor: **AUTHORITY-ECOS-F-12-0-REVIEW-01** determines
whether the contradiction estate requires charter amendment before :12:1
Topology Determination is commissioned.

**Execution posture:** documentation-only — zero code files touched; Lattice
unchanged at `56e0536` clean; Register Revision 14; thirteen standing pauses
UNLIFTED; no Store-semantics change; no state transition (tranche posture
CHARTER RATIFIED · ACTIVE per §9); commission §7 restrictions observed in
full.

## 11. Addendum — ECOS-F:12:0 Interview-Corpus Deep Read (2026-12-01)

At Programme Authority direction, the design-concerns interview corpus
(`lattice/design-concerns/candidates/interview-sessions/`) was re-inspected
at full-read depth beyond the §10 inspection statement: topology-session.md
complete (TOP-01..13, all seven clarifications, completion record);
tension-session.md complete; INTERVIEW-CLOSURE-TEN-01 complete; TEN-R001/R002
complete with R003..R006 consumed through the session's reconciliation
records; tension-future-capability-observation; the Level 2/3 advisory
analysis complete.

**Estate changes (addenda only):**

- `ECOS-F-12-0-d1-contradiction-classification.md` §6 — interview-corpus
  addendum: IA-1..IA-9 (topology: candidate owner wording with
  descriptive-not-normative boundary; deferred provenance/authority with
  confirming role as working assumption only; four-step canonicalisation
  route; protected-concept invariance; Knowledge Fabric testimony vs
  semantic edges; nine endpoint pairs Unresolved under the controlling
  report; five conflations; withdrawn illustration approval; Missing
  examples/audiences/diagram) and IB-1..IB-8 (tension: Draft provisional
  account; A–D necessary-only with E unresolved and sufficiency
  unestablished; boundary distinctions; all counterexamples Missing;
  Level 2 retained / Level 3 deferred with triggers; closure dispositions;
  preserved future-capability observation). No classification changed; no
  contradiction closed.
- `ECOS-F-12-0-d5-tension-register.md` §4 — TR-7/TR-8 context gains;
  **TR-10 second concrete instance**: the tension closure record defers
  TEN-03 (review route) to a "governance workstream" with no recorded
  recipient — a live unowned obligation alongside auth-01's gap. A
  **candidate fourth OQ** (routing of the TEN-03 governance transfer) is
  flagged recommendation-grade for the review act; D-6's OQ set is
  unchanged pending AUTHORITY-ECOS-F-12-0-REVIEW-01.
- `ECOS-F-12-0-execution-record.md` §8 — inspection-depth addendum recorded.

**Bearing:** the interview corpora align with ratified doctrine everywhere
they overlap; no interview finding contradicts a ratified ADR position; the
addenda enrich OBS-2/TR-7/TR-8/TR-10 and flag one routing observation. No
charter amendment is identified by the addendum. Restrictions unchanged:
classification/analysis only, nothing closed, zero code, Lattice `56e0536`,
Register Revision 14, thirteen pauses UNLIFTED. Successor unchanged:
**AUTHORITY-ECOS-F-12-0-REVIEW-01**.

---

## 12. Addendum — ECOS-F:12:0 Website-Surface Inspection (2026-12-01)

At Programme Authority direction ("observe the interview details in
`lattice/design-concerns` … You may also want to look in the
`website/lattice` folder and see if that gives you any extra information"),
the `website` repository's Lattice surface was inspected after §11:
`website/lattice/` — README, `publication-policy.json`, `generate.mjs` +
`generate.test.mjs`, `page-metadata.schema.json`, and the `generated/` tree
(index, architecture, 38 concepts, metadata registers, publication,
governance, interviews, questions, examples, patterns, journeys, stories,
reference, evidence corpus of 1,299 source views, generation manifest,
search index). Website HEAD `e0da87e`, clean ("Documentation pre-alpha run
for Chorais").

**Finding.** A deployed, generated Lattice documentation subsite exists:
`website/lattice/generated/` (generator `docs-v1.1`, generated 2026-11-30
under `DOCS-V1-GENERATION-01`, controlled by `website/lattice/publication-policy.json`,
source revision `ac3a8039…`, graph revision `db1c4b49…`, reproducible
regeneration, AT-01..AT-15 acceptance tests), GitHub Pages-deployable at the
`lattice/generated/` path of the existing Chorais site deployment. It
publishes 38 concept pages, the full ECOS-F authority/governance corpus as
Draft source views, the ratified ADR-0115 seven-service stewardship table
(Lattice/Synaptic separation; RegistryHub canonical-definitions steward),
and controlling interview lifecycles TOP Complete / TEN Closed / AUTH Held /
SIG Active — all with **implemented authority nullability** ("publication
never promotes source authority"; owner/steward/review_owner/approval_authority
distinct nullable fields, AT-09; no status escalation through rendering,
AT-15) and an explicit Lattice↔Chorais separation record ("The existing
Chorais site and custom content are untouched. The deployable Lattice site
is isolated under `lattice/generated/`."

**Addenda filed (observation-grade only):**

- `ECOS-F-12-0-d1-contradiction-classification.md` §7 — website-surface
  evidence WA-1..WA-8 (deployed subsite; implemented apophatic authority
  model; publication-status vocabulary; subsite isolation; interview
  lifecycles consistent; 38-concept registry incl. concept:topology
  Draft/lexicon-Missing; ADR-0115 stewardship table published; ECOS-F
  authority acts rendered as evidence-not-authority) + §7.1 bearing
  (no classification change) + §7.2 discipline notes.
- `ECOS-F-12-0-d3-authority-boundary-analysis.md` §8 — WA-D3-1: AF-1
  (apophatic-strong) and AF-6 (assignments unestablished; ADR-0141
  form-grade vs appointments) corroborated as **implemented** publication
  behaviour; findings register unchanged.
- `ECOS-F-12-0-d4-terminology-reconciliation.md` §5 — WA-D4-1/-2:
  publication-status vocabulary observed as a further layered vocabulary;
  38-concept published registry confirms §2.1 sense-1 quarantine and TD-1;
  a future Annex D entry for the publication-status vocabulary noted
  recommendation-grade only, not adopted.
- `ECOS-F-12-0-d5-tension-register.md` §5 — **TR-11 context gain**: the
  published-surface question now has an **implemented counterparty**
  (subsite isolation + authority-nullability mechanisms operating) while
  the boundary's authority semantics remain undetermined — precisely the
  entry's open substance. TR-11 stays OPEN, route :12:5 unchanged; register
  counts unchanged (OPEN 8 · OUTSIDE/DORMANT 3 · CARRIED 2).
- `ECOS-F-12-0-execution-record.md` §9 — inspection finding + outcome
  recorded.

**Bearing:** nothing on the published surface creates a contradiction
between recorded positions; no C-1..C-13 classification changes; no tension
count changes; no charter amendment is identified; nothing published is
promoted to programme standing and no publication-surface determination is
made by :12:0. Restrictions unchanged: classification/analysis only,
nothing closed, zero code, Lattice `56e0536`, website `e0da87e` clean,
Register Revision 14, thirteen pauses UNLIFTED. Successor unchanged:
**AUTHORITY-ECOS-F-12-0-REVIEW-01** (carrying three candidate OQs from D-6
plus the TEN-03 routing flag).

## 13. Review Acceptance and Work-Unit Execution — ECOS-F:12:0 ACCEPTED; ECOS-F:12:1 Topology Determination EXECUTED (2026-12-01)

**Review act received and filed verbatim:** `AUTHORITY-ECOS-F-12-0-REVIEW-01.md` —
ECOS-F:12:0 **COMPLETE · ACCEPTED**. Governing determinations now binding on all
F:12 work:

- **RF-12-0-1/2** — all C-1..C-13 examined and classified; majority reclassified
  as terminology collisions, authority-layer/lifecycle/perspective differences
  and architectural tensions rather than strict contradictions.
- **RF-12-0-3** — only **C-2 (Collections)** and **C-3 (Authority Locus)** remain
  primary true contradictions requiring architectural determination.
- **RF-12-0-4** — topology census accepted: nine models, one substantive
  authority-plane conflict, majority layer-compatible.
- **RF-12-0-5** — authority posture adopted: strong apophatic, weak cataphatic.
- **AD-12-0-R1/R2** — classifications are the governing starting position;
  the contradiction register remains active; entries may only be resolved,
  reclassified, deferred or accepted-as-tensions through Authority acts — never
  silently retired.
- **AD-12-0-R4/R5** — mandatory contradiction→work-unit bindings (C-11→:12:1,
  C-1/C-2→:12:2, C-6/C-7/C-8→:12:3, C-4→:12:4+:12:5, C-5/C-9→:12:4, C-3→:12:7,
  C-10→:12:6+:12:7, C-12→:12:8, C-13→Annex D/:12:1); **a work unit may not
  conclude while any contradiction routed to it remains undispositioned.**
- **AD-12-0-R6/R7** — TR-1..TR-13 adopted as the governing tension register;
  **TR-10 (positive authority-attribution gap) elevated to Priority Review
  Item: every F:12 determination shall explicitly state where authority does
  not live and where authority does live, where applicable.**
- **RF-12-0-6/7** — no topology determination accepted without simultaneous
  authority implications (reaffirming AD-12-C-4); protected concept Topology
  and architectural topology remain distinct review subjects; the
  protected-concept definition stays outside F:12 authority.
- **AD-12-0-R8/R9** — eight-work-unit structure operative (:12:1..:12:8);
  no charter amendment; charter confirmed fit for execution.

**Commission received and filed verbatim:** `AUTHORITY-ECOS-F-12-1-COMMISSION-01.md`
— ECOS-F:12:1 Topology Determination. Mandatory inputs TM-1..TM-9, C-11, TR-1,
TR-7, Annex D, AD-12-C-4, AD-12-OPEN-3 plus all topology interview material;
questions TQ-1..TQ-7; deliverables d1..d6 + execution record; restrictions —
no implementation, no sub-lattice/addressing/registry/federation/mesh
determination.

**ECOS-F:12:1 EXECUTED (seven deliverables filed at this records directory):**

- `ECOS-F-12-1-d1-topology-determination.md` — **DT-1** topology
  (authority-boundary sense) is the canonical architectural meaning; ADR-0155
  D-8's ratified position confirmed and extended (Multi-Authority Peer the only
  topology class with doctrinal content; hub/mesh/bridge/proxy
  implementation-class; no topology element grants authority). **DT-3**
  topology-agnosticism (F:10.10) RETAINED as a mechanism-plane semantic-
  invariance discipline and SUBORDINATED — Lattice is topology-agnostic at the
  semantic layer, NOT authority-agnostic. **DT-4** authority-boundary vocabulary
  canonical; fabric/infrastructure vocabulary subordinate, renamed-scoped.
  **DT-5** ADR-0142 identity constructs (Fabric Id/Node Id) compose as
  identity-of-mechanism, conferring nothing; issuance untouched (:12:3/OQ-4).
  **DT-6** single-authority-domain reduction doctrine — every F:12 construct
  must reduce cleanly to the one-domain degenerate case, the F:12 analogue of
  ADR-0129's ratified single-node anchor; binds :12:2..:12:7. **DT-7**
  ADR-0142 D-4 Location (runtime, no semantic standing) vs ADR-0152 L3 LOCATOR
  (architectural addressability layer; designation references authority, never
  confers it) — layer-distinct, no conflict; bare-word usage rule fixed.
  **DT-8** AD-12-OPEN-3 hypothesis survives challenge and is recommended for
  adoption as the F:12 architecture-shaping principle (OQ-7,
  recommendation-grade). **C-11 dispositioned RESOLVED-BY-SEPARATION** (the
  only contradiction routed to :12:1 — AD-12-0-R5 discharged; register entry
  closes only via the accepting Authority act). **Authority-axis completeness
  test (A-2) SATISFIED** — every determination carries its authority
  implication in the same record; consolidated TR-10 statement delivered
  (where authority does not live: topology elements, shapes, identity,
  location, membership/participation, meshes, registry posture, records;
  where it does: authority domains, exercised through governance, recorded in
  state-carrying records).
- `ECOS-F-12-1-d2-topology-node-model.md` — **N-1** topology node = authority
  domain (bounded space holding meaning and authority locally); **N-2** node
  test adopted as F:12's general node-admission discipline ("would still exist
  after any reasonable change of implementation"); **N-3** candidate evaluation
  — authority domain PASSES; fabric instance, runtime node, mesh, RegistryHub,
  bridge FAIL (RegistryHub nodehood finally settled negatively); sub-lattice
  deliberately UNDETERMINED (:12:2); family outside topology (ADR-0159 D-2);
  **N-4** ADR-0143 four-concept model (Identity/Membership/Participation/
  Authority-never-conferred) composes cleanly one plane down; **N-5** nesting
  discipline inherited ("topology PRESENTS the nesting; must not INVENT
  authority by nesting"); **N-6** boundary semantics — semantics, authority,
  trust, acceptance do not flow across an authority boundary by default;
  crossing a boundary IS federation (ratified definition consumed, :12:6's).
- `ECOS-F-12-1-d3-authority-topology-analysis.md` — TQ-3/TQ-4: topology
  (authority-boundary sense) and authority are the same subject stated twice
  (AT-1); separation impossible (AT-2) — demonstrated three ways; the
  apophatic chain (ten ratified "never confers" records tabulated) fully
  determines the topology model's authority posture without resolving C-3
  (AT-3); the :12:1 frame is C-3-agnostic by construction — :12:7 inherits a
  non-prejudicial frame (AT-4); TR-10 consolidated statement (AT-5/§5);
  platform-authority vs programme-governance-authority layer separation
  preserved.
- `ECOS-F-12-1-d4-topology-vocabulary-disposition.md` — five senses of the
  carrying word dispositioned (T-sense-1 protected concept QUARANTINED per
  TR-7/TD-1; T-sense-2 subordinate mechanism plane; T-sense-3 canonical;
  T-sense-4 surface rendering; T-sense-5 retained-and-subordinated);
  TM-1..TM-9 survival table — seven survive (two canonical/operationalising,
  four subordinate mechanics, TM-5 deferred to F:13), TM-8 deferred to :12:7
  as a non-topology authority claim (supersession consumed, adjudication not
  pre-judged), TM-9 quarantined; **no estate model rejected**; **Annex D v2
  TD-1..TD-6** produced review-ready (protected-concept quarantine;
  topology sense discipline with bare-word ban; node vs runtime node;
  location vs locator; membership three-sense scope rule;
  topology-agnostic discipline); F12-CR-7 discharged.
- `ECOS-F-12-1-d5-hypothesis-assessment.md` — AD-12-OPEN-3 challenged on four
  axes (census, reduction lineage, prejudice check, authority doctrine):
  SURVIVES; recommendation to adopt with refined wording recorded (d5 §7);
  **HF-3 load-bearing: hypothesis adoption ≠ TR-1's mesh-reduction proof** —
  explainability-first does not entail reducibility; TR-1 remains OPEN for
  :12:7; H is compatible with and supportive of the ratified :12:6/:12:7 split
  (TR-2); prejudices no contradiction.
- `ECOS-F-12-1-d6-determination-package.md` — consolidated review package:
  determination summary; **charter §5.2 :12:1 ownership coverage 7/7**
  (node vocabulary+node test; fabric identity composition; single-node
  reduction doctrine; topology-agnostic + two-vocabulary disposition;
  location-grade disambiguation; OPEN-3 hypothesis answer; authority-axis
  completeness test); contradiction/tension disposition table; Authority
  action list for AUTHORITY-ECOS-F-12-1-REVIEW-01 (accept/amend determinations;
  confirm C-11 closure; adopt Annex D v2; determine OQ-7; note DT-6 binding
  and the :12:7 handoff shape and TR-10 posture; successor direction);
  F:13 entry-estate items.
- `ECOS-F-12-1-execution-record.md` — inputs consumed (mandatory + supporting,
  incl. ADR-0142 D-4 full text, ADR-0143 D-1, ADR-0129 degenerate anchor,
  ADR-0152 D-A/D-D, charter §5.2/§10/Annexes); restrictions observed; posture.

**Restrictions observed:** no implementation (zero code); no specification or
charter amendment; no sub-lattice (C-1/C-2 → :12:2), addressing (C-6/C-7/C-8 →
:12:3), registry (C-4/C-5/C-9 → :12:4), collaboration-boundary (:12:5),
federation (:12:6) or mesh determination and no C-3 adjudication (:12:7); no
contradiction closed by executor authority (C-11 disposition review-ready,
closes only via the accepting act); protected concept Topology never defined
or used as doctrine; no Register mutation (RM-12); no pause lifted; no
F:12-exceeding authority exercised.

**Posture:** documentation-only; Lattice `56e0536` clean; Register Revision 14
unchanged; thirteen standing pauses UNLIFTED; no Store-semantics change; no
state transition (tranche posture CHARTER RATIFIED · ACTIVE; :12:0 COMPLETE ·
ACCEPTED; :12:1 EXECUTED — review pending). All :12:1 outputs are review-ready
and ineffective until AUTHORITY-ECOS-F-12-1-REVIEW-01 accepts them (charter
§5.3). **Successor: AUTHORITY-ECOS-F-12-1-REVIEW-01**, then (upon acceptance)
AUTHORITY-ECOS-F-12-2-COMMISSION-01 — Sub-Lattice Determination, consuming
DT-1/DT-2/DT-6, N-1/N-2/N-5, C-1, C-2, TM-6 and Annex D v2.

---

## 14. Review Acceptance — AUTHORITY-ECOS-F-12-1-REVIEW-01; ECOS-F:12:1 COMPLETE · ACCEPTED (2026-12-01)

**Review received and filed verbatim:** `AUTHORITY-ECOS-F-12-1-REVIEW-01.md`
— Topology Determination Review (Determination Review, EFFECTUAL UPON
ISSUE). Review basis: the seven :12:1 deliverables plus TM-1..TM-9, C-11,
TR-1, TR-7, TR-10, Annex D, AD-12-C-4 and the accepted findings of
AUTHORITY-ECOS-F-12-0-REVIEW-01.

**Checklist dispositions (all satisfied):** RC-TOP-A1..A6 commission
compliance (no implementation; no registry/federation/mesh determination;
no pause lifted; no Register mutation); RC-TOP-B1..B9 ownership coverage
(node vocabulary, node test, fabric identity composition, single-domain
reduction doctrine, topology-agnosticism disposition, vocabulary
disposition, location-semantics disambiguation, hypothesis answered,
authority-axis completeness test); RC-TOP-C1..C5 contradiction estate
(C-11 dispositioned, Annex D updated, TR-1/TR-7/TR-10 dispositions
recorded); RC-TOP-D1..D4 future-work handoff (:12:2 prepared, node-admission
discipline reusable, authority boundary preserved, no unresolved ownership
item inside :12:1 scope).

**Governing findings and determinations:**

- **RF-12-1-1 — ownership coverage 7/7 COMPLETE**; **RF-12-1-2** — the work
  unit remained within determined scope; no downstream determination
  prematurely executed.
- **RF-12-1-3** — topology census accepted (nine models/fragments; seven
  compatible; one genuine conflict; one quarantined subject).
- **RF-12-1-4 (DT-1)** — the canonical architectural meaning of topology is
  **Authority-boundary structure**.
- **RF-12-1-5 (N-1)** — a topology node is an **Authority Domain**.
- **RF-12-1-6 (N-2)** — the Node Test becomes the governing F:12 admission
  discipline; the accepted topology-admission criterion is: "Would the
  construct survive any reasonable implementation change?"
- **RF-12-1-7 (DT-3)** — topology-agnosticism remains valid only as a
  **mechanism-plane discipline**; it is not architectural doctrine.
- **RF-12-1-8/9/10 (AT-1/AT-2/AT-3)** — topology and authority are
  inseparable review subjects; topology cannot be determined without
  simultaneously determining authority implications (confirms AD-12-C-4);
  the apophatic authority chain is sufficient to establish the authority
  posture of the topology model without requiring prior resolution of C-3.
- **AD-12-1-R1** — **C-11 RESOLVED BY SEPARATION**; the contradiction
  register entry is **closed** (the first contradiction resolved under the
  AD-12-0-R4/R5 binding regime).
- **RF-12-1-12** — the continuing quarantine of the protected concept
  Topology is accepted; tranche authority does not extend to
  concept-canonicalisation.
- **AD-12-1-R2** — the refined hypothesis wording is adopted: "Mesh and
  federation semantics shall first be explainable within a single authority
  domain before being projected across authority boundaries."
- **AD-12-1-R3** — this determination does **not** prove TR-1; mesh
  reduction remains unproven and continues to route to :12:7.
- **AD-12-1-R4/R5** — TD-1..TD-6 adopted as **Annex D v2**, the governing
  terminology discipline for all future F:12 work; the bare word "topology"
  shall not appear in a determination without qualification (authors shall
  distinguish topology (authority-boundary sense) from topology
  (infrastructure sense)).
- **AC-1..AC-5** — open-assumption register established (TR-1 mesh
  reduction UNPROVEN → :12:7; sub-lattice nodehood UNDETERMINED → :12:2;
  identity-issuance-follows-authority-boundaries UNDETERMINED → :12:3;
  registry-architecture/authority-topology alignment UNPROVEN → :12:4;
  positive authority attribution without reintroducing C-3 UNPROVEN →
  :12:5+:12:7 — the most important open question identified by TR-10).
  **SD-12-1-R3: no downstream work unit may assume them true.**
- **AD-12-1-R6..R10** — the topology determination estate, node model,
  authority-topology analysis, vocabulary disposition and hypothesis
  assessment are accepted. **AD-12-1-R11 — status becomes ECOS-F:12:1
  COMPLETE · ACCEPTED.**

**Posture:** documentation-only; Lattice `56e0536` clean; Register Revision
14 unchanged; thirteen standing pauses UNLIFTED; no state transition
(tranche posture CHARTER RATIFIED · ACTIVE; :12:0 and :12:1 COMPLETE ·
ACCEPTED; :12:2..:12:8 pending commission). All :12:1 determinations are now
effective as accepted determinations of record.

**Successor (SD-12-1-R1): AUTHORITY-ECOS-F-12-2-COMMISSION-01** —
Sub-Lattice Determination, which shall explicitly consume **DT-1, DT-2,
DT-6, N-1, N-2, N-5, C-1, C-2, TM-6 and Annex D v2** (SD-12-1-R2), with
AC-1..AC-5 remaining live review subjects (SD-12-1-R3). No :12:2 commission
has been issued at the time of this record; execution awaits the Authority
act.

---

## 15. Work-Unit Execution — ECOS-F:12:2 Sub-Lattice Determination EXECUTED (2026-12-01)

**Commission received:** AUTHORITY-ECOS-F-12-2-COMMISSION-01 (with the
Addendum — Acceptance Criteria AC-12-2-1..12 and Review Gates
RG-12-2-A..F) filed verbatim in the Tranche-12 directory. Status becomes
ECOS-F:12 SUB-LATTICE DETERMINATION IN PROGRESS per AD-12-2-1.

**Inputs consumed:** the full mandatory set — DT-1/DT-2/DT-6, N-1/N-2/N-5,
Annex D v2 (TD-1..TD-6), TM-6, C-1, C-2, TR-10, TR-1 — plus the
supporting estate: ADR-0152 (D-F/D-G at ratified grade), ADR-0159
(ratified; §7/§8/§11/§13 — including the terminal sub-lattice position
"a family forms neither a lattice nor a sub-lattice in the authority
sense; the only adopted sub-lattice model remaining the ADDR-01 Fabric
Scope Clarification; FFM-06 DISCHARGED"), ADR-0135 (eight ratified
negations incl. Not A Topology Construct), ADR-0136 (no sub-lattice
negations), the nested-lattice analysis (three readings, conditions
2a/2b, watch-items W-1/W-2/W-5/W-6), Source F:2.2/F:8.5, the F:8
collection estate (collection-model.md F8-D1..D10/OQ/FC), ADR-0125
(ratified), knowledge-foundations.md Addendum C §C-R1 (ACA-07 D-3,
executed 2026-11-18), and a full evidence sweep of the
`lattice/design-concerns/` corpus.

**Decisive sweep finding:** zero occurrences of "sub-lattice" or nesting
across the entire design-concerns corpus; no collection characterisation;
`concept:collection` degree 0. No live constituency for the construct.

**Determinations produced (review-ready; ineffective until the accepting
act, charter §5.3):**

- **SL-1** — Sub-Lattices DO NOT EXIST as a first-class architectural
  construct in Lattice 1.0 (SQ-1: NO). The three readings decompose:
  runtime boundary → mechanism plane (N-2 FAIL); nested ownership domain
  → a topology node under a recorded authority act (N-1/N-5; adds nothing
  beyond node vocabulary); locality partition → locator/placement plane.
  SQ-5: ADR-0152 D-F explains addressability behaviour only.
- **SL-2** — Node-test assessment: six candidates (runtime boundary,
  nested ownership domain, locality partition, family, bridge,
  collection) evaluated against N-2; none bypasses; only the
  ownership-domain reading passes, *as a topology node, not as a
  sub-lattice*. **Open assumption AC-2 DETERMINED NEGATIVE.**
- **SL-3** — Complete authority axis: authority does not live in
  sub-lattices, runtime boundaries, locality partitions, Fabric Scope
  (never authority — ADR-0152 D-F), collections, families or bridges;
  authority lives in authority domains via recorded governance acts;
  nesting presents and never invents authority (N-5); RG-12-2-C and
  RG-12-2-D demonstrated (no new authority by existence; trivially clean
  single-authority-domain reduction; DT-6 reinforced).
- **SL-4** — **C-1 RESOLVED** by decomposition + negative determination
  (T-2 core retired via TD-7; T-6 residual answered in the negative).
- **SL-5** — **C-2 RESOLVED-BY-REFERENCE**: supersession record LOCATED —
  ACA-07 D-3 (2026-11-18) → knowledge-foundations.md Addendum C §C-R1
  (verbatim: "Collections do not own Knowledge"; supersedes "F:2.2 —
  where read as assigning ownership of Knowledge to Collections" and the
  Closure Summary line "Collections / own knowledge"; collection-model.md
  F8-D3 authoritative where conflict exists; prevalence clause subordinates
  the residual phrase) → ADR-0125 (RATIFIED) ratifies F:8.5's
  "hierarchical, purpose-driven, governance-aware views". Classification
  revised **T-1 → T-4** per the :12:0 pre-stated rule. Residual phrase
  re-scoped: "independently governed" = governed within its own scope
  under recorded policy, never sovereign.
- **SL-6** — Collections exist as governed reference structures
  (first-class, ADR-0125); never authority domains, topology nodes or
  sub-lattices; collection hierarchy organisational, never authority
  structure.
- **SL-7** — Addressing-scope posture (recommendation-grade): no
  sub-lattice addressable segment exists; Fabric Scope persists exactly
  as ratified; W-1/RIA-03/04/10 handed to :12:3 as inputs.
- **SL-8** — Future-compatibility map: :12:3 inherits a negative result;
  :12:5 inherits collections as authority-free collaboration surfaces;
  :12:6 unchanged (N-6 stands); **TR-1 reframed** — the sub-lattice half
  of the reduction claim dissolves, the remaining claim (mesh reduces to
  node-concerns lifted across trust boundaries) stays OPEN for :12:7.
- **CF-1/CF-2** — citation-integrity findings recorded, not actioned:
  "Source F:2.2"/"Source F:8.5" are shared-understanding sections, not
  ECOS work units; Tranche-8 D-2's POST-7-RESTART supersession
  attribution is unsupported (operative record is ACA-07 D-3/§C-R1).
- **TD-7/TD-8** — proposed Annex D v2 extensions ("sub-lattice" retired
  from F:12 architectural usage; collection terminology discipline).

**AD-12-0-R5 compliance:** both contradictions routed to :12:2 (C-1, C-2)
are dispositioned. The work unit may conclude. Neither register entry is
closed by this unit's own authority (AD-12-2-Addendum / AD-12-0-R2:
closing occurs only via AUTHORITY-ECOS-F-12-2-REVIEW-01).

**Deliverables filed:** ECOS-F-12-2-d1-sub-lattice-definition-review.md ·
d2-node-test-assessment.md · d3-authority-analysis.md ·
d4-collections-reconciliation.md · d5-addressing-scope-analysis.md ·
d6-determination-package.md · execution-record · deliverables-all
(concatenation).

**Restrictions observed:** no addressing/discovery/registry/federation/
mesh/Lattice↔Chorais determination; no implementation, runtime topology,
new record classes, pause lifting or Register mutation (RM-12); no
specification or charter amendment; protected concept Topology untouched
(TR-7/TD-1); C-3 untouched (:12:7); Annex D v2 discipline held throughout;
TR-10 where-authority-lives statement delivered in every determination.

**Posture:** documentation-only; Lattice `56e0536` clean; Register
Revision 14 unchanged; thirteen standing pauses UNLIFTED; no state
transition beyond the commission's own (tranche posture CHARTER RATIFIED
· ACTIVE; :12:0 and :12:1 COMPLETE · ACCEPTED; :12:2 EXECUTED — review
pending).

**Successor: AUTHORITY-ECOS-F-12-2-REVIEW-01** — review against the
Addendum's governing standard (AC-12-2-1..12; RG-12-2-A..F), with the
Authority action list at d6 §8 (accept/amend determination set; close
C-1 and C-2 by act; adopt TD-7/TD-8; record AC-2 negative and the TR-1
reframe; note CF-1/CF-2 and the :12:3/:12:5 handoffs). Upon acceptance:
AUTHORITY-ECOS-F-12-3-COMMISSION-01 (Addressing and Discovery
Determination) per SD-12-2-2.

---

## 16. Review Addendum Execution — Addressable Spaces, Visibility Domains and Governed Collection Spaces (2026-12-01)

**Authority Review Amendment Package received** (supplementing
AUTHORITY-ECOS-F-12-2-REVIEW-01): SR-12-2-A..D with evaluation questions
AQ-1..5, VQ-1..4, CQ-1..4. The package challenges whether the :12:2
"non-existence" determination means Sub-Lattices do not exist at all, or
merely do not exist as topology primitives — and whether Addressable
Knowledge Space, Visibility Domain and Governed Collection Space survive
after topology-node rejection. Standing restriction: DT-1/DT-2/DT-6 shall
not be overturned unless their actual logic is shown unsound.

**Addendum executed and filed:**
ECOS-F-12-2-review-addendum-addressable-spaces.md (Tranche-12 directory;
§1 Findings, §2 SR-12-2-A, §3 Revised C-1, §4 SR-12-2-B, §5 Revised C-2,
§6 SR-12-2-D, §7 Routing, §8 TR-10 statement, §9 Dispositions,
§10 State Record).

**Findings (review-ready; ineffective until the accepting act):**

- **AS-1** — the Authority's distinction is architecturally meaningful:
  Sub-Lattice as topology primitive = rejected; Sub-Lattice as logical,
  addressable, governed knowledge space = survives — expressible entirely
  by existing ratified constructs (Fabric Scope locator context ADR-0152
  D-F; Collections ADR-0125/ADR-0126 with collection-derived visibility
  consumed by ADR-0133; Discovery Scope F:9.2; IA-03 candidate-grade
  namespace behaviour). The lattice://finance/supplier-invoicing example
  decomposes fully; no new construct required.
- **AS-2** — scoping gap acknowledged: the addressable-space reading was
  not in the original candidate set; SL-1 re-scoped explicitly as a
  topology-plane determination (AQ-1 YES / AQ-2 NO).
- **AS-4** — DT-1/DT-2/DT-6/N-1/N-2/N-5 re-tested and confirmed sound and
  unviolated by the addressable-space reading.
- **VD-1..VD-3** — visibility, addressability and governance are
  separable concerns by ratification (ADR-0133 seven negations incl. Not
  A Permission Mechanism; PSU-004 Access Control vs Governance split);
  they converge on EXISTING objects (Collection + Authority Domain +
  Fabric Scope + Discovery Scope); elevation of a named "governed
  knowledge space" object routed to :12:5 (+ :12:3), not determined.
- **CB-1..CB-4** — C-2 remains RESOLVED-BY-REFERENCE; the governance-access
  lens adds a T-5/T-7 overlay (Collection as Structure vs Collection as
  Governed Surface — perspective/governance-layer difference); no true
  contradiction remains.
- **RB-1** — RBAC-like concerns reveal no new construct: PSU-004 agreed
  working position (Core enforces access; governance evaluates authority);
  ADR-0133 mechanics/authority separation permanent; detailed RBAC routed
  to the future GOV work stream — outside F:12.
- **TD-7R** — TD-7 refinement recommended: extend the lawful residual
  senses of "sub-lattice" to include the organisation/locator-plane
  "addressable governed knowledge space" sense, pending :12:3/:12:5.

**Concluding dispositions:** C-1 → CLARIFICATION ONLY; C-2 → CLARIFICATION
ONLY; Sub-Lattice posture → CLARIFICATION ONLY (SL-1/SL-2 stand with the
re-scoped reading). Routing: addressable-space construct → :12:3;
elevation question → :12:5; visibility → already governed by ADR-0133 (no
routing); RBAC/audit → GOV deferral.

**Restrictions observed:** DT instruments untouched (restriction honoured);
deliverables d1..d6 unaltered (append-only discipline); no DT overturned;
no new construct created; no contradiction closed (AD-12-0-R2 — closures
remain the accepting Authority act's); protected concept Topology untouched;
C-3 untouched (:12:7).

**Posture:** documentation-only; Lattice `56e0536` clean; Register
Revision 14 unchanged; thirteen standing pauses UNLIFTED; RM-12 no Register
mutation; no pause lifted; tranche posture CHARTER RATIFIED · ACTIVE;
:12:0 and :12:1 COMPLETE · ACCEPTED; :12:2 EXECUTED — review pending
(now with addendum).

**Successor: AUTHORITY-ECOS-F-12-2-REVIEW-01** — must now disposition both
the original determination set (SL-1..SL-8) and the addendum's
clarification-only recommendations (TD-7R; C-1/C-2 clarification posture;
routing to :12:3/:12:5/GOV), under the governing standard AC-12-2-1..12 +
RG-12-2-A..F as supplemented by the review package.

---

## 17. Review Acceptance — ECOS-F:12:2 Sub-Lattice Determination COMPLETE · ACCEPTED (2026-12-01)

**Review act received and filed verbatim:**
`AUTHORITY-ECOS-F-12-2-REVIEW-01.md` (Tranche-12 directory).
Classification: Architectural Determination Review; effect EFFECTUAL
UPON ISSUE.

**Checklist disposition:** AC-12-2-1..12 SATISFIED (AD-12-2-RC-1);
RG-12-2-A..F ANSWERED (AD-12-2-RC-2) — no review-gate remains
unresolved.

**Core determinations now effective:**

- **SL-1 ACCEPTED WITH CLARIFICATION** — Sub-Lattices do not exist as
  first-class topology primitives; the determination is topology-plane
  only and shall not be interpreted as covering Addressable Knowledge
  Spaces, Visibility Domains, Governed Knowledge Spaces or Collaboration
  Scopes (those remain open subjects).
- **SL-2 ACCEPTED** — no evaluated candidate satisfies N-2 (Node Test).
- **SL-3 ACCEPTED** — authority does not live in sub-lattices, runtime
  boundaries, collections, families, bridges or nesting (consistent with
  TR-10/DT-1/DT-2/DT-6).
- **SL-4 ACCEPTED WITH CLARIFICATION** — C-1 resolved at the topology
  plane; addressable-space interpretations remain valid future review
  subjects.
- **SL-5 ACCEPTED** — C-2 RESOLVED-BY-REFERENCE; supersession chain
  accepted; contradiction no longer active.
- **SL-6 ACCEPTED WITH CLARIFICATION** — collections are governed
  reference structures; "Collection as Structure" vs "Collection as
  Governed Surface" are perspective layers on the same object class, not
  competing ontology claims.
- **SL-7 ACCEPTED** — sub-lattice addressability remains :12:3's
  responsibility.
- **SL-8 ACCEPTED** — the sub-lattice component of TR-1 is dissolved;
  the remaining component (node concerns lifted across trust boundaries)
  routes to :12:7.

**Addendum findings accepted:** AS-1..AS-4 (RF-12-2-4); VD-1..VD-3
(RF-12-2-5); RB-1 (RF-12-2-6).

**New Authority determinations (AD-12-2-R1..R18):** Addressable
Knowledge Space is a legitimate architectural concern and ≠ Topology
Node (R1/R2), survives review and is routed for further determination
(R3); Visibility/Addressability/Governance remain separate concerns, no
merged construct created (R4); any elevation of Governed Knowledge Space
remains future work (R5); RBAC/permission/audit models remain GOV-owned,
no F:12 ownership (R6); **TD-7R adopted (R7)** — "sub-lattice" may
continue in the restricted Addressable Governed Knowledge Space sense
only as explicitly-identified locator-/organisation-/visibility-plane
usage, never implying Authority Domain, Topology Node or Federation
Participant (R8); **routing: Addressable Knowledge Space → :12:3 (R9);
elevation question → :12:5 (R10); visibility → already governed by
ADR-0133 (R11); RBAC/audit → GOV (R12)**; **AC-2 DETERMINED NEGATIVE
(R13)**; AC-1/TR-1 remains OPEN, routing to :12:7 (R14).

**Contradiction closures (AD-12-2-R17): C-1 CLOSED; C-2 CLOSED** — the
first two contradiction-register entries closed by accepting Authority
act per AD-12-0-R2. Status: **ECOS-F:12:2 COMPLETE · ACCEPTED**
(AD-12-2-R16); Addressable Knowledge Space established as a valid
future review subject without overturning the accepted topology model
(AD-12-2-R18).

**Propagation:** review act filed verbatim; DECOR dated entry appended
and staging mirror re-promoted; INDEX refresh 135 recorded.

**Posture:** documentation-only; Lattice `56e0536` clean; Register
Revision 14 unchanged; thirteen standing pauses UNLIFTED; RM-12 no
Register mutation; no pause lifted; protected concept Topology untouched;
C-3 untouched (:12:7); tranche posture CHARTER RATIFIED · ACTIVE;
:12:0, :12:1 and :12:2 COMPLETE · ACCEPTED.

**Successor (SD-12-2-R1): AUTHORITY-ECOS-F-12-3-COMMISSION-01** —
Addressing and Discovery Determination, which shall explicitly consume
AS-1..AS-4, TD-7R and AD-12-2-R9 (SD-12-2-R2); Collaboration Boundary
Determination shall explicitly consume VD-1..VD-3 and AD-12-2-R10
(SD-12-2-R3). No :12:3 commission has been issued at the time of this
record; execution awaits the Authority act.

## 18. Work-Unit Execution — ECOS-F:12:3 Addressing and Discovery Determination EXECUTED (2026-12-01)

**Commission received:** AUTHORITY-ECOS-F-12-3-COMMISSION-01 filed
verbatim in the Tranche-12 directory. Status becomes ECOS-F:12:3 OPEN
FOR EXECUTION; this record marks execution COMPLETE at deliverable
grade.

**Inputs consumed:** the full mandatory set — DT-1..DT-7, N-1/N-2/N-5,
TD-1..TD-7R (Annex D v2), AS-1..AS-4 and VD-1..VD-3 (consumed per
SD-12-2-R2/R3), AD-12-2-R1..R3/R9, C-6, C-7, C-8, TR-4, TR-10, TR-13 —
plus the supporting estate: ADR-0151 and ADR-0152 (ratified grade),
ADR-0129, ADR-0130, ADR-0133 (ratified), ADR-0142 D-4, IA-02, IA-03,
IA-04 (candidate grade), the F:9 discovery estate (Discovery Scope
F:9.2, F:9.6, §18), the F:8 collection estate (F8-D7, F8-D9; §C-R1
supersession chain via knowledge-foundations.md Addendum C), the F:11
exchange estate (§5, F11-FC12), the RIA baselines (RIA-03/04/05/07/
08/10), the RegistryHub and registry-families analyses (fenced as
:12:4 inputs), PSU-004/PSU-007, and the F:10 deferral instruments
(F10-OQ1/F10-FC8).

**Determinations produced (review-ready; ineffective until the
accepting act, charter §5.3; AD-12-0-R2 closure discipline applies to
all contradiction dispositions):**

- **AM-1..AM-8 (d1 addressability model)** — the four-layer L1..L4
  model (ADR-0152 D-A) adopted as the addressability architecture; an
  address is a locator-plane (L3) operational construct, never
  authoritative; the determinism-of-intent test governs scheme-shaped
  classification (wildcard forms are L4 discovery expressions —
  RIA-07 confirmed); the authority designation is the locator's only
  authority-bearing component, a reference to authority never a grant
  (RIA-10/RIA-08 confirmed); locator depth is presentation-class,
  never authority-class (W-1 dispositioned; RIA-04 confirmed); no
  scheme vocabulary adopted, registry-side ownership fenced to :12:4
  (AM-6); **C-6 RESOLVED** (AM-7 — identity remains opaque and
  location-independent; ownership participates in addressing only as
  the L3 authority designation; RIA-05 not adopted); the identity /
  reference / locator / discovery-expression relationship and
  conversion rules fixed with FR-CAN-1 failure classes only (AM-8).
- **DM-1..DM-10 (d2 discovery model)** — the discovery chain fixed and
  non-reorderable (governance filter → collection filter → discovery
  within Discovery Scopes → ranked candidate set with monotonic
  narrowing → candidate→resolution handoff → reference resolution);
  **TR-4 RESOLVED** (DM-2 — visibility-first sequencing adopted; the
  charter assumption "discovery derives from addressing" amended to
  discovery-derives-from-visibility-governed-scope, locators
  constructed at resolution); discovery cannot occur without
  visibility evaluation — fail-closed at every contributing node,
  never delegated (DM-3, AQ-6 NO); visibility exists without
  discovery (DM-4, AQ-7 YES); discovery-expression boundary L4, no
  grammar adopted (ADR-DISC-01 venue stands — DM-5); Discovery Scope
  first-class with the ACA-10 fail-closed/degradation plane split
  (DM-6); candidate-set rules and exchange provenance, no tenth
  surface (DM-7); collections optional accelerators never mandatory
  boundaries (ADR-0125 D-9), F8-D7 retained, F8-D9 collection
  discovery routed to :12:4, the collection-model §9 strong reading
  NOT adopted (DM-8, AQ-9); the IA-estate discovery-time access-
  control gap recorded as an F:13 alignment observation, the ratified
  governance filter governing (DM-9); cross-fabric discovery only via
  Exchange, participation lattice-level never node-level, federation
  and mesh fenced to :12:6/:12:7 (DM-10).
- **AKS-1..AKS-6 (d3 Addressable Knowledge Space)** — the space is a
  COMPOSITION of ratified constructs (authority designation +
  locator-layer scope context + namespace-path organisation +
  discovery scope bounds + collection-derived visibility filters —
  AKS-1, AQ-3); NOT a first-class architectural construct — it fails
  the N-2 admission discipline and DT-6 reduction, presenting as a
  derived named view at the locator/organisation/visibility planes
  (AKS-2, AQ-4, RG-12-3-E NO); first-class REJECTED, composition
  ADOPTED, addressing-surface YES as its primary architectural
  identity (AKS-3); representation by locator-layer scoping
  composition without violating DT-1/DT-2/DT-6, with the review
  examples decomposed onto ratified layers (AKS-4, AQ-10); the
  elevation question remains routed to :12:5 with :12:3 recording no
  addressing need requires elevation (AKS-5); "Addressable Knowledge
  Space" canonical, "sub-lattice" retired in new records (AKS-6).
- **VG-1..VG-5 (d4 visibility and governance)** — visibility,
  addressability and governance remain separate concerns, no merged
  construct (VG-1, AQ-5); evaluation ordering governance → visibility
  → discovery → addressing/resolution → retrieval with the ACA-10
  fail-closed/degradation posture (VG-2); **C-8 RESOLVED-BY-LAYER-
  SEPARATION** (VG-3 — a weak reference is a verification-state
  attribute of an L2 reference (Unresolved/Ambiguous outcomes), never
  meaning multiplicity; the registry remains arbiter of canonical
  meaning, one canonical entry per meaning; candidate sets are L4,
  never persisted; resolution loud-failing; T-5 dissolved, T-6
  answered); VD-1..VD-3 confirmed with convergence on existing
  objects, elevation → :12:5 (VG-4); TR-13 digest-depth obligation
  discharged, standing for :12:4 onward (VG-5).
- **AA-1..AA-6 (d5 authority and addressability)** — addressing
  implies no authority beyond designation-by-reference; namespace
  delegation is an authority act, never syntax (AA-1, AQ-11);
  discovery implies no authority and cannot self-authorise (AA-2,
  AQ-12); the issuance posture is DETERMINED apophatically — identity
  exists by declaration, no issuer architecturally required
  (ADR-0151 D-5, preserving IP-5/IP-6) — while positive issuance
  mechanics are DEFERRED (F10-OQ1/F10-FC8; GOV) (AA-3, AQ-13); **C-7
  RESOLVED-BY-RECONCILIATION** (AA-4 — ADR-0151 D-5 located as the
  later ratified reconciliation record; the ADR-0142 D-4 reservation
  narrowed not overturned; the residual positive question recorded,
  not dissolved; T-4 confirmed, T-1 residual dissolved); **TR-10
  addressability-layer disposition delivered** (AA-5 — consolidated
  where-authority-does/does-not-live register for the addressing and
  discovery layers: authority does not live in identity tuples,
  references, locators, addresses, addressable segments, Fabric
  Scope, namespace syntax, discovery expressions, scopes, candidate
  sets or analytics observations; authority DOES live in authority
  domains via recorded acts, at the address plane only via explicit
  designation and explicit authority acts, and at the discovery plane
  only via recorded governance decisions; TR-10 remains OPEN for
  :12:5/:12:7); C-6 cross-reference adopted (AA-6).

**Contradiction dispositions (review-ready):** C-6 RESOLVED (AM-7);
C-7 RESOLVED-BY-RECONCILIATION (AA-4); C-8 RESOLVED-BY-LAYER-
SEPARATION (VG-3). No contradiction closes except via the accepting
review act (AD-12-0-R2). TR-4 resolved (review-ready); TR-10 narrowed
at this layer and OPEN for :12:5/:12:7; TR-13 carried as a standing
discipline.

**Commission compliance:** AC-12-3-1..10 all SATISFIED (d6 §2);
RG-12-3-A..G all answered (d6 §3); AQ-1..13 all answered (execution
record §2); authority-axis completeness test satisfied throughout
(AD-12-C-4/RF-12-0-6).

**Restrictions observed (commission §10):** no registry-architecture,
collaboration-boundary, federation, mesh, F:13-posture or protected-
concept-topology determination; no implementation — documentation-
only, zero code, Lattice `56e0536` clean; DT-1/DT-2/DT-6 unviolated;
no pause lifted; Register untouched (Revision 14); no new record
class; bare-word "topology" discipline and TD-7R observed throughout.

**Posture:** ECOS-F:12:3 EXECUTED (deliverables D-1..D-6, execution
record and deliverables-all filed in the Tranche-12 directory); all
determinations review-ready; tranche CHARTER RATIFIED · ACTIVE;
:12:0, :12:1 and :12:2 COMPLETE · ACCEPTED.

**Successor:** AUTHORITY-ECOS-F-12-3-REVIEW-01 — the review shall
disposition C-6/C-7/C-8, record TR-4, record the issuance deferral,
note the DM-9 F:13 alignment observation, and confirm the d6 §4
handoffs; subject to acceptance, the next eligible activity is
AUTHORITY-ECOS-F-12-4-COMMISSION-01 (Registry Architecture Review).

## 19. Review Acceptance — ECOS-F:12:3 Addressing and Discovery Determination COMPLETE · ACCEPTED (2026-12-01)

**Review act received and filed verbatim:**
`AUTHORITY-ECOS-F-12-3-REVIEW-01.md` (Tranche-12 directory).
Classification: Architectural Determination Review; effect EFFECTUAL
UPON ISSUE.

**Checklist disposition:** AC-12-3-1..10 SATISFIED (RF-12-3-1);
RG-12-3-A..G ANSWERED (RF-12-3-2) — no review gate remains
unresolved.

**Core determinations now effective:**

- **AM-1 ACCEPTED** — the four-layer model (L1 Identity / L2 Reference
  / L3 Locator / L4 Discovery Expression) becomes the governing
  addressability architecture of Lattice 1.0.
- **AM-2 ACCEPTED** — an Address is an L3 locator-plane construct and
  possesses no semantic or authority-bearing standing.
- **AM-3 ACCEPTED** — classification of scheme-shaped forms governed by
  Determinism of Intent; wildcard-bearing expressions are Discovery
  Expressions regardless of surface syntax.
- **AM-4 ACCEPTED** — authority designation remains "reference to
  authority, never a grant of authority".
- **DM-1 ACCEPTED** — the discovery chain is fixed and non-reorderable:
  Governance → Visibility → Discovery → Addressing/Resolution.
- **DM-2 ACCEPTED; TR-4 RESOLVED (AD-12-3-R1)** — the governing
  discovery posture becomes "discovery derives from visibility-governed
  scope; locators are constructed at resolution"; the earlier
  assumption that discovery derives from addressing is superseded.
- **DM-3/DM-4 ACCEPTED** — discovery requires visibility evaluation;
  visibility does not require discovery.
- **DM-5..DM-10 ACCEPTED** — the estate now possesses a coherent
  discovery model (no discovery grammar adopted — ADR-DISC-01 venue
  stands; Discovery Scope first-class; candidate-set monotonic
  narrowing with exchange provenance; collections optional accelerators
  never mandatory boundaries; cross-fabric discovery only via Exchange).

**Addressable Knowledge Space determinations (AD-12-3-R2..R5):** the
space EXISTS (R2); it is NOT a Topology Node (R3); it is a composition
of existing ratified constructs with no new architectural primitive
introduced (R4); AKS-1..AKS-4 accepted (RF-12-3-11..13) — such spaces
survive as locator-/organisation-/visibility-plane groupings without
topology-node standing; **the Elevation Question remains OPEN and
routed to :12:5 Collaboration Boundary Determination (R5)**.

**Visibility and governance:** VG-1 accepted — visibility,
addressability and governance remain separate concerns; VG-2 accepted —
the governance-first evaluation order becomes governing programme
posture; VG-4 accepted — VD-1..VD-3 remain valid and are carried
forward unchanged (RF-12-3-14..16).

**Contradiction closures (AD-12-3-R6..R8, R18): C-6 CLOSED (RESOLVED —
identity remains opaque and location-independent; ownership
participates only through authority designation); C-7 CLOSED
(RESOLVED-BY-RECONCILIATION — identity exists by declaration; issuance
mechanics remain deferred); C-8 CLOSED (RESOLVED-BY-LAYER-SEPARATION —
weak references carry verification state; the registry remains arbiter
of canonical meaning).** Three further contradiction-register entries
closed by accepting Authority act per AD-12-0-R2.

**Authority determinations (RF-12-3-17; AD-12-3-R9..R12):** AA-1..AA-6
accepted; addressing creates no authority and discovery creates no
authority (R9); the Authority Designation is the sole authority-
referencing construct of the address layer — it references authority
and never grants it (R10); **TR-10 materially narrowed at the
addressing and discovery layer (R11) and REMAINS OPEN, routing to
:12:5, :12:7 and GOV (R12)** — the positive authority-attribution
problem remains unresolved.

**Terminology (AD-12-3-R13..R15):** AKS-6 adopted; "Addressable
Knowledge Space" is the preferred term; "Sub-Lattice" remains retired
in new records except where explicitly scoped as locator-/organisation-/
visibility-plane usage under TD-7R.

**Status:** **ECOS-F:12:3 COMPLETE · ACCEPTED (AD-12-3-R17)**;
**Addressing and Discovery DETERMINED (AD-12-3-R19)**; the determination
estate accepted (AD-12-3-R16).

**Propagation:** review act filed verbatim; DECOR dated entry appended
and staging mirror re-promoted; INDEX refresh 137 recorded.

**Posture:** documentation-only; Lattice `56e0536` clean; Register
Revision 14 unchanged; thirteen standing pauses UNLIFTED; RM-12 no
Register mutation; no pause lifted; protected concept Topology
untouched; tranche posture CHARTER RATIFIED · ACTIVE; :12:0, :12:1,
:12:2 and :12:3 COMPLETE · ACCEPTED. Contradiction register: C-1, C-2,
C-6, C-7, C-8, C-11 CLOSED; C-3 (:12:7) and the remainder remain active
per AD-12-0-R2; TR-4 resolved; TR-10 narrowed and open (:12:5/:12:7/
GOV); TR-13 carried.

**Successor (SD-12-3-R1): AUTHORITY-ECOS-F-12-4-COMMISSION-01** —
Registry Architecture Review, which shall explicitly consume AM-6, DM-8,
DM-10, AA-5 and AKS-1..AKS-5 (SD-12-3-R2); Collaboration Boundary
Determination shall explicitly consume AKS-5, VD-1..VD-3, AD-12-3-R5 and
AD-12-3-R12 (SD-12-3-R3). No :12:4 commission has been issued at the
time of this record; execution awaits the Authority act.

## 20. Work-Unit Execution — ECOS-F:12:4 Registry Architecture Review EXECUTED (2026-12-01)

**Commission received:** AUTHORITY-ECOS-F-12-4-COMMISSION-01 filed
verbatim in the Tranche-12 directory. Status becomes ECOS-F:12:4 OPEN
FOR EXECUTION; this record marks execution COMPLETE at deliverable
grade.

**Inputs consumed:** the full mandatory set — AM-6, DM-8, DM-10, AA-5,
AKS-1..AKS-5 (consumed per SD-12-3-R2) — plus the supporting estate:
F12-RFC-REG-01 (anchor deferred concern, DC-1), ADR-0158 and ADR-0159
(ratified 2026-11-26), F8-D9, the Registry Families pre-concern
analysis (RA-01..RA-03), the Registry Identity and Addressability
analysis (RIA-02, RIA-05), the RegistryHub topology analysis, the
Nested Lattice Registry Hierarchy analysis (W-6; Conditions 2a/2b),
IA-09 (candidate grade; §1.4 fenced to :12:7 as C-3), IA-03 and IA-04
(candidate grade), the Knowledge Ontology, the Collection Model and the
Discovery Model. TR-5 evidence recovery performed; AC-4 (UNPROVEN,
routed :12:4) discharged.

**Determinations produced (review-ready; ineffective until the
accepting act, charter §5.3; AD-12-0-R2 closure discipline applies to
all contradiction dispositions):**

- **REG-1..REG-5 (d1 registry definition)** — a registry is the
  governed meaning-plane surface of an Authority Domain (REG-1);
  responsibilities fixed (REG-2: canonical-meaning holding, declaration
  admission, conformance/revision gating, collection-discovery support
  per F8-D9, scheme/routing declaration, taxonomy holding);
  non-responsibilities fixed (REG-3: no authority creation, no trust
  verdicts, no federation engagement, no visibility/mesh doctrine, no
  identity issuance, no ontology authorship); relationship map to
  collections, Authority Domains and Addressable Knowledge Spaces
  recorded (REG-4); RegistryHub posture: entrypoint role architectural,
  hub component implementation, LocalOnly/LocalPreferred intra-domain,
  MeshPreferred/MeshRequired fenced to :12:6/:12:7 (REG-5).
- **REG-6..REG-9 (d2 registry families)** — Registry Families EXIST as
  governance constructs under the ADR-0158 D-1 two-sense reconciliation
  (REG-6); family authority is TM-1 delegated definition authority
  only, with the never-transfer triad and families-own-nothing doctrine
  (REG-7); ownership model: domain-owned default, no nesting by
  default, split ownership prohibited, deviations only by explicit
  governance declaration (nested-lattice Condition 2b), RA-02
  family-ownership reading NOT adopted (REG-8); ADR-0159 consumed as
  ratified federation input fenced to :12:6, D-2 layer-consistent with
  :12:2/TD-7R (REG-9).
- **REG-10..REG-13 (d3 registry authority)** — registry architecture
  introduces NO new authority surface; the registry is an exercise
  point of the owning domain's authority (REG-10; authority-axis test
  satisfied); registry authority vs registry trust separated (REG-11);
  TR-10 narrowed at the registry layer — authority is domain-
  attributable through the registry, mandate-declaration residual OPEN
  routing to :12:5/:12:7/GOV (REG-12); IA-09 consumed — §3.2/§3.3
  aligned, §1.4 Mesh Authority Principle fenced to :12:7 as C-3 (REG-13).
- **REG-14..REG-18 (d4 taxonomy and meaning)** — ontology ⊃ taxonomy ⊃
  meaning ⊃ registry layering (REG-14); meaning becomes canonical
  through governed admission at the owning registry (REG-15); taxonomy
  ownership follows authority — single-ownership default, multi-family
  holding only by explicit authority, cross-estate class assignment
  routed to :12:5 (REG-16); scheme/routing declaration posture per AM-6
  — no global grammar, enumeration deferred to F:13, version selection
  remains ADR-RES-01 (REG-17); registry architecture is INDEPENDENT of
  federation with a clean input estate enumerated for :12:6 (REG-18).
- **Dispositions (d5)** — C-4 RECLASSIFIED (record-class dissolution at
  the registry plane + ADR-0158 D-5/D-6; genuine cross-estate taxonomy
  residual → :12:5); C-5 RESOLVED-BY-LAYERED-OWNERSHIP-MODEL (REG-8
  layered model; Core-owned correct inside the single-instance
  boundary; family-owned structurally impossible); C-9
  RESOLVED-BY-RETIREMENT (formal retirement of the flattened-mirror
  assumption; reinforced by ADR-0159 D-3 and the RegistryHub verdict);
  TR-3 ADOPTED as a binding constraint (registry posture aligns with,
  never derives from, authority-boundary topology; meaning-plane
  content is topology-independent); TR-5 doctrine discharged via
  ADR-0158 ratification with a GOV records-hygiene flag for the
  unrecorded family-ownership act statement; AC-4 DISCHARGED;
  F12-RFC-REG-01 PARTIALLY DISCHARGED — two of seven capability areas
  determined, one prepared, four routed with named destinations;
  hold-for-:12:8 single closure recommended (review-ready).

**Deliverables filed:** ECOS-F-12-4-d1-registry-definition.md,
d2-registry-family-analysis.md, d3-registry-authority-analysis.md,
d4-taxonomy-and-meaning-analysis.md,
d5-contradiction-and-tension-disposition.md,
d6-determination-package.md, ECOS-F-12-4-deliverables-all.md, and this
execution record.

**Status:** ECOS-F:12:4 EXECUTED — all determinations and dispositions
review-ready and ineffective until AUTHORITY-ECOS-F-12-4-REVIEW-01
accepts.

**Propagation:** DECOR dated entry appended and staging mirror
re-promoted; INDEX refresh 138 recorded.

**Posture:** documentation-only; Lattice `56e0536` clean; Register
Revision 14 unchanged; thirteen standing pauses UNLIFTED; RM-12 no
Register mutation; no pause lifted; protected concept Topology
untouched; tranche posture CHARTER RATIFIED · ACTIVE; :12:0, :12:1,
:12:2 and :12:3 COMPLETE · ACCEPTED; :12:4 executed pending review.
Contradiction register (review-ready): C-1, C-2, C-6, C-7, C-8, C-11
CLOSED; C-4, C-5, C-9 closure recommended; C-3 (:12:7), C-10
(:12:6+:12:7), C-12 (:12:8) active per AD-12-0-R2. TR-10 narrowed and
open; AC-4 discharged; AC-1 and AC-5 remain open per SD-12-1-R3.

**Successor (SD-12-4-1): AUTHORITY-ECOS-F-12-4-REVIEW-01** — the
review shall answer RG-12-4-A..G (d6 §3) and, subject to outcome,
permit AUTHORITY-ECOS-F-12-5-COMMISSION-01 (Collaboration Boundary
Determination), which shall consume AKS-5, VD-1..VD-3, AD-12-2-R10,
AD-12-3-R5, AD-12-3-R12 plus the :12:4 cross-estate handoffs (C-4
residual; cross-estate registry relationships; Chorais interoperability)
recorded in d6 §4.

## 21. Review Acceptance — ECOS-F:12:4 Registry Architecture Review COMPLETE · ACCEPTED (2026-12-01)

**Review act received:** AUTHORITY-ECOS-F-12-4-REVIEW-01 filed verbatim
in the Tranche-12 directory. Effect: EFFECTUAL UPON ISSUE. Checklist
disposition: AC-12-4-1..10 SATISFIED (RF-12-4-1); RG-12-4-A..G
ANSWERED (RF-12-4-2) — no review gate remains unresolved.

**Registry determinations now effective:** REG-1 accepted — a Registry
is the governed meaning-plane surface of an Authority Domain
(RF-12-4-3); REG-2 responsibilities and REG-3 non-responsibilities
accepted, the latter adopted as governing constraints (RF-12-4-4/-5;
AD-12-4-R1); REG-6 accepted — Registry Families exist as governance
constructs (RF-12-4-6); REG-7 accepted — families own nothing, grant
nothing, transfer nothing (RF-12-4-7); REG-8 accepted — the ownership
model becomes Domain-Owned by Default / Explicit Governance
Declaration for exceptions / Split Ownership Prohibited (RF-12-4-8;
AD-12-4-R2); REG-10 accepted — Registry Architecture introduces NO NEW
AUTHORITY SURFACE (RF-12-4-9); REG-11 accepted — Registry Trust and
Registry Authority remain distinct concepts (RF-12-4-10); **AD-12-4-R3:
Registry Authority = Exercise Point, not Authority Source** — the
registry exercises the authority of the owning domain and creates none
of its own; REG-14 accepted — Ontology ⊃ Taxonomy ⊃ Meaning ⊃ Registry
Holdings layering adopted (RF-12-4-12); REG-15 accepted — meaning
becomes canonical through governed admission at the owning registry
(RF-12-4-13); REG-16 accepted — taxonomy ownership follows authority
(RF-12-4-14). REG-12 accepted — TR-10 materially narrowed at the
registry plane (RF-12-4-11).

**Contradiction register:** **C-4 RECLASSIFIED (AD-12-4-R4)** — no
longer an intra-registry conflict; the remaining unresolved question
becomes Cross-Estate Taxonomy Assignment, routed to :12:5; C-4 remains
ACTIVE through its cross-estate residual (AD-12-4-R18). **C-5 CLOSED
(RESOLVED-BY-LAYERED-OWNERSHIP-MODEL, AD-12-4-R5/R17)**. **C-9 CLOSED
(RESOLVED-BY-RETIREMENT, AD-12-4-R6/R17)**.

**Tension determinations:** **TR-3 ADOPTED as a binding standing
constraint (AD-12-4-R7)** — Registry Architecture aligns with
Authority-Boundary Topology; it does not derive from it. **TR-5
DOCTRINALLY DISCHARGED (AD-12-4-R8)** — remaining records-hygiene note
routed to GOV; no architectural work remains. **TR-10 REMAINS OPEN
(AD-12-4-R9)** — narrowed but unresolved; route remains :12:5, :12:7,
GOV.

**Assumption register:** **AC-4 DISCHARGED (AD-12-4-R10)** — Registry
Architecture now aligns cleanly with authority topology.

**F12-RFC-REG-01:** PARTIALLY DISCHARGED (AD-12-4-R11) — 2 capability
areas determined, 1 prepared, 4 routed; final closure adopted to occur
at :12:8 rather than through intermediate closures (AD-12-4-R12).

**Status:** **ECOS-F:12:4 COMPLETE · ACCEPTED (AD-12-4-R15)**;
**Registry Architecture DETERMINED (AD-12-4-R16)**; the Registry
Architecture and Taxonomy and Meaning estates accepted
(AD-12-4-R13/R14).

**Propagation:** review act filed verbatim; DECOR dated entry appended
and staging mirror re-promoted; INDEX refresh 139 recorded.

**Posture:** documentation-only; Lattice `56e0536` clean; Register
Revision 14 unchanged; thirteen standing pauses UNLIFTED; RM-12 no
Register mutation; no pause lifted; protected concept Topology
untouched; tranche posture CHARTER RATIFIED · ACTIVE; :12:0, :12:1,
:12:2, :12:3 and :12:4 COMPLETE · ACCEPTED. Contradiction register:
C-1, C-2, C-5, C-6, C-7, C-8, C-9, C-11 CLOSED; C-4 active through its
cross-estate residual (:12:5); C-3 (:12:7), C-10 (:12:6+:12:7), C-12
(:12:8) active per AD-12-0-R2. TR-3 adopted as binding constraint;
TR-5 doctrinally discharged (GOV records-hygiene note); TR-10 narrowed
and open (:12:5/:12:7/GOV); AC-4 discharged; AC-1 and AC-5 remain open
per SD-12-1-R3.

**Successor (SD-12-4-R1): AUTHORITY-ECOS-F-12-5-COMMISSION-01** —
Collaboration Boundary Determination, which shall consume AKS-5,
VD-1..VD-3, AD-12-3-R5, AD-12-3-R12, the C-4 residual, the TR-10
residual and the F12-RFC-REG-01 residual areas (SD-12-4-R2);
Collaboration Boundary Determination becomes the primary owner of the
remaining Cross-Estate Authority, Cross-Estate Ownership, Governed
Knowledge Space and Boundary questions (SD-12-4-R3). No :12:5
commission has been issued at the time of this record; execution
awaits the Authority act.

## 22. Work-Unit Execution — ECOS-F:12:5 Collaboration Boundary Determination EXECUTED (2026-12-01)

**Commission received:** AUTHORITY-ECOS-F-12-5-COMMISSION-01 filed
verbatim in the Tranche-12 directory. Status becomes ECOS-F:12:5
COLLABORATION BOUNDARY DETERMINATION IN PROGRESS / OPEN FOR
EXECUTION; this record marks execution COMPLETE at deliverable grade.

**Inputs consumed:** the full mandatory set — AKS-1..AKS-5, VD-1..VD-3,
AD-12-3-R5, AD-12-3-R12, REG-4, REG-7, REG-8, REG-10, REG-16 — plus
the supporting estate: F12-RFC-REG-01 (anchor deferred concern, DC-1),
the C-4 residual (AD-12-4-R4/R18), the TR-10 residual (REG-12;
AD-12-3-R12; AD-12-4-R9), TR-2, TR-6 and TR-11 (tension register,
:12:0-d5, full-record grade), AC-5 (AUTHORITY-ECOS-F-12-1-REVIEW-01
§9), ADR-0133, ADR-0134, ADR-0135, ADR-0155, ADR-0157, ADR-0158 and
ADR-0159 (all ratified, consumed at ratified grade), the Knowledge
Exchange Model (F:11 estate), the Governance Model (F:7 estate), the
Service Nomenclature and Stewardship Model, the Collection Model and
the Discovery Model. The commission's DP-12-5-1..DP-12-5-10 decision
principles applied as binding evaluation disciplines throughout.

**Determinations produced (review-ready; ineffective until the
accepting act, charter §5.3; AD-12-0-R2 closure discipline applies to
all contradiction and tension dispositions):**

- **CB-1..CB-7 (d1 collaboration boundary model)** — a Collaboration
  Boundary IS the authority boundary (DT-1) viewed from the
  relationship plane, a descriptive plane and not a new construct
  (CB-1); collaboration is governed crossing between independently
  governed Authority Domains via recorded instruments, with three
  necessary elements and revocability (CB-2); collaboration is not
  federation, not a topology construct (authority-boundary sense), not
  trust, not visibility, not a mechanism, not a new primitive (CB-3);
  participants and the eight-instrument set I-1..I-8 fixed, each with
  an explicit authority/ownership/visibility/governance model (CB-4;
  SC-12-5-6 compliance); collaboration CAN occur without federation
  (CB-5) and without discovery (CB-6); relationship map for Authority
  Domain / AKS / Collection / Registry Family (CB-7).
- **AB-1..AB-5 (d2 authority boundary analysis)** — the local-authority
  inventory L-1..L-7 never crosses (AB-1); the reference inventory
  R-1..R-7 crosses as evidence and designation only (AB-2); the
  never-transfer set (ratified triad plus canonical meaning, acceptance,
  visibility doctrine, prohibited-set delegation) (AB-3); the TR-10
  instrument-attribution doctrine — every collaboration instrument
  names its declaring Authority Domain, an unattributed instrument is
  VOID, achieving the estate's first plane-wide positive attribution
  inventory, with the mandate/declaration-mechanics residual routing
  to GOV/:12:7 (AB-4); delegation is a governance permission, not a
  collaboration instrument (AB-5).
- **E-1..E-5 (d3 addressable knowledge space evaluation)** — the
  DP-12-5-7 elevation test run explicitly: the composition does not
  fail, no new capability appears, no contradiction requires elevation
  (E-2); the Addressable Knowledge Space REMAINS A COMPOSITION and is
  NOT elevated to first-class, answering the AD-12-2-R10/AD-12-3-R5
  routed elevation question NEGATIVE and confirming AKS-2/AD-12-2-R2
  (E-3); Governed Knowledge Space and Visibility Domain — same test,
  NOT ELEVATED; instruments may name compositions as TARGETS without
  elevating them, targetability never creates authority (E-4); VD-1..VD-3
  confirmed at the collaboration layer with VD-3's open elevation
  question answered (E-5).
- **XE-1..XE-5 (d4 cross-estate ownership analysis)** — the Lattice ↔
  Chorais boundary IS an authority boundary (DT-1) and the two estates
  are independently governed, with the five DP-12-5-9 elements answered
  (XE-1); cross-estate taxonomy-class assignment operates by recorded
  cross-estate governance instrument — ownership never crosses, the
  owning estate's canonical standing is preserved, fail-closed on
  conflict, no harmonisation doctrine (XE-2) — DETERMINING the C-4
  residual; cross-boundary ownership model: ownership-before-
  representation, domain-owned default extended cross-estate, split
  ownership prohibited, representations never become authoritative
  originals (XE-3); cross-estate registry relationships and Lattice ↔
  Chorais interoperability DETERMINED at the boundary layer —
  instrument-set-mediated, no super-registry or authority sub-lattice,
  realisation → F:13 (XE-4; F12-RFC-REG-01 areas 5/7); TR-11's
  architectural component DETERMINED with a documentation-workflow
  residual (XE-5).
- **Dispositions (d5)** — C-4 residual RESOLVED (recommended; XE-2
  determinate answer: the owning estate, always; cross-estate
  expressions are references); TR-10 materially narrowed at the
  collaboration layer, remains OPEN (residual → GOV/:12:7); TR-6
  RECLASSIFIED as a binding layer-separation discipline (fabric-plane
  vs registry-plane vocabularies; no cross-plane borrowing; joint
  mapping unchanged → :12:6+:12:7 through C-10); TR-11
  RESOLVED-BY-BOUNDARY-DETERMINATION (recommended) with documentation
  residual deferred; AC-5 collaboration-layer satisfaction recorded,
  UNPROVEN as a whole → :12:7; F12-RFC-REG-01 accounting updated (areas
  3, 5, 7 advanced; final closure still recommended at :12:8).
- **Register/commission naming collision recorded (d5 §4)** — the
  commission names the owned subject "TR-2 Authority Boundary
  Ambiguity"; the governing register's TR-2 is "Intra-fabric mesh
  without federation" (routed :12:7, untouched here), and the
  commission-described subject matter corresponds to register TR-11
  (routed :12:5, dispositioned). The Authority is invited to confirm
  the intended mapping at review; no register renumbering proposed.
- **SC-12-5-6 excerpt anomaly recorded** — the commission's §14
  contains an embedded SC-12-5-6 excerpt outside its numbered
  acceptance-criteria section; treated as a governing success
  criterion with a full compliance table (d6 §4); the anomaly is noted
  in the execution record.

**Deliverables filed:** ECOS-F-12-5-d1-collaboration-boundary-model.md,
d2-authority-boundary-analysis.md,
d3-addressable-knowledge-space-evaluation.md,
d4-cross-estate-ownership-analysis.md,
d5-contradiction-and-tension-disposition.md,
d6-determination-package.md, ECOS-F-12-5-deliverables-all.md, and this
execution record.

**Status:** ECOS-F:12:5 EXECUTED — all determinations and dispositions
review-ready and ineffective until AUTHORITY-ECOS-F-12-5-REVIEW-01
accepts.

**Propagation:** DECOR dated entry appended and staging mirror
re-promoted; INDEX refresh 140 recorded.

**Posture:** documentation-only; Lattice `56e0536` clean; Register
Revision 14 unchanged; thirteen standing pauses UNLIFTED; RM-12 no
Register mutation; no pause lifted; protected concept Topology
untouched; tranche posture CHARTER RATIFIED · ACTIVE; :12:0, :12:1,
:12:2, :12:3 and :12:4 COMPLETE · ACCEPTED; :12:5 executed pending
review. Contradiction register (review-ready): C-1, C-2, C-6, C-7,
C-8, C-9, C-11 CLOSED; C-4 closure recommended; C-3 (:12:7), C-10
(:12:6+:12:7), C-12 (:12:8) active per AD-12-0-R2. TR-10 narrowed and
open (GOV/:12:7); AC-1 and AC-5 remain open per SD-12-1-R3.

**Successor (SD-12-5-1): AUTHORITY-ECOS-F-12-5-REVIEW-01** — the
review shall answer RG-12-5-A..G (d6 §3) and, subject to outcome,
permit AUTHORITY-ECOS-F-12-6-COMMISSION-01 (Federation Determination),
which shall consume the :12:6 handoffs recorded in d6 §5 (the
instrument-complete collaboration estate, the never-transfer and
reference inventories, the cross-estate boundary estate, the TR-6
layer-separation discipline and the C-10 joint trust-mapping
obligation).

## 23. Review Acceptance — ECOS-F:12:5 Collaboration Boundary Determination COMPLETE · ACCEPTED (2026-12-01)

**Review act received:** AUTHORITY-ECOS-F-12-5-REVIEW-01 filed verbatim
in the Tranche-12 directory. Effect: EFFECTUAL UPON ISSUE. Checklist
disposition: AC-12-5-1..10 SATISFIED (RF-12-5-1); RG-12-5-A..G
ANSWERED (RF-12-5-2) — no review gate remains unresolved.

**Collaboration determinations now effective:** CB-1 accepted — the
Collaboration Boundary is the Authority Boundary viewed from the
Relationship Plane; no new architectural primitive is created
(RF-12-5-3); CB-2 accepted — collaboration is a governed crossing
between independently governed Authority Domains via recorded
instruments (RF-12-5-4); CB-3 accepted — collaboration is
distinguished from federation, topology, trust, visibility and
mechanism (RF-12-5-5); CB-4 accepted — the collaboration instrument
set I-1..I-8 becomes the governing collaboration model (RF-12-5-6);
CB-5/CB-6 accepted — collaboration may occur without federation and
without discovery (RF-12-5-7).

**Authority boundary determinations now effective:** AB-1 accepted —
the local-authority inventory L-1..L-7 is adopted; these authority
classes remain local and never cross a collaboration boundary
(RF-12-5-8); AB-2 accepted — the reference inventory R-1..R-7 is
adopted as evidence, designation and declared-state surfaces only
(RF-12-5-9); AB-3 accepted — the never-transfer set N-1..N-7 is
adopted as governing doctrine (RF-12-5-10); AB-4 accepted — the
instrument-attribution doctrine becomes governing programme
architecture (RF-12-5-11); **AD-12-5-R1: every Collaboration
Instrument must identify its Declaring Authority Domain — an
unattributed instrument is architecturally void**; AB-5 accepted —
delegation remains a governance permission rather than a
collaboration capability (RF-12-5-12).

**Addressable Knowledge Space determination:** the elevation test
properly executed (RF-12-5-13); **AKS REMAINS A COMPOSITION
(AD-12-5-R2)**; Governed Knowledge Space NOT ELEVATED (AD-12-5-R3);
Visibility Domain NOT ELEVATED (AD-12-5-R4); the AD-12-2-R10 /
AD-12-3-R5 routing obligation is satisfied and closed (AD-12-5-R5).

**Cross-estate determinations now effective:** XE-1 accepted — the
Lattice↔Chorais boundary is an Authority Boundary (RF-12-5-14); XE-2
accepted — cross-estate taxonomy assignment is determined; ownership
never crosses; assignments are references under recorded governance
instruments (RF-12-5-15); XE-3 accepted — the cross-boundary ownership
model is adopted; domain-owned default extends across collaboration
boundaries; split ownership remains prohibited (RF-12-5-16); XE-4
accepted — cross-estate registry relationships and interoperability
determined at the architectural boundary layer; realisation remains
future work (RF-12-5-17); XE-5 accepted — TR-11 is resolved at the
architectural layer (RF-12-5-18).

**Contradiction and tension dispositions:** **C-4 RESOLVED and CLOSED
(AD-12-5-R6/R17)** — cross-estate taxonomy assignment is now
determined; the contradiction register entry is closed. **TR-11
RESOLVED-BY-BOUNDARY-DETERMINATION (AD-12-5-R8/R18)** — the
architectural question is closed; a documentation-process residual
remains outside F:12. **TR-6 RECLASSIFIED (AD-12-5-R7/R19)** — it
becomes a standing layer-separation discipline; the remaining
trust-vocabulary mapping obligation continues through C-10, :12:6 and
:12:7. **TR-10 REMAINS OPEN (AD-12-5-R9)** — materially narrowed but
not closed; residual ownership remains :12:7 and GOV.

**Assumption register:** **AC-5 SATISFIED AT THE COLLABORATION LAYER
(AD-12-5-R10)** — the assumption remains open at mesh scope and routes
to :12:7.

**Deferred concerns:** F12-RFC-REG-01 PARTIALLY DISCHARGED
(AD-12-5-R11) — the concern remains active; final concern closure
reaffirmed → :12:8 (AD-12-5-R12).

**Flagged anomalies at review:** the commission TR-2 naming collision
(recorded in d5 §4 and the execution record) was not explicitly
dispositioned — the review lists TR-2 among reviewed subjects but
records no TR-2 act; register TR-2 (Intra-fabric mesh without
federation) remains unchanged and routed to :12:7. The SC-12-5-6
excerpt anomaly was treated as a governing success criterion; its
compliance table stands at d6 §4.

**Status:** **ECOS-F:12:5 COMPLETE · ACCEPTED (AD-12-5-R16)**; the
Collaboration Boundary, Authority Boundary and Cross-Estate Ownership
estates accepted (AD-12-5-R13/R14/R15).

**Propagation:** review act filed verbatim; DECOR dated entry appended
and staging mirror re-promoted; INDEX refresh 141 recorded.

**Posture:** documentation-only; Lattice `56e0536` clean; Register
Revision 14 unchanged; thirteen standing pauses UNLIFTED; no pause
lifted; protected concept Topology untouched; tranche posture CHARTER
RATIFIED · ACTIVE; :12:0, :12:1, :12:2, :12:3, :12:4 and :12:5
COMPLETE · ACCEPTED. Contradiction register: C-1, C-2, C-4, C-5, C-6,
C-7, C-8, C-9, C-11 CLOSED; C-3 (:12:7), C-10 (:12:6+:12:7), C-12
(:12:8) active per AD-12-0-R2. TR-3 adopted as binding standing
constraint; TR-6 reclassified layer-separation discipline; TR-11
resolved; TR-10 open Priority Item (:12:7/GOV); AC-4 discharged; AC-2
negative; AC-1 and AC-5 open (→ :12:7).

**Successor (SD-12-5-R1): AUTHORITY-ECOS-F-12-6-COMMISSION-01** —
Federation Determination, which shall explicitly consume CB-4, CB-5,
AB-1..AB-3, XE-1..XE-4, REG-18, TR-6 and the F12-RFC-REG-01 residuals
(SD-12-5-R2) and shall not revisit Topology, Addressability, Registry
Architecture or the Collaboration Boundary — those are determined
(SD-12-5-R3). No :12:6 commission has been issued at the time of this
record; execution awaits the Authority act.

## 24. Work-Unit Execution — ECOS-F:12:6 Federation Determination EXECUTED (2026-12-01)

**Commission received:** AUTHORITY-ECOS-F-12-6-COMMISSION-01 filed
verbatim in the Tranche-12 directory. Status becomes ECOS-F:12:6
FEDERATION DETERMINATION IN PROGRESS / OPEN FOR EXECUTION; this record
marks execution COMPLETE at deliverable grade.

**Inputs consumed:** the full mandatory set — CB-4, CB-5, AB-1, AB-2,
AB-3, XE-1..XE-4, REG-18 and the F12-RFC-REG-01 residuals — plus the
inherited contradiction/tension obligations C-10, TR-2 and TR-6, the
standing TR-10 Priority Item, ADR-0155, ADR-0157, ADR-0158, ADR-0159,
ADR-0130, ADR-0134 and ADR-0135 (all ratified, consumed at ratified
degree via two sub-agent full-record digests), the Knowledge Exchange
Model (F:11 estate) and the Governance Model (F:7 estate). The
commission's binding decision principles (DP-12-5-1, DP-12-5-3,
DP-12-5-4, DP-12-5-5, DP-12-5-10) applied throughout; the TR-10
four-part authority-axis statement appears in the trust plane (FT-3)
and the consolidated axis table in d6 §4.

**Determinations produced (review-ready; ineffective until the
accepting act, charter §5.3; AD-12-0-R2 closure discipline applies to
all contradiction and tension dispositions):**

- **FD-1..FD-4 (d1 federation definition)** — federation IS governed
  interaction among independent Authority Domains across an authority
  boundary (DT-1) via recorded instruments, with full local-authority
  retention, FED-4-gated engagement and a crossing ledger limited to
  the reference inventory; the authority boundary viewed from the
  PARTICIPATION plane (collaboration = relationship plane) (FD-1);
  ratified negations adopted as determination posture — federation is
  not mesh, not authority transfer, not trust federation, not
  replication, not collaboration (FD-2); the FED-4 engagement test
  becomes the governing admission discipline and satisfies the
  federation component of AD-12-1-R2 by single-domain grounding,
  sharpening the TR-2 boundary (FD-3); vocabulary disposition and
  REG-9 fence discharge (FD-4).
- **FP-1..FP-5 (d2 federation participation model)** — participants
  are Authority Domains ONLY; surfaces as sources/targets; Registry
  Families structurally only (declared state consumed); bridges are
  venues; estates participate as independent Authority Domains (FP-1);
  three fail-closed participation gates — instrument (Federation
  Agreement completes I-3), alignment (levels 0–3, Level 0 denies),
  evaluation (Layer A + intersection admission) (FP-2); the crossing
  ledger versus the never-transfer set N-1..N-7, which is extended
  unchanged to every federation pattern (FP-3); participation ≠
  acceptance ≠ trust ≠ convergence ≠ compatibility, and entrypoint
  postures with the MeshPreferred/MeshRequired federation-plane
  component determined and the mesh-dependent component fenced →
  :12:7 (FP-4); federation fails closed — FF-3/8/9/10 adopted (FP-5).
- **FE-1..FE-4 (d3 exchange and registry federation analysis)** —
  exchange is a mechanism-class family WITHIN federation, not
  federation itself; cross-fabric discovery only via Exchange (DM-10)
  (FE-1); Registry Federation is a COMPOSED BEHAVIOUR, not a
  mechanism — ADR-0157 carriage + ADR-0159 structural participation +
  ADR-0155 domain-level participation — with no registry-federation
  mechanism, participant class or authority, and RegistryHub
  federation (F11-FC12) remaining deferred (FE-2); REG-18 confirmed at
  the federation plane, no registry determination reopened (FE-3);
  cross-estate federation under the same model, no special regime,
  no super-registry or authority sub-lattice (FE-4).
- **FT-1..FT-4 (d4 trust and governance alignment analysis)** —
  Governance Alignment is the structural precondition of federated
  capability (gate G-2), levels 0–3, not merger, per-party records,
  crosses as evidence only (FT-1); the C-10 trust-object mapping
  DETERMINED — Vocabulary A (fabric-plane trust, ADR-0134) and
  Vocabulary B (registry-plane trust, ADR-0157) are parallel and
  non-interchangeable, mapped BY TRUST OBJECT under binding
  discipline M-1..M-4 (name the plane; never merge; map by object,
  never borrow; keep taxonomies separate); the mapping is
  plane-independent and :12:7 is bound to apply it (FT-2); federation
  trust posture — agreement-anchored, event-evolved, non-transitive;
  bridge four-leg graph with no aggregates; attribution extended to
  every federation instrument (FT-3); Governance Model consumed by
  reference, governance mechanics remain GOV-owned (FT-4).
- **Dispositions (d5)** — C-10 RESOLVED-BY-TRUST-OBJECT-MAPPING
  (recommended; the mapping is determined here and applied at :12:7);
  TR-6 RESOLVED (recommended; completes the :12:5 reclassification
  chain); TR-2 DEFERRED with route :12:7 confirmed and sharpened
  (FD-3); TR-10 REMAINS OPEN as Priority Item, narrowed, route GOV +
  :12:7; AC-1 federation component satisfied, mesh component UNPROVEN
  → :12:7; F12-RFC-REG-01 updated — area 1 (Registry Federation)
  disposed as composed behaviour, area 4 (Cross-Registry Discovery)
  framed at the federation layer without protocol, final closure →
  :12:8 reaffirmed. No commission/register naming collision this unit
  (commission §7 TR-2 text matches register TR-2 exactly, unlike
  :12:5). Projected register state recorded at d5 §7.
- **Consolidation (d6)** — determination register (FD/FP/FE/FT);
  AC-12-6-1..10 all SATISFIED; RG-12-6-A..G all ANSWERED;
  authority-axis consolidation; handoffs to :12:7 (C-3, TR-1 and
  TR-10 residuals, FT-2 application, mesh fence), :12:8 (F12-RFC-REG-01
  closure), F:13 (realisation), GOV and Annex D; restriction
  compliance (commission §13); TR-13 digest-depth statements.

**Restrictions held:** no mesh determination and no C-3 resolution
(the Mesh Authority Principle is nowhere invoked); no implementation,
no protocol specification, no runtime topology; no F:13 authority;
protected-concept Topology untouched; DT-1/DT-2/DT-6 unviolated;
registry architecture not reopened (SD-12-5-R3 honoured); no new
record class; no pause lifted (thirteen standing pauses UNLIFTED);
Register untouched (Revision 14); all closures review-ready only
(AD-12-0-R2).

**Propagation:** this session log §24; DECOR dated entry +
staging-mirror re-promotion; INDEX refresh 142.

**Posture:** documentation-only; zero code change; Lattice `56e0536`
clean; Register Revision 14 unchanged; thirteen pauses UNLIFTED;
:12:0..:12:5 COMPLETE · ACCEPTED; :12:6 EXECUTED pending review;
charter ratified ACTIVE. Contradiction register (review-ready):
C-1, C-2, C-4, C-5, C-6, C-7, C-8, C-9, C-11 CLOSED; C-10
closure-recommended (:12:6); C-3 (→:12:7), C-12 (→:12:8) open; TR-2
deferred (→:12:7, sharpened); TR-6 closure-recommended; TR-10 OPEN
Priority Item (→GOV/:12:7); TR-3 standing constraint; AC-4
discharged; AC-2 negative; AC-1 and AC-5 open (→ :12:7).

**Successor (SD-12-6-1): AUTHORITY-ECOS-F-12-6-REVIEW-01** — the
review shall answer RG-12-6-A..G and disposition the C-10 and TR-6
closure recommendations. Subject to review outcome, the next eligible
activity is AUTHORITY-ECOS-F-12-7-COMMISSION-01 — Mesh Determination,
which inherits C-3, the TR-1 residual, the TR-10 residual and the
federation determinations, and shall apply the FT-2 trust-object
mapping discipline M-1..M-4 (SD-12-6-3). No :12:6 review has been
issued at the time of this record; the work unit awaits the Authority
act.

## 25. Review Acceptance — ECOS-F:12:6 Federation Determination COMPLETE · ACCEPTED (2026-12-01)

**Review act received:** AUTHORITY-ECOS-F-12-6-REVIEW-01 filed verbatim
in the Tranche-12 directory. Effect: EFFECTUAL UPON ISSUE. Checklist
disposition: AC-12-6-1..10 SATISFIED (RF-12-6-1); RG-12-6-A..G
ANSWERED (RF-12-6-2) — no review gate remains unresolved.

**Federation determinations now effective:** FD-1 accepted —
federation is governed interaction among independent Authority
Domains across an authority boundary via recorded instruments
(RF-12-6-3); FD-2 accepted — federation is distinct from mesh,
authority transfer, trust federation, replication, aggregation and
collaboration (RF-12-6-4); FD-3 accepted — the FED-4 engagement test
becomes the governing federation admission discipline; **AD-12-6-R1:
federation applies only when an Authority Boundary is crossed — where
no boundary is crossed, federation doctrine does not apply**
(RF-12-6-5).

**Participation determinations now effective:** FP-1 accepted — only
Authority Domains participate in federation (RF-12-6-6); FP-2
accepted — the participation-gate model (Instrument Gate, Alignment
Gate, Evaluation Gate) becomes governing federation doctrine
(RF-12-6-7); FP-3 accepted — the Crossing Ledger and Never-Transfer
Set are adopted unchanged at the federation plane (RF-12-6-8); FP-4
and FP-5 accepted — participation does not imply acceptance, trust,
compatibility or convergence, and federation remains fail-closed
(RF-12-6-9).

**Exchange and Registry Federation determinations now effective:**
FE-1 accepted — exchange is a mechanism-class family within
federation, not federation itself (RF-12-6-10); FE-2 accepted —
Registry Federation is a composed behaviour, not a mechanism;
**AD-12-6-R2: Registry Federation does not constitute a distinct
authority surface, participant class or federation mechanism**
(RF-12-6-11); FE-3 and FE-4 accepted — registry architecture remains
complete without federation and the Lattice↔Chorais case requires no
special federation regime (RF-12-6-12).

**Trust and Governance Alignment determinations now effective:**
FT-1 accepted — Governance Alignment is the structural prerequisite
for federated capability (RF-12-6-13); FT-2 accepted — the
trust-object mapping is complete; **AD-12-6-R3: C-10
RESOLVED-BY-TRUST-OBJECT-MAPPING, with M-1 (Name the Plane), M-2
(Never Merge), M-3 (Map by Trust Object) and M-4 (Preserve Vocabulary
Separation) now binding** (RF-12-6-14); FT-3 accepted — the trust and
alignment posture remains locally evaluated and non-transitive
(RF-12-6-15); FT-4 accepted — governance mechanics remain GOV-owned
(RF-12-6-16).

**Contradiction and tension dispositions:** **C-10 RESOLVED and
CLOSED (AD-12-6-R3/R12)** — the trust-object mapping is determined;
the contradiction register entry is closed; :12:7 is bound to apply
M-1..M-4. **TR-6 RESOLVED and CLOSED (AD-12-6-R4/R13)** — the
reclassification chain opened at :12:5 is complete; the standing
output becomes the Trust-Object Mapping Discipline. **TR-2 REMAINS
OPEN (AD-12-6-R5)** — the route to :12:7 is confirmed and sharpened.
**TR-10 REMAINS OPEN (AD-12-6-R6)** — materially narrowed at the
federation layer but not closed; route remains :12:7 and GOV.
**AC-1 federation component SATISFIED (AD-12-6-R7)** — the mesh
component remains unproven and routes to :12:7.

**Deferred concerns:** F12-RFC-REG-01 PARTIALLY DISCHARGED
(AD-12-6-R8) — Registry Federation is now determined and
Cross-Registry Discovery is framed; the concern remains active until
:12:8.

**Anomaly note:** the :12:6 commission TR-2 naming-collision check
recorded in the execution record is confirmed clean — the commission
§7 TR-2 text matches register TR-2 exactly; no anomaly carried
forward.

**Status:** **ECOS-F:12:6 COMPLETE · ACCEPTED (AD-12-6-R10)**; the
Federation estate accepted (AD-12-6-R9); **Federation DETERMINED
(AD-12-6-R11)**.

**Propagation:** review act filed verbatim; DECOR dated entry appended
and staging mirror re-promoted; INDEX refresh 143 recorded.

**Posture:** documentation-only; Lattice `56e0536` clean; Register
Revision 14 unchanged; thirteen standing pauses UNLIFTED; no pause
lifted; protected concept Topology untouched; tranche posture CHARTER
RATIFIED · ACTIVE; :12:0 through :12:6 COMPLETE · ACCEPTED.
Contradiction register: C-1, C-2, C-4, C-5, C-6, C-7, C-8, C-9,
C-10, C-11 CLOSED; C-3 (→:12:7), C-12 (→:12:8) active per
AD-12-0-R2. TR-2 open (→:12:7, sharpened); TR-3 standing constraint;
TR-6 closed (Trust-Object Mapping Discipline standing); TR-10 open
Priority Item (:12:7/GOV); AC-4 discharged; AC-2 negative; AC-1
federation component satisfied, mesh component open (→:12:7); AC-5
open (→:12:7).

**Successor (SD-12-6-R1): AUTHORITY-ECOS-F-12-7-COMMISSION-01** —
Mesh Determination, which shall explicitly consume FD-1..FD-4,
FP-1..FP-5, FE-1..FE-4, FT-1..FT-4, TR-2, TR-10, AC-1 and C-3
(SD-12-6-R2) and is prohibited from reopening Topology, Registry
Architecture, Addressability, Discovery, Collaboration or Federation
— those are now determined (SD-12-6-R3). No :12:7 commission has been
issued at the time of this record; the tranche awaits the Authority
act.

## 26. Work-Unit Execution — ECOS-F:12:7 Mesh Determination EXECUTED (2026-12-01)

**Commission received:** AUTHORITY-ECOS-F-12-7-COMMISSION-01 was
issued by the Programme Authority and executed by Zed (executor of
record) as ECOS-F:12:7 — Mesh Determination. The commission owns the
remaining major unresolved architectural subjects: C-3 (Authority
Locus), TR-1 (Mesh Reduction Hypothesis), TR-2 (Intra-Fabric Mesh
Without Federation) and TR-10 (Positive Authority Attribution Gap).
Mandatory inputs were consumed at full-record grade via two
independent digests (ADR-0142, ADR-0143, ADR-0132; IA-09, F:10
distributed-fabric-model, the C-3 record and the TR-1/TR-2/TR-10
register entries), cross-checked against the :12:1..:12:6 accepted
estates; candidate-grade material (F:10, interview corpus) was used
for corroboration only.

**Determinations (all review-ready; ineffective until
AUTHORITY-ECOS-F-12-7-REVIEW-01 accepts — charter §5.3):**

- **MD-1** Mesh = the operational coordination context of a single
  logical fabric instance; intra-fabric; strictly below the authority
  boundary and below the trust boundary; nil authority (ADR-0142 D-4
  ratified definition).
- **MD-2** Eleven negations (MD-2.1..MD-2.11): not an authority, not
  an authority surface, not a topology node (authority-boundary
  sense), not a federation participant, not a trust surface, not a
  membership scope, not a fabric class, not governance, not a
  transfer mechanism, not first-class, not a deployment doctrine.
- **MD-3** The mesh-scope boundary (FED-4 mirror): mesh doctrine
  governs wherever NO authority boundary is crossed; federation
  doctrine wherever one is — jointly exhaustive with FD-3; completes
  TR-2's content boundary.
- **MD-4** Elevation test run and failed on all three DP-12-5-7
  questions — Mesh is NOT a first-class construct; it is a
  designation over the ratified DF-cluster constructs (ADR-0142,
  ADR-0143, ADR-0132), paralleling the AKS posture of :12:3/:12:5.
- **MD-5** Vocabulary discipline: mesh = MD-1 sense;
  "mesh-authoritative" (IA-09 §1.4; F:10.3) = responsibility-plane
  reading only; "mesh trust" is not estate vocabulary.
- **MA-1** Four-part authority-axis statement for the mesh layer:
  authority does not live there; it lives in Authority Domains alone
  (DT-2, ADR-0124, ADR-0141); nothing is exercised at the mesh
  layer; every conferral, transfer, acceptance, gating and
  trust-posture act is prohibited.
- **MA-2** C-3 resolved by THREE-PLANE SEPARATION: State Plane
  (IA-01 "Record Authoritative" — records authoritative for STATE,
  preserved; ADR-0141 AF-04 — records never confer authority);
  Responsibility Plane ("mesh-authoritative" = stewardship
  responsibility — ADR-0142 D-2; ADR-0143 D-2 "Responsibilities
  belong to the mesh"); Authority Plane (Authority Domains only,
  DT-2). Each claim true on its own plane; neither an authority-
  source claim. Not vocabulary-only — rests on ratified negative
  doctrine plus the six accepted :12:1..:12:6 determinations. A
  binding interpretation of IA-09 within F:12 scope.
- **MA-3** Complete mesh-layer holdings inventory (membership,
  advertisement, discovery, lease indicators, stewardship
  responsibilities, re-evaluation) — all behaviour/standing grade,
  none authority-bearing.
- **MA-4** Positive-attribution inventory completed at the final
  architectural plane — the mesh-plane attribution is empty by
  determination; the architectural layer of TR-10 is closed across
  all seven F:12 planes.
- **MF-1..MF-4** Federation–mesh comparison: adjacent non-
  overlapping planes (seam confirmed from both sides — MD-3 + FD-3);
  participants differ in kind (standing-and-lifecycle vs Authority-
  Domain-only three-gate admission, no conversion path); registries
  participate in mesh as artefacts, never authority sources (IA-09
  §3.3 preserved); null crossing inventory — nothing crosses via the
  mesh; MQ-9 answered YES.
- **MT-1..MT-4** Trust and mesh: no trust posture at the mesh layer;
  one-way membership → trust candidate-evidence contract (ADR-0143
  D-7); M-1..M-4 applied at the mesh layer — mesh-layer trust
  vocabulary is Vocabulary A (fabric plane, ADR-0134); cross-mesh
  local reassessment only, never verdict import (ADR-0132 D-8);
  trust-plane authority-axis statement complete.

**Dispositions (recommendation-grade, AD-12-0-R2):** C-3
RESOLVED-BY-PLANE-SEPARATION — closes the last true contradiction;
on acceptance C-1..C-11 are ALL CLOSED, with C-12 (→:12:8) the
register's only open entry. TR-1 RESOLVED-NEGATIVE / DISPROVEN on
three independent grounds (boundary mislocation — trust is
inter-fabric only; subject mislocation — sub-lattice nodehood was
determined negative at :12:2; independent determination succeeded
without reduction). TR-2 RESOLVED via the MD-3 content boundary.
TR-10 REMAINS OPEN — architectural component determined, residual
(assignments, mandates, AUTH-HOLD-01, TEN-03) routed to GOV.
AC-1 DISCHARGED — AD-12-1-R2 satisfied in full (federation
component :12:6 FD-3; mesh component :12:7). AC-5 satisfied at the
architectural layer; GOV mechanics residual shares the TR-10 route.
F12-RFC-REG-01 not materially advanced (not owned here); final
closure at :12:8 unchanged. All acceptance criteria AC-12-7-1..10
satisfied and all commission §11 checklist questions answered
(d6 §2..§4).

**Restrictions held:** Topology, Addressability, Discovery,
Registry Architecture, Collaboration Boundary and Federation not
reopened; no implementation, no runtime topology, no protocol
specification, no new record class; Register Revision 14 untouched;
thirteen pauses UNLIFTED; protected-concept Topology untouched; no
F:13 authority exercised; the Mesh Authority Principle invoked only
within its designated venue and only as responsibility-plane
language. Lattice `56e0536` clean; documentation-only, zero code.

**Propagation:** deliverables D-1..D-6, deliverables-all and this
execution record filed in the Tranche-12 history directory; DECOR
dated entry appended and staging mirror re-promoted; INDEX refresh
144.

**Posture:** ECOS-F:12:7 EXECUTED — all determinations, dispositions
and assumption updates review-ready and ineffective until
AUTHORITY-ECOS-F-12-7-REVIEW-01 accepts. Assumption status: AC-1
discharged (recommended); AC-5 satisfied at the architectural layer
(recommended); AC-2 negative; AC-4 discharged. Tension status: TR-1
disproven, TR-2 resolved (recommended); TR-10 OPEN Priority Item —
architectural component determined, residual → GOV; TR-3 standing
constraint unchanged.

**Successor (SD-12-7-1): AUTHORITY-ECOS-F-12-7-REVIEW-01** — and,
subject to review outcome, AUTHORITY-ECOS-F-12-8-COMMISSION-01
(Lattice 1.0 Completeness and Terminal-State Determination),
which inherits C-12, the F12-RFC-REG-01 closure obligation, the completed
plane-by-plane authority-attribution inventory and the deferred-
concern accounting (F10-OQ3 re-evaluation deployment model
Deferred/UNASSIGNED — not to be silently claimed; F10-OQ1
RegistryHub; F10-OQ8 distributed governance integration; DF-C
placement doctrine bound-not-commissioned). No :12:7 review act has
been issued at the time of this record; the tranche awaits the
Authority act.

## 27. Authority Review — ECOS-F:12:7 Mesh Determination COMPLETE · ACCEPTED (2026-12-01)

**Review act received:** AUTHORITY-ECOS-F-12-7-REVIEW-01 was issued
by the Programme Authority (EFFECTUAL UPON ISSUE) and filed verbatim
in the Tranche-12 history directory. Classification: Architectural
Determination Review.

**Acceptance:** RF-12-7-1 records AC-12-7-1..10 SATISFIED;
RF-12-7-2 records all commission checklist items explicitly
answered. The full determination estate is accepted: MD-1 (mesh =
the operational coordination context of a single logical fabric
instance — below the authority and trust boundaries, nil
authority), MD-2 (negations), MD-3 (the mesh/federation seam), MD-4
(NOT elevated first-class), MA-1/MA-3/MA-4 (nil authority; no new
authority source), MF-1..MF-4 (adjacent non-overlapping planes;
participant, registry and crossing models consistent) and
MT-1..MT-4 (trust-object mapping applied; no mesh-specific trust
vocabulary).

**Dispositions (now EFFECTUAL):** C-3 RESOLVED-BY-PLANE-SEPARATION
(AD-12-7-R1) and CLOSED (AD-12-7-R7); TR-1 RESOLVED-NEGATIVE — mesh
reduction hypothesis disproven (AD-12-7-R2); TR-2 RESOLVED — the
Mesh/Federation content boundary is explicit (AD-12-7-R3); TR-10
ARCHITECTURAL COMPONENT DETERMINED — the positive-authority-
attribution problem is resolved at the architectural layer, the
residual (governance mechanisms, assignments, mandates,
authorisation instruments) routing to GOV (AD-12-7-R4); AC-1
DISCHARGED (AD-12-7-R5); AC-5 SATISFIED at the architectural layer
(AD-12-7-R6). F12-RFC-REG-01 remains PARTIALLY DISCHARGED; final
closure owned by :12:8 (AD-12-7-R10).

**Contradiction register (AD-12-7-R7..R9):** C-1..C-11 ALL CLOSED.
C-12 is the sole remaining open contradiction and routes to :12:8.

**Tranche posture (AD-12-7-R12..R14):** ECOS-F:12:7 COMPLETE ·
ACCEPTED; Mesh DETERMINED; **the Architectural Determination Estate
of ECOS-F:12 is complete — all architecture-bearing work units of
the tranche have completed.** Status now: :12:0..:12:7 COMPLETE ·
ACCEPTED.

**Propagation:** review act filed; DECOR dated entry appended and
staging mirror re-promoted; INDEX refresh 145.

**Successor (SD-12-7-R1): AUTHORITY-ECOS-F-12-8-COMMISSION-01** —
Lattice 1.0 Completeness and Terminal-State Determination, which
shall explicitly consume C-12, F12-RFC-REG-01, the TR-10 residual,
the Deferred Concern Inventory, F10-OQ3, F10-OQ1, F10-OQ8 and DF-C
(SD-12-7-R2); no further architectural determination work units
remain after :12:8 (SD-12-7-R3). No :12:8 commission has been issued
at the time of this record; the tranche awaits the Authority act.

## 28. Work-Unit Execution — ECOS-F:12:8 Lattice 1.0 Completeness and Terminal-State Determination EXECUTED (2026-12-01)

**Commission received:** AUTHORITY-ECOS-F-12-8-COMMISSION-01 was
issued by the Programme Authority and executed by Zed (executor of
record) as ECOS-F:12:8 — Lattice 1.0 Completeness and Terminal-State
Determination, the FINAL architectural determination work unit of
the tranche (SD-12-8-3: no further architectural determination work
units after :12:8). The commission is the sole owner of C-12 and of
the F12-RFC-REG-01 closure test, and must classify every deferred
concern into one and only one D-category. Mandatory inputs were
consumed at full-record grade via two independent digests (the
complete contradiction, tension and deferred-concern registers; the
F12-RFC-REG-01 record; charter-draft-02; the F:12-A analysis estate;
the C-12 full record), cross-checked against the :12:0..:12:7
accepted estates; F10-OQ standings were re-verified at source
(distributed-fabric-model L4225-4418); candidate-grade material was
used per TF-7 discipline only.

**Determinations (all review-ready; ineffective until
AUTHORITY-ECOS-F-12-8-REVIEW-01 accepts — charter §5.3; AD-12-0-R2):**

- **LD-1** Lattice 1.0 = the single-estate, single-node,
  authority-bounded knowledge system whose architecture is FULLY
  DETERMINED by :12:0..:12:7 — one logical fabric instance per
  estate; Authority Domains as sole topology nodes (authority-
  boundary sense); four-layer addressing (AM-1); the governance →
  visibility → discovery → addressing chain (DM-1); the Registry as
  governed meaning-plane surface (REG-1); collaboration as governed
  crossing via recorded instruments (CB-2, I-1..I-8); federation as
  cross-boundary governed interaction (FD-1, FED-4); mesh as intra-
  fabric coordination context (MD-1); authority living solely in
  Authority Domains (DT-2, ADR-0124, ADR-0141).
- **LD-2** 1.0 exclusions DETERMINED, not incidental: not distributed
  execution, not multi-estate, not realised federation, not
  delegation, not cross-boundary capability (charter §5/§6
  preserved; GA-4 satisfied).
- **LD-3** Determined characteristics: structural-absence
  observability posture (SP-4 satisfied structurally); F12-C absent
  (skip-with-record recommended for 1.0); the C-12 evidence-chain
  contract = realisation obligation, not architecture gap;
  terminology estate complete.
- **CA-1/CA-2** Completeness assessment: all architectural
  obligations COMPLETE (seven planes; contradiction register closed
  except C-12, dispositioned here; F12-RFC-REG-01 all seven areas
  determined; plane-by-plane authority-attribution inventory
  complete); ALL OPEN OBLIGATIONS NON-ARCHITECTURAL (realisation,
  GOV mechanics, deferred items, U-3 acceptance model).
- **CA-3** CRC-1..CRC-12 all answered; **CRC-12 = YES —
  architectural completeness**, with the mandatory qualification:
  architectural completeness ≠ realisation completeness (realisation
  and certification remain F:13's domain, CP-F/M-9).
- **DM-1** Deferred-concern mapping complete, every item classified
  exactly once: **D-1 EMPTY — nothing is required before F:13** (key
  finding); D-2 (DC-6 RC-11-1..RC-11-3 restart chain; F12-RFC-REG-01
  certification residuals); D-3 future-programme candidates requiring
  new programme authority (registry realisation areas, F10-OQ1..
  OQ7 with OQ3 explicitly Deferred/UNASSIGNED and not silently
  claimed, DF-C uncommissioned, F12-C pause-gated, GA-1/GA-2, DC-9);
  D-4 discarded (DC-5/7/10/11/12; HN-1..HN-3 absorbed; OP-7..OP-11
  review obligations DISCHARGED by the :12:0..:12:7 estate); D-5
  governance owned (DC-2 DP-1/DP-V-4 Register decision kept
  separable, DC-3 FL-C-1, DC-4 FL-11-1, DC-8 SIF-1/CR-8, F10-OQ8,
  TR-10 residual + AUTH-HOLD-01 + TEN-03, TR-7, L2-R-1..R-4, TR-3
  standing). Thirteen pauses UNLIFTED.
- **F12-RFC-REG-01 closure test (CD-7):** all seven capability areas
  architecturally DETERMINED (Registry Federation FE-1..FE-4;
  Registry Families REG-6..REG-8; Taxonomy Architecture REG-14..
  REG-16; Cross-Registry Discovery DM estate + FE-1; Cross-Estate
  Registry Relationships XE-1..XE-4; Registry Authority Delegation
  AB-5 + AD-12-4-R3; Lattice↔Chorais Interoperability XE-4).
  **Terminal disposition recommended: CLOSED — ARCHITECTURALLY
  FULLY DETERMINED**, status moving from IDENTIFIED·DEFERRED·
  NON-BLOCKING on review acceptance, all realisation residuals
  explicitly routed, nothing silently dropped.
- **CX-1** C-12 RECLASSIFIED (recommended) → inter-plane evidence-
  chain design tension: the source record itself classifies it as a
  "lifecycle-adjacent tension rather than a flat contradiction"
  (primary T-4, secondary T-6); IA-06 (lossy stimulus delivery) and
  IA-08 (evidence-derived maturity transitions) govern different
  planes and do not conflict; the genuinely undetermined item is the
  inter-plane evidence-chain fidelity contract — a realisation-grade
  design obligation, inherited by the F:13 entry estate (FE-2(k)).
  On acceptance the contradiction register is FULLY DISPOSITIONED:
  C-1..C-11 CLOSED, C-12 CLOSED-BY-RECLASSIFICATION.
- **FE-1..FE-4** F:13 entry estate: the fully determined
  architectural estate plus the certified corpus under the PATH-01
  §1 Integration, Hardening and Certification mandate with mandatory
  whole-register conformance (§2); binding constraints carried
  (RM-5/RM-6/RM-12, GE-13, SP-4, RC-11-1..RC-11-3, CR-5/CR-8,
  thirteen pauses UNLIFTED, mandate §5/§6 distinctions, terminology
  estate, DP-12-5-1..10, fail-closed doctrine, C-12 reclassified
  obligation, U-3 acceptance-model obligation); F:13 conforms and
  certifies and does not decide architecture; **entry condition
  SATISFIED** — no undetermined spine item, D-1 empty. F:13 opening
  itself remains an Authority act (SD-12-8-2).

**Dispositions and restrictions:** all acceptance criteria
AC-12-8-1..10 satisfied and all CRC checklist items answered
(d6 §2..§3). Restrictions held: no implementation, no new
architecture, no new record class, no reopening of accepted
determinations or closed contradictions (C-12 dispositioned under
the commission's explicit sole-ownership grant), no pause lifts,
Register Revision 14 untouched, no F:13 authority exercised, no new
work units. Four-part authority-axis statement in every
determination section; whole-estate consolidation in d6 §4.
Lattice `56e0536` clean; documentation-only, zero code.

**Propagation:** deliverables D-1..D-6, deliverables-all and this
execution record filed in the Tranche-12 history directory; DECOR
dated entry appended and staging mirror re-promoted; INDEX refresh
146.

**Posture:** ECOS-F:12:8 EXECUTED — all determinations, dispositions
and closure recommendations review-ready and ineffective until
AUTHORITY-ECOS-F-12-8-REVIEW-01 accepts. Terminal state: PATH-01 §3
materialise reached; ECOS-F:12 ready for Closure Review; SD-12-8-2
options (Closure Review or F:13 Opening) recorded for the Authority
to decide.

**Successor (SD-12-8-1): AUTHORITY-ECOS-F-12-8-REVIEW-01** — and,
subject to review outcome, ECOS-F:12 Closure Review or F:13 Opening
as determined by the Authority (SD-12-8-2). No further architectural
determination work units exist after :12:8 (SD-12-8-3). No :12:8
review act has been issued at the time of this record; the tranche
awaits the Authority act.

## 29. Authority Review — ECOS-F:12:8 Lattice 1.0 Completeness and Terminal-State Determination COMPLETE · ACCEPTED (2026-12-01)

**Review act received:** AUTHORITY-ECOS-F-12-8-REVIEW-01 was issued
by the Programme Authority (EFFECTUAL UPON ISSUE; Terminal
Architectural Review) and filed verbatim in the Tranche-12 history
directory.

**Acceptance:** RF-12-8-1 records AC-12-8-1..10 SATISFIED. The full
terminal determination estate is accepted: LD-1 (Lattice 1.0 = the
single-estate, single-node, authority-bounded knowledge system whose
architecture is fully determined by the accepted F:12 estate), LD-2
(the exclusions become part of the governing 1.0 posture — not
distributed execution, not multi-estate operation, not realised
federation, not delegation architecture, not agent coordination, not
workflow orchestration), LD-3 (structural-absence observability;
F12-C non-foundational posture; evidence-chain design obligation;
complete terminology estate), CA-1 (all architecture-bearing
obligations complete), CA-2 (all remaining open items are
realisation, governance, future programme or deferred concerns — no
unresolved architectural determination remains), CA-3 (the closure-
readiness checklist complete and fully dispositioned), DM-1 (every
deferred concern classified) and FE-1..FE-4 (F:13 entry estate).

**Determinations (now EFFECTUAL):** **Lattice 1.0 ARCHITECTURALLY
COMPLETE** (AD-12-8-R1, reaffirmed AD-12-8-R18). C-12 RECLASSIFIED
(AD-12-8-R2) — the register is now fully dispositioned: **C-1..C-12
DISPOSITIONED** (AD-12-8-R3). Deferred-concern mapping accepted
(AD-12-8-R4); **D-1 EMPTY** — no deferred concern blocks F:13 entry
(AD-12-8-R5). **F12-RFC-REG-01 CLOSED** (AD-12-8-R6) — closure
reason ARCHITECTURALLY FULLY DETERMINED (AD-12-8-R7): all seven
capability areas possess accepted architectural determinations;
realisation residuals remain explicitly routed. **F:13 Entry Estate
COMPLETE** (AD-12-8-R8); **F:13 Entry Condition SATISFIED**
(AD-12-8-R9). **TR-10 ARCHITECTURAL COMPONENT FULLY DISCHARGED**
(AD-12-8-R10); the remaining TR-10 residual is governance-owned,
outside F:12 scope, routed to GOV (AD-12-8-R11). **PATH-01 §3
MATERIALISE ACHIEVED** for the F:12 architectural review mandate
(AD-12-8-R13); **ECOS-F:12 ARCHITECTURAL DETERMINATION COMPLETE**
(AD-12-8-R14); **ECOS-F:12 COMPLETE** (AD-12-8-R17).

**Status:** ECOS-F:12:8 COMPLETE · ACCEPTED (AD-12-8-R16). Tranche
status now: :12:0..:12:8 all COMPLETE · ACCEPTED. Architecture
determination activity within ECOS-F:12 is CONCLUDED (SD-12-8-R3);
future work occurs through F:13 or separately authorised future
programme activity.

**Propagation:** review act filed; DECOR dated entry appended and
staging mirror re-promoted; INDEX refresh 147.

**Successor (SD-12-8-R1): AUTHORITY-ECOS-F-12-CLOSURE-REVIEW-01** —
the closure review shall consider the complete F:12 determination
estate, the fully dispositioned contradiction register, the fully
the fully classified deferred-concern estate, F:13 readiness and archive
readiness (SD-12-8-R2). No ECOS-F:12 closure review act has been
issued at the time of this record; the tranche awaits the Authority
act.

## 30. Authority Closure Review — ECOS-F:12 CLOSED · ARCHIVE READY (2026-12-01)

**Closure act received:** AUTHORITY-ECOS-F-12-CLOSURE-REVIEW-01 was
issued by the Programme Authority (EFFECTUAL UPON ISSUE; Tranche
Closure Review) and filed verbatim in the Tranche-12 history
directory.

**Closure readiness (§2):** CRC-1..CRC-9 record :12:0..:12:8 all
COMPLETE · ACCEPTED; CRC-10 all architecture-bearing questions
dispositioned; CRC-11 contradiction register dispositioned; CRC-12
F:13 entry estate defined and accepted.

**Findings (now EFFECTUAL):** ECOS-F:12 fulfilled its chartered
purpose — Topology, Authority, Addressability, Discovery, Registry
Architecture, Collaboration, Federation and Mesh determined, with a
complete architectural determination estate (RF-CLOSE-12-1);
Lattice 1.0 has a complete architectural definition with no
unresolved architecture-bearing question (RF-CLOSE-12-2); Authority
Domain recorded as the governing topology primitive, consistency
held across all subsequent determinations (RF-CLOSE-12-3). The
contradiction register is FULLY DISPOSITIONED — C-1..C-11 CLOSED,
C-12 RECLASSIFIED to an inter-plane evidence-chain design obligation
(AD-CLOSE-12-1). The deferred-concern estate is accepted as
complete; **D-1 EMPTY** (AD-CLOSE-12-2). F12-RFC-REG-01 CLOSED —
ARCHITECTURALLY FULLY DETERMINED; no further F:12 activity is
required regarding Registry Architecture (AD-CLOSE-12-3). The F:13
entry estate is complete; **F:13 ENTRY CONDITION SATISFIED**
(AD-CLOSE-12-4). Register Revision 14 PRESERVED (RF-CLOSE-12-10);
thirteen standing pauses UNLIFTED (RF-CLOSE-12-11); no F:13
authority was exercised during F:12 and no implementation activity
occurred (RF-CLOSE-12-12).

**Determinations:** ECOS-F:12 COMPLETE (AD-CLOSE-12-5); Lattice 1.0
ARCHITECTURALLY COMPLETE (AD-CLOSE-12-6); all chartered objectives
discharged (AD-CLOSE-12-7); **ECOS-F:12 — Topology, Authority and
Knowledge-System Architecture — CLOSED** (AD-CLOSE-12-8); status
becomes **ECOS-F:12 CLOSED · ARCHIVE READY** (AD-CLOSE-12-9).
Tranche status now: :12:0..:12:8 all COMPLETE · ACCEPTED; tranche
CLOSED · ARCHIVE READY.

**Propagation:** closure act filed; DECOR dated entry appended and
staging mirror re-promoted; INDEX refresh 148.

**Successor (SD-CLOSE-12-1): AUTHORITY-ECOS-F-13-OPENING-01** or
equivalent F:13 commissioning activity, which shall consume the
complete F:12 determination estate, the F:13 entry estate, the
deferred-concern registry and the carried governance obligations
(SD-CLOSE-12-2). No further architectural determination activity
remains within F:12 (SD-CLOSE-12-3). No F:13 opening act has been
issued at the time of this record; the programme awaits the
Authority act.
