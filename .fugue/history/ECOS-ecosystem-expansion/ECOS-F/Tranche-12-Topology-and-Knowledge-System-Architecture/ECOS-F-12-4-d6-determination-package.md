# ECOS-F-12-4-d6 — Determination Package
## Registry Architecture Review Work Unit · ECOS-F:12:4

**Record class:** Determination package (review-ready; ineffective until AUTHORITY-ECOS-F-12-4-REVIEW-01 accepts). Consolidates REG-1..REG-18 (d1..d4) and the dispositions of d5 into the review surface required by commission §10–§12.

---

## 1. Determinations Summary

| ID | Determination | Deliverable | Grade |
|---|---|---|---|
| REG-1 | A registry is the governed meaning-plane surface of an Authority Domain; the entrypoint role is architectural, the hub implementation is not | d1 | Determination (recommendation-grade pending review) |
| REG-2 | Registry responsibilities: canonical-meaning holding, declaration admission, conformance/revision gating, collection-discovery support (F8-D9), scheme/routing declaration, taxonomy holding | d1 | Determination |
| REG-3 | Registry non-responsibilities: no authority creation, no trust verdicts, no federation engagement, no visibility doctrine, no mesh doctrine, no identity issuance, no ontology authorship | d1 | Determination |
| REG-4 | Relationship map: collections ↔ registries (discovery support, F8-D9) ↔ Authority Domains (ownership) ↔ Addressable Knowledge Spaces (composition, AKS posture) | d1 | Determination |
| REG-5 | RegistryHub/entrypoint posture: entrypoint role architectural; hub component implementation; LocalOnly/LocalPreferred intra-domain; MeshPreferred/MeshRequired fenced to :12:6/:12:7 | d1 | Determination with fences |
| REG-6 | Registry Families EXIST as governance constructs; Family(Governance)/Family(Taxonomy) two-sense reconciliation (ADR-0158 D-1) | d2 | Determination |
| REG-7 | Family authority = TM-1 delegated definition authority only; never-transfer triad (ADR-0158 D-6); families own nothing (D-5) | d2 | Determination |
| REG-8 | Ownership model: domain-owned default; no nesting by default; split ownership prohibited; deviations only by explicit governance declaration (nested-lattice Condition 2b); RA-02 "family-owned" reading NOT adopted | d2 | Determination |
| REG-9 | ADR-0159 consumed as ratified federation input, fenced to :12:6; D-2 layer-consistent with :12:2/TD-7R | d2 | Consumption record |
| REG-10 | Registry architecture introduces NO new authority surface; the registry is an exercise point of the owning domain's authority | d3 | Determination (authority-axis test satisfied) |
| REG-11 | Registry authority vs registry trust are distinct postures; trust is not authority and confers none | d3 | Determination |
| REG-12 | TR-10 narrowed at the registry layer: authority is domain-attributable through the registry; mandate-declaration residual remains OPEN → :12:5/:12:7/GOV | d3 | Determination with open residual |
| REG-13 | IA-09 consumption: §3.2/§3.3 aligned; §1.4 Mesh Authority Principle fenced to :12:7 as C-3 subject | d3 | Consumption record |
| REG-14 | Ontology ⊃ taxonomy ⊃ meaning ⊃ registry layering — layered, not competing | d4 | Determination |
| REG-15 | Meaning becomes canonical through governed admission at the owning registry | d4 | Determination |
| REG-16 | Taxonomy ownership follows authority; single-ownership default; multi-family holding only by explicit authority; cross-estate class assignment routed to :12:5 | d4 | Determination with route |
| REG-17 | Scheme/routing declaration posture (AM-6 consumption); no global scheme grammar; enumeration deferred to F:13; version selection remains ADR-RES-01 | d4 | Determination |
| REG-18 | Registry architecture is INDEPENDENT of federation; clean input estate for :12:6 enumerated | d4 | Determination |

**Contradiction and tension dispositions (d5):** C-4 RECLASSIFIED (cross-estate residual → :12:5); C-5 RESOLVED-BY-LAYERED-OWNERSHIP-MODEL; C-9 RESOLVED-BY-RETIREMENT; TR-3 ADOPTED as binding constraint; TR-5 doctrine discharged, GOV records-hygiene flag remains; AC-4 DISCHARGED; F12-RFC-REG-01 PARTIALLY DISCHARGED with itemised residual routing.

---

## 2. Acceptance Criteria Compliance (AC-12-4-1 .. AC-12-4-10)

| Criterion | Status | Evidence |
|---|---|---|
| AC-12-4-1 Registry definition determined | SATISFIED | REG-1 (d1) |
| AC-12-4-2 Registry-family posture determined | SATISFIED | REG-6, REG-7, REG-8 (d2) |
| AC-12-4-3 Registry authority posture determined | SATISFIED | REG-10, REG-11 (d3) |
| AC-12-4-4 Relationship to collections determined | SATISFIED | REG-2.5, REG-4 (d1; F8-D9) |
| AC-12-4-5 Relationship to taxonomies determined | SATISFIED | REG-14, REG-15, REG-16 (d4) |
| AC-12-4-6 C-4 dispositioned | SATISFIED | d5 §2 |
| AC-12-4-7 C-5 dispositioned | SATISFIED | d5 §3 |
| AC-12-4-8 C-9 dispositioned | SATISFIED | d5 §4 |
| AC-12-4-9 TR-3 dispositioned | SATISFIED | d5 §5 |
| AC-12-4-10 Authority-axis completeness satisfied | SATISFIED | REG-1.d, REG-7, REG-8, REG-10 (consolidated statement, d3 §1), REG-16; every determination carries the axis statement |

---

## 3. Review-Gate Answers (RG-12-4-A .. RG-12-4-G)

- **RG-12-4-A — What is a Registry?** The governed meaning-plane surface of an Authority Domain (REG-1), with the responsibilities (REG-2) and prohibitions (REG-3) stated and the entrypoint/hub separation recorded (REG-5).
- **RG-12-4-B — Do Registry Families exist?** Yes — as governance constructs holding declared structure over related domains' estates, never as owners, authority surfaces or trust subjects (REG-6, REG-7; ADR-0158).
- **RG-12-4-C — Do registries hold authority?** No. The registry is an exercise point of the owning domain's authority (REG-10); registry authority and registry trust are distinct postures (REG-11).
- **RG-12-4-D — How does meaning become canonical?** Governed admission at the owning registry (REG-15), within the ontology ⊃ taxonomy ⊃ meaning ⊃ registry layering (REG-14).
- **RG-12-4-E — How does taxonomy relate to authority?** Taxonomy ownership follows authority: single-ownership default at the owning domain; multi-family holding only by explicit authority act (REG-16).
- **RG-12-4-F — How is F12-RFC-REG-01 dispositioned?** Partially discharged; two of seven capability areas determined, one prepared with a ratified constraint estate, four routed with named destinations; recommended to hold the concern open for single closure at :12:8 (d5 §6).
- **RG-12-4-G — What remains for Federation?** The clean input estate enumerated at REG-18 (d4): determined registry definition, ownership model, family constructs, scheme/routing declaration posture, ADR-0159 ratified constraints (D-7 only Authority Domains federate; D-8 no family discovery filter class; D-9 families not trust subjects), DM-10 exchange posture — federation determination itself remains wholly owned by :12:6.

---

## 4. Handoffs to Subsequent Work Units

**:12:5 — Collaboration Boundary Determination (consumes):**
- AKS-5, VD-1..VD-3, AD-12-2-R10, AD-12-3-R5, AD-12-3-R12 (existing routes).
- C-4 residual: cross-estate taxonomy-class assignment (Lattice ↔ Chorais class ownership) — genuine authority question, T-1 residual (d5 §2).
- Cross-estate registry relationships and Lattice ↔ Chorais registry interoperability — boundary-layer review subjects (d5 §6, areas 5/7).
- TR-10 mandate-declaration residual — collaboration-boundary layer (REG-12; AD-12-3-R12).

**:12:6 — Federation Determination (consumes):**
- REG-18 clean input estate (d4 §REG-18 enumeration).
- DM-10, ADR-0155/0157/0159 federation estate; C-10 joint trust mapping (TR-6); F11-FC12 lineage.
- REG-5 fences: MeshPreferred/MeshRequired entrypoint postures become determinable only under :12:6/:12:7.
- REG-9 fence: ADR-0159 content is ratified constraint input, not a substitute for determination.

**:12:7 — Mesh Determination (consumes):**
- TR-1 remainder (AC-1 — UNPROVEN, node concerns lifted across trust boundaries).
- C-3 (IA-09 §1.4 Mesh Authority Principle — REG-13 fence).
- TR-10 mesh-layer residual (REG-12, AD-12-3-R12).
- REG-5 fence: MeshRequired entrypoint posture.

**:12:8 — Lattice 1.0 Completeness and Terminal-State Determination (consumes):**
- REG-17 deferred scheme enumeration (venue candidate).
- F12-RFC-REG-01 recommended single-closure posture (d5 §6) — the Authority may close the concern here once residual routes conclude.
- Deferred identity-issuance mechanics posture (AA-3/AA-4 lineage; C-7 closure record) remains deferred-not-forgotten.

**F:13 (conformance tranche, inherits):**
- REG-17 enumeration obligation (scheme families enumeration as conformance work).
- TR-3 adopted constraint: registry posture aligns with (never derives from) authority-boundary topology; meaning-plane content is topology-independent.
- GOV records-hygiene flag (TR-5 b): family-ownership act statement location/registration.

**GOV (routed, non-F:12):**
- TR-5 records-hygiene flag (d5 §8b): locate-and-register or formally supersede the pre-F:12 family-ownership act statement.
- TR-10 mandate-declaration mechanics (GOV layer, alongside :12:5/:12:7 routes).

---

## 5. Deferred Items

| Item | Posture | Destination |
|---|---|---|
| Cross-estate taxonomy-class assignment | Genuine T-1 residual, undetermined | :12:5 |
| Cross-estate registry relationships; Lattice ↔ Chorais registry interoperability | Undetermined | :12:5 (boundary), F:13 (realisation) |
| Registry federation; cross-registry discovery protocols; registry synchronisation | Undetermined; input estate clean and complete | :12:6 |
| Mesh entrypoint postures (MeshPreferred/MeshRequired) | Fenced | :12:7 |
| Mesh Authority Principle (IA-09 §1.4 / C-3) | Fenced | :12:7 |
| TR-10 mandate-declaration residual | OPEN, Priority Review Item posture preserved | :12:5, :12:7, GOV |
| Scheme-family enumeration | Deferred determination venue | :12:8 candidate / F:13 |
| AC-1 (TR-1 remainder), AC-5 (positive authority attribution) | UNPROVEN / UNPROVEN | :12:7; :12:5+:12:7 |
| F12-RFC-REG-01 closure act | Awaiting Authority choice (hold-to-:12:8 recommended) | :12:8 |
| Identity issuance mechanics | Deferred (C-7 closure posture) | GOV / F10-OQ1 lineage |

---

## 6. Items Requiring Authority Action

1. **Accept REG-1..REG-18** as the registry-architecture determination estate (subject to review).
2. **Close C-4** (as RECLASSIFIED, with the cross-estate residual routed to :12:5), **close C-5** (RESOLVED-BY-LAYERED-OWNERSHIP-MODEL), **close C-9** (RESOLVED-BY-RETIREMENT) by Authority act — per AD-12-0-R2 these closures cannot occur in this record.
3. **Record TR-3 adoption** as a standing binding constraint on F:12 and F:13 work.
4. **Note the GOV records-hygiene flag** (TR-5): the unrecorded family-ownership act statement requires location-and-registration or formal supersession.
5. **Note the TR-10 narrowing** (REG-12): Priority Review Item posture preserved; residual routes recorded.
6. **Disposition F12-RFC-REG-01**: either reclassify now to partially-discharged/routed, or (recommended) hold for single closure at :12:8.
7. **Note AC-4 discharged** in the open-assumption register.

---

## 7. Restriction Compliance (commission §13)

No federation determination (REG-18/REG-9 fences; ADR-0159 consumed as ratified input only), no mesh determination (:12:7), no implementation of RegistryHub, Registry Families, Registry Federation or discovery protocols, no addressing implementation or determination beyond AM-6/DM-8/DM-10 consumption (REG-17, REG-2.5, REG-4), no collaboration-boundary determination (routed residuals only), no F:13 authority exercised, no pause lifted (thirteen standing pauses remain UNLIFTED), no Register mutation (Register Revision 14 unchanged), determination-vs-conformance boundary preserved (F:12 determines; F:13 conforms — AD-12-C-9), authority-axis completeness satisfied in every determination.
