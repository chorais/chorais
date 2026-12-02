# ECOS-F-12-3-d6 — Determination Package
## Addressing and Discovery Determination Work Unit · ECOS-F:12:3

Tranche: ECOS-F:12 — Topology, Authority and Knowledge-System Architecture

Deliverable: D-6 of 7

Record class: **Consolidated review package for AUTHORITY-ECOS-F-12-3-REVIEW-01.** Contains no new determination content; it consolidates D-1..D-5 for review, maps commission acceptance criteria, answers the review gates, records handoffs, and lists items requiring Authority action. Ineffective until AUTHORITY-ECOS-F-12-3-REVIEW-01 accepts it (charter §5.3).

---

## 1. Determinations Summary

| ID | Determination | Deliverable | Grade |
|---|---|---|---|
| AM-1 | Four-layer addressability model (L1 identity / L2 reference / L3 locator / L4 discovery expression) is the addressability architecture of Lattice 1.0 (ADR-0152 D-A adopted; IA-02/IA-03 layer-consistent) | d1 §1 | Determination |
| AM-2 | An address is a locator-plane (L3) construct — operational, human-readable, non-authoritative, resolution-required, never persisted where deterministic references are required, no semantic standing (AQ-1; RG-12-3-A) | d1 §2 | Determination |
| AM-3 | Determinism-of-intent test governs classification of scheme-shaped forms: wildcard-bearing forms are L4 discovery expressions regardless of surface; RIA-07 confirmed (RG-12-3-B/C) | d1 §3 | Determination |
| AM-4 | Authority designation is the locator's only authority-bearing component — a reference to authority, never a grant; absent designation = local resolution only; RIA-10 and RIA-08 confirmed (AQ-11 partial) | d1 §4 | Determination |
| AM-5 | Locator depth/naming discipline: depth is presentation-class, never authority-class (W-1 dispositioned); runtime boundaries never structural in identifiers (RIA-04); namespace hierarchy = key convention, traversal → discovery | d1 §5 | Determination |
| AM-6 | Scheme posture: no global locator grammar or scheme vocabulary adopted; scheme families consumed as implementation renderings; version-selection deferred (ADR-RES-01); registry-side scheme/routing ownership → :12:4 | d1 §6 | Determination |
| AM-7 | **C-6 RESOLVED** — identity remains opaque and location-independent; ownership participates in addressing only as the L3 authority designation; RIA-05 ownership-in-address reading not adopted; T-3/T-6 classification confirmed | d1 §7 | Determination (closure via accepting act) |
| AM-8 | Identity–reference–locator–discovery-expression relationship and conversion rules fixed; failure classes FR-CAN-1 only (AQ-2) | d1 §8 | Determination |
| DM-1 | Discovery chain fixed and non-reorderable: governance filter → collection filter → discovery in Discovery Scopes → ranked candidate set (monotonic narrowing) → candidate→resolution handoff → reference resolution | d2 §1 | Determination |
| DM-2 | **TR-4 RESOLVED** — visibility-first sequencing adopted; charter assumption "discovery derives from addressing" amended to: discovery derives from visibility-governed scope; locators constructed at resolution | d2 §2 | Determination (tension update via accepting act) |
| DM-3 | Discovery cannot occur without visibility evaluation — fail-closed at every contributing node, never delegated (AQ-6: NO) | d2 §3 | Determination |
| DM-4 | Visibility exists without discovery — visibility is not a pipeline stage (AQ-7: YES) | d2 §4 | Determination |
| DM-5 | Discovery-expression boundary: L4, 0..n, never persisted as reference, never embedded in locator; no grammar adopted (ADR-DISC-01 venue stands) | d2 §5 | Determination |
| DM-6 | Discovery Scope first-class; no scope value bypasses visibility; failure posture per ACA-10 fail-closed/degradation plane split (AQ-8) | d2 §6 | Determination |
| DM-7 | Candidate-set rules: one logical artefact, monotonic narrowing, ranking post-construction; exchange provenance carries source-authority; no tenth surface | d2 §7 | Determination |
| DM-8 | Collections are optional accelerators, never mandatory boundaries (ADR-0125 D-9); discovery operates directly against fabric; collection discovery = registry concern (F8-D9 → :12:4); collection-model §9 strong reading NOT adopted | d2 §8 | Determination |
| DM-9 | Discovery-time access-control gap in IA estate recorded as F:13 alignment observation — ratified governance filter governs; not a :12:3 gap | d2 §9 | Observation |
| DM-10 | Cross-fabric discovery only via Exchange; participation lattice-level never node-level; distribution within-lattice vs federation cross-lattice (ADR-0130 D-8); federation/mesh stay :12:6/:12:7 | d2 §10 | Determination |
| AKS-1 | Addressable Knowledge Space = composition of ratified constructs: authority designation + locator-layer scope context + namespace-path organisation + discovery scope bounds + collection-derived visibility filters (AQ-3) | d3 §1 | Determination |
| AKS-2 | Addressable Knowledge Space is NOT a first-class architectural construct — composition of ratified constructs presenting as a derived named view at locator/organisation/visibility planes; no authority, no node, no record class (AQ-4; RG-12-3-D/E) | d3 §2 | Determination |
| AKS-3 | Commission §6 alternatives: first-class REJECTED; composition ADOPTED; derived view ADOPTED (presentation); governance surface NO; addressing surface YES (primary architectural identity) | d3 §3 | Determination |
| AKS-4 | Representation without violating DT-1/DT-2/DT-6: locator-layer scoping composition (ADR-0152 D-F); review examples decomposed onto ratified layers (AQ-10) | d3 §4 | Determination |
| AKS-5 | Elevation question remains routed to :12:5 (AD-12-2-R10); :12:3 records no addressing need requires elevation | d3 §5 | Determination/Posture |
| AKS-6 | TD-7R applied: "Addressable Knowledge Space" canonical; "sub-lattice" retired in new records | d3 §6 | Determination |
| VG-1 | Visibility, addressability and governance remain separate concerns; no merged construct (AQ-5; VD-3/AD-12-2-R4 reaffirmed) | d4 §1 | Determination |
| VG-2 | Evaluation ordering governance → visibility → discovery → addressing/resolution → retrieval; ACA-10 fail-closed vs degradation plane split governs failures | d4 §2 | Determination |
| VG-3 | **C-8 RESOLVED-BY-LAYER-SEPARATION** — weak reference = verification-state attribute of an L2 reference (Unresolved/Ambiguous outcomes), never meaning multiplicity; registry stays arbiter of canonical meaning; candidate sets are L4, never persisted; loud-failing failures; T-5 dissolved, T-6 answered | d4 §3 | Determination (closure via accepting act) |
| VG-4 | VD-1..VD-3 consumed and confirmed at the addressing layer; convergence on existing objects; elevation → :12:5 | d4 §4 | Determination |
| VG-5 | TR-13 digest-depth obligation discharged for this work unit; standing discipline continues for :12:4 onward | d4 §5 | Procedural |
| AA-1 | Addressing implies no authority beyond designation-by-reference; namespace delegation = authority act (RIA-10); standing ADR-0152 boundaries reaffirmed (AQ-11) | d5 §1 | Determination |
| AA-2 | Discovery implies no authority — cannot self-authorise; exchange never grants visibility (AQ-12) | d5 §2 | Determination |
| AA-3 | Issuance posture determined (apophatic): identity exists by declaration, no issuer architecturally required (ADR-0151 D-5; IP-5/IP-6); positive mechanics DEFERRED (F10-OQ1/F10-FC8; GOV) (AQ-13) | d5 §3 | Determination + Deferral |
| AA-4 | **C-7 RESOLVED-BY-RECONCILIATION** — ADR-0151 D-5 is the located later ratified reconciliation record; ADR-0142 D-4 reservation narrowed not overturned; residual positive question recorded, not dissolved; T-4 confirmed, T-1 residual dissolved | d5 §4 | Determination (closure via accepting act) |
| AA-5 | **TR-10 addressability-layer disposition** — consolidated where-authority-does/does-not-live register for the addressing and discovery layers; designation semantics ratified, issuance mechanics undefined (deferred); TR-10 remains OPEN for :12:5/:12:7 | d5 §5 | Determination (tension narrowed, not closed) |
| AA-6 | C-6 cross-reference to d1 AM-7 adopted without modification | d5 §6 | Cross-reference |

**Governing-question coverage (commission §4):** AQ-1 → AM-2; AQ-2 → AM-8; AQ-3 → AKS-1; AQ-4 → AKS-2; AQ-5 → VG-1; AQ-6 → DM-3; AQ-7 → DM-4; AQ-8 → DM-6; AQ-9 → DM-8; AQ-10 → AKS-4; AQ-11 → AM-4/AA-1; AQ-12 → AA-2; AQ-13 → AA-3. **All thirteen governing questions answered.**

---

## 2. Acceptance Criteria Compliance (AC-12-3-1 .. AC-12-3-10)

| Criterion | Disposition | Where |
|---|---|---|
| AC-12-3-1 — all addressing concepts dispositioned | **SATISFIED** | AM-1..AM-8 (layers, address, classification, designation, depth/naming, schemes, C-6, relationships) |
| AC-12-3-2 — all discovery concepts dispositioned | **SATISFIED** | DM-1..DM-8, DM-10 (chain, sequencing, visibility dependency, expressions, scopes, candidate sets, collections, cross-fabric) |
| AC-12-3-3 — C-6 dispositioned | **SATISFIED** | AM-7 (RESOLVED; closure via accepting act) |
| AC-12-3-4 — C-7 dispositioned | **SATISFIED** | AA-4 (RESOLVED-BY-RECONCILIATION; closure via accepting act) |
| AC-12-3-5 — C-8 dispositioned | **SATISFIED** | VG-3 (RESOLVED-BY-LAYER-SEPARATION; closure via accepting act) |
| AC-12-3-6 — TR-4 receives a determination | **SATISFIED** | DM-2 (RESOLVED — visibility-first adopted; register update via accepting act) |
| AC-12-3-7 — TR-10 receives an addressability-layer disposition | **SATISFIED** | AA-5 (consolidated disposition; TR-10 remains open for :12:5/:12:7) |
| AC-12-3-8 — Addressable Knowledge Space receives a determination | **SATISFIED** | AKS-1..AKS-6 (exists as composition; not first-class; elevation → :12:5) |
| AC-12-3-9 — authority-axis completeness test | **SATISFIED** | TR-10 statements in every determination section of d1..d5; AA-5 consolidated register |
| AC-12-3-10 — no violation of DT-1, DT-2, DT-6 | **SATISFIED** | Explicit re-tests at AKS-2/AKS-4; topology model untouched; no new authority locus |

**All ten acceptance criteria satisfied.**

## 3. Review-Gate Answers (RG-12-3-A .. RG-12-3-G)

| Gate | Answer |
|---|---|
| RG-12-3-A — What is an address? | AM-2: a locator-plane (L3) operational, human-readable expression of current reachability; non-authoritative; requires resolution; never persisted where deterministic references are required |
| RG-12-3-B — What is a locator? | AM-1/AM-4: the L3 construct — reference-class routing + authority designation + identity path + optional operational context; designation anchored; no semantic standing (DT-7) |
| RG-12-3-C — What is a discovery expression? | AM-3/DM-5: an L4 evaluated expansion form, 0..n candidates, never persisted as reference, never embedded in a locator; classification by determinism-of-intent; no grammar adopted |
| RG-12-3-D — Does an Addressable Knowledge Space exist? | YES — in the restricted composition sense (AKS-1): a bounded, governed, addressable naming context within one Authority Domain |
| RG-12-3-E — Does it become a first-class construct? | NO (AKS-2/AKS-3); elevation question routed to :12:5 (AKS-5) |
| RG-12-3-F — What authority implications exist? | AA-1/AA-2/AA-5: addressing implies only designation-by-reference; discovery implies none; :12:3 creates no new authority; consolidated register at AA-5 |
| RG-12-3-G — What remains deferred? | See §5 below |

## 4. Handoffs to Subsequent Work Units

| Target | Handoff items |
|---|---|
| **:12:4 Registry Architecture Review** | Scheme enumeration/routing adoption work (AM-6); collection discovery as registry concern (F8-D9, DM-8); IA-03 O4/O5 → IA-09 per ACA-07 D-6 — untouched; fenced RegistryHub posture and resolution-strategy openness (`LocalOnly/LocalPreferred/MeshPreferred/MeshRequired`) recorded as candidate-grade inputs only (AM-6); F11-FC12 RegistryHub federation deferral (pending F:12) recorded as an input; registry curation authority executes recorded governance (VG-3) — :12:4 to determine the registry architecture consistent with it |
| **:12:5 Collaboration Boundary Determination** | Elevation question for Addressable Knowledge Space / Governed Knowledge Space (AD-12-2-R10; AKS-5; VG-4); VD-1..VD-3 convergence findings; TR-10 ownership for the collaboration layer; positive-attribution gap remains live |
| **:12:6 Federation Determination** | Cross-fabric discovery only via Exchange (DM-10); distribution within-lattice vs federation cross-lattice (ADR-0130 D-8); exchange provenance rules (DM-7); :12:3 determines no federation semantics |
| **:12:7 Mesh Determination** | TR-1 remaining component (node concerns lifted across trust boundaries) — unproven, open; TR-10 ownership for the mesh layer; AC-1 assumption remains live (no downstream unit may assume it true) |
| **:12:8 Lattice 1.0 Completeness** | Deferred issuance mechanics (AA-3/AA-4; GOV / F10-OQ1); DM-9 IA alignment observation for F:13 conformance; discovery-expression grammar venue (ADR-DISC-01); scheme vocabulary adoption status (AM-6); version-selection deferral (ADR-RES-01) |
| **F:13 (entry estate)** | DM-9 alignment item; IA contracts candidate-grade subordination to ratified instruments (DM-9, d1 §9) |

## 5. Deferred Items (RG-12-3-G)

- **Identity issuance mechanics** (who issues, by what mechanism) — deferred by ADR-0151 D-5, F10-OQ1/F10-FC8; routes to GOV positive-attribution work; recorded at AA-3/AA-4; NOT dissolved.
- **Discovery-expression grammar** — venue remains ADR-DISC-01 (DM-5); no grammar adopted.
- **Scheme enumeration/vocabularies** — adoption/alignment work; routes to :12:4 (AM-6).
- **Version-selection semantics** — deferred to ADR-RES-01 (AM-6).
- **Addressable Knowledge Space elevation** — routed to :12:5 (AKS-5).
- **Cross-fabric discovery/exchange semantics** — :12:6/:12:7 (DM-10).
- **TR-10 positive authority attribution** — narrowed at this layer (AA-5), open for :12:5/:12:7 and GOV.

## 6. Items Requiring Authority Action

1. **Accept or amend the determination set** AM-1..AM-8, DM-1..DM-10, AKS-1..AKS-6, VG-1..VG-5, AA-1..AA-6.
2. **Close C-6, C-7 and C-8 by act** (recommended dispositions: RESOLVED; RESOLVED-BY-RECONCILIATION; RESOLVED-BY-LAYER-SEPARATION) per AD-12-0-R2 — no closure occurs without the accepting act.
3. **Record TR-4 as resolved** (visibility-first sequencing adopted; charter assumption amended) and **TR-13 as carried** (standing digest-depth discipline).
4. **Record the issuance deferral** (AA-3/AA-4) as the governing :12:3 posture on identity issuance — apophatic determined, cataphatic deferred to GOV / F10-OQ1.
5. **Note the DM-9 IA alignment observation** for the F:13 entry estate.
6. **Confirm the routing table** (§4) as the mandatory consumption obligations for :12:4..:12:8 commissions.

## 7. Restriction Compliance (commission §10)

No determination was made of registry architecture (:12:4 — AM-6 explicitly fences it), collaboration boundaries (:12:5 — AKS-5 routes elevation), federation (:12:6 — DM-10 fences), mesh (:12:7 — TR-1 untouched), F:13 posture (:12:8 handoffs only), protected-concept topology (untouched), or implementation of addressing/discovery (documentation-only; zero code). DT-1/DT-2/DT-6 are unviolated (AC-12-3-10). Annex D v2 terminology discipline observed throughout (bare-word "topology" qualified per AD-12-1-R5; TD-7R applied at AKS-6).
