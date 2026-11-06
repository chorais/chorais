# CORE-D1 — ADR Implementation Digests (ADR-0101…ADR-0106)

Tranche: ECOS-CORE · Deliverable: CORE-D1 (Foundation Design Consolidation)
Record type: Tranche working record (drafting material for the Plugin Foundation Implementation Plan and per-ADR acceptance criteria)
Date: 2026-11-04
Provenance: two independent sub-agent digests produced 2026-11-04 (sessions 07258795 / 92f18adf), reading the ratified ADRs in `docs/adr/` in full. Retained verbatim below. This record grants no authority; it consolidates evidence.

**Ratified corpus note (corrects commission shorthand):** the six ratified ADRs are —

| ADR | Ratified title | Ratification act | Date |
|---|---|---|---|
| ADR-0101 | Plugin Distribution, Manifest & Identity | AD-ADR-0101-RATIFICATION-01 | 2026-10-27 |
| ADR-0102 | Capability & Trait Architecture | AD-ADR-0102-RATIFICATION-01 | 2026-10-27 |
| ADR-0103 | Resource Architecture | AD-ADR-0103-RATIFICATION-01 | 2026-10-27 |
| ADR-0104 | Resolution, Selection, Admission & Candidate Sets | AD-ADR-0104-RATIFICATION-01 | 2026-10-27 |
| ADR-0105 | Provenance, Trust & Integrity | AD-ADR-0105-RATIFICATION-01 | 2026-10-27 |
| ADR-0106 | Chord Query Surfaces & Collection Semantics | AD-ADR-0106-RATIFICATION-01 | 2026-10-28 |

---

# DIGEST SET A — ADR-0101…ADR-0103

## ADR-0101 — Plugin Distribution, Manifest & Identity

### 1. Ratified normative positions

- **§1 (Status):** Ratified by AD-ADR-0101-RATIFICATION-01 (2026-10-27). Binding architectural reference; successor ADRs (ADR-0102–0106) shall consume it as foundational guidance.
- **§4 (Decision):** The architecture shall formally distinguish `Plugin`, `Distribution`, `Manifest`, `Registration`, `Registry Object` as separate concepts.
- **§5.1:** A Plugin is *the distributable architectural unit*; it is not a Provider, Memory, Registry Object, Capability, or Resource — but "may contain any combination of these things."
- **§5.2:** A Distribution is *the deployable form of a Plugin*. "This ADR intentionally does not mandate a deployment format."
- **§5.3:** "Each Distribution shall contain a Manifest. The Manifest acts as the authoritative admission artefact for the Plugin." It describes Identity, Version, Metadata, Declarations, Registrations. "The Manifest is authoritative. Runtime-derived metadata is not authoritative." "Declaration content is reserved for future ADRs. This ADR does not define declaration schemas."
- **§5.4:** A Distribution may register Providers, Memories, Scenas, Safety Components, Future Registry Objects. "Registrations are derived from Manifest content."
- **§5.5:** Registry Objects remain independently addressable entities, are not Plugins, and not all derive from Plugins. "The Registry is the primary destination for Plugin-originated registrations." "Registry Objects are addressable and discoverable without an additional runtime lookup layer. The RegistryHub continues to operate on Registry Objects. This ADR consumes ADR-0097."
- **§6.1 (Identity Model):** "A Plugin possesses a Plugin Identity. Plugin Identity originates at the Distribution level. Registry Objects shall not define Plugin Identity. Registry Objects inherit Plugin Identity. Plugin Identity enters the resolution vocabulary through this ADR, consistent with ADR-0099." Loose estate usage of "plugin" is distinct from the defined Plugin.
- **§6.2 (Fully Qualified Identity):** Plugin identity shall be represented as `name@version` (e.g. `qdrant@2.1.0`, `chorais-memory@5.0.2`); in fully qualified addressing a namespace prefix appears (e.g. `example.chorais.qdrant@2.0`). "The exact syntax may evolve but the architectural requirement remains: Version forms part of Identity."
- **§6.3 (Version Is Identity):** "Version is not metadata. Version is part of identity." `plugin@1.0.0 ≠ plugin@2.0.0` architecturally. "Identity and compatibility are separate architectural concerns. ADR-0101 defines identity. ADR-0006 defines compatibility. This ADR does not create or redefine compatibility behaviour."
- **§6.4 (Immutability):** "A realised Plugin Identity shall be immutable. A Plugin shall never modify its identity after admission."
- **§6.5 (Identity Persistence):** "Plugin Identity survives changes to registrations. Removing a registration does not remove the Plugin."
- **§6.6 (Shorthand Addressing):** `name` and `name@latest` "are shorthand references only. Shorthands are not identities. Shorthands shall resolve to a concrete Plugin Identity before execution."
- **§6.7 (Deployment Version):** "A Plugin's version is its deployment version. Plugin-contributed Registry Objects do not carry independent deployment versions."
- **§7:** Registry Object Identity and Plugin Identity are separate concerns; composition `Plugin Identity + Registration Identity → Registry Object Identity`; "Registry Objects inherit Plugin Version from the admitted Plugin." (Applies to Plugin-originated Registry Objects.)
- **§7.1 (Addressability):** A Plugin-originated Registry Object is addressable as the composed form within its namespace family, e.g. `example.chorais.qdrant.qdrant-db@2.0`; "this addressing does not affect versioning of other namespace families, such as stdlib and workspace."
- **§8.1 (Freeze Boundary):** Once selection and resolution occur, `Plugin Identity`, `Plugin Version`, `Registry Object Identity` "shall become frozen execution facts."
- **§8.2 (Replay):** "Replay shall operate against frozen identities. Replay records must preserve: Plugin Identity, Plugin Version, Registry Object Identity used during original execution. Replay re-derivation treats the frozen Plugin Identity as a constraint against which re-derivation is validated." Composes with ADR-0096 replay posture and ADR-0100 replay identity principle.
- **§9 (Provenance):** "Plugin provenance becomes a first-class architectural concern. Registry Objects shall preserve origin information describing: Distribution, Plugin Identity, Plugin Version from which they originated. Loss of plugin origin information is architecturally invalid. Enforcement semantics … remain a future provenance, trust and integrity concern."
- **§10 (Manifest Hydration):** "Plugin metadata may be hydrated into runtime structures" (Capabilities, Resources, Exposure Declarations, Publisher Information, Operational Metadata). "Hydration mechanisms may vary. Hydrated information remains derived from Manifest authority."
- **§11 (Namespace Relationship):** Adopts the existing namespace-family model (stdlib, plugins, workspace, scena). "Namespace membership does not define Plugin Identity. … A Plugin Manifest that does not declare a namespace fails admissibility. Namespace authority and sub-namespace semantics are deferred to governance."
- **§12.1 (Atomic Admission):** "Plugin admission shall be atomic. … Admitted or Not Admitted. Partial admission is not considered a valid architecture state."
- **§12.2 (Registration Consistency):** "A Plugin's registrations shall enter the registry as a coherent set. Partial registration states are considered admission failures."
- **§12.3 (Admission Mechanics):** "Admission mechanics remain owned by future resolution and admission architecture. Placement of admission machinery shall respect ADR-0097, under which the RegistryHub does not host registration."
- **§13.1/§13.2:** Resolution attempts to obtain a valid Registry Object; success is not guaranteed. The ADR does not mandate `Resolve or Fail` as the only outcomes; resolution behaviour shall be defined by future pipeline architecture.
- **§13.4 (Constraint):** "Fabricated registry-object identities must not become architecturally indistinguishable from resolved identities. Any future fabrication model must remain explicitly identifiable."
- **§14 (Alias Posture):** Aliases remain a future concern; neither adopted nor rejected.
- **§16 (Rejected Alternatives):** Plugin ≠ Provider (RA-1); Plugin ≠ Registry Object (RA-2); version-is-metadata-only rejected (RA-3); partial admission rejected (RA-4); Registry Objects define Plugin Identity rejected (RA-5); deployment-unit-as-identity rejected (RA-6 — identity belongs to the Distribution artefact; deployment is an act upon it).

### 2. Required implementation surfaces

- **Plugin identity model types** (§6.1–6.3): a Plugin Identity representation carrying `name@version`, with namespace-qualified composed form (§6.2, §7.1); identity must be immutable post-admission (§6.4) and distinct from Registry Object identity and from compatibility metadata (§6.3).
- **Manifest concept & admission artefact** (§5.3, §11): a Manifest structure/contract that is authoritative for admission, carries identity, version, metadata, declarations, registrations, and a **mandatory namespace declaration** — absence of which fails admissibility (§11). Declaration *schemas* are explicitly not defined (§5.3, OQ-4), so the surface is a carrier + admissibility rule, not a schema.
- **Plugin-originated registration pipeline** (§5.4, §12.1–12.2, §12.3): machinery that derives Registrations from Manifest content and enters them into the registry as one atomic, coherent set — placed **outside the RegistryHub** (ADR-0097: RegistryHub does not host registration).
- **Registry Object provenance/origin fields** (§9): Registry Objects must carry origin information recording Distribution, Plugin Identity, Plugin Version. "Loss of plugin origin information is architecturally invalid."
- **Inheritance of Plugin Version onto Registry Objects** (§6.7, §7, §7.1): Plugin-contributed Registry Objects have no independent deployment version; their addressable identity composes Plugin Identity + Registration Identity.
- **Freeze/replay integration points** (§8.1–8.2): freeze of Plugin Identity/Version/Registry Object Identity at selection+resolution time; replay records extended to preserve those three facts; re-derivation validates against frozen Plugin Identity — integration with existing replay machinery (ADR-0096 posture, ADR-0100 replay identity).
- **Shorthand resolution behaviour** (§6.6): `name` / `name@latest` references must be resolved to concrete Plugin Identity before execution.
- **Resolution-vocabulary binding** (§6.1): "plugin identity" enters the resolution vocabulary per ADR-0099 — vocabulary/registry-metadata integration with the existing resolution vocabulary substrate.
- **Namespace-family integration** (§11): works within the existing namespace families (stdlib, plugins, workspace, scena) without new namespace semantics.
- **Fabrication identifiability constraint** (§13.4): any existing or future fallback/fabricated identity path (§3 notes such behaviour exists today in discovery) must remain explicitly distinguishable from resolved identities — this constrains existing discovery/fabrication code paths.
- **Explicitly *not* new surfaces:** no deployment-format mandate (§5.2), no RegistryHub category change (§5.5 — RegistryHub keeps operating on Registry Objects), no alias mechanism (§14), no capability/resource/trust machinery (§15 Neutral).

### 3. Open questions

- **OQ-1 (§17):** Should Plugin become a first-class ADR-0100 identity category? — Deferred.
- **OQ-2 (§17):** Publisher identity model — Deferred.
- **OQ-3 (§17):** Alias architecture — Deferred (also §14).
- **OQ-4 (§17):** Manifest schema structure — Deferred (§5.3: "does not define declaration schemas").
- **OQ-5 (§17):** Resolution fabrication policies — Deferred to ADR-0104 (§13.2–13.3 likewise leave resolution outcomes — Resolved/Fabricated/Deferred/Failed — to future ADRs with no preference recorded).
- Also deferred within body text: declaration content/schemas (§5.3), deployment format (§5.2), admission mechanics ownership (§12.3 — future resolution and admission architecture), enforcement semantics for provenance loss (§9), hydration mechanisms (§10), namespace authority and sub-namespace semantics (§11 — deferred to governance), alias categories Registry/Plugin/Migration (§14).

### 4. Dependencies

- **Header (Depends On):** ADR-0095, ADR-0096, ADR-0097, ADR-0098, ADR-0099, ADR-0100.
- **ADR-0097 (§5.5, §12.3):** RegistryHub continues to operate on Registry Objects; RegistryHub does not host registration — admission machinery must be placed accordingly.
- **ADR-0099 (§6.1):** Plugin Identity enters the resolution vocabulary consistent with ADR-0099.
- **ADR-0096 + ADR-0100 (§8.2):** replay posture and replay identity principle — freeze/replay surfaces must compose with these.
- **ADR-0006 (§6.3):** compatibility is owned by ADR-0006; ADR-0101 must not create or redefine compatibility behaviour.
- **Existing substrate (§2, §5.5, §11):** current Discovery, Registry Objects, Providers, Memories, Scenas, Namespaces subsystems; existing namespace-family model; existing discovery paths that "may currently fabricate fallback identities" (§3) which must remain explicitly identifiable (§13.4).
- **Blocks (header):** ADR-0102, ADR-0103, ADR-0104, ADR-0105, ADR-0106 all consume ADR-0101.
- **Migration surface (§15 Negative):** "may require migration of existing registration flows."
- Note: X7CP25/X7CP26 compatibility markers are **not** mentioned in ADR-0101 (they appear in ADR-0103 §12.5).

### 5. Acceptance-relevant testable behaviours

1. **Identity format:** a Plugin Identity serialises as `name@version`; the namespace-qualified composed form renders as `namespace.name@version` (§6.2); two identities differing only in version are unequal (§6.3).
2. **Immutability:** any attempt to modify a realised Plugin Identity after admission is rejected/invalid (§6.4).
3. **Identity persistence:** removing a Plugin's registration leaves the Plugin Identity intact; identity outlives registrations (§6.5).
4. **Shorthand resolution:** a `name` or `name@latest` reference never reaches execution unresolved — it must resolve to a concrete `name@version` first (§6.6).
5. **Registry Object version inheritance:** a Registry Object admitted via a Plugin carries the Plugin's version; it has no independent deployment version (§6.7, §7); its composed address is `plugin-namespace.plugin-name.registration-name@version` shaped (§7.1); stdlib/workspace versioning is unaffected (§7.1).
6. **Manifest authority:** runtime-derived metadata cannot override Manifest content (§5.3); Manifest is the admission gate.
7. **Namespace admissibility:** a Manifest without a namespace declaration fails admission (§11).
8. **Atomic admission:** a Distribution whose registration set partially succeeds leaves the registry unchanged — either all registrations enter or none (§12.1–12.2); partial registration is an admission failure.
9. **Registration placement:** admission machinery runs outside RegistryHub; RegistryHub consumes the resulting Registry Objects (§5.5, §12.3, ADR-0097).
10. **Provenance preservation:** every Plugin-originated Registry Object carries Distribution + Plugin Identity + Plugin Version origin; a code path that drops this is architecturally invalid (§9).
11. **Freeze boundary:** after selection+resolution, Plugin Identity/Version/Registry Object Identity are immutable execution facts (§8.1).
12. **Replay:** replay records contain the three identity facts from original execution; re-derivation against a mismatched Plugin Identity is flagged/invalidated (§8.2).
13. **Fabrication identifiability:** a fabricated/fallback registry-object identity is distinguishable from a resolved one through explicit marking (§13.4) — golden test on identity provenance/flag.
14. **Isolation of concerns:** Plugin admission never changes compatibility behaviour (ADR-0006 remains authoritative, §6.3); no alias mechanism is introduced (§14).

## ADR-0102 — Capability & Trait Architecture

### 1. Ratified normative positions

- **§1 (Status):** Ratified by AD-ADR-0102-RATIFICATION-01 (2026-10-27); binding; consumed by ADR-0103–0106.
- **§4 (Decision):** "The architecture adopts Capability and Trait as distinct concepts. Capabilities describe: What functionality exists. Traits describe: How that functionality is realised. Capabilities and Traits shall remain separate architectural dimensions. Resources remain a separate dimension governed by ADR-0103."
- **§4A Normative Requirements (all binding):**
  - **NR-1:** "A Capability SHALL describe functional outcomes. A Capability SHALL NOT identify a specific implementation."
  - **NR-2:** "A Trait SHALL describe implementation characteristics. A Trait SHALL NOT define Capability identity. A Trait SHALL NOT constitute Capability fulfilment in isolation."
  - **NR-3:** "Resources SHALL remain architecturally distinct from Capabilities and Traits. Capability evaluation SHALL NOT redefine Resource semantics. Resource ownership remains with ADR-0103."
  - **NR-4:** "Capability declarations SHALL originate from Plugin-originated declarations governed by ADR-0101 or equivalent future registration mechanisms. Capability declarations SHALL be attributable to an identifiable source."
  - **NR-5:** "Capability dependencies SHALL be expressible without reference to specific implementations. Dependencies MAY be satisfied by multiple implementations."
  - **NR-6:** "Capability Matching SHALL produce candidate possibilities. Capability Matching SHALL NOT perform Selection. SHALL NOT perform Resolution. SHALL NOT perform Admission."
  - **NR-7:** "Hydration SHALL preserve Capability identity. Hydration SHALL NOT create new Capabilities implicitly."
  - **NR-8:** "Capability architecture SHALL NOT define version compatibility semantics. Compatibility ownership remains with ADR-0006."
- **§5.1–5.3 (Core Concepts):** Capability = "What can it do?" (implementation-independent); Trait = "How does it do it?" (descriptive; does not define capability identity); Resource = "What environment exists?" — owned by ADR-0103; probing/observing is Resource Observation owned by ADR-0103 (BC-1).
- **§6 (Architectural Separation):** "These concerns shall not be collapsed" (Capability / Trait / Resource).
- **§7.1:** "Capabilities are first-class architectural concepts. Capabilities are not implementation names. Capabilities are not registry identities. Capabilities are not plugin identities."
- **§7.2 (Stable Vocabulary):** "Capabilities should be stable across implementations. Capability names constitute controlled vocabulary. Capability names SHALL NOT become uncontrolled free-form strings. The vocabulary is expected to operate as a core vocabulary plus an extensible vocabulary." Vocabulary governance mechanics deferred (OQ-3, OQ-4).
- **§7.3 (Ownership):** "Capability declarations originate from Plugin declarations defined by ADR-0101," traceable through Plugin→Distribution→Manifest→Capability Declaration "while remaining implementation-independent once declared." **Estate gap:** "Manifest-level capability declaration fields do not currently exist in the estate … The manifest capability-declaration surface is successor implementation work and a prerequisite for the declaration chain described here. This is recorded as an estate gap, not an ADR defect."
- **§8 (Capability Registration):** "Capabilities become associated with Registry Objects through registration" (Plugin→Manifest→Capability Declaration→Hydration→Registry Object). "Within the model defined by this ADR, Capabilities themselves are not Registry Objects. Capabilities describe Registry Objects." PD-1 (Capabilities as a dedicated RegistryHub registry category) is "explicitly acknowledged and remains open"; the ADR "neither adopts nor rejects PD-1" (OQ-1).
- **§9.1–9.3 (Traits):** Traits provide descriptive qualification distinguishing multiple implementations of the same Capability; "Traits do not define Identity, Capability Identity, Plugin Identity, Registry Identity"; "Multiple Traits may describe a single Registry Object. The architecture imposes no fixed Trait hierarchy. Future ADRs may define governance around Trait authoring." Traits "are expected to participate in matching as filters (§11.4)."
- **§10.1 (Dependencies):** "Dependencies should be expressed through Capabilities rather than implementations" (`Requires: vector-storage` preferred over `Requires: qdrant-provider`).
- **§10.3:** "A dependency is satisfied when one or more candidates provide the required Capability. Selection of a specific candidate is outside the scope of this ADR."
- **§10.4:** "No declaration location is adopted by this ADR" (Registry Objects vs Plugin distributions unresolved, OQ-7; Shared Understanding leaned towards Registry Objects).
- **§11.1–11.3 (Matching):** Matching determines "which Registry Objects satisfy a stated Capability requirement"; output is candidates — "Matching does not select, resolve, or execute candidates." Formally separates `Requirement→Matching→Candidate Production` from `Selection→Resolution→Admission→Execution` (the latter belongs to ADR-0104).
- **§11.4 (Trait Filtering):** "Trait filtering participates in the matching stage" — `Capability Match → Trait Filter → Candidate Production`; "narrows candidates by property tests without scoring or ranking, consistent with the ADR-0099 definition of Filtering. Trait filtering does not select, resolve, or admit candidates. Query and operator syntax for trait filters remains owned by ADR-0106."
- **§12 (Candidate Relationship):** "Capability Matching is expected to become a primary producer of Candidate Sets"; Candidate Sets governed by ADR-0104; "this ADR adopts no outcome taxonomy" for No Candidate / Unsatisfied Dependency / Prerequisite Failure; the Shared Understanding leaning towards lowering-time failure (`Prerequisites Unsatisfied` style) "remains input to ADR-0104 and is not a decision of this ADR."
- **§13.1–13.2 (Hydration):** "Capabilities may be declared at Plugin level and hydrated into Registry Objects. This follows the ADR-0101 hydration model. … Hydration does not alter Capability identity."
- **§13.3 (Enforcement Surfaces):** "Existing capability-enforcement mechanisms should be preferred where practical. The architecture favours Extending Existing Mechanisms rather than Creating Parallel Mechanisms." Consumption Principle: "Successor implementation work SHOULD consume existing capability-enforcement mechanisms before introducing new capability-enforcement mechanisms. Parallel capability subsystems require explicit architectural justification. Successor implementation work SHALL inventory existing capability-enforcement surfaces before extending them, and SHALL record a per-surface disposition (consume or supersede). Known surfaces include the provider-capability admissibility envelope path (currently exercised only in test fixtures), the evaluator required and provided capability compatibility contract, governance principal and authority capability-class checks, persona routing capability gates, and tool and provider invocation capability gates." Also: "Successor implementation work SHALL additionally disposition ADR-0068 (Provider Capability Catalogue) — by consuming or superseding it — before introducing any new capability register or catalogue."
- **§14 (Compatibility):** "Compatibility ownership remains with ADR-0006. This ADR introduces no compatibility model. Whether Capabilities themselves carry versions is unresolved (OQ-8); no Capability version model is created by this ADR."
- **§14A:** Vocabulary binding per ADR-0099 (following ADR-0101 §6.1 precedent); Capability Requirement corresponds to the ADR-0095 Constraint role without redefining it; no merge/rename/re-scope of ADR-0095 domains; ADR-0096 selection untouched; no registry category introduced (OQ-1/OQ-2 would operate within ADR-0097's role model); no participation redefinition (ADR-0098); "This ADR introduces no identity mechanism. Capability and Trait identity is not created by this ADR" (ADR-0100).
- **§17A Boundary Constraints (binding):** BC-1 Resource boundary (belongs exclusively to ADR-0103); BC-2 Selection boundary (ADR-0104); BC-3 Trust boundary (ADR-0105); BC-4 Language boundary (ADR-0106).
- **§16, §18, §19:** Capability Matching may eventually consume Resource information (ADR-0103 owns Resources); "Capabilities and Traits do not imply trust" (ADR-0105); no language syntax introduced (ADR-0106).
- **§21 (Rejected Alternatives):** Capability=Trait (RA-1); Capability=Resource (RA-2); Matching=Selection (RA-3); dependencies-must-reference-implementations (RA-4); Generic Capability Resolver (RA-5 — ADR-0100 constraints apply); Capability Identity = Plugin Identity (RA-6); Capability Ownership implies Capability Identity (RA-7); Matching produces execution decisions (RA-8); Capabilities Require Resources To Be Capabilities (RA-9).

### 2. Required implementation surfaces

- **Capability concept/type** (§5.1, §7.1): first-class, implementation-independent functional-outcome descriptor; not an implementation name, registry identity, or plugin identity.
- **Trait concept/type** (§5.2, §9): implementation-characteristic descriptor; non-identity; multiple traits per Registry Object permitted; no fixed hierarchy.
- **Controlled capability vocabulary** (§7.2): core vocabulary + extensible vocabulary mechanism; names SHALL NOT be free-form strings (governance mechanics deferred — OQ-3/OQ-4).
- **Manifest capability-declaration surface** (§7.3, §13): ADR-0101 manifest extended with capability declaration fields — explicitly recorded as not existing today and "a prerequisite for the declaration chain described here." This is the flagship new surface.
- **Capability hydration path** (§8, §13.1–13.2): Plugin Manifest → Capability Declaration → Hydration → Registry Object metadata; hydration preserves capability identity and creates no implicit capabilities (NR-7).
- **Capability dependency declaration** (§10): expression of `Requires: <capability>` without implementation references; location (Registry Object vs Distribution) unresolved (OQ-7, §10.4).
- **Capability Matching engine** (§11, NR-6): input = stated capability requirement; output = candidate possibilities; hard boundary — no selection, resolution, admission, execution, ordering, or scheduling (§11.2–11.3, BC-2). Producer relationship to Candidate Sets deferred to ADR-0104 (§12).
- **Trait filtering stage** (§9.1, §11.4): property-test narrowing inside matching, no scoring/ranking; syntax owned by ADR-0106.
- **Inventory & disposition artefacts** (§13.3 Consumption Principle — binding "SHALL"s on successor implementation work): (a) inventory of existing capability-enforcement surfaces with per-surface consume-or-supersede disposition; known surfaces: provider-capability admissibility envelope path (test fixtures only today), evaluator required/provided capability compatibility contract, governance principal & authority capability-class checks, persona routing capability gates, tool & provider invocation capability gates; (b) explicit disposition of ADR-0068 (Provider Capability Catalogue) before any new capability register/catalogue.
- **Vocabulary binding into resolution vocabulary** (§14A Vocabulary Binding): Capability & Trait definitions enter the resolution vocabulary per ADR-0099.
- **Explicitly *not* surfaces:** no Capability/Trait registry categories (§8, §14A — OQ-1/OQ-2 open); no identity mechanism (§14A, RA-5, RA-6); no compatibility model (§14, NR-8); no capability version model (§14, OQ-8); no query/chord syntax (BC-4); no resource machinery (BC-1).

### 3. Open questions

- **OQ-1 (§22, §8):** Should Capabilities become a dedicated RegistryHub registry category? PD-1 acknowledged (expected yes), final ratification remains an ADR concern; §8 records current-architecture posture without adopting/rejecting PD-1. Deferred.
- **OQ-2 (§22):** Should Traits become a dedicated RegistryHub category? Deferred.
- **OQ-3 (§22, §7.2):** How should Capability governance operate? Deferred.
- **OQ-4 (§22, §3A, §7.2):** How should Capability namespaces be structured / capability identifier naming convention? Deferred — multiple conventions exist in the estate; successor work reconciles them rather than inheriting the ADR's example spelling.
- **OQ-5 (§22):** What matching algorithm(s) should be standardised? Deferred.
- **OQ-6 (§22):** Should strong and weak Traits be formally distinguished? Deferred.
- **OQ-7 (§22, §10.4):** Where should Capability dependency declarations primarily reside (Registry Objects vs Plugin distributions)? Leaning: Registry Objects. Unresolved; nothing adopted.
- **OQ-8 (§22, §14):** How do Capability versions relate to Plugin versions and ADR-0006 compatibility? Leaning towards Capability-level versioning (`vector-storage@1.0`); interaction unrecorded; no Capability version model created. Deferred.
- Also deferred in-body: outcome taxonomy for matching failure modes (§12); Trait authoring governance (§9.3); illustrative syntax is non-normative (§3A).

### 4. Dependencies

- **Header (Depends On):** ADR-0006 (compatibility), ADR-0095, ADR-0096, ADR-0097, ADR-0098, ADR-0099, ADR-0100, **ADR-0101**.
- **ADR-0101 (§2, §7.3, §8, §13.1, §15):** Plugin/Distribution/Manifest/Identity/Registration concepts; capability declarations originate from ADR-0101-governed Plugin declarations (NR-4); hydration follows the ADR-0101 hydration model (§13.1); **the manifest capability-declaration surface depends on the ADR-0101 manifest existing** (§7.3 estate gap).
- **ADR-0097 (§14A, §8):** any PD-1/OQ-1/OQ-2 registry category operates within the RegistryHub role model; no category introduced now.
- **ADR-0096 (§14A, §11.3):** matching output precedes deterministic selection; matching must not modify ADR-0096 selection semantics.
- **ADR-0098 (§14A):** participation flows through existing participation machinery.
- **ADR-0099 (§14A Vocabulary Binding, §11.4):** canonical definitions are the vocabulary baseline; trait filtering per ADR-0099's Filtering definition.
- **ADR-0100 (§14A, RA-5, RA-6):** prohibition on generic Trait→Identity resolution; no identity mechanism introduced.
- **ADR-0006 (§14, NR-8):** compatibility ownership.
- **ADR-0068 (§13.3):** must be dispositioned (consumed or superseded) by successor implementation work before any new capability register/catalogue.
- **Existing estate surfaces (§13.3):** provider-capability admissibility envelope path, evaluator capability compatibility contract, governance capability-class checks, persona routing gates, tool/provider invocation gates — all subject to mandatory inventory-first.
- **Successor ADRs (header Blocks / §17A):** ADR-0103 (Resources), ADR-0104 (Selection/Resolution/Admission/Scheduling/Candidate Sets), ADR-0105 (Trust), ADR-0106 (Query language).
- Compatibility markers X7CP25/X7CP26: **not** mentioned in ADR-0102.

### 5. Acceptance-relevant testable behaviours

1. **NR-1 conformance:** a capability declaration that references a specific implementation (e.g. `qdrant` as a capability) is invalid; capabilities express functional outcomes only.
2. **NR-2 conformance:** a trait never changes capability identity; a trait alone cannot satisfy a capability requirement.
3. **NR-4 / provenance:** every capability declaration is attributable to an identifiable source (Plugin/Distribution chain per ADR-0101); unattributed declarations are rejected.
4. **Manifest declaration surface:** a manifest with capability declaration fields hydrates capabilities onto the resulting Registry Objects; the declaration chain Plugin→Manifest→Declaration→Hydration→Registry Object metadata is traceable (§7.3, §8, §13.2).
5. **NR-7:** hydration preserves capability identity verbatim; no capability appears in Registry Object metadata that was not declared at manifest level.
6. **Controlled vocabulary:** capability names outside the core+extensible vocabulary are rejected (no free-form strings, §7.2).
7. **NR-6 matching boundary:** given a capability requirement, matching returns candidate possibilities; calling matching never mutates selection/resolution/admission state and never executes anything.
8. **Multi-implementation satisfaction (NR-5):** a dependency expressed as a capability is satisfied by any one of multiple providers of that capability; substituting an implementation does not change dependent artefacts (§10.2).
9. **Trait filtering (§11.4):** with a trait filter applied, candidates are narrowed by property tests only; ordering and scores are unchanged; candidates outside the trait filter are removed.
10. **Separation of stages (§11.3):** pipeline test asserting `Requirement→Matching→Candidate Production` terminates before `Selection→Resolution→Admission→Execution` — no leakage of selection logic into matching.
11. **NR-8 / RA-3:** capability matching does not consult or modify ADR-0006 compatibility semantics; capability identity is version-free (no capability version model created, §14/OQ-8).
12. **No identity creation (§14A, RA-5/RA-6/RA-7):** matching a capability does not mint or resolve any identity; capability ≠ plugin identity.
13. **Inventory-first governance (§13.3):** implementation work touching capability enforcement produces a recorded inventory with per-surface dispositions, including the five named surfaces and the ADR-0068 disposition — process-level acceptance criterion.
14. **BC boundaries:** resource evaluation does not enter capability evaluation (BC-1); no query syntax ships under this ADR's surfaces (BC-4); no trust scoring in matching output (BC-3).

## ADR-0103 — Resource Architecture

### 1. Ratified normative positions

- **§1 (Status):** Ratified by AD-ADR-0103-RATIFICATION-01 (2026-10-27); binding; consumed by ADR-0104–0106.
- **§4 (Decision):** "The architecture adopts Resources as a distinct architectural concept. Resources describe: Observed environmental attributes. Resources are: Observed, Measured, Potentially changing" and are separate from Capability, Trait, Identity. "Resources may participate in filtering. Resources shall not perform selection."
- **§4A Normative Requirements (binding):**
  - **NR-1:** "Resources SHALL remain distinct from Capability, Trait, Identity. Resources SHALL NOT define any of these concepts."
  - **NR-2:** "Resources SHALL originate from observation. Resources SHALL NOT originate from assumption. Unobserved state SHALL NOT be represented as observed state."
  - **NR-3:** "Resources SHALL be representable as measurable observations. Resource observations SHOULD be attributable to an observation source."
  - **NR-4:** "Resources SHALL support freshness evaluation. Resources SHALL NOT be assumed current indefinitely."
  - **NR-5:** "Federation SHALL federate observations. Federation SHALL NOT transform observations into architectural truth."
  - **NR-6:** "Resources MAY participate in filtering. Resources SHALL NOT perform selection. Resources SHALL NOT determine execution winners."
  - **NR-7:** "Resources SHALL NOT alter Plugin Identity, Registry Identity, Capability Identity."
  - **NR-8:** "Resources SHALL NOT imply Trust, Integrity, Governance Consequence. Trust ownership remains with ADR-0105."
- **§5.1:** "A Resource is an observed characteristic of an execution environment. … Resources are observations. Resources are not promises."
- **§5.4 (Externally Reachable Resources):** "A measurable, observable, or externally reachable thing." Services, Endpoints, Accounts, Remote Systems are in scope as observation subjects. "External Resources are not Capabilities. External Resources are not Traits. External Resources are not Identity."
- **§6 (Resource Ownership):** "Resources belong primarily to execution environments" (Nodes, Runtime Environments, Infrastructure, Execution Targets); "Resources do not belong to Capabilities, Traits, Plugin Identity although those concepts may reference them."
- **§7.1:** "Resource architecture is observation-based" — observed values preferred over assumptions.
- **§7.2:** "A Resource observation SHOULD identify: Observation Source, Observation Time, Observed Value where practical."
- **§7.3 (Unknown State):** "Observed / Unknown / Unavailable … These states shall not be collapsed."
- **§7.4:** "Resources expose Measurement Surfaces and/or Availability Surfaces. … The two surface classes are explicitly distinguished. Measurement Surfaces describe what the environment exhibits. Availability Surfaces describe whether something can currently be reached or used."
- **§8.1:** "Resources represent observations. Resources do not represent architectural intent."
- **§8.2–8.3:** Categories (Compute, Memory, Storage, Network, Reachability, Runtime Availability) are illustrative; "the architecture permits additional resource categories. Resource expansion does not require modification of core architectural concepts."
- **§8.4 (Declared vs Observed):** The existing declared `resources` grammar block in Chord/Scena syntax "represents declared resource requirements … Declared requirements are not observed Resources." Canonical categories (compute, memory, gpu, npu, network, tokens, concurrency, time) recorded; the block "is currently decorative at runtime: no runtime consumer reads it today. Grammar ownership remains with ADR-0106 (§16). Runtime consumption of declared resources is successor implementation work. Any future wiring of declared requirements against observed Resources shall preserve the declared-versus-observed distinction recorded here."
- **§9.1 (Availability):** "Availability describes whether an observed Resource may currently be used. Availability is not identical to existence."
- **§9.2:** Availability state names (Available, Unavailable, Unknown, Degraded) are illustrative; "This ADR does not mandate specific state names."
- **§9.3:** "Resource availability states are distinct from resource-sensitive Registry Object runtime states" (Available/Busy/Paused/Waiting/Backoff/Unavailable — deferred, Topic 5). "The two vocabularies shall not be conflated."
- **§10.1–10.3 (Freshness):** "Resources change. Therefore observations have age. Freshness describes how recently a Resource was observed. Freshness does not describe trustworthiness." "A stale Resource remains an observation. A stale Resource does not automatically become invalid. The architecture records staleness rather than assuming correctness. In distributed topologies, staleness is an expected property rather than a failure condition (§11.5)."
- **§11.1–11.2 (Federation):** "Federation permits [multi-environment] observations to be surfaced together. Federation distributes observations. Federation does not create architectural truth. Federation does not imply correctness."
- **§11.3:** "Conflicting observations may legitimately exist. … The architecture records observations. Which observation is authoritative remains an open question (OQ-8)."
- **§11.4:** "Resource Federation owns: Observation Exchange, Observation Visibility. Resource Federation does not own: Trust, Selection, Identity."
- **§11.5 (Evaluation Topology):** "Local evaluation: Always Just-In-Time. … Federated evaluation: Use latest advertised observations. Federated decisions necessarily operate with some degree of staleness. Federated resource information therefore represents Most Recently Known State rather than Guaranteed Current State. This distinction is considered fundamental to federated execution." Topology↔freshness mapping: Current ← local JIT; Recent ← latest advertised (Most Recently Known State); Unknown ← no observation (§7.3); Unavailable ← observed-and-reported-unavailable (§7.3, §9.2).
- **§11.6 (Transport Integrity Boundary):** "Resource Federation does not own transport integrity … remains owned by ADR-0105. … Observation transport must not silently inherit integrity-weakening postures from existing estate transport machinery. The current estate registry-object sync engine operates with signature verification disabled (`verify_signatures=False`). That posture is a recorded estate fact and a boundary hazard. **Observation federation SHALL NOT inherit integrity-weakening transport postures without explicit ADR-0105 governance.**"
- **§12.1–12.4 (Resource Filtering):** "Resource Filtering narrows candidate possibilities based on Resource observations"; answers "Which candidates remain plausible?"; "Resource Filtering is not Selection / Resolution / Admission / Scheduling. These concerns belong to ADR-0104." Output: "reduced candidate possibilities … does not choose execution destinations"; candidate-set semantics (unrealised/realised sets, rehydration, collection semantics) owned by ADR-0104.
- **§12.5 (Estate Alignment Posture):** X7CP25 (`requires_gpu` gated against execution-environment `gpu_available` flag) and X7CP26 (required execution-context capabilities gated against execution-environment capabilities list) in `chorais/execution/evaluators/compatibility.py` are "directionally aligned" gates that "currently consume unattributed environment attributes: no observation source, no observation time, no freshness. Read as Resources, such attributes would violate NR-2 and NR-3." Migration posture: future attributes feeding such gates "become observed Resources with source and time attribution (NR-2, NR-3) or remain explicitly non-Resource compatibility inputs." Guardrail: "successor implementation work shall inventory existing environment-attribute and resource-like estate surfaces before extending them. This guardrail is architectural governance only. It defines no implementation."
- **§13A:** Resource is "a new dimension additional to the four ratified ADR-0095 domains … not a fifth collapse into any of them"; Resource Filtering is not the ADR-0095 Constraint domain ("constraints … evaluate against declarations, whereas Resource Filtering evaluates requirements against observations"); Resource joins the ADR-0099 vocabulary as a new addition; ADR-0099 canonical definitions #8 Capability, #9 Trait, #10 Constraint remain untouched.
- **§14, §14.1–14.2:** ADR-0103 owns Resource Observation / Freshness / Federation / Filtering; ADR-0104 owns Selection / Resolution / Admission / Scheduling / Candidate Sets. Filtering output "is an input to" the illustrative resolution pipeline; "This ADR defines no resolution hooks and no resolution outcomes." "Resource observations participate only as observed inputs. What enters frozen selection composition, and what constitutes replay evidence, remains owned by ADR-0104, with replay identity owned by ADR-0096."
- **§18 (Rejected Alternatives):** Resource=Capability (RA-1); Resource=Trait (RA-2); Resource=Identity (RA-3); Filtering=Selection (RA-4); Federated Observation = Federated Truth (RA-5); Exposure Surface = Resource (RA-6 — "Interfaces expose Resources. Interfaces are not themselves Resources."); Resources May Be Assumed (RA-7).

### 2. Required implementation surfaces

- **Resource concept/type** (§5.1, §4): an observed environmental attribute — observation-based, measurable (NR-3), potentially changing; includes externally reachable subjects (§5.4).
- **Observation record model** (§7.2, NR-2/NR-3): observation source, observation time, observed value (source attribution is a SHOULD, measurability a SHALL).
- **State vocabulary distinguishing Observed / Unknown / Unavailable** (§7.3): states shall not be collapsed — distinct from availability (§9).
- **Measurement Surfaces and Availability Surfaces** (§7.4): two explicitly distinguished surface classes — measurable data (e.g. free_vram, core_count, free_memory, free_space) vs reachability/availability facts (e.g. `reachable == true`, `hasCmd(ImageMagick)`).
- **Freshness mechanism** (NR-4, §10): observation age tracking; staleness recorded, not treated as invalidity (§10.3).
- **Federation exchange for observations** (§11): observation exchange + observation visibility surfaces (§11.4); local JIT evaluation path vs federated latest-advertised path (§11.5); transport for observation exchange must not inherit integrity-weakening postures such as the estate's `verify_signatures=False` sync-engine posture without ADR-0105 governance (§11.6).
- **Resource Filtering stage** (§12): input = requirements + observed Resources; output = reduced candidate possibilities; hard boundary against Selection/Resolution/Admission/Scheduling (ADR-0104).
- **Declared-vs-observed separation** (§8.4): existing Chord/Scena `resources` declared block remains grammar-side (ADR-0106); any future runtime wiring preserves the declared/observed distinction — a constraint on the existing grammar/runtime seam, which is currently decorative.
- **Inventory guardrail artefact** (§12.5): inventory of existing environment-attribute and resource-like estate surfaces before extension — including X7CP25/X7CP26 in `chorais/execution/evaluators/compatibility.py`.
- **Vocabulary binding** (§13A): "Resource" added to the ADR-0099-bound resolution vocabulary.
- **Explicitly *not* surfaces:** no Resource registry category (§19 OQ-1 — no RESOURCE member in RegistryCategory contract today; introduction deferred); no availability-state naming mandate (§9.2); no Registry Object runtime states (§9.3 — deferred, Topic 5); no resolution hooks/outcomes (§14.1); no frozen-selection composition or replay evidence (§14.2); no query syntax (§16); no trust/integrity machinery (NR-8, §11.6, §15).

### 3. Open questions

- **OQ-1 (§19):** Should Resources become a dedicated Registry category? "The deferral is a decision, not an omission"; interacts with Registry Object versioning (ADR-0006 compatibility ownership). Deferred.
- **OQ-2 (§19):** How should Resource freshness thresholds be governed / what federation freshness guarantees? Topology answers the structural part (§11.5); threshold governance open. Deferred.
- **OQ-3 (§19):** How should Resource taxonomy governance operate? Deferred.
- **OQ-4 (§19):** How should conflicting federated observations be surfaced? Deferred (§11.3 records conflicts without resolution).
- **OQ-5 (§19):** What relationship should exist between Resource Federation and future provenance systems? Deferred.
- **OQ-6 (§19, §11.6):** What resource information is safe to expose across trust boundaries? Deferred.
- **OQ-7 (§19):** Should resource observations themselves become first-class artefacts, or remain node-owned transient measurements? Interacts with OQ-5. Deferred.
- **OQ-8 (§19, §11.3):** Which observations are authoritative when observations conflict? Interacts with ADR-0105 trust and ADR-0104 selection. Deferred.
- Also deferred in-body: Registry Object runtime states (§9.3, Topic 5); availability state naming (§9.2); resource category taxonomy (§8.2 — illustrative only); runtime consumption of declared `resources` block (§8.4); illustrative syntax non-normative (§3A).

### 4. Dependencies

- **Header (Depends On):** ADR-0006, ADR-0095, ADR-0096, ADR-0097, ADR-0098, ADR-0099, ADR-0100, ADR-0101, **ADR-0102**.
- **ADR-0101 (§2, §6):** Plugin/Distribution/Manifest/Registrations/Registry Objects substrate; resource concepts must not alter Plugin Identity (NR-7).
- **ADR-0102 (§2, §13, §13.1, §4A NR-3):** Capability/Trait separation pre-anchored Resource to this ADR; ADR-0103 consumes but does not redefine Capability/Trait/Matching concepts.
- **ADR-0097 (§13A, §19 OQ-1):** any Resource registry category operates within the RegistryHub role model; no category introduced now.
- **ADR-0096 (§13A, §14.2):** replay identity owned by ADR-0096; resource observations are observed inputs only.
- **ADR-0098 (§13A):** participation proceeds through existing participation machinery.
- **ADR-0099 (§13A):** Resource is a new vocabulary addition; canonical #8/#9/#10 untouched.
- **ADR-0095 (§13A):** Resource is a new dimension, not a collapse into the four domains; Constraint domain remains ADR-0095's.
- **ADR-0105 (NR-8, §11.6, §15):** transport integrity, trust, integrity, governance consequences owned by ADR-0105.
- **ADR-0104 (§12.1–12.4, §14):** candidate sets, selection, resolution, admission, scheduling; resolution pipeline ownership.
- **ADR-0106 (§8.4, §16):** grammar ownership of the declared `resources` block; query surfaces.
- **Existing estate substrate:** the registry-object sync engine with `verify_signatures=False` (§11.6); `chorais/execution/evaluators/compatibility.py` X7CP25/X7CP26 gates (§12.5); the declared `resources` Chord/Scena grammar block (§8.4); existing runtime surfaces/nodes/providers/execution environments (§2).
- **Compatibility markers:** X7CP25 and X7CP26 explicitly named with their migration posture (§12.5).
- **Blocks (header):** ADR-0104, ADR-0105, ADR-0106.

### 5. Acceptance-relevant testable behaviours

1. **NR-2 observation origin:** a Resource value without an underlying observation cannot be represented as observed; assumed state is rejected or marked Unknown (never Observed).
2. **State non-collapse (§7.3):** Observed, Unknown, and Unavailable are representable distinctly; unobserved surfaces as Unknown, not a default value; observed-as-unreachable surfaces Unavailable, not Unknown.
3. **NR-3 measurability & attribution:** every Resource is representable as a measurable observation; observations SHOULD carry source, time, and value (§7.2) — testable as presence of attribution fields when a source is available.
4. **Surface-class distinction (§7.4):** a Measurement Surface exposes measurable data; an Availability Surface exposes reachability/availability; the two classes are distinguishable in the representation and never merged.
5. **NR-4 freshness (§10):** each observation carries an age; freshness evaluation is supported for every Resource; a stale observation remains retrievable and is marked stale rather than deleted or auto-invalidated (§10.3).
6. **Evaluation topology (§11.5):** locally evaluated resources are Just-In-Time (Current); federated resources reflect latest advertised observation (Recent / Most Recently Known State); no code path presents federated data as Guaranteed Current State — golden test on freshness labels per evaluation path.
7. **NR-5 / RA-5:** federation distributes observations without minting "architectural truth" — conflicting observations (Node A=X, Node B=Y) are both recordable simultaneously (§11.3); no automatic conflict resolution occurs (OQ-8).
8. **NR-6 filtering boundary:** a resource filter (e.g. `>= 24GB VRAM`) excludes non-conforming candidates (Node B = 16GB excluded, §12.2) but never selects, orders, or schedules; output is reduced candidate possibilities only (§12.4).
9. **NR-7 identity separation:** resource observation/filtering cannot mutate Plugin Identity, Registry Identity, or Capability Identity (§4A NR-7).
10. **NR-8 trust separation:** resource data carries no trust/integrity/governance-consequence semantics; no trust scoring derives from observations (§15).
11. **Transport integrity guardrail (§11.6):** observation federation transport does not silently reuse integrity-weakening postures (e.g. `verify_signatures=False`); any such posture requires explicit ADR-0105 governance record — testable as a governance check/integration test on transport configuration.
12. **Declared-vs-observed separation (§8.4):** the declared `resources` grammar block is not read as observed Resources; any wiring preserves the distinction; grammar changes remain with ADR-0106.
13. **Estate migration posture (§12.5):** environment attributes feeding X7CP25/X7CP26-style gates either carry observation source+time attribution (NR-2/NR-3-conformant Resources) or are explicitly typed as non-Resource compatibility inputs — no unattributed attributes silently become Resources.
14. **Inventory guardrail (§12.5):** implementation work produces the inventory of environment-attribute/resource-like surfaces before extension — process-level acceptance criterion.
15. **Extensibility (§8.3):** a new resource category can be added without modifying core architectural concepts (open/closed test).

---

# DIGEST SET B — ADR-0104…ADR-0106

## ADR-0104 — Resolution, Selection, Admission & Candidate Sets

### 1. Ratified normative positions

**The Decision (§4).** The architecture adopts six concepts as first-class architectural concepts: *Candidate, Candidate Set, Selection, Resolution, Admission, Outcome*. Binding separations: "Resolution is distinct from Selection. Selection is distinct from Matching. Admission is distinct from Resolution. Failure outcomes are first-class outcomes."

**Normative Requirements (§4A):**
- **NR-1:** "Candidate Sets SHALL be architectural concepts. Candidate Sets SHALL NOT be implementation details."
- **NR-2:** "Selection SHALL consume Candidate Sets. Selection SHALL NOT redefine Candidate production."
- **NR-3:** "Resolution SHALL consume Selection outcomes. Resolution SHALL NOT redefine Matching. Resolution SHALL NOT redefine Resource Filtering."
- **NR-4:** "Admission SHALL follow Resolution. Admission SHALL be represented explicitly."
- **NR-5:** "Failure outcomes SHALL be represented explicitly. Failure outcomes SHALL NOT be treated as implicit behaviour."
- **NR-6:** "Equivalent inputs SHALL produce equivalent outcomes. ADR-0096 remains authoritative."
- **NR-7:** "Replayability SHALL be preserved. Resolution decisions SHALL be reconstructable."
- **NR-8:** "Trust participation SHALL remain external. Trust ownership remains ADR-0105."

**Core concept definitions (§5).** Candidate = "a possibility remaining after applicable matching and filtering stages," neither Selected, Resolved nor Admitted (§5.1). Candidate Set = "the collection of Candidates available for Selection," a formal architectural concept (§5.2). Selection "chooses. Selection does not execute. Selection does not admit. Selection does not establish trust" (§5.3). Resolution "transforms Selection into a concrete outcome" and may succeed or fail (§5.4). Admission answers "May the resolved outcome proceed?" and follows Resolution (§5.5). Outcome is "the final result produced by Resolution and Admission," successful or unsuccessful (§5.6).

**Canonical stage model (§6.1).** Discovery → Matching (ADR-0102) → Filtering (ADR-0102 Trait Filtering, ADR-0103 Resource Filtering) → Candidate Set (ADR-0104) → Selection (ADR-0104) → Resolution (ADR-0104) → Admission (ADR-0104). "Discovery is an upstream stage… not owned by this ADR. Scheduling follows Admission. Scheduling ownership is received by this ADR with the model deferred (§15). Execution is outside stage ownership."

**Candidate Sets (§7).** Ownership: Candidate Set ownership belongs to ADR-0104; candidate production ownership remains external (§7.2). Lifecycle (§7.3) — three states: *Unrealised* (defined by a query/requirement/evaluation context, not yet realised against the registry), *Realised Empty*, *Realised*. "Realisation mechanics remain implementation concerns." Frozen-at-Selection (§7.4): "Candidate ordering is frozen at Selection… A Candidate Set is never refreshed mid-deterministic-stage. A changed set is a new execution input. It is not a mutation of the frozen one. Frozen candidate ordering is a replay input (§13)." Persistence posture (§7.4): "Realised-snapshot persistence is the first-class persistence form; Unrealised-set persistence is deferred until query objects exist; Rehydration under changed trust or governance constitutes a new execution under current governance."

**Interface posture (§7.5).** Anticipated-not-ratified operations: Realise, Refresh, Count, Select, Iterate, Aggregate, Map, Transform. Traversal semantics anticipated: *Unordered fan-out*, *Deterministic ordered traversal*. "These are recorded as anticipated. They are not ratified by this ADR. No API surface is mandated. Where deterministic ordered traversal is adopted, ordering shall use stable identity components consistent with ADR-0100 and ADR-0101." Query and language-level surfaces remain owned by ADR-0106 (§20).

**Selection (§8).** Selection owns Choice only; does not own Trust, Governance, Capability Matching, Resource Observation (§8.2). "Selection shall compose with ADR-0096. Equivalent inputs must yield equivalent outputs" (§8.3). **Determinism boundary (§8.4):** "Determinism begins at Selection. Matching, Filtering and Candidate Production generate possibilities. They are not deterministic stages and do not participate in the ADR-0096 determinism chain. From Selection onward, equivalent inputs shall produce equivalent outcomes (NR-6), including frozen candidate ordering (§7.4) and recorded tie-breaks (OQ-6)." Selection policy layers (§8.5): Scena Intent, Governance Constraints, Node Defaults, Runtime Fallback — "The layers are received as a participation model. No precedence order between layers is mandated by this ADR. Exact precedence remains subject to future review (OQ-7). Candidate ties within a layer are governed by OQ-6."

**Admission (§10).** Admission is not Selection, not Trust, not Governance (§10.2). Trust and governance participation may influence Admission but ownership remains external (§10.3). Admission evaluates concerns: Reachability, Existence, Resource Availability, Trust, Governance (§10.4). "An inexpensive-first evaluation ordering is illustrative and may be efficient. No mandatory ordering is adopted. Trust and governance evaluation is unnecessary when a basic check already fails. Admission concern evaluation is distinct from resolution-time evaluator surfaces (§9, §14). The two estate surfaces shall not be collapsed (§21)."

**Failure behaviour (§11).** "Failure outcomes are first-class outcomes. The architecture shall not assume successful Resolution" (§11.1). Illustrative classes: No Candidate, Prerequisites Unsatisfied, Resolution Failure, Not Admitted — architectural examples; outcome taxonomy governance remains open (§11.2). Loud failure: "The architecture prefers explicit outcome production over silent behaviour. Failure should be observable. Failure should be representable" (§11.3). Candidate failure vs Resolution failure (§11.4): "A candidate-level failure means one possibility within the Candidate Set is not viable. It is not a Resolution failure. Evaluation may progress to further candidates… Failure is declared only on Candidate Set Exhaustion. Candidate ordering is frozen at Selection (§7.4) so that progression and its recorded outcomes are replayable." FB-3 disposition (§11.5): "Resolution may fail. Estate fallback synthesis of registry entries (source marker `runtime_hub_fallback`) is the FB-3 estate conflict. FB-3 is resolved by successor implementation work in favour of loud failure (§11.3). The ADR-0101 §13.3 outcome taxonomy is received as input to the Outcome Model (§12, OQ-2). Fabricated identities must remain distinguishable from resolved identities (ADR-0101 §13.4)." Prerequisites Unsatisfied placement (§11.6): ADR-0102 §12's Topic 2 leaning (lowering-time failure with a Prerequisites-Unsatisfied-style error, against late runtime discovery failure) "is received as input to the outcome taxonomy (OQ-2). Final placement of Prerequisites Unsatisfied remains open under OQ-2."

**Outcome model (§12).** Successful outcomes proceed beyond Admission (§12.1); unsuccessful outcomes remain valid architectural outcomes (§12.2); "Outcomes should be reconstructable. Replayability is required" (§12.3).

**Replay & determinism (§13).** "ADR-0096 remains authoritative… This ADR introduces no competing determinism model" (§13.1). "Replay shall operate from recorded decision inputs. Replay shall not require alternate logic paths" (§13.2). "The exact composition of replay evidence and frozen-selection artefacts shall remain consistent with ADR-0096" (§13.3).

**Trust & governance participation (§14).** Trust and Governance participate in Resolution and Admission flows (§14.1). Trust remains owned by ADR-0105; "This ADR defines participation surfaces only" (§14.2). Non-ownership of Trust Evaluation, Governance Consequences, Integrity Scoring (§14.3).

**Scheduling (§15).** Scheduling acknowledged but no model, policy or algorithm ratified (§15.2); ownership **received and held** from ADR-0102 §17/§17A BC-2 and ADR-0103 §14 (§15.4). Topic 5's "When" concern classes (Execute, Queue, Pause, Backoff, Retry, Federate, Fail) and the rejection of Scheduling = Admission are "received as input, not adopted as a ratified model (OQ-4)" (§15.4).

**Ratified baseline relationships (§15A–§20).** Downstream of ADR-0095's four domains, not a fifth (§15A). Composes with ADR-0096's Selection → Freeze → Audit → Replay → Recovery chain; "inherits the ADR-0096 freeze requirements, including the deterministic winner with a recorded tie-break. RegistryHub stage-ownership constraints are inherited unchanged." Selection/Resolution/Admission are **not hub-owned stages**; "the hub provides artefacts and evaluation surfaces" (§15A → ADR-0097). Consumes ADR-0098 evaluator layering. Admits vocabulary terms Candidate, Candidate Set, Admission, Outcome into ADR-0099 vocabulary; introduces no second Resolution concept (§15A → ADR-0099). No generic identity-resolution mechanism (ADR-0100 A5 constraint) — "Candidates carry identities formed under ADR-0101 and ADR-0100. Resolution validates selected identities" (§15A → ADR-0100). ADR-0101 §13 positions are binding inputs: Resolution success not guaranteed (13.1), no Resolve-or-Fail mandate (13.2), outcome classes Resolved/Fabricated/Deferred/Failed (13.3), fabricated identities distinguishable (13.4) (§16). Accepts grants from ADR-0103 §13A, §14, §14.1, §14.2: frozen selection composition, replay evidence definition, unrealised/realised sets, rehydration, collection semantics (§18); pipeline trust/governance-consequence ownership stays with ADR-0105; replay identity stays with ADR-0096.

**Consumption Inventory Guardrail (§21, third subsection):** "Successor implementation work shall inventory existing selection, admission, compatibility, scheduling and outcome-recording surfaces before extending them. Existing surfaces include: Selection precedence implementation; Evaluator package and pipeline stop behaviour; Hub evaluator gating during resolution; Compatibility gate shadow mode; Distributed scheduler modules; Replay verify-equality validation; Raise-based failure recording. Existing surfaces are consumed or explicitly migrated. Parallel mechanisms shall not be created."

**Rejected alternatives (§22):** Matching=Selection, Selection=Resolution, Filtering=Selection, Trust Owns Resolution, "No Candidate is not an Outcome", Replay Requires Different Logic, Candidate Sets Are Implementation Detail, Failure Paths Are Exceptional Architecture — all rejected.

### 2. Required implementation surfaces

1. **Candidate Set as an architectural concept with explicit lifecycle** (§7.3): a runtime type/state machine with the three states Unrealised / Realised Empty / Realised, including a realisation operation against the registry; state distinction must be observable.
2. **Realised-snapshot persistence as first-class** (§7.4): persistence of the realised candidate set snapshot; no mid-deterministic-stage refresh path; a changed set must present as a new execution input rather than mutation.
3. **Frozen candidate ordering at Selection** (§7.4, §8.4): ordering frozen when Selection consumes the set; the frozen ordering recorded as a replay input (§13.2).
4. **Selection stage** (§8): consumes Candidate Sets, records choice + tie-break evidence (per ADR-0096 deterministic-winner-with-recorded-tie-break, §15A/§8.4/OQ-6), sits at the head of the ADR-0096 determinism chain.
5. **Selection policy-layer participation model** (§8.5): four layers (Scena Intent, Governance Constraints, Node Defaults, Runtime Fallback) representable as participation inputs — no precedence mandated (OQ-7).
6. **Resolution stage** (§9): consumes Selected Candidate + Selection Evidence + Resource/Capability Inputs and produces a concrete Outcome; explicitly distinct code path from matching/filtering.
7. **Admission stage** (§10): explicit, separately represented evaluation of the five concerns (Reachability, Existence, Resource Availability, Trust, Governance), distinct from the resolution-time evaluator estate, with short-circuit permitted when a basic check fails.
8. **Explicit Outcome model** (§11, §12): first-class outcomes including unsuccessful classes (No Candidate, Prerequisites Unsatisfied, Resolution Failure, Not Admitted as illustrative); loud-failure production replacing silent behaviour; candidate-level failure progression until Candidate Set Exhaustion; resolution failure only declared on exhaustion.
9. **FB-3 remediation** (§11.5): elimination/replacement of the estate fallback synthesis path marked `runtime_hub_fallback` in favour of loud failure; fabricated identities remain distinguishable from resolved identities.
10. **Replay evidence** (§13): replay operates from recorded decision inputs (frozen ordering, selection tie-breaks, outcome records) with no alternate logic path; composition consistent with ADR-0096.
11. **Trust/governance participation surfaces** (§14, §10.4): defined entry points where ADR-0105-owned trust/governance findings participate in Resolution and Admission — participation only, no evaluation logic.
12. **Scheduling ownership receipt** (§15.4): the architecture must acknowledge/place scheduling after Admission in the pipeline; no scheduler semantics mandated but the ownership slot must not be re-owned elsewhere.
13. **Consumption inventory artefact** (§21): a documented inventory of the seven existing estate surfaces before extension; consumption-or-migration decisions for each; no parallel mechanisms.
14. **Integration points:** RegistryHub provides artefacts/evaluation surfaces but Selection/Resolution/Admission are not hub-owned stages (§15A → ADR-0097); ADR-0098 evaluator layering consumed, not redefined; downstream of ADR-0102 matching/trait-filtering and ADR-0103 resource-filtering/freshness outputs (§6).

### 3. Open questions

- **OQ-1** (§23): Should Candidate Sets become RegistryHub artefacts? — Deferred.
- **OQ-2** (§23): What outcome taxonomy should be standardised? — Deferred. Receives ADR-0101 §13.3 classes (§11.5) and ADR-0102 §12 Prerequisites-Unsatisfied leaning (§11.6).
- **OQ-3** (§23): How should Admission policies be represented? — Deferred.
- **OQ-4** (§23): How should Scheduling be governed? — Deferred (ownership settled per §15.4; model/policy/algorithm are not).
- **OQ-5** (§23): What trust participation interfaces are required? — Deferred.
- **OQ-6** (§23): How should unresolved candidate ties be represented? Tie behaviour must compose with ADR-0096's deterministic-winner-with-recorded-tie-break; "Recording the tie-break with the frozen selection is consistent with that requirement." Deferred.
- **OQ-7** (§23): What precedence ordering governs the selection policy layers (§8.5)? "Precedence must be resolved and frozen before registry-candidate progression is deterministic (§11.4)." Distinct from OQ-6. Deferred.
- Also deferred at §7.4: unrealised-set persistence until query objects exist; §7.5: API surface and naming for the anticipated operations; §11.2: outcome taxonomy governance.
- Cross-cutting: ADR-0106 §22A dispositions route SU OQ-1 (Candidate Sets as formal runtime type), SU OQ-2 (minimum runtime API), SU OQ-3 (persistence relationship) back to **ADR-0104 runtime estate concerns** — still open.

### 4. Dependencies

- **Must exist first (upstream producers, §6, §15A):** ADR-0102 Capability Matching + Trait Filtering, ADR-0103 Resource Filtering and Freshness Inputs; ADR-0095 four resolution domains; ADR-0101 Plugin/Manifest/Distribution/Identity/Registration (§16) — note ADR-0105 §6B records the same dependency direction: "Plugin Distribution and Plugin Version chain links cannot exist until ADR-0101 implementation work lands."
- **Must compose, not redefine:** ADR-0096 determinism chain, freeze requirements, replay identity (§8.3, §13, §15A); ADR-0097 RegistryHub role model and stage-ownership constraints (§15A); ADR-0098 participation model and evaluator layering (§15A); ADR-0099 vocabulary binding (§15A); ADR-0100 identity architecture, A5 prohibition (§15A); ADR-0006 compatibility (§15A → ADR-0006).
- **Downstream consumers:** ADR-0105 (trust participation surfaces, §19) and ADR-0106 (query/collection/language surfaces, §20) depend on ADR-0104.
- **Inventory-before-extension constraint (§21):** the seven estate surfaces must be inventoried and consumed or explicitly migrated — no parallel mechanisms.
- **Foundation-not-policy boundary:** no scheduling model/policy/algorithm (§15.2), no admission policy representation (OQ-3), no outcome taxonomy (OQ-2), no trust evaluation (§14.3), no language surface (§20).
- **Concrete substrate (from ADR-0104 §21 names and ADR-0106 §19C cross-reference):** selection precedence implementation, evaluator pipeline stop behaviour, hub evaluator gating, compatibility gate shadow mode, distributed scheduler modules, replay verify-equality validation, raise-based failure recording.

### 5. Acceptance-relevant testable behaviours

- Given identical registry/requirement inputs, two Selection runs produce identical selected candidates and identical frozen candidate ordering (NR-6, §8.3).
- Ordering of a Realised Candidate Set, once Selection consumes it, is immutable for the duration of the deterministic stage; any request to refresh mid-stage either fails loudly or yields a new execution input — never a mutated frozen set (§7.4).
- A Candidate Set observably exists in exactly one of Unrealised / Realised Empty / Realised states at any point (§7.3).
- A run where every candidate fails candidate-level evaluation ends with an explicit *Candidate Set Exhaustion* outcome, not a silent success and not a Resolution-failure classification (§11.4).
- A run with no candidates after filtering produces an explicit *No Candidate* outcome (RA-5 rejection, §11.2).
- Candidate-level admission failure (candidate A) followed by candidate-level failure (candidate B) followed by success (candidate C) is recorded per-candidate and the whole progression is replayable from recorded inputs (§11.4 example).
- Replay of a recorded execution reproduces the same outcome using only recorded decision inputs, with no alternate code path (NR-7, §13.2).
- A replay executed after trust revocation is a new execution evaluated under current governance; the historical record is byte-identical to before (§7.4 rehydration posture; cf. ADR-0105 §6A.3).
- The resolution pipeline never synthesises registry entries via the `runtime_hub_fallback` path; resolution failure is produced loudly and observably (§11.5, §11.3).
- Fabricated identities (where the legacy path remains during migration) are structurally distinguishable from resolved identities (§11.5).
- Admission failure on a basic check (e.g. Existence) short-circuits trust/governance evaluation without invoking trust evaluators (§10.4).
- Resolution-time evaluator participation and admission-time concern evaluation are exercised through distinct surfaces — a trust finding consumed at resolution does not collapse into the admission concern evaluator (§10.4, §14, §21).
- Selection of a candidate whose identity was formed under ADR-0101/ADR-0100 succeeds via validation, and no code path resolves an identity from a generic trait (ADR-0100 A5, §15A).
- Golden/dark tests: outcome records contain sufficient evidence (frozen ordering + tie-break + inputs) to reconstruct the resolution decision offline (§12.3, §13.2).
- Inventory audit test: each of the seven §21 estate surfaces is either consumed by the new pipeline or explicitly migrated, with a record; no new parallel mechanism (e.g. a second selection-precedence implementation) is introduced.

## ADR-0105 — Provenance, Trust & Integrity

### 1. Ratified normative positions

**The Decision (§4).** Provenance, Trust, Integrity, Governance Consequences adopted as first-class architectural concepts. ADR-0105 owns: Trust Evaluation, Integrity Evaluation, Governance Consequences, Provenance Evaluation. ADR-0105 does not own: Identity, Capability, Resource Observation, Filtering, Selection, Resolution, Admission.

**Normative Requirements (§4A):**
- **NR-1:** "Provenance SHALL be representable. Unknown provenance SHALL be representable."
- **NR-2:** "Trust SHALL be separable from: Identity, Capability, Resource Observation."
- **NR-3:** "Integrity SHALL be separable from trust."
- **NR-4:** "Governance consequences SHALL be explicit."
- **NR-5:** "Trust participation, integrity evaluation, provenance evaluation and governance consequences SHALL be auditable."
- **NR-6:** "Trust SHALL consume evidence. Trust SHALL NOT create evidence."
- **NR-7:** "Integrity SHALL consume evidence. Integrity SHALL NOT fabricate evidence."
- **NR-8:** "Trust participation SHALL NOT redefine: Selection, Resolution, Admission."
- **NR-9:** "Governance consequences SHALL follow findings. Governance consequences SHALL NOT produce findings."
- **NR-10:** "Historical provenance SHALL be immutable. Trust, integrity and governance outcomes SHALL NOT rewrite provenance."

**Foundation versus policy (§4B, FA-1..FA-6).** ADR-0105 establishes governance participation (FA-1) but not governance policy (FA-2); trust evaluation surfaces (FA-3) but not trust decisions (FA-4); integrity evaluation surfaces (FA-5) but not organisation-specific integrity rules (FA-6).

**Architectural positions (§5, P-1..P-5).** Observation is not trust — ADR-0103 owns observation, ADR-0105 owns trust evaluation of observations (P-1). Identity is not trust — ADR-0101 owns identity, ADR-0105 owns trust evaluation concerning identity evidence (P-2). Trust is not integrity — separate evaluations (P-3). Governance consequence is not trust evaluation — "Governance acts on findings. Governance does not create findings" (P-4). "Trust participates in decisions. Trust does not own decisions" (P-5).

**Provenance (§6).** ADR-0105 owns provenance evaluation; "Known origin provides evidence. Known origin does not establish trust" (§6.2). Provenance may participate in Trust, Integrity and Governance Evaluation while remaining distinct from all three (§6.3).

**Provenance immutability and trust revocation (§6A).** "Historical provenance is immutable. Trust SHALL NOT rewrite provenance. Integrity SHALL NOT rewrite provenance. Governance SHALL NOT rewrite provenance" (§6A.1). Trust revocation does not modify Existing Traces, Existing Logs, Historical Provenance; "Trust revocation may affect future behaviour through governance decisions" (§6A.2). Replay posture (§6A.3): "Replay is a new execution request. Replay is evaluated under current trust. Replay is evaluated under current governance. A previously valid execution may become non-replayable following trust revocation. Historical records remain unaffected. Replay ownership, including Deterministic Replay Inputs, remains ADR-0104. This section records participation posture only."

**Provenance evaluation inputs (§6B).** "A meaningful provenance chain is capable of answering: User / Account / Role; Assembly; Scena; Registry Object; Plugin Distribution; Plugin Version; Namespace. Plugin-of-Origin is an architectural fact. The platform should remain capable of determining which plugin distribution caused a registry object to exist. Publisher identity is governance-relevant. Publisher identity, when known, is historically preserved. Subsequent changes do not rewrite historical records." Dependency note: "Plugin Distribution and Plugin Version chain links cannot exist until ADR-0101 implementation work lands. No provenance storage model or serialization format is adopted (OQ-3)."

**Trust (§7, §7A).** ADR-0105 owns trust evaluation (§7.1). Trust inputs: Identity Evidence, Provenance Evidence, Observation Evidence, Federation Evidence, Integrity Findings (§7.2). Trust outputs: Trust Findings, Confidence Findings, Governance Inputs (§7.3). "Resolution ownership remains ADR-0104. Trust participation does not transfer ownership" (§7.4). Composite trust layering (§7A): "Plugin declares trust-related metadata. Runtime evaluates trust. Engines apply findings through admissibility and policy. Governance determines consequences. Declaration-side trust metadata participates as evidence. Declaration is not evaluation. Evaluation ownership remains ADR-0105. Application ownership remains ADR-0104. Consequence ownership remains ADR-0105."

**Integrity (§8, §8A).** ADR-0105 owns integrity evaluation (§8.1). Integrity inputs: Observation Records, Provenance Records, Signatures, Verification Evidence, Federation Records (§8.2). "Integrity findings do not imply trust findings. Trust findings do not imply integrity findings" (§8.3). Integrity changes are recorded as historical events; illustrative event records include Original Hash, Current Hash, Integrity Status, Integrity Failure Reason (§8A). "Integrity failure does not rewrite provenance. Governance events exist as independent records. Governance events do not mutate historical execution records. No integrity event format is adopted (OQ-4)."

**Governance consequences (§9, §9A).** ADR-0105 owns governance consequences (§9.1). "Governance consumes: Trust Findings, Integrity Findings, Provenance Findings. Governance does not produce them" (§9.2). Illustrative outcomes: Allow, Restrict, Require Review, Deny, Record, Escalate — "No governance taxonomy is ratified" (§9.3). Change tolerance (§9A): "A strict integrity-failure-immediately-rejects model is insufficient. The adopted principle is: Integrity State → Governance Decision → Operational Consequence rather than: Integrity State → Automatic Execution Failure. Governance determines consequences (§9.2)."

**Accepted handoffs from ADR-0103 (§10).** Ownership of Observation Transport Integrity (§10.1): the estate's registry-object sync engine "operates with signature verification disabled (verify_signatures=False). That posture is a recorded estate fact and a recorded boundary hazard (ADR-0103 §11.6). **Observation federation SHALL NOT inherit integrity-weakening transport postures without explicit ADR-0105 governance.** Signature verification remains an integrity evaluation input (§8.2). Transport integrity ownership does not transfer observation ownership. Observation remains ADR-0103." Trust-Boundary Exposure accepted from ADR-0103 OQ-6 (§10.2). Provenance Relationship (Observation ↔ Provenance) accepted from ADR-0103 OQ-5 (§10.3).

**Accepted handoffs from ADR-0104 (§11).** Trust may participate in resolution — resolution ownership stays ADR-0104 (§11.1); trust may participate in admission — admission ownership stays ADR-0104 (§11.2); governance participation ownership belongs to ADR-0105 (§11.3). FB-3 routing (§11.4): ADR-0105 accepts ownership of Trust, Integrity and Governance implications of FB-3 but not Failure Behaviour or Resolution Behaviour, which remain ADR-0104 concerns.

**Participation surfaces (§11A).** "Trust and governance findings participate through distinct surfaces. Resolution-time participation occurs within the resolution pipeline (ADR-0104 §14). Admission participation occurs within admission evaluation (ADR-0104 §10.4). The two surfaces shall not be collapsed (ADR-0104 §21). … Resolution, admission and candidate-set ownership remain ADR-0104."

**Evaluation ownership without mechanisms (§12–§14).** Trust evaluation consumes evidence, produces findings; "ADR-0105 does not mandate implementation mechanisms" (§12). Same posture for integrity evaluation (§13). Governance: "ADR-0105 does not mandate governance policy. ADR-0105 defines ownership only" (§14).

**Baseline relationships (§15–§18D).** Trust is not a fifth semantic resolution domain (§18A → ADR-0095); trust evaluation participates in deterministic processes without weakening deterministic selection (→ ADR-0096); operates within the RegistryHub model (→ ADR-0097); participates through established participation mechanisms (→ ADR-0098); consumes ADR-0099 vocabulary with no duplicates (→ ADR-0099); identity remains evidence, no identity-resolution mechanism (→ ADR-0100). **Determinism composition (§18B):** "Trust findings participate in deterministic processes as recorded inputs. Integrity findings participate in deterministic processes as recorded inputs. Inputs are frozen at the point of consumption. ADR-0096 replay identity is preserved. ADR-0104 frozen selection composition is preserved. No alternate replay logic is introduced. The changing nature of trust evaluation does not weaken determinism." **Estate relationships (§18C):** ADR-0005/0010/0011/0012/0013 provenance machinery consumed (invariants remain binding; no new serialization format per OQ-3); ADR-0019 Registry Trust Model clarified; ADR-0020 signature verification consumed as integrity input; ADR-0021 tamper detection consumed within ADR-0105 ownership; ADR-0022, ADR-0007, ADR-0018, ADR-0054 consumed; ADR-0048 Federation Trust Model clarified — "Federated trust synchronisation is recorded, not resolved (§21A)." **Consumption-inventory guardrail (§18C):** RegistrySignature, trust_rank, TrustScale, SecurityLevel, Provenance chain machinery, Governance-fatal machinery, Attestation surfaces — "acknowledged, not redefined. Existing estate surfaces are consumed as context. Their vocabulary and behaviour are not redefined by ADR-0105." Compatibility remains ADR-0006 (§18D).

**Rejected alternatives (§20).** Trust=Identity, Trust=Capability, Observation=Trust, Integrity=Trust, Trust Owns Selection, Trust Owns Resolution, Governance Consequence=Trust Evaluation, Provenance Automatically Creates Trust, and **RA-9: "Integrity Failure Automatically Prevents Execution — Rejected. Governance determines consequences (§9A)."**

### 2. Required implementation surfaces

1. **Provenance evaluation surface** (§6.1, §6B): evaluates provenance chains against the §6B chain-link capability set (User/Account/Role, Assembly, Scena, Registry Object, Plugin Distribution, Plugin Version, Namespace) — including explicit representation of *unknown provenance* (NR-1) and the Plugin-of-Origin determination capability.
2. **Provenance immutability enforcement** (§6A.1, NR-10): the platform must structurally prevent trust/integrity/governance outcomes from rewriting provenance records, traces or logs; trust revocation must be expressible without mutating history (§6A.2).
3. **Trust evaluation surface** (§7, §12): consumes the five evidence classes (§7.2), emits Trust Findings, Confidence Findings, Governance Inputs (§7.3); consumes declaration-side metadata as evidence only (§7A); produces no decisions (FA-4) and creates no evidence (NR-6).
4. **Integrity evaluation surface** (§8, §13): consumes observation records, provenance records, signatures, verification evidence, federation records (§8.2); emits integrity findings independent of trust findings (§8.3); fabricates no evidence (NR-7).
5. **Integrity event / audit records** (§8A, NR-5): historical integrity event records (at minimum: original hash, current hash, integrity status, failure reason as illustrative fields) plus independent governance event records that never mutate historical execution records; all four evaluation/consequence flows auditable.
6. **Governance consequence surface** (§9, §14): consumes trust/integrity/provenance findings and produces explicit consequences (NR-4); implements the §9A change-tolerance principle (Integrity State → Governance Decision → Operational Consequence) — i.e. an integrity finding must *not* hard-wire to automatic execution failure.
7. **Participation surfaces into ADR-0104 pipeline** (§11, §11A): resolution-time trust/governance participation surface and admission-time participation surface as two distinct, non-collapsible surfaces.
8. **Observation transport integrity posture** (§10.1): the verify_signatures=False sync-engine posture must be recorded as a hazard and observation federation must not inherit integrity-weakening transport without explicit governance — a gate/policy hook on federated transport configuration.
9. **Trust revocation / replay posture** (§6A.2, §6A.3): revocation affects future behaviour only; replay evaluated under current trust and governance; integration with ADR-0104 deterministic replay inputs.
10. **Determinism composition** (§18B): trust and integrity findings recorded as frozen-at-consumption inputs within deterministic processes.
11. **Consumption inventory** (§18C): documented inventory and non-redefinition posture for RegistrySignature, trust_rank, TrustScale, SecurityLevel, provenance chain machinery, governance-fatal machinery, attestation surfaces.
12. **Integration points:** consumes ADR-0010/0011/0012/0013 provenance machinery and invariants as-is; ADR-0019/0020/0021 trust/signature/tamper models clarified/consumed; ADR-0098 participation mechanisms; RegistryHub model (§18A); language-level access to trust/governance/provenance findings is routed to ADR-0106 (§12 of ADR-0106), not implemented here.

### 3. Open questions

- **OQ-1** (§21): What trust model should become canonical? — Deferred.
- **OQ-2** (§21): What governance taxonomy should become canonical? — Deferred.
- **OQ-3** (§21; also §6B, §18C): How should provenance be represented? No provenance storage model or serialization format adopted; ADR-0012 format consumed unchanged. — Deferred.
- **OQ-4** (§21; also §8A): How should integrity evidence be standardised? No integrity event format adopted. — Deferred.
- **OQ-5** (§21): What trust-boundary exposure rules are required? — Deferred (concern accepted from ADR-0103 OQ-6, §10.2).
- **OQ-6** (§21): How should provenance be represented across federation? — Deferred.
- **OQ-7** (§21): How should governance consequences participate in runtime admission? — Deferred.
- **Forward Architectural Concerns (§21A)** — recorded, not adopted, do not block ratification: governance policy frameworks; admission policy frameworks; trust scoring schemes; reputation systems; federated governance models; cross-domain governance; risk models; operational exception models; human approval workflows. Plus DQ-1…DQ-7 (frozen Scena trust behaviour; in-flight Scena trust behaviour; trust revocation policy levels; governance override semantics; deterministic build guarantees; federated trust synchronisation; integrity-recovery workflows); and SU OQ-3/SU OQ-4.
- Programme-level note (§21A): a Plugin Architecture Open Questions Review is expected after ADR-0105 and ADR-0106 ratification (commission §11).
- Note on §6B: the chain-capability list is a normative capability requirement, but **ordering of the chain links is not itself mandated** — the required links are enumerated without a ratified sequence or representation (OQ-3).

### 4. Dependencies

- **Must exist first:** ADR-0104 (blocks relationship; provenance/trust participation attaches to resolution/admission surfaces defined there, §11, §18, header "Depends On … ADR-0104"). ADR-0101 implementation work must land before Plugin Distribution and Plugin Version chain links can exist (§6B dependency note). ADR-0103 observation/federation outputs consumed as evidence (§17); ADR-0102 capability outputs consumed (§16).
- **Existing estate substrate consumed (§18C):** ADR-0005 provenance model; ADR-0010 provenance contract; ADR-0011 provenance invariants (binding); ADR-0012 provenance serialization format; ADR-0013 provenance governance semantics; ADR-0019 registry trust model (clarified); ADR-0020 signature verification model; ADR-0021 tamper detection model; ADR-0022 security governance semantics; ADR-0048 federation trust model (clarified); ADR-0007 security model; ADR-0018 loader discovery security gate; ADR-0054 canonical governance policy set. Estate surfaces: RegistrySignature, trust_rank, TrustScale, SecurityLevel, provenance chain machinery, governance-fatal machinery, attestation surfaces — consumed, not redefined; plus the recorded estate fact `verify_signatures=False` in the registry-object sync engine (§10.1).
- **Must compose, not redefine (§18A):** ADR-0095, ADR-0096, ADR-0097, ADR-0098, ADR-0099, ADR-0100; ADR-0006 compatibility (§18D); ADR-0104 replay ownership including Deterministic Replay Inputs (§6A.3).
- **Foundation-not-policy boundary (§4B):** no governance policy, no trust decisions, no organisation-specific integrity rules — future concerns (§21A).
- **Downstream:** ADR-0106 depends on ADR-0105 (header) and owns the language surfaces over trust/governance/provenance (§12 of ADR-0106); ADR-0105 Blocks ADR-0106.

### 5. Acceptance-relevant testable behaviours

- A provenance chain for any registry object can answer the seven §6B questions where data exists, and returns a distinct, representable *unknown* value where it does not (NR-1, §6B).
- Plugin-of-Origin: given a registry object, the platform can determine which plugin distribution caused it to exist (§6B).
- Publisher identity, once recorded, is preserved across subsequent changes; later changes do not rewrite the historical record (§6B).
- After trust revocation: existing traces, logs and historical provenance are byte-identical to their pre-revocation state; only future decisions change (NR-10, §6A.2).
- Replay after trust revocation is evaluated under current trust/governance and may become non-replayable, without altering historical records (§6A.3).
- An integrity failure (hash mismatch with recorded original hash) produces an integrity event record with status and failure reason; it does not automatically abort execution — a governance decision intervenes (§9A, RA-9).
- Integrity findings and trust findings are independent: a negative integrity finding does not imply a trust finding and vice versa (§8.3).
- Trust evaluation consumes only pre-existing evidence; no code path within trust evaluation creates evidence records (NR-6). Same for integrity (NR-7).
- Governance consequences only ever reference findings that already exist; a governance event cannot create a finding (NR-9, §9.2, P-4).
- All trust participation, integrity evaluation, provenance evaluation and governance consequences emit audit records (NR-5).
- Trust/integrity findings consumed within a deterministic process are recorded inputs frozen at consumption; re-running the deterministic process with the same recorded inputs yields the same outcome regardless of subsequent trust changes (§18B).
- Resolution-time trust participation and admission-time trust participation exercise two distinct surfaces; collapsing them is a testable violation (§11A, ADR-0104 §10.4/§21).
- Federated observation transport configured with an integrity-weakening posture (e.g. signature verification off) is blocked or explicitly governed — cannot silently inherit the estate's verify_signatures=False posture (§10.1).
- Declaration-side trust metadata in a plugin manifest is treated as evidence, not as an evaluation result; the evaluation path remains ADR-0105-owned (§7A).
- Inventory audit: RegistrySignature, trust_rank, TrustScale, SecurityLevel, provenance chain machinery, governance-fatal machinery and attestation surfaces are consumed unchanged — no vocabulary or behaviour redefinition (§18C).
- A governance consequence of an integrity finding can be Restrict/Record/Require Review rather than Deny — the change-tolerance chain is exercisable (§9.3, §9A).

## ADR-0106 — Chord Query Surfaces & Collection Semantics

### 1. Ratified normative positions

**The Decision (§4).** Query Surface, Collection, Collection Semantic, Operator, Traversal, Aggregation adopted as first-class architectural concepts. ADR-0106 owns: Language-Level Collection Semantics, Operator Semantics, Traversal Semantics, Aggregation Semantics, Query Surface Semantics. "ADR-0106 does not own: The concepts being queried."

**Normative Requirements (§4A):**
- **NR-1:** "Architectural concepts SHALL remain owned by their governing ADR. ADR-0106 SHALL define expression. ADR-0106 SHALL NOT redefine ownership."
- **NR-2:** "Collections SHALL be first-class architectural concepts."
- **NR-3:** "Collection semantics SHALL be independent of implementation."
- **NR-4:** "Deterministic ordered traversal SHALL be available and SHALL be used where ordering matters. Unordered traversal remains a legitimate, distinct model (§8.4). Traversal determinism is a property of the ordered model. It is not a prohibition on the unordered model."
- **NR-5:** "Operator meanings SHALL remain stable."
- **NR-6:** "Language surfaces SHALL compose with ADR-0099 vocabulary. ADR-0106 SHALL NOT create parallel vocabulary."
- **NR-7:** "Query evaluation SHALL NOT redefine: Matching, Filtering, Selection, Resolution, Trust Evaluation."
- **NR-8:** "Aggregation SHALL consume collections. Aggregation SHALL NOT alter collection membership."

**Architectural positions (§5, P-1..P-5).** Collection is not Candidate Set — ADR-0104 owns Candidate Sets, ADR-0106 owns collection semantics (P-1). "Traversal is not Selection. Traversal explores. Selection decides" (P-2). "Filtering is not Resource Filtering. Language filtering consumes resource-filtered outputs. ADR-0103 remains authoritative" (P-3). "Query is not Resolution. Query evaluates information. Resolution produces outcomes" (P-4). "Grammar is not Architecture. Grammar expresses architecture" (P-5).

**Query surfaces (§6).** "A query surface is the architectural entry point through which concepts may be expressed, inspected or traversed" (§6.1). May expose Identity, Capability, Trait, Resource, Candidate, Trust, Integrity, Governance — without owning them (§6.2). "Concept ownership remains unchanged regardless of query access" (§6.3).

**Runtime-first surface evaluation (§6A).** Future query-surface capabilities SHALL be evaluated in this order: Runtime Only → Existing Chord Extension → New Chord Syntax. "Every future language capability shall be classified before implementation" as A (Runtime Only), B (Existing Chord Extension), or C (New Chord Syntax). "ADR-0106 adopts no Chord syntax. ADR-0106 ratifies no Chord grammar extensions. Future syntax adoption requires separate authority disposition."

**Collections (§7).** ADR-0106 owns collection semantics (§7.1); collections provide a language-level model for Traversal, Aggregation, Projection, Grouping (§7.2). "Candidate Sets remain owned by ADR-0104. Collections may contain Candidate Sets. Collections are not Candidate Sets" (§7.3). Illustrative operations: Count, Map, Transform, Group, Aggregate, Traverse — "No syntax is ratified" (§7.4).

**Traversal semantics (§8).** ADR-0106 owns traversal semantics (§8.1). "Traversal determines: What is visited. Selection determines: What proceeds" (§8.3). Two traversal models recorded as accepted inputs (§8.4): **All()** — "Unordered traversal model. Traverses all realised candidates. Ordering not guaranteed." **AllInOrder()** — "Ordered traversal model. Traverses all realised candidates using deterministic ordering." "Both models are legitimate. Both models are accepted inputs. Neither model is mandated. Traversal determinism applies to the ordered model. Ordering shall use stable identity components consistent with ADR-0100 and ADR-0101. AllInOrder() shall evaluate using a defined ordering policy. An explicit ordering policy may be supplied. If no ordering policy is supplied, the runtime ordering policy applies. Ordering policies are runtime, deployment, and configuration concerns. ADR-0106 does not ratify specific ordering policies. **Ordered traversal is not frozen results. Ordered traversal is not replay. Ordered traversal is not historical reconstruction. Query definitions may be frozen. Collections are not frozen by virtue of ordered traversal.**"

**Aggregation semantics (§9).** "Aggregation derives information from collections. Aggregation produces information. Governance produces consequences" (§9.2–§9.3).

**Operators (§10).** "Operator meanings must remain stable. Equivalent inputs shall produce equivalent interpretation" (§10.2). "Operators do not redefine architectural concepts" (§10.3).

**Accepted handoffs (§11, §11A, §12).** From ADR-0104: Candidate Set Interface Posture (§7.5), Collection Traversal Concepts, Language Surface Concerns, Aggregation Concerns (§11). From ADR-0102: exclusively, Query Syntax, Chord Grammar, Query Operators, Collection Syntax (BC-4); trait-filter query and operator syntax; ADR-0102 §19's permission for language-level query surfaces over Capabilities and Traits (§11A.1). From ADR-0103: grammar ownership; §16's permission for language-surface exposure of Resource concepts (§11A.2). From ADR-0105: Trust Query Surfaces (§12.1), Governance Query Surfaces (§12.2), Provenance Query Surfaces (§12.3) — language-level access owned by ADR-0106, concepts owned by ADR-0105.

**Collection semantics (§13).** Collection semantics govern Membership, Traversal, Grouping, Aggregation, Projection (§13.1). "ADR-0106 defines collection membership semantics. ADR-0106 does not create members. Collections do not create architectural objects. Queries do not create architectural objects. Collections are expressive views over existing concepts. Membership semantics govern expression. Membership semantics do not govern existence" (§13.2). "Projection determines: What information is exposed — not: What exists" (§13.3).

**Grammar (§14).** ADR-0106 owns grammar (§14.1); "Grammar provides consistent expression" (§14.2); vocabulary ownership remains ADR-0099 (§14.3). Vocabulary reconciliation (§14.4): "Language-level filtering expressions express ADR-0099 Filtering. ADR-0106 does not create a second Filtering concept. Filtering ownership remains ADR-0103. Expression ownership remains ADR-0106. ADR-0099 Discovery includes query surfaces. ADR-0106 owns expression. ADR-0106 does not own discovery mechanisms. Vocabulary entry: Collection, Traversal, Aggregation, Operator, Grammar and Query Surface enter the resolution vocabulary through ADR-0106, consistent with ADR-0099 binding rule 3."

**Baseline and estate relationships (§19–§19D).** Traversal and query evaluation SHALL compose with deterministic behaviour (ADR-0096) (§19A); query surfaces operate within the RegistryHub model (→ ADR-0097); query participation through existing participation mechanisms (→ ADR-0098); no duplicate vocabulary (→ ADR-0099); no identity-resolution mechanism (→ ADR-0100). Estate relationships (§19B): ADR-0005/0006/0007/0010/0011/0012/0013/0018/0019/0020/0021/0022/0048/0054 consumed or clarified — "ADR-0106 introduces no implementation authority over any estate surface."

**Consumption-Inventory Guardrail (§19C).** Estate surfaces acknowledged as observed facts, consumed not redefined, no implementation authority granted: Registry query CLI surfaces (trait-shaped filters over registry entries; `cli/main.py`; `cli/registry_loader.py` `RegistryLoader.query()`); RegistryLoader query surfaces (hardcoded field matching with sorted deterministic output; `cli/registry_loader.py`); Distributed registry listing surfaces (coarse equality-only filters over remote registries; `distributed/endpoints/registry.py`); Registry inspection surfaces (local, distributed, entry, consistency, trust-rank, governance-posture inspection; `cli/registry_inspector.py`); Identity-keyed runtime surfaces (per-registry `capabilities()` verbs and RegistryHub enumeration; `execution/runtime_registry.py`; `execution/hub.py`); Query-vs-mutate RBAC distinction (viewer-level query authorisation vs operator-level mutation; `distributed/endpoints/rbac.py`); Deterministic output precedents (stable tie-break ordering and sorted-key serialisation observed in the estate); Absence of canonical query grammar; Absence of canonical operator model. "These surfaces are estate facts. ADR-0106 owns their future language model. Their current implementation remains untouched. The trait-shaped versus identity-keyed asymmetry is acknowledged as migration pressure and is not resolved by this ADR."

**Determinism composition and replay safety (§19D).** Query/traversal/aggregation/operator evaluation each consume recorded inputs; inputs frozen at point of consumption; replay identity remains ADR-0096-owned; frozen Selection ownership remains ADR-0104-owned; trust replay posture remains ADR-0105-owned; "ADR-0106 introduces no alternate replay logic. Query definitions are replay-relevant artefacts. Replay of query evaluation remains a new evaluation. Replay is not historical result reconstruction."

**Rejected alternatives (§21).** Collection=Candidate Set, Traversal=Selection, Query=Resolution, Filtering=Resource Filtering, Grammar=Vocabulary, Operators redefine architecture, Traversal owns Candidate Sets, Query ownership implies concept ownership — all rejected.

**Topic 6 SU OQ dispositions (§22A).** SU OQ-1 (Candidate Sets as formal runtime type), SU OQ-2 (minimum Candidate Set runtime API), SU OQ-3 (Candidate Sets ↔ execution state persistence) — all "Outside ADR-0106 language ownership. Remains with ADR-0104 runtime estate concerns." SU OQ-4 (future Chord syntax for discovery/query) — tracked by OQ-1; adoption requires separate authority disposition (§6A). SU OQ-5 (query definitions as first-class Chord entities) — recorded, not adopted.

**Informational addenda (§24).** ADDENDUM-A: language ownership register — granted: Query Surfaces, Collection Semantics, Grammar, Operators, Traversal Semantics, Aggregation Semantics, Language-Level Expressions, Language-Level Collection Behaviour; not granted: the concept families (Identity … Governance Consequences); ownership matrix marks Identity/Capability/Resource/Selection/Resolution/Trust/Integrity/Governance Consequence as *Expressible* by ADR-0106 (§5). ADDENDUM-B: collection semantics intake register — collection semantics may apply to Capabilities, Traits, Resources, Candidates, Observations, Trust Findings, Integrity Findings, Governance Records (§5). ADDENDUM-C: successor handoff register — all handoffs Accepted; explicit non-handoffs include Scheduling Ownership (§5). "In case of divergence, the ADR body governs" (§24, ADDENDUM-A §2).

### 2. Required implementation surfaces

1. **Query surface concept** (§6): an architectural entry point through which the eight expressible concept families (Identity, Capability, Trait, Resource, Candidate, Trust, Integrity, Governance) can be expressed, inspected or traversed — without changing concept ownership (§6.3).
2. **Runtime-first classification discipline** (§6A): a governance/process surface by which every future language capability is classified A/B/C before implementation — an implementation-plan gate rather than a code artefact, but required by the ratified text.
3. **Collection as a first-class architectural concept** (NR-2, §7): a language-level collection model supporting traversal, aggregation, projection, grouping (§7.2); capable of containing Candidate Sets without being one (§7.3); implementation-independent semantics (NR-3).
4. **Two traversal models** (§8.4): an unordered model (All()-like) and an ordered model (AllInOrder()-like — deterministic ordering using stable identity components per ADR-0100/0101, with a defined ordering policy: explicit policy if supplied, runtime ordering policy otherwise). Neither mandated; both must be available (NR-4).
5. **Ordering-policy slot** (§8.4): runtime/deployment/configuration-level ordering policies, not ratified by the ADR but required for AllInOrder() to evaluate.
6. **Aggregation semantics** (§9, NR-8): information-derivation over collections that never alters collection membership.
7. **Operator semantics** (§10): stable operator meanings with input→interpretation determinism (§10.2); no operator redefines architectural concepts (§10.3).
8. **Collection membership/projection semantics** (§13): membership semantics governing expression only — collections and queries must not create architectural objects; projection governs exposure, not existence.
9. **Grammar ownership placeholder** (§14): ADR-0106 owns grammar and consistent expression, but **no concrete grammar is adopted** (§6A, §3A, §7.4) — the implementation surface at ratification is the ownership boundary plus vocabulary entry of Collection/Traversal/Aggregation/Operator/Grammar/Query Surface into the ADR-0099 vocabulary (§14.4), not a parser.
10. **Query surfaces over ADR-0105 concepts** (§12): language-level access to trust findings, governance records and provenance information — expression only.
11. **Determinism/replay composition** (§19D): query, traversal, aggregation and operator evaluation consume recorded inputs frozen at consumption; query definitions treated as replay-relevant artefacts; replay of query evaluation is a new evaluation.
12. **Inventory-before-extension posture** (§19C): the listed estate surfaces (`cli/main.py`, `cli/registry_loader.py`, `distributed/endpoints/registry.py`, `cli/registry_inspector.py`, `execution/runtime_registry.py`, `execution/hub.py`, `distributed/endpoints/rbac.py`) remain untouched; the future language model is owned by ADR-0106; the trait-shaped vs identity-keyed asymmetry is recorded migration pressure, not resolved.

### 3. Open questions

- **OQ-1** (§22): What concrete grammar should become canonical? — Deferred. (SU OQ-4 tracks here; adoption of any Chord syntax requires separate authority disposition, §6A.)
- **OQ-2** (§22): What operator set should become canonical? — Deferred.
- **OQ-3** (§22): How should collection traversal be represented? — Deferred.
- **OQ-4** (§22): How should aggregation semantics be standardised? — Deferred.
- **OQ-5** (§22): What projection model should become canonical? — Deferred.
- **OQ-6** (§22): How should query evaluation compose with distributed operation? — Deferred.
- **OQ-7** (§22): How should future collection optimisations be governed? — Deferred.
- **Routed onward (§22A):** SU OQ-1/2/3 (Candidate Set runtime type, minimum API, persistence relationship) remain with **ADR-0104 runtime estate concerns**; SU OQ-5 recorded, not adopted.
- Deferred within the body: specific ordering policies (§8.4); collection operations syntax (§7.4); concrete grammar (§3A, §6A); canonical grammar, operator set, query evaluation model and collection optimisation (§20 Negative).

### 4. Dependencies

- **Must exist first:** the full ADR-0101–0105 stack (header Depends On); specifically ADR-0104's Candidate Sets and §7.5 interface posture (handoffs accepted §11), ADR-0105's trust/governance/provenance findings and records as expressible data (§12), ADR-0102's permission for language-level query surfaces over Capabilities/Traits (§11A.1), ADR-0103's grammar routing and §16 permission (§11A.2), ADR-0099 vocabulary and binding rule 3 for vocabulary entry (§14.4, NR-6), ADR-0100/0101 stable identity components for ordered traversal ordering (§8.4), ADR-0096 determinism (§19A), ADR-0097 RegistryHub model (§19A), ADR-0098 participation mechanisms (§19A).
- **Existing repo substrate (§19C, consumed not touched):** `cli/main.py`; `cli/registry_loader.py` (`RegistryLoader.query()` — hardcoded field matching, sorted deterministic output); `distributed/endpoints/registry.py` (equality-only remote filters); `cli/registry_inspector.py` (inspection surfaces); `execution/runtime_registry.py` and `execution/hub.py` (identity-keyed runtime surfaces, RegistryHub enumeration); `distributed/endpoints/rbac.py` (query-vs-mutate RBAC). Estate facts also include deterministic output precedents and the *absence* of any canonical query grammar or operator model.
- **Foundation-not-expression boundaries:** ADR-0106 does not own the queried concepts (§4, NR-1, ADDENDUM-A §3, ADDENDUM-C §5 — including Scheduling Ownership explicitly a non-handoff); no Chord syntax or grammar extensions adopted (§6A); no ordering policies ratified (§8.4); membership semantics govern expression, not existence (§13.2).
- **Downstream:** the Plugin Architecture Open Questions Review is the blocked next programme activity (§1 Blocks-field note); programme completion expected upon ratification (ADDENDUM-C §7).

### 5. Acceptance-relevant testable behaviours

- A collection can be formed over candidates (and over capabilities, traits, resources, observations, trust findings, integrity findings, governance records — ADDENDUM-B §5) without any of those concepts' ownership, meaning or existence changing (NR-1, §6.3, §13.2).
- Evaluating a query/collection expression never creates, destroys or mutates an architectural object; collections are views (§13.2 — a query over plugins cannot register a plugin).
- An unordered traversal (All()-class) visits all realised candidates; no ordering guarantee is asserted for it (§8.4).
- An ordered traversal (AllInOrder()-class) over the same realised candidate set produces identical visiting order across runs, using stable identity components (ADR-0100/0101) (NR-4, §8.4).
- An explicit ordering policy supplied to ordered traversal overrides the runtime ordering policy; absence of an explicit policy falls back to the runtime policy (§8.4).
- Ordered traversal does not freeze the collection: post-traversal changes to underlying data are reflected in a subsequent traversal; ordered traversal is not replay and not historical reconstruction (§8.4).
- Aggregation over a collection returns derived information and leaves membership bit-identical (NR-8).
- The same operator applied to equivalent inputs yields the same interpretation (NR-5, §10.2).
- Query evaluation against a concept never redefines matching, filtering, selection, resolution or trust evaluation (NR-7) — e.g. language-level filtering composes with (does not bypass) ADR-0103 resource-filtered outputs (P-3).
- Language-level access to trust findings, governance records and provenance information reads through to ADR-0105-owned data without altering its evaluation or records (§12).
- Recorded-input determinism: query/traversal/aggregation/operator evaluation on the same recorded inputs produces the same result; inputs frozen at consumption; replay of a query evaluation is a new evaluation, not result reconstruction (§19D).
- Vocabulary check: Collection, Traversal, Aggregation, Operator, Grammar and Query Surface are registered through ADR-0106 per ADR-0099 binding rule 3, and no parallel vocabulary term duplicates an ADR-0099 concept (NR-6, §14.4).
- Governance test: any new query-surface capability in the plan carries an A/B/C classification with the §6A evaluation order applied; unclassified capabilities or ratified-by-ADR-0106 Chord syntax are violations (§6A).
- Estate-preservation test: the §19C surfaces (files above) are unchanged by ADR-0106 implementation work — existing `RegistryLoader.query()`, remote listing filters, inspector surfaces, runtime `capabilities()` verbs and RBAC distinctions behave as before.
- RBAC integration: query-surface expression respects the viewer-query / operator-mutate distinction rather than creating a new authorisation path (§19C).

---

## Cross-cutting observations for the implementation plan (both digest sets)

1. **Ordering of implementation:** ADR-0101 is the substrate (ADR-0102's flagship manifest surface depends on it, §7.3 estate gap; ADR-0105 §6B gates Plugin Distribution/Version chain links on it). ADR-0104 surfaces are foundational for ADR-0105 (participation) and ADR-0106 (expression). ADR-0106 is expression-only at ratification — its concrete grammar/operator work is deferred (OQ-1/OQ-2).
2. **Shared invariant across all ADRs:** no alternate replay logic; recorded-input determinism with frozen-at-consumption inputs; ADR-0096 replay identity authoritative everywhere (ADR-0104 §13, ADR-0105 §18B, ADR-0106 §19D).
3. **Shared anti-collapse invariants:** (a) resolution-time vs admission-time trust/governance participation surfaces must remain distinct (ADR-0104 §10.4/§21; ADR-0105 §11A); (b) Capability/Trait/Resource never collapse (ADR-0102 §6; ADR-0103 §4A NR-1).
4. **Consumption-inventory guardrails** (ADR-0102 §13.3 five capability surfaces + ADR-0068; ADR-0103 §12.5 environment-attribute surfaces; ADR-0104 §21 seven pipeline surfaces; ADR-0105 §18C seven trust/identity estate surfaces; ADR-0106 §19C nine query-surface estate facts) — a single consolidated estate-surface inventory artefact with per-surface dispositions would satisfy all five and is a natural first plan work item.
5. **Foundation-not-policy/expression boundaries:** trust scoring, governance taxonomy, admission policy, scheduling model, grammar and operators land as pluggable surfaces or remain deferred (ADR-0105 §4B/§21A; ADR-0106 §6A/§8.4/§20).