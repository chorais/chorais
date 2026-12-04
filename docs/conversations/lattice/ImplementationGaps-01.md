Question:

From the ECOS-F shared understanding, implementation architecture and platform decisions. I want you to provide your appriasal of the following in Lattice terms:
- What is a perspective?
- What is a lens?
- What is the relationship between lenses and perspectives?
- What is an understanding event?
- What is Understanding supposed to do?
- What creates engrams and assertions?
- What alters engrams and assertions in terms of evolution and maturity?
- What is re-evaluation?
- What is a Dervied Assertion?
- What does confidence represent and thus what is is supposed to influence?
- What does Trust represent and thus what is is supposed to influence?
- What produces different discovery outcomes?
-  What is the visibility model for, what does it impact and are there other candiadates that require different levels of visibility as a first class concept
- What is the identity model for Understanding and the Knowledge Artefact model
- What roles should we potentially model and what would the permissions structure be? 
-  How mature and capable is the shared understanding data around Signals and stimulus engine
- How should chorais integrate with Lattice

Provide strong answers to each of these questions grounded in the existing ECOS-F ADRs and shared understanding and interivwe artefacts. Where no knowledge is available simply state - do not invent. Eisting truth is paramount. Where concertns have been noted but deferred explain why and where the defers happened and provide some background even if the are is incomplete.

Answer:
I'll start by locating the ECOS-F artefacts (ADRs, shared understanding, interview records) across the relevant repositories.

The ECOS-F corpus lives under `chorais/.fugue/history/ECOS-ecosystem-expansion/ECOS-F/`. Let me map its structure before delegating detailed reading.

The corpus is large. Let me get the listings of the three key ECOS-F document directories, the ADR estate, and the Lattice repo structure.

I now have the full map: ECOS-F models, IA contracts, PSUs, the ADR-0115–0159 Lattice estate, Tranche records, future-concern (ED) registers, and the interview artefacts in both repos. I'll fan out six parallel research agents over disjoint artefact clusters, each required to cite sources and mark gaps honestly.

All six research passes completed against the ECOS-F corpus. Below is the consolidated appraisal. Everything is grounded in named artefacts; where the corpus is silent, that is stated explicitly, and deferred concerns are traced to their registration records.

**Evidence hierarchy used** (as the corpus itself treats it): ratified ADRs (`chorais/docs/adr/ADR-0115…0159`) > Authority Reconciliation Annotations (ACA-09 etc., which prevail over ADR bodies for scoped clauses) > implementation-architecture contracts (IA-01…09) > platform decisions (PSU-001…008, advisory) > shared-understanding models > future concerns (ED register, FCQR) — and Tranche authority acts record what was actually accepted. All paths below are relative to `chorais/` unless prefixed `lattice/`.

---

## 1. What is a Perspective?

A **governed interpretive stance**: the *purpose-level* concept that decides which of the same underlying Assertions/Relationships matter.

- *"A Perspective represents a conceptual viewpoint through which Information and Knowledge are interpreted"* — `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/perspective-model.md` §F:4.1. Examples: Family, Governance, Engineering, Security.
- *"A Perspective does not create knowledge. A Perspective determines significance"* — `shared-understanding/knowledge-ontology.md` §5.
- The canonical formula, ratified in `docs/adr/ADR-0121` Determination 1: **Perspective = why** — the interpretive stance or purpose. It is deliberately not a Knowledge Artefact and not an Understanding Artefact; *"A Perspective represents intent"* (perspective-model §F:4.17). It never executes and never generates Engrams directly.
- It is nonetheless a **persisted, versioned, governed Registry Artefact** (data model: Id, Name, Version, Purpose, Lens Definitions, Governance, Scope, Lifecycle, Lineage — §F:4.17; ratified at responsibility grade in ADR-0121 D2.5). Addressable by weak typed reference, e.g. `perspective://finance` (`platform-decisions/PSU-007…` §PSU-007.11).

**Deferred:** the *Paradigm* concept that sits above Perspective is intentionally undefined (F4-OQ4/F4-FC1; ADR-0121 D10.2 — "no successor may assume Paradigm semantics"). Cross-family perspective addressability (`lattice://a/*/perspective/finance`) has no agreed interpretation — ED-30 (`future/ED-30-registry-identity-addressability-resolution-semantics.md`).

## 2. What is a Lens?

The **executable configuration layer**: *"the concrete mechanism through which a Perspective is applied"* — Goals, Filters, Vocabulary, Relationship Preferences, Fact Thresholds, Confidence Thresholds (perspective-model §F:4.2). Ratified as **Lens = how** (ADR-0121 D1.1).

- A Lens *"does not create Knowledge. A Lens influences Understanding"* — and the epistemic line is hard: *"No lens or perspective state ever acquires Fact Status, Canonical Confidence or any ADR-0117 epistemic property"* (ADR-0121 D1.1).
- Thresholds **select, never modify** knowledge (ADR-0121 D3.1); interpretation *"may Prioritise, Weight, Rank, Suppress… but may never remove, invalidate, demote or destroy knowledge"* (D6.3 — the Knowledge Preservation Principle).
- Vocabulary is **by reference only** — a lens can never create or redefine a vocabulary entry (D4.1/4.3).
- Six-state lifecycle (Draft → Review → Approved → Active → Superseded → Archived), every change an immutable new version; the lens version + perspective version are recorded in resulting Engrams for historical reproducibility (§F:4.15; ADR-0121 D7).

## 3. Relationship between lenses and perspectives

**Governed composition — neither containment nor projection alone.**

- **Many-to-many**: *"One Perspective → Many Lenses; One Lens → Many Perspectives"* (perspective-model §Lens Reuse; ADR-0121 D1.3 — reuse creates no ownership, dependency or lifecycle coupling).
- **Assembly**: the Perspective Definition *assembles* an ordered **Lens Chain**; *"composition order is part of the deterministic definition"* (ADR-0121 D1.2). Structural perspective **inheritance was explicitly rejected** — composition is the sole sanctioned reuse/specialisation mechanism (D1.6).
- **Projection**: the Lens Chain *enacts* the Perspective during Understanding — Perspective provides Intent, Lens Chain provides Behaviour (§F:4.17 Understanding Topology).
- **Engram boundary**: an Engram may use many Lenses but belongs to **exactly one Perspective** (or none) — F4-F18, ADR-0121 D1.4. Different Perspectives legitimately produce different Engrams from the same knowledge.
- **Who registers them**: RegistryHub stewards canonical definitions; Governance accepts lifecycle transitions (ADR-0121 D2, D9.1). Versions evolve independently.
- Named references use the weak-reference resolution model (`perspective://finance`, PSU-007.11).

**Deferred:** perspective conflict resolution was deferred in the shared understanding (F4-OQ3/F4-FC3) then resolved by ADR-0121 D6.5, routing to the Understanding/Governance models; the Chord representation of Perspectives/Lenses remains deferred (F4-FC4, ADR-0121 D10.2); lens/perspective identity grammar remains open under ED-30 (RIA-01/03/07 — *"no agreed interpretation currently exists"* for wildcard locators).

## 4. What is an Understanding Event?

A **bounded, deterministic, provenance-carrying execution of interpretation** — an *execution artefact*, not a Registry artefact.

- It combines Inputs, Perspective, Lens Chain, Reasoning Goal, Strategy and Provider into a single bound execution (`shared-understanding/understanding-model.md` §16; contract surface in `implementation-architecture/IA-05-understanding-and-evaluation-contract.md` §2).
- **Critical correction you must know**: ADR-0123's body originally guaranteed the event produces "exactly one primary Engram". That was **superseded by ACA-09 D-2** (Authority Reconciliation Annotation inside `docs/adr/ADR-0123-understanding-model.md`): the authoritative model is now

  ```
  Understanding Event → Understanding Results / Candidates / Signals
                      → Engram Construction (separate, subsequent stage)
                      → Zero To Many Engrams
  ```

  An event may produce **no, one, or many** Engrams; one Engram may be built from multiple Results. The annotation retains ADR-0123's authority for determinism, provenance, attribution and event identity.
- **Maturity**: the FA-UNDERSTANDING-EVENT class is contract-declared but **never materialised** in Lattice 1.0 — the demonstrator ran over a placeholder `fa-understanding-event-000` (`Tranche-14-Lattice-1-0…/F14-D4-D11-understanding-capability-matrix.md`). Materialisation is routed to F:15.

## 5. What is Understanding supposed to do?

**Propose meaning; never decide anything.** The doctrine is deliberately asymmetric:

- *"Understanding is a process, never an artefact"* (ADR-0116 D6, retained per ACA-09 D-1); it derives meaning from Knowledge **without becoming Knowledge** (understanding-model §2).
- *"Understanding may propose. Owning systems decide."* (IA-05 §17). It **never mutates** Knowledge, Registry or Governance state (IA-05 §10–13).
- Outputs are **Results, Candidates and Signals** — including Confidence Adjustment Candidates — always as candidates for governance, never direct writes (understanding-model §10).
- It has a **persistent artefact form** (ECOS-F:8:1 D-1): the durable, *descriptive* output record of an event — *"may describe, characterise, organise, synthesise; shall not grant, govern"*.
- Realisation posture: the Understanding capability was **accepted in Chorais** (Tranche-8 closure, M-6 ACHIEVED, PASS WITH OBSERVATIONS), but in Lattice 1.0 the Understanding Layer is *"defined, stored and addressable but not yet behaviourally realised"* (`AUTHORITY-ECOS-F-14-CLOSURE-DISPOSITION-01.md` EC-14-L). Interpretive behaviour is F:15 scope.

## 6. What creates engrams and assertions?

**Engrams** — a hard creator asymmetry:

```
Understanding Event → Results/Candidates/Signals → Engram Construction
                    → Engram Candidate → Governance → Engram
```

(ACA-09 D-1 annotation on ADR-0116; IA-05 §13–14.) **Understanding does not create Engrams** — it creates raw material; a separate construction stage proposes candidates; **Governance creates Engrams** by accepting them. In the realised Lattice, Engram production is currently operator craft over the placeholder event (`internal/operator/craft.go`); no production machinery exists (F:15 boundary).

**Assertions** — created by **admission-time producers**: content ingestion, understanding, exchange, and user declaration (ADR-0116 Consequences — understanding is *explicitly* a legitimate producer, but only through admission completion and governance). Provenance origin classes: Declared, Inferred, Correlated, Experiential, External (ADR-0116 D3). Plus the one special creation path — the **Derived From promotion pipeline** (see Q9).

## 7. What alters engrams and assertions (evolution and maturity)?

A strict **two-plane doctrine**:

- **Assertions (knowledge plane)**: change only via **successor chains** (UPS-2 succession, IA-07) or the derived-assertion promotion pipeline — never in-place mutation. Perspectives, lenses and engrams are immutable under UPS-9 (typed refusal on update, `F14-D4-D11`). Contradiction is expressed as typed `contradicts` relationships (ADR-0118 D-6).
- **Engrams (understanding plane)**: `IA-08- engram-lifecycle-and-maturity-contract.md` owns maturity and dissonance. Key findings: *"Maturity is a characteristic of Understanding rather than Knowledge"* (IA-08.1); maturity and dissonance are independent of Status and Lifecycle (four-way separation, IA-08.4); maturity **may increase or decrease**; an understanding may be simultaneously mature and contested (IA-08.9). Transitions are **evidence-derived and candidate-gated** — Maturity/Dissonance Evidence (§13A/§14A) feeds Candidates (§15A/15B) along a reviewable traceability chain. *"Assessments shall not directly modify governance status"* (IA-08.13). Branching a new Engram does **not** inherit maturity, dissonance, status or trust (§12.3).
- **Reinforcement/decay are the weak link**: decay states exist (engram-model F:5.10 — Frequently Used → Archived, influencing ranking/priority/materialisation) and `Reinforcement` is a named evidence type, but the *signal layer* that would feed them has no unified home — that is exactly what ED-31 records (`future/ED-31-stimulus-surface-reinforcement-and-memory-telemetry.md`).
- **No executable maturity/decay machinery exists in Lattice 1.0** — deferred to F:15 with the bounding negative (`F14-RC-D3`). IA-08 deliberately leaves scoring algorithms, thresholds and triggers open (O1–O8).

## 8. What is re-evaluation?

Two vocabularies that share one principle — **propose outcomes, route to governance, never grant, never delete**:

- **Mesh re-evaluation** (ADR-0132, Determinations 1–10): event-driven; triggers include Import, Node reconnection, Explicit submission, Governance, and Understanding events; produces an outcome taxonomy (Accepted / Enriched / Contradictory / Governance Review / Understanding Review) and routes onward rather than effecting change.
- **RE-EVALUATE** (Tranche-9, `ECOS-F-9-2-d1-reevaluate-concept-model.md`): *"the governed capability by which the system changes its mind over time"* — assembles pinned re-evaluation inputs from the certified estate (REVAL request model: typed references, never inline values), evaluates whether determinations/lifecycle states require reconsideration, and routes every outcome through governance. Requirements include deterministic replay (M7-3), zero grant paths (REQ-9-05), trust consumed at use only, fail-closed. **M-7 "Governed Re-Evaluation Operational" was ACHIEVED** and independently validated (Tranche-9 closure).
- Understanding participates **as input**: understanding events can *trigger* re-evaluation (ADR-0132) and understanding artefacts are re-evaluation inputs — but outcomes about understanding route to "Understanding Review", never modify engrams directly.
- In Lattice 1.0, re-evaluation is deferred to F:15 (`re_evaluation_executed: false`; the record classes are declared but never materialised) — a real-scope distinction from the Chorais estate where M-7 was achieved, not a contradiction.

**Deferred:** VR-1..VR-7 validation recommendations accepted as Not Realised and forwarded as FCQR-9-01..04 (digest-depth assurance, monotonic reconstruction hardening, historical documentation, replay digest); all thirteen standing pauses remained UNLIFTED through Tranche-9.

## 9. What is a Derived Assertion?

The corpus uses the term in **four senses**, only one ratified:

1. **Promotion-pipeline sense (ratified)** — ADR-0118 D-9: where relationship-state evolution justifies a new Assertion, it is created *"as a Lattice artefact — an Assertion like any other, never a special class"*, entering through the Assertion's **Derived From** field (ADR-0116 D3), which records the lineage (Assertions, Relationships, Engrams) it arose from. Relative to a primary assertion it differs **only in recorded lineage**.
2. Synaptic-model derived knowledge (synaptic-model §8 — shared understanding).
3. **Storage-tier sense**: derived assertions are optional, **regenerable Tier-3** material (`operational-model.md` F:12.3; ADR-0136 envelope; CAND-0144 D-2) — contrasting with Tier-1 authoritative knowledge that must persist.
4. **Understanding-output sense (doctrine-defined, unrealised)**: UD-2 (`AUTHORITY-ECOS-F-14-4-DECISION-01.md` §4) lists Derived Assertions as an Understanding output — but *"no dedicated record class in Register Revision 14"* exists; they are carried structurally as Understanding Results/Candidates, never materialised (`F14-D4-D11` §2; `F14-RC-D2` row 20). Also an **open engram-field finding**: Derived Assertions, Lenses and Evidence References are absent from FA-ENGRAM fields (`F14-RC-D4` §3 — requires Authority disposition).

For **provenance/derivation semantics specific to understanding-output Derived Assertions** (whether Derived From applies, how derivation is recorded): **no knowledge found in corpus** — the capability is deferred to F:15 (AD-14-UL-3).

## 10. What does confidence represent and influence?

**Definition (ratified)** — ADR-0117 Determination 7: *"Canonical Confidence is the Assertion's own confidence in its statement. It records strength of belief in the statement as made."*

- Three-way separation: **Fact Status = where the ecosystem stands** (acceptance); **Confidence = how strongly the statement is believed**; **Trust = what governance permits**. *"Both may influence one another; neither determines the other."*
- Confidence taxonomy: Canonical (Assertion semantics, Lattice-owned); Perspective Confidence (derived evaluation, CAND-0122); Relationship Confidence (a Synaptic property, evolved by evidence accumulation — synaptic-model §6, worked example 0.4 → 0.7 → 0.95); Understanding Confidence (candidates only); Governance Confidence (CAND-0126).
- **What it influences (all read-only, never lifecycle-acting)**: (a) **ranking** — one of the nine ratified ranking surfaces, ordering never filtering (ADR-0128 D2/D4); (b) **challenge/escalation thresholds** — *"challenge thresholds scale with confidence, evidence volume, authority strength and acceptance status"* (ADR-0117 D4); (c) **re-evaluation** — Confidence Review is an Assertion/Relationship re-evaluation mode (IA-09 §6); (d) **federated import weighting** — *"weighing, never obeying"* (ADR-0134 D4); (e) governance policy inputs (thresholds/postures, ADR-0124 D1). Non-mutation is invariant: Understanding may not modify Confidence or Trust (IA-05 §6.5, AC9).
- **Gap**: the corpus defines what Canonical Confidence *is* and *owns* but records **no production mechanism, representation or update policy** beyond "attribution of confidence semantics to CAND-0118 is confirmed" — for that mechanism, no further knowledge found in corpus. Signal-driven confidence influence is graded "partially answered" in ED-31 §6.2.

## 11. What does trust represent and influence?

**Trust is a governance posture between principals — never a property of knowledge.** *"Lattice owns Knowledge… Governance owns Trust"* (`shared-understanding/governance-model.md` §2). Three ratified doctrines at three scopes, consistent but distinct:

- **Federation trust** (ADR-0134 D1): *"the governed, per-fabric posture toward another fabric's reliability in governed cooperation, held as a record, evaluated at use, and expressed only as capability extension."* Per-fabric, **directed, not symmetric, not transitive** ("A trusts bridge, bridge trusts B ⇒ NOT A trusts B" — also ADR-0135 D5). Five ordinal levels (None/Limited/Moderate/Strong/Equivalent) — *"not numeric scores and carry no arithmetic"*. Seven load-bearing negations: **not authority, not governance, not visibility, not acceptance, not a ranking input** (the no-tenth-surface rule), not transferable, not derivable from observation alone. Evaluated at use, never cached, fail-closed; changes only through governed events — **no silent drift, no elapsed-time decay, no observation-derived adjustment** (D8).
- **Registry trust** (ADR-0157 D-1): a **local, use-context evaluation posture** — Layer A (may this authority claim be accepted?) and Layer B (may this capability be used?). *"Conditions, not records"*; evaluated never propagated; *"provenance federates; trust remains local"* (D-7). The ADR-0134 taxonomy is explicitly **NOT adopted at registry scope** (D-6).
- **Plugin-architecture trust** (ADR-0105): trust participates in decisions but *"Trust does not own resolution"* (§7.4); observation is not trust; trust revocation can make previously valid executions non-replayable (§6A.3).

**Influences**: admission of authority claims (Layer A — realised in `lattice/internal/authoritytrust/gate.go`, stateless, additive-and-tightening, fail-closed FF-3/FF-9), capability use (Layer B), federation participation (exchange admission, response detail, mode permission). **Prohibited from**: visibility widening, resolution/ranking ordering, acceptance state, authority. Lattice's contracts even enforce **zero trust storage** on understanding records (INV-8-26/27, `lattice/contracts/families/f-ecos-understanding.yaml`).

**Deferred**: Trust Federation / Trust Brokerage / Cross-Mesh Authority (F7-FC1/F7-FC4 — deferred because the model assumes one logical mesh); trust-evolution *policy content* (which evidence moves which level) is governance policy (F7-OQ3 territory, deferred to the GOV programme); F11-OQ2 provenance-exchange boundaries remain open and jointly owned; registry-scope posture gradation reserved for a future authority act (ADR-0157 D-6); stimulus-driven trust explicitly must remain evaluative unless authority acts otherwise (ED-31 §6.2).

## 12. What produces different discovery outcomes?

For the same query string, divergence arises at four ordered points — and none of them changes knowledge:

1. **Pre-discovery narrowing (fail-closed)**: Governance Filter → Collection Filter → Execution → Candidate Set → Understanding Input, with monotonic narrowing — *"each pipeline stage may only narrow the candidate space"* (ADR-0126 D4). Visibility is requester-relative; denial is final within the request.
2. **Execution shaping**: perspective preferences act as **filters, never interpretation** (ADR-0126 D1, D10; ADR-0127 D1); accumulated **context/activation state makes execution path-sensitive** — *"Spain → Madrid is not Madrid alone"* (ADR-0127 D1); decay modes and activation windows change which context participates (D5).
3. **Ordering**: per-request **ranking strategies** reorder the identical candidate set — *"ranking position is an ordering fact about a result, not a property of the ranked artefacts"* (ADR-0126 D7; nine ranking types, ADR-0128).
4. **Reach**: dynamic node participation changes the partitions serving discovery (ADR-0129 D1); cross-lattice results exist only through explicit, revocable **Exchange Relationships** — *"connectivity never implies an exchange relationship"* (ADR-0130 D1).

Tranche-6 delivered this as runtime behaviour (seven-stage pipeline, fail-closed denials, deterministic canonical ordering — `Tranche-6-Discovery-Query/TRANCHE_CLOSE_SUMMARY.md`). Deep divergence of *meaning* is deliberately deferred downstream to Understanding, via the Perspective/Lens machinery. The corpus is consistent: discovery finds / Understanding interprets / Persona communicates (ADR-0126 D1).

**Deferred (with dispositions)**: F9-OQ1 shared goal framework (deferred, no successor may assume convergence); F9-FC2 recommendation engines (deferred to future demand); F9-FC6 discovery provider architecture (deferred, unresolved); F9-FC7 personas/scenas interaction and F9-FC8 persistent cognitive workspaces (deferred, unresolved). F9-FC3/F9-FC4/F9-FC5 were deferred then since ratified by ADR-0130/0129/0131.

## 13. The visibility model — purpose, impact, and other candidates

**Purpose** (ADR-0133 D1): *"the governed determination of what may be seen"* — decomposed into classification, evaluation (at access time, under the requester's governance context, **never cached past the event**), and authority. It is explicitly **not** trust, not acceptance, not a permission mechanism — role/permission definitions were routed to the GOV programme (F7-OQ3).

**Impact — the governed access list** (ADR-0133 D3): discovery (the Governance Filter precedes execution), delivery/consumption, exchange (XB-1…XB-6, imported artefacts become locally governed), distribution (every node enforces), and direct access — *"no unratified sixth path"*. Propagation is **monotonically narrowing**; union within one authority, intersection across authorities (D4). Resolution outcomes include fail-closed `AccessDenied` (IA-03).

**Other record classes requiring visibility** — the corpus *did* sweep derived artefacts explicitly (ADR-0133 D5): Collections, Context Snapshots (four classes: Private/Shared/Collection/**Mesh reserved-inactive**), Materialised Discovery, Analytics/observation records (*"no observational exemption"*), Exchange Records, Re-Evaluation/Contradiction records, Notification records, the Filter Trail provenance class, knowledge-health metrics. **What it did not sweep with a dedicated class vocabulary**: the primary content layer — Assertions, Relationships and Engrams carry visibility only through the general per-artefact governance instrument (governance-model §6; Engrams are governable in their own right per ADR-0122 D1). **Understanding Results/Candidates/Signals**: Understanding Events are execution artefacts (IA-05 §2.3), so no visibility classification applies — **no knowledge found in corpus** of visibility treatment for Understanding Result content itself. Provenance in general is only partially covered (Filter Trail); exchange-level provenance visibility is the open F11-OQ2.

**Deferred**: Mesh Visibility Class reserved/inactive (ADR-0127 D6; activation requires explicit amendment); F11-OQ2 provenance boundaries (open, jointly owned); telemetry/signals visibility (ED-31, open); cross-mesh governance visibility (declined by ADR-0141 D-9 — no standalone record class exists; F7-FC1/FC4 deferred pending fabric identity doctrine); "Visibility Domains / Addressable Knowledge Spaces" recorded as open subjects in ADR-0145 §4.

## 14. Identity model for Understanding and Knowledge Artefacts

Four identity planes, cleanly separated:

1. **Actor/service/node/lattice identity** (PSU-004, advisory): identity categories Human Actor/Service/Node/Lattice; attribution fields Created/Modified By/At; **no anonymous mutation**; identity retirement never invalidates historical attribution. Authentication ≠ trust.
2. **Record identity**: {ContractType, RecordId}, location-independent (PSU-004); per-class global Id fields — Assertions *"global identity; independent addressability within the fabric"* (ADR-0116 D3), Relationships likewise (ADR-0118 D1).
3. **Registry identity** (ADR-0151): the only identity scheme with a **full ratified grammar** — `{namespace, name, version}`, canonical form `namespace/name@version`, eight properties (globally unique, immutable, location-independent, locally generatable…), **version-is-identity**, and **identity does not cross federation boundaries** (D-7). This is what Engram version-recording obligations consume.
4. **Execution/content identity** (ADR-0100): ten categories including Provenance (`canonical_hash`), Execution (`execution_id = uuid5(scena_id|effective_ir_hash)`, deliberately not wall-clock), Lineage (`lineage_digest`). Content addressing exists but is confined to these categories — not a general scheme for knowledge artefacts. ADR-0111 adds dual carriage (`request_id`/`correlation_id`) into memory.

**For Understanding specifically**: the *process/event* is an execution artefact (IA-05 §2.3 ratifies the classification and stops there) and inherits execution identity families; the **persistent identity-bearing record is the Engram** (ADR-0122 D5: unique identifier + human-readable name, own version evolving independently of source knowledge, exactly-one-Perspective attribution, Lens Chain + versions recorded). **Gaps — stated plainly**: no ratified engram identifier *grammar* (contrast ADR-0151); no ratified identity or versioning scheme for Understanding Results/Candidates/Signals as records; the ADR-0116 structure table contains no assertion *version* field — **no knowledge found in corpus** of a ratified assertion-versioning scheme; composite-perspective attribution (F5-OQ1) routed to CAND-0124 with no composite-identity semantics ratified.

## 15. Roles and permissions

The corpus ratifies **two layers and deliberately leaves a third unratified**:

- **Closed role vocabulary — six roles**: Knowledge Curator, Reviewer, Approver, Collection Owner, Governance Officer, Administrator (`governance-model.md` §5; ratified verbatim in ADR-0124 D2; consumed verbatim by ADR-0141 D-4 — "no add, remove or merge"). Principle: *"role provides authority, identity provides attribution"* — never fused (no person objects, AR-3).
- **Permission structure (record forms, ratified)** — ADR-0141 D-2 (GF-B): **six authority classes** (Acceptance, Review, Approval, Escalation, Replay, Evolution) exercised through **four governing instruments** (Visibility, Promotion, Challenge, Delegation) across a four-zone authority topology (Lattice Knowledge / Synaptic Meaning / Understanding Understanding / RegistryHub Definitions). A permission = authority class + instrument + scope + policy conditions; *"no permission exists outside the four ratified instruments."* Delegation Records are revocable and never exceed the delegating role's permissions. The act model (Review/Decide/Approve/Delegate/Escalate/Challenge/Amend Policy) and a four-tier audit taxonomy (No/Basic/Governed/Regulated — ADR-0133 D8) complete the form.
- **Unratified layer — the content**: which identity holds which role, actual bindings, actual delegation grants are **estate policy, not architecture** (ADR-0141 D-9, F7-OQ3 resolution). A concrete permission matrix, role hierarchies, or operator/observer permission-bearing roles: **no knowledge found in corpus** — they are reserved extension points (estate-policy bindings, or new roles requiring ADR-0124/0141 amendment). "Author" is not a role; authorship is expressed as the **proposal discipline** — Understanding, Lattice and Synaptic may propose; Governance decides (ADR-0124 D3).

**Why deferred**: the corpus could ratify authority-as-role-based but refused to ratify a permission vocabulary ahead of its consuming doctrine (F7-OQ3, deferred by ADR-0124 D2 to the GOV programme, resolved at implementation-form grade by ADR-0141). Governance Provider models (F7-FC3), cross-mesh governance (F7-FC1/FC4) and governance-of-personas (F7-FC6) remain deferred pending platform architecture and fabric identity doctrine.

## 16. Maturity of the shared understanding around Signals and the stimulus engine

**Verdict: stratified — three overlapping terminologies at three different maturity levels**, and that stratification is itself the headline finding:

| Concept | Lineage | Maturity |
|---|---|---|
| **IA-06 Stimulus Events / Stimulus Surface** (immutable observation telemetry: usage, interpretation, lifecycle, review, evolution-reserved) | IA-06 contract (candidate grade) → ratified into shared understanding via knowledge-foundations Addendum C (C-R2) and knowledge-ontology C-R3 ("Stimulus owns what happened. Stimulus does not own why it matters") | **Contracted, unimplemented** — full contract with 23 ACs, but no StimulusEvent implementation exists anywhere in `lattice/`; its own OQs (event family schemas, source registration, persistence) are implementation-defined; delivery is advisory/loss-tolerant |
| **Re-evaluation trigger stimuli** (ST-9-1..7 admitted trigger signals) | Tranche-9 spec → realisation → independent validation | **Implemented and validated** — real code in `lattice/internal/lifecycle/stimulus.go`, zero-blocker validation, M-7 ACHIEVED. But this is a **different concept** — trigger signals, never observations of knowledge usage |
| **Understanding Signals** (IA-05 §11 / ACA-09 output layer) | ACA-09 doctrine → Tranche-8 carriage | **Carriage only** — opaque descriptive fields (`internal/understanding/admission.go`); the SIG-01 interview (`lattice/design-concerns/candidates/sig-01/gap-register.md`) records **16 open gaps, closure "No", no runtime delivery specification** |
| **Reinforcement, memory telemetry, stimulus persistence, cross-system consolidation** | ED-31 / ED-32 | **Conceptual-only** — registered, constrained, deliberately unanswered |

The deepest recorded finding (ED-31 §7) still holds: **no artefact owns "signal/stimulus" as a unified concept** — IA-06 gave the Lattice observation layer a home without unifying it with the trigger-stimulus lineage, the Understanding-Signals lineage, or reinforcement/memory-telemetry. ED-31 was registered 2026-11-16 following PSU-008 evidence analysis precisely because signals existed *"only as scattered, grade-local inputs"* with no emission model, persistence posture or unified consumer. ED-32 (2026-11-18) defers cross-system event convergence until implementation experience exists for both IA-06 and the Chorais execution/event model.

## 17. How should Chorais integrate with Lattice?

The corpus supports **one dominant, internally consistent shape**:

1. **Two independently governed estates across an authority boundary.** *"The Lattice ↔ Chorais boundary is an authority boundary (DT-1), and the two estates are independently governed"* (ADR-0148 XE-1). Lattice is *"a peer fabric within the Chorais ecosystem… not a subsystem"* (distributed-fabric-model F:10.1; ratified in ADR-0142 D-1) — consumed by Chorais through agreed fabric contracts with graceful degradation: knowledge unavailability yields **suspension of dependent assemblies and restartable execution, never silent semantic weakening** (F:10 §11; ADR-0142 R-8). Lattice confirms this at implementation level: *"Lattice shares no build, module or deployment surface with Chorais or Chord"* (`lattice/README.md`).
2. **Exchange, not fusion.** Crossing goes through ratified instruments: XB-1…XB-6 boundary discipline (ADR-0130, consumed unchanged by ADR-0135 D-6 and ADR-0148 FE-1), the **Bridge Lattice pattern** for cross-organisational sharing (ADR-0135 — preferred, not mandated; Lattice has already realised the FB-BRIDGE/FD-EXCHANGE contract classes, `lattice/docs/contracts/generated/crosswalk.md`), and the CB-4 instrument set at the registry plane. Verdicts are provenance, weighed not obeyed; authority, acceptance, trust postures and canonical definitions **never cross** (ADR-0135 D8; ADR-0148 N-1…N-7).
3. **Registry integration is structural, never authoritative.** Lattice consumes and extends the RegistryHub *pattern* (IA-03 §4.5 — "RegistryHub shall become an ecosystem capability"), but ratified doctrine fences the hub component out of federation topology (ADR-0147 REG-5) and permits only family *declared structure* to cross (ADR-0159 D-1 — structural only). **No super-registry, no merged registry plane, no unified vocabulary** (ADR-0148 XE-4).
4. **Event systems stay independent** until ED-32's evidence trigger is met — IA-06 §12.2 explicitly places platform-wide event convergence outside its scope.

**What must be decided first** (all recorded as deliberately unowned): the **F:13 realisation estate** — transports, envelopes and the Chorais-side consumption surface for Lattice's realised contract classes (ADR-0148 XE-4 routes realisation to F:13; **no knowledge found in corpus** of a Chorais-side realisation counterpart); **F10-OQ1 RegistryHub ownership**, confirmed external to Lattice scope (ADR-0150 DM-1/U-4) and requiring a Chorais-side authority act; **F11-OQ2 provenance exchange boundaries** (open, jointly owned — any bridge-based integration inherits this); and the fact that **no standing body can authorise a joint integration regime today** — every instrument needs its Declaring Authority Domain recorded separately on each side (ADR-0148 XE-1/AD-12-5-R1). Lattice 1.0 itself is explicitly *"NOT a realised federation"* (ADR-0150 LD-2.3), and Tranche A standing pauses exclude Federation/Mesh until the assertion persistence path is proven.

---

### Overall appraisal

The corpus is remarkably coherent for its size: the why/how/what trichotomy (Perspective → Lens → Engram), the propose/decide asymmetry (Understanding → Governance), the two-plane evolution doctrine (assertions mutate only by succession; engrams mature only by evidence-derived candidates), and the confidence/trust/visibility tri-separation are all ratified, mutually consistent, and — where implemented — faithfully realised in Lattice (fail-closed gates, zero-trust-storage, UPS-9 immutability). The honest weak points are exactly where the corpus itself placed markers: the stimulus/signal unification (ED-31), event-model convergence (ED-32), understanding-event and engram-production materialisation (F:15), derived-assertion record identity, and all realisation-grade integration mechanics (F:13). Nothing above invents beyond those markers; every "deferred" entry names its registration record and the recorded reason.

If useful, I can drill into any single area against the underlying ADR text (e.g. verify the visibility treatment per owning ADR, or trace F:15's ten deferred capability domains in full), or turn this into a written appraisal document in the repo.

----

Additional explanation from Me:

Ok so a further idea of describing Perepectives and Lenses is the below, consider whether this aligns to your interpretation:

"Perspective as the Primary Discriminator establishing the foundational coordinate systemor vantage poiint of the observer = "We are looking at X from this point P", we define lenses as being wavelength filters, just as in glasses, different coloured lenses promote or demote specific wavelengths, lenses defines what the system sees as important and what is unimportant. Perspective creates the initial subjective position, lenses define the relevance and value within the subjectivity, "

Response from Zed:

Mostly yes — the metaphor lands on the corpus's strongest ratified commitments — but it assigns one load-bearing property to the wrong concept, and it needs two guardrails. Here's the alignment check against the recorded model:

## Where it aligns well

**"We are looking at X from this point P" — Perspective as vantage point.** This matches F:4.1 ("a conceptual viewpoint through which Information and Knowledge are interpreted") and the ratified formula **Perspective = why** (ADR-0121 D1). It also matches the deliberate abstraction: the perspective never executes, never generates engrams — it *positions*. And the downstream consequence is right too: the resulting Engram belongs to exactly one Perspective (F4-F18), so the engram is literally a memory of "X as seen from P."

**Lenses as wavelength filters promoting/demoting wavelengths.** This is an excellent fit for the most carefully hedged determination in the corpus. ADR-0121 D3.1: thresholds are *selection* criteria; D6.3 (Knowledge Preservation Principle): interpretation *"may Prioritise, Weight, Rank, Suppress, Hide, Promote or Deprioritise knowledge. It may never remove, invalidate, demote or destroy knowledge."* That is precisely an optical filter: it modulates **salience**, never the **signal**. The knowledge beneath the lenses is untouched; only its prominence changes. The metaphor is arguably better than the corpus's own language for conveying that invariant.

**"Lenses define the relevance and value within the subjectivity."** Aligns with Lens = how, and with the composition model: the Perspective Definition assembles the ordered Lens Chain, so lens behaviour genuinely operates *inside* the stance the perspective establishes (ADR-0121 D1.2/D1.6 — assembly, not inheritance). The many-to-many reuse rule (D1.3) even extends the metaphor naturally: the same coloured filter can be worn from different vantage points without coupling.

## Where it diverges

**1. Significance belongs to the Perspective, not the Lens.** This is the one real misattribution. The corpus is explicit: *"A Perspective defines what is important, relevant or significant"* (knowledge-ontology §5) and *"A Lens defines behaviour. A Lens does not define purpose"* (perspective-model F:4.17). Your formulation gives "what the system sees as important and what is unimportant" to the lens. The recorded split is:

- **Perspective**: decides *what matters* from vantage P (significance, intent).
- **Lens**: operationalises *how much, and how* — weights, thresholds, vocabulary bindings, suppressions that enact that significance.

Suggested correction: lenses don't define importance; they **enact the importance the perspective declares**. In optics terms: the vantage point determines which wavelengths matter; the filters determine how strongly each is passed.

**2. "Subjective position" needs a determinism guardrail.** The corpus is at pains to make this *not* arbitrary subjectivity: perspectives and lenses are governed, versioned registry artefacts; lens version + perspective version are recorded in the resulting Engram for **historical reproducibility** (F:4.15, ADR-0121 D7); understanding events carry determinism profiles. "Subjective" is fine if it means *viewpoint-relative* — different perspectives legitimately produce different engrams from the same knowledge (F:4.17 Engram Perspective Boundary) — but it must not suggest non-reproducibility. The position is subjective *per vantage*, deterministic *given the versions*.

**3. "Primary discriminator" — safe for Understanding, dangerous for Discovery.** At the Understanding layer, yes: the perspective is the discriminator that makes the same knowledge yield different understandings. But the corpus explicitly fences this out of Discovery: *"Perspective inputs are filters and provenance, never interpretation; Perspective ≠ Discovery"* (ADR-0126 D10; "Discovery finds / Understanding interprets" D1). If the discriminator language migrates into the discovery model, it contradicts a ratified boundary. Keep it scoped to interpretation.

**4. The optical metaphor under-describes lens capability.** A lens is more than a passive filter: it carries Goals, **Vocabulary (by reference only)**, Relationship Preferences, composition rules and **conflict rules** (F:4.2, F:4.6, F:4.10) — and stacking filters has explicit conflict semantics (Override / Merge / Preserve / Abort / Escalate / Least Privilege, ratified as governance-configurable in D9.3). Two stacked coloured filters don't negotiate; a lens chain does. Worth noting if the metaphor is used pedagogically.

## A reconciled formulation

> **The Perspective establishes the vantage point and what matters from it** — the coordinate system of interpretation ("X, seen from P"). **The Lens Chain is the set of wavelength filters that determine how strongly each aspect of the signal is promoted, demoted or suppressed within that vantage** — modulating salience, never altering the signal itself. The result is viewpoint-relative but version-deterministic: the same knowledge viewed from P with the same filter versions always yields the same memory, and every memory remembers which vantage and which filters produced it.

That last clause encodes the three corpus invariants the original metaphor misses: one-perspective engram attribution (F4-F18), filter-versions-recorded reproducibility (D7), and the never-modify-salience-only rule (D3.1/D6.3).


Further refinement from me:

Re 1) Signficance does belong to the Perspective - however the application of weights and thresholds through Lenses determine "for this particular understanding action", the relative importance, essentially Lenses act as modifiers rather than authority allowing a degree of variance based on the filtering concept.
2) Subjective position is purely from an expklantory concpet of the viewpoint position. Given this analogy:
- A box is on a table, from the left hand side there is a spotlight shining towards the box, there are two marked on the floor, one on the left and one on the right.
If two people are viewing a box from two different sides, and I ask if the box is in shade, then the answer will be Yes from one viewpoint and No from the other. Yet these are mutually exclusive facts that are based on the viewpoint of the observer

3) Primary discriminator: Assertions may have canonical confidence, a perspective may amend this confidence based on the perspective. In this way, if a perspective is applied to an assertion or engram, this can alter it's importance to that perspective - Primary discriminator works on the idea, that the perpective is the first thing that will alter the appraisal of an assertion. Perepective do not interpret or rewrite they do provide confidence allowing understanding to use that to rank which assertions are important based upon the perpective.


Response from Zed:

All three refinements move the framing closer to the corpus, and the third one lands on a ratified data-model field I should make explicit. Assessment per point:
1) Lenses as modifiers, not authority — aligned, with one precision
“Modifiers rather than authority” is exactly the ratified posture: ADR-0121 D3.1 (thresholds are selection criteria that “never modify, assign or demote Fact Status, any confidence class, or Relationship Acceptance State”) and D6.3 (promote/deprioritise, never destroy). Per-understanding-action variance also matches: the lens chain is bound per event, and lens version + perspective version are recorded in the resulting Engram, so the variance is reproducible rather than arbitrary (F:4.15, D7).
The precision: lenses apply weights and thresholds as selection criteria against existing confidence/status values — they don’t emit weights into the knowledge. The modifier acts on salience within the action; the values it selects against stay owned by their owning disciplines (Canonical Confidence by Lattice, Relationship Confidence by Synaptic). So: modifiers, not authorities, and not authors either.
2) The spotlight analogy — strong, and it maps to the corpus almost field-for-field
Two marked positions on the floor = perspectives as registered, named, versioned vantage points — not free-floating viewpoints. That’s F:4.17 and ADR-0121 D2.
“In shade from P1” / “not in shade from P2” = “the same information may produce different outcomes when viewed through different perspectives” (knowledge-ontology §5), and different perspectives legitimately produce different engrams from the same knowledge (F:4.17 Engram Perspective Boundary).
“Mutually exclusive facts based on viewpoint” = divergence between engrams sharing source knowledge is “a natural and expected characteristic of the fabric… and never requires modification of the underlying Assertions” (ADR-0122 D-2). The underlying assertions (box on table, light position, observer positions) are shared; the shade verdicts are understanding-plane outputs.
One sharpening the corpus forces: the analogy holds cleanly at the understanding/engram plane. If “the box is in shade” were recorded as two canonical assertions stated absolutely, the corpus machinery would treat them as a contradiction (typed contradicts relationship, ADR-0118 D-6; re-evaluation outcomes, ADR-0132) rather than viewpoint variance. The way to keep the analogy contradiction-free in corpus terms is exactly what you did implicitly: make the vantage part of the statement — “in shade from P1” — i.e. perspective-qualified. The marks on the floor aren’t noise in the observation; they’re part of the claim’s identity.
3) Primary discriminator — aligned, and grounded in a field I should have named earlier
Your restatement is more accurate than the original, and the corpus supports it more concretely than my previous answer showed: the ratified Assertion structure (ADR-0116 D3) includes Perspective Confidence Profiles as a first-class field alongside Canonical Confidence. So “a perspective may amend this confidence” is not just permitted — it has a named home on the record. The taxonomy (ADR-0117 D7) grades it: Perspective Confidence is a derived evaluation of the same Assertion, it “does not create new Assertions” and “represents alternative evaluation” (knowledge-foundations F:2.5, F:2.13A).
Two precision points to keep the term safe:
“Amend” means “hold an additional evaluation”, never “overwrite”. Canonical Confidence is untouched; the perspective’s appraisal lives alongside it. That preserves “perspectives do not interpret or rewrite” — the perspective appraises, the lens chain interprets, neither rewrites.
The pipeline ordering is what makes “primary” true. The ratified topology is Perspective (intent) → Lens Chain (behaviour) → Understanding → Engram (F:4.17). The perspective is first in the appraisal order: it establishes stance and perspective confidence, then lenses weight/filter within that stance, then understanding acts on the ranked result. And the same holds one plane earlier — in Discovery, perspective preferences enter as “filters and provenance, never interpretation” (ADR-0126 D10) — so “first thing to alter appraisal” is consistent across both planes, as long as discriminator-language stays attached to appraisal/ranking and doesn’t drift into “discovery interprets”.
Revised combined formulation
The Perspective is the primary discriminator: the registered vantage point that first appraises the knowledge — establishing stance and holding a perspective-relative confidence evaluation alongside (never replacing) canonical confidence. Lenses are modifiers, not authorities: per-understanding-action weights, filters and thresholds that determine relative importance within that vantage — selecting against the appraised values, never assigning or rewriting them. Understanding then acts on the ranked result. Divergent verdicts from different vantage points (“in shade from P1”, “not in shade from P2”) are expected characteristics of the fabric, not faults: the vantage is part of the claim, the underlying assertions are untouched, and the lens versions that produced each verdict are remembered with it.
That formulation is, as far as I can trace, consistent with every ratified determination we’ve touched: ADR-0116 D3, ADR-0117 D7, ADR-0121 D1/D3/D6/D7, ADR-0122 D-2, ADR-0126 D1/D10, knowledge-ontology §5, and perspective-model F:4.1/4.2/4.17. The only vocabulary caution: “primary discriminator” and the optics analogy are your explanatory layer, not corpus terms — worth labelling as such if this goes into any document that will be read as ratified shared understanding.


Question:

Lets dive in a bit more into lenses regarding goals etc. how do these figure into the understanding process? For instnce ADR-0121 talks about the lens and perspective model


Having now read ADR-0121’s determinations directly and the F:4.7/F:4.11/F:4.12 sections of the perspective model, here’s the grounded dive. One important provenance note up front: the lens data model is ratified at responsibility grade (ADR-0121 D2.5), but the execution semantics (F:4.7) remain Candidate Findings — the configuration fields are firm; the runtime mechanics are shared-understanding grade, not yet determination grade.
Where the lens sits in the understanding process
The conceptual model (shared-understanding/understanding-model.md §F:6.1) is:
Knowledge  +  Perspective  +  Lens Chain  +  Reasoning Goal  →  Understanding  →  Engram
And F:4.7 gives the per-lens view:
Knowledge Structures → Lens → Understanding → Engram
The key structural insight is in F:4.7 Intermediate Execution State: a lens may adjust Importance Scores, Fact Acceptance Thresholds, Relationship Visibility, Relationship Classification Preferences and Vocabulary Selection “before the next Lens executes” — therefore “Understanding should be considered an accumulation process rather than a single transformation.” The lens chain is a pipeline of salience-modulation stages over a shared understanding state, not a single filter.
The configuration fields, and what each does to the process
From F:4.2 and the F:4.12 Lens Data Model (adopted at responsibility grade by ADR-0121 D2.5):
Field
Corpus semantics
Role in the understanding process
Goals
“Describes intended outcomes” — e.g. “Identify Family Relationships”, “Identify Governance Risk” (F:4.12)
Declares what this lens is for. In composition, Goals can be marked Protected (F:4.6) — downstream lenses may not override them. See caveat below.
Filters
“Defines significance weighting. Filters do not remove knowledge. Filters influence: Importance, Visibility, Priority, Selection” (F:4.12)
The salience-modulation engine. This is the “wavelength” mechanism: it adjusts the shared understanding state’s importance scores and priorities without touching knowledge.
Vocabulary
“Preferred terminology” — but references to registry values, never definitions (D4.1). A lens “can never create, rename, redefine or approve a vocabulary entry” (D4.3)
Determines which terms the interpretation attends to and prioritises; aliases resolve canonically. Shapes the language of the emerging engram without shaping the types.
Relationship Preferences / Weighting
“Which relationship types a lens prioritises, weights, demotes or filters during interpretation” — always expressed over a referenced ADR-0119 registry entry (D3.1–3.2)
Biases which connections matter for this interpretation (e.g. a Family lens weights family relationships up, demotes dependency). Adds no type semantics.
Fact Thresholds
“Controls acceptable Fact Status” (e.g. Accepted+) — “selection criteria — which Assertions an interpretation attends to. Neither ever modifies, assigns or demotes Fact Status” (D3.1)
The admission gate for the understanding action: below-threshold assertions are not attended to, not invalidated.
Confidence Thresholds
“Controls uncertainty tolerance” (F:4.12), same select-never-modify discipline (D3.1)
Sets how much epistemic slack this interpretation will act on.
Composition Rules / Conflict Rules
Participation modes (Additive / Override / Merge / Protected — F:4.6); conflict classes and resolution modes (F:4.10)
Governs how the lens behaves when chained — see below.
Plus lineage, scope, governance rules, status, metadata — the registry-artefact envelope (F:4.12).
How the fields behave in a chain
Serial flow — the composition order “is part of the deterministic definition” (D1.2, F:4.4): each lens mutates the shared understanding state (importance scores, thresholds, vocabulary selection) and hands it to the next; “execution order is significant” (F:4.11).
Parallel flow — “parallel paths allow different significance models to be applied simultaneously”; subsets are unioned before a downstream lens or engram generation (F:4.11).
Federated / Engram Rehydration / Hybrid — independent engram production; and notably, existing engrams are valid lens inputs (F:4.11: a lens may operate over Engrams) — understanding can rehydrate and re-filter prior understanding, which is how a lens chain can work over accumulated memory rather than just raw knowledge.
Conflict handling — when stacked lenses disagree, F:4.10 defines conflict categories (Vocabulary, Significance, Threshold, Relationship Preference, Governance) and resolution modes including Override, Merge, Preserve, Abort, Escalate, and Least Privilege. ADR-0121 D6 ratifies this model and routes execution-level conflicts to the Understanding Model and governance-directed policy to the Governance Stewardship Model (D6.5).
What a lens actually emits
F:4.7 Lens Outputs — a lens “does not typically create Assertions directly”; it contributes:
Significance, Prioritisation, Vocabulary Selection,
Relationship Preferences, Confidence Interpretation, Fact Interpretation
…“which influence Engram generation.” Understanding-model §6 concurs — Lens Chains contribute Filtering, Weighting, Vocabulary, Classification, Significance.
The invariants that bind all of it
No lens or perspective state “ever acquires Fact Status, Canonical Confidence or any ADR-0117 epistemic property” (D1.1).
Filters influence salience; they “never remove, invalidate, demote or destroy knowledge” (D6.3).
Preference state never appears as a field on Assertions, Relationships or Engrams — the engram records only which lens versions ran (D3.3, D7).
Understanding Governance governs Allowed Lens Chains per governance scope (understanding-model.md §11), and replay consumes the Lens Chain as a pinned input (§13).
Two honest gaps
Goals are the thinnest field. The corpus gives Goals only “describes intended outcomes” (F:4.12) plus Protected status in composition. Their mechanical role — whether they gate execution, bias selection, or are purely descriptive/provenance — is not specified anywhere I can find. Note also that Goals are distinct from the Reasoning Goal, which is the event-level, mandatory, governed input (F:6.2: “An Understanding Event requires an explicit Reasoning Goal”; “the same Knowledge, Perspective and Lens Chain may produce different Understanding outcomes when different Reasoning Goals are applied”). The corpus separates them deliberately (§8: Reasoning Goal = what to achieve; Understanding Strategy = how to execute it) but never reconciles lens-Goals with Reasoning Goals. No knowledge found in corpus on that relationship.
Execution mechanics are candidate-grade. F:4.7/F:4.11 are Candidate Findings, and ADR-0121 D2.5 ratified responsibilities, explicitly leaving field-level serialisation as an implementation concern. Which is consistent with the earlier finding that lens/perspective execution is one of the ten F:15 deferred capability domains (Perspective Execution, Lens Execution — AD-14-UL-3): nothing has run yet.
So in your “wavelength filters” terms: Filters are the attenuation curve, Fact/Confidence Thresholds are the acceptance band, Vocabulary and Relationship Preferences select which frequencies the filter attends to, Goals are the filter’s stated intent (Protected but mechanically under-specified), and the chain’s composition order plus conflict modes make the stack deterministic. What the corpus has not yet done — and says so — is define how any of this executes at runtime.
