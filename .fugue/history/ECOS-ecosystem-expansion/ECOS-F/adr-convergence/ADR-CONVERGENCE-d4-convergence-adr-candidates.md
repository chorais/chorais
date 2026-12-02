# ADR-CONVERGENCE-d4 — Convergence ADR Candidates

**Deliverable:** D-4 of 6 · Analysis-only. **No ADR is created, drafted or modified by this commission.** This record defines what convergence ADRs *would* be, for later authorisation.

---

## 1. Purpose of the Convergence Layer

F:12 determined architecture in governance records (work-unit deliverables + review acts) that live in the history estate, while the ADR corpus holds older, partly conflicting doctrine on the same subjects. Convergence ADRs are the promoted-plane records that make the ADR corpus state **one architectural truth** per plane, so that documentation, discovery skills, implementation and F:13 all retrieve the same doctrine.

Design rule adopted (from the F:12 estate itself): a convergence ADR **promotes and reconciles determinations; it never re-determines them**. Each convergence ADR cites the accepted review acts as its authority basis.

## 2. The Set — Six Convergence ADRs

### CONV-01 — Authority-Boundary Topology of Lattice 1.0

- **Purpose:** Make DT-1/DT-2/DT-6 the corpus-level topology doctrine: topology is authority-boundary structure; nodes are Authority Domains; sub-lattice constructs are locator/organisation/visibility-plane disciplines only (TD-7R); addressing/visibility/registry/collaboration/federation/mesh create no authority surfaces.
- **Inputs:** :12:1 and :12:2 deliverables + review acts; DT-1, DT-2, DT-6; N-1/N-2/N-5.
- **Determinations promoted:** DT-1..DT-6 estate; TD-7R plane discipline; AC-2 (negative); the corpus-wide "no new authority surface" refrain (REG-10, AD-12-4-R3, MD-2, AD-12-8-R10).
- **Superseded sources:** scattered authority statements in ADR-0092 (host/registry ownership language), ADR-0124 governance-authority vocabulary, ADR-0142 fabric-boundary phrasing ("Fabric routes. Fabric does not decide." — retained, now read through DT-1); legacy topology vocabulary in ADR-0112 ("memory space topology" — interpretation constrained, content retained).

### CONV-02 — Addressability and Discovery Architecture

- **Purpose:** Adopt the four-layer addressing model (L1 Identity, L2 Reference, L3 Locator, L4 Discovery Expression) and the fixed discovery chain (Governance → Visibility → Discovery → Addressing/Resolution) as corpus doctrine; fix the Determinism-of-Intent classification rule and the visibility-derived discovery posture.
- **Inputs:** :12:3 deliverables + AUTHORITY-ECOS-F-12-3-REVIEW-01; AM-1..AM-8; DM-1..DM-10; AKS-1..AKS-6; AA-1..AA-6.
- **Determinations promoted:** AM estate (address = L3 locator construct, no authority standing; designation references never grants); DM estate (discovery derives from visibility-governed scope; locators constructed at resolution; discovery requires visibility, not conversely); AKS composition posture.
- **Superseded sources:** ADR-0126/0127/0128/0129 discovery-doctrine passages that imply discovery-first or address-derived discovery; ADR-0152/0153 addressability/resolution passages read against AM estate; ADR-0095–0099 semantic-resolution vocabulary (mapped, not rewritten); the superseded "discovery derives from addressing" assumption recorded in AD-12-3-R1.

### CONV-03 — Registry Architecture and Canonical Meaning

- **Purpose:** Adopt REG-1..REG-18 as corpus doctrine: Registry = the governed meaning-plane surface of an Authority Domain; registry authority = Exercise Point, not Authority Source; Registry Families own/grant/transfer nothing; meaning becomes canonical through governed admission; ontology ⊃ taxonomy ⊃ meaning ⊃ registry holdings layering; registry architecture complete without federation.
- **Inputs:** :12:4 deliverables + AUTHORITY-ECOS-F-12-4-REVIEW-01; REG-1..REG-18; F12-RFC-REG-01 closure act.
- **Determinations promoted:** REG estate; AD-12-4-R1..R12; F12-RFC-REG-01 CLOSED (architecturally fully determined).
- **Superseded sources:** legacy registry core 0001–0009 (largely Proposed; doctrine conflicts with REG-1 — see D-5 §4); 0014 (already superseded); ADR-0093 amendment's "Registry = Host-owned authority" framing (reconciled: host ownership is domain ownership; the registry exercises, never sources); ADR-0097 RegistryHub role (architectural role restated under REG estate); ADR-0121 perspective/lens registry vocabulary; ADR-0151–0159 passages re-read under REG-1..REG-18 (content largely consistent — convergence records the reconciliation).

### CONV-04 — Collaboration and Federation Across Authority Boundaries

- **Purpose:** Adopt the collaboration model (governed crossing between independently governed Authority Domains via recorded instruments I-1..I-8; collaboration ≠ federation) and the federation model (cross-boundary governed interaction; FED-4 admission test; only Authority Domains participate; fail-closed; exchange = mechanism-class family; registry federation = composed behaviour; trust-object mapping M-1..M-4) as corpus doctrine.
- **Inputs:** :12:5 and :12:6 deliverables + review acts; CB-1..CB-7; AB-1..AB-5 (L-1..L-7, R-1..R-7, N-1..N-7); XE-1..XE-5; FD-1..FD-4; FP-1..FP-5; FE-1..FE-4; FT-1..FT-4.
- **Determinations promoted:** the instrument-attribution doctrine (unattributed instrument void — AD-12-5-R1); never-transfer set; Lattice↔Chorais = Authority Boundary (XE-1); ownership never crosses (XE-2/XE-3); C-4, C-5, C-9, C-10 closures.
- **Superseded sources:** 0008/0046 federation-readiness contract (already superseded — convergence records the final resting place); ADR-0130 XB-1..XB-6 (retained as mechanism doctrine, now nested under FD/FP); ADR-0134/0135 trust and bridge-lattice doctrine (reconciled with FT/M-1..M-4); ADR-0155 federation model (read under FD estate).

### CONV-05 — Mesh Architecture and the Federation Seam

- **Purpose:** Adopt MD-1..MD-5 and MA-1..MA-4 as corpus doctrine: mesh = operational coordination context of a single logical fabric instance, below authority and trust boundaries, exercising no authority; the seam rule (no boundary crossed → mesh; boundary crossed → federation); mesh not elevated to first-class construct; TR-1 resolved-negative, TR-2 resolved.
- **Inputs:** :12:7 deliverables + AUTHORITY-ECOS-F-12-7-REVIEW-01; MD-1..MD-5; MA-1..MA-4.
- **Determinations promoted:** the mesh/federation seam; plane separation (State/Responsibility/Authority — C-3 resolution); the completed authority-axis inventory.
- **Superseded sources:** ADR-0132 mesh re-evaluation passages that read "mesh" as a distributed scope (re-scoped to MD-1); ADR-0143 node/mesh membership (membership doctrine retained, mesh scope restated); ADR-0142 distributed-fabric vocabulary. **Includes the F10-OQ3/ADR-0144 reconciliation note** (D-2 §5): placement policy is realisation-plane policy under ADR-0144; it exercises no authority and does not alter the seam.

### CONV-06 — Lattice 1.0 Definition (Terminal/Umbrella)

- **Purpose:** Adopt LD-1..LD-3 as the corpus-level definition of Lattice 1.0: a single-estate, single-node, authority-bounded knowledge system whose architecture is fully determined by the accepted F:12 estate; the exclusions (not distributed execution, not multi-estate, not realised federation, not delegation, not agent coordination, not workflow orchestration); architectural completeness stated (CRC-12 YES).
- **Inputs:** :12:8 deliverables + AUTHORITY-ECOS-F-12-8-REVIEW-01 + CLOSURE-REVIEW-01; LD-1..LD-3; CA-1..CA-3; D-1..D-5 deferred-concern mapping; F12-RFC-REG-01 closure.
- **Determinations promoted:** the terminal estate; F:13 entry condition satisfied; TR-10 architectural component fully discharged (residual → GOV).
- **Superseded sources:** any corpus implication that Lattice is already distributed/federated in the realised sense; "Superseded ADR" band inheritance for 0008/0046/0014 referenced as history, not doctrine.

---

## 3. Question Set Answers

**Q1 — Which candidates are already obsolete because F:12 determined the subject explicitly?**
None at candidate level (all relevant candidates were promoted before F:12). At corpus level: the federation-readiness pair (0008/0046) and the legacy registry core (0001–0009, 0014) are doctrinally obsolete on subjects F:12 determined explicitly.

**Q2 — Which candidates should still be promoted independently?**
One: CAND-0146 (non-F:12 scope; deferred to its owning concern — D-2 §2.2).

**Q3 — Which candidates should be merged into convergence ADRs?**
No *candidate* merges; the convergence ADRs absorb and reconcile *promoted* doctrine as listed in each "Superseded sources" block above. Candidates CAND-0151..0159 packages are already absorbed via their promoted ADRs.

**Q4 — How many convergence ADRs are actually required?**
Six (CONV-01..CONV-06). Fewer would lose plane separation (the authority-axis discipline requires per-plane records); more would fragment — e.g. splitting collaboration from federation would contradict CB-3/FD-2's adjacency doctrine and re-invite the C-5/C-10 vocabulary failure mode.

**Q5 — Can the ADR estate be simplified without information loss?**
Yes — materially. Six convergence ADRs let the estate (a) mark the legacy registry core and federation-readiness pair as superseded-with-pointer rather than rewritten, (b) stop duplicating authority-boundary caveats in ~19 records (each keeps its mechanism content and defers authority doctrine to CONV-01/04), and (c) give F:13 a single entry citation per plane. No determination content is lost: every superseded passage remains in its source record; convergence adds pointers, not rewrites.

**Q6 — What ADR structure best supports documentation, discovery skills, implementation and F:13?**
- Keep the existing numbered corpus (`ADR-NNNN`) — numbering continuity is a discovery asset.
- Convergence ADR numbering: **now fixed by Authority act.** The original recommendation in this record (0160+ continuation band) was superseded by AUTHORITY-ADR-NUMBERING-RECONCILIATION-01 (AD-NR-1/AD-NR-2), which allocates the reclaimed 0145–0150 gap: ADR-0145=CONV-01 … ADR-0150=CONV-06. AD-NR-3 records that ADR-0151..0159 remain authoritative predecessors despite higher ordinals — the convergence programme is governed by architectural dependency, not numerical order (AD-NR-8 requires dependency to be recorded in provenance wherever numbering misleads). AD-NR-6/AD-NR-7 establish the standing policy: no gap repurposing without an explicit Authority act; candidate-number alignment no longer presumed.
- Structure: Status (Accepted — convergence; authority basis = cited review acts) · Purpose · Governing Determinations (verbatim determination IDs with citations into the Tranche-12 history estate) · Reconciled Sources (per-ADR pointer table) · Authority Axis (the four mandatory questions per the F:12 discipline) · Non-Responsibilities · Successor Direction.
- Each convergence ADR consumes prior convergence ADRs by reference; CONV-06 consumes all.

---

## 4. Convergence ADR Specification Table (summary)

| ID | Title | Promotes | Primary superseded sources | Depends on |
|---|---|---|---|---|
| CONV-01 | Authority-Boundary Topology of Lattice 1.0 | DT-1/2/6, TD-7R | 0092, 0112, 0124, 0142 (interpretive) | — |
| CONV-02 | Addressability and Discovery Architecture | AM-1..8, DM-1..10, AKS, AA | 0095–0099, 0126–0129, 0131, 0133, 0152, 0153 | CONV-01 |
| CONV-03 | Registry Architecture and Canonical Meaning | REG-1..18, F12-RFC-REG-01 closure | 0001–0009, 0014, 0093-amendment framing, 0097, 0121, 0151–0154, 0158, 0159 | CONV-01, CONV-02 |
| CONV-04 | Collaboration and Federation Across Authority Boundaries | CB, AB, XE, FD, FP, FE, FT, M-1..4 | 0008, 0046, 0047–0052, 0130, 0134, 0135, 0155, 0157 | CONV-01, CONV-03 |
| CONV-05 | Mesh Architecture and the Federation Seam | MD-1..5, MA-1..4 (+ ADR-0144 reconciliation note) | 0132, 0142, 0143 (interpretive) | CONV-01, CONV-04 |
| CONV-06 | Lattice 1.0 Definition | LD-1..3, CA, terminal estate | umbrella references | CONV-01..05 |

**Numbering allocation (post-analysis Authority act):** AUTHORITY-ADR-NUMBERING-RECONCILIATION-01, AD-NR-2 — CONV-01..CONV-06 are reserved as **ADR-0145..ADR-0150** respectively; the former 0145–0150 gap is now an allocated architectural integration range (RF-NR-1); candidate-number alignment is no longer presumed (AD-NR-7); architectural dependency governs over numerical order (AD-NR-3/AD-NR-8).
