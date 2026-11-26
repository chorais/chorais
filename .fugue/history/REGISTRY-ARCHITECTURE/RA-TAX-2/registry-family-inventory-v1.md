# Registry Family Inventory — v1

```text
Artefact:    registry-family-inventory-v1.md (RA-TAX:2 work stream WS-2 deliverable)
Programme:   REGISTRY-ARCHITECTURE
Tranche:     RA-TAX:2 — Registry Taxonomy
Work stream: WS-2 — Family Model & Candidate Inventory
Status:      SUBMITTED — pending WS-2 Family Model & Candidate Inventory Submission review
Date:        2026-11-25
Inputs:      registry-family-model-v1.md (companion WS-2 deliverable — FM-1
             definition, FC-1..FC-7 criteria, FM-2 tests, FM-5 grouping test);
             Ratified RA-CORE:1 outputs (not re-derived, R-TAX-3);
             taxonomy-foundations-v1.md (ACCEPTED — AD-WS1-TAXONOMY-FOUNDATIONS-01;
             TM-1 ADOPTED); Authoritative Input Set v1 (R-TAX-4);
             ECOS-F platform-decision analyses;
             WS-2 Authority Work Stream Commission §5 candidate sources.
Scope note:  This document is the evaluated Candidate Family Inventory and
             Disposition Ledger required by commission §5–§6, implementing
             AC-T6 at work-stream level. Every evaluated candidate receives
             exactly one disposition — Accepted / Modified / Merged / Split /
             Rejected / Deferred — with rationale. No candidate is ratified:
             dispositions are submission-grade recommendations pending the
             Authority's WS-2 review.
```

## Provenance marking

| Tag | Meaning |
|---|---|
| `[RA: source]` | Restates ratified or executed authority. Binding already. |
| `[R: RD-n / AI-n / WF-n / TF-n / TM-n]` | Formalises a recovered decision or binding finding from the Authoritative Input Set, ratified Registry Core, or accepted WS-1 foundations. |
| `[F]` | New WS-2 formalisation — requires the Authority's WS-2 review acceptance. |
| `[E: source §loc]` | Evidence citation from the reviewed architecture corpus. |

---

## 1. Evaluation Method

Every candidate in §2 was evaluated through one identical procedure
`[F]` — the consistency condition of commission §11:

```text
Step 1  EVIDENCE SEARCH
        Is there an evidenced category registry for
        this candidate in the consumed corpus?
        Primary sources: hub category census
        [E: topology §RA-2], ownership-domain category
        diagrams [E: topology §RA-6], registry-family
        model diagrams [E: families §RA-01, §RA-02],
        platform positions [E: nested-lattice PSU-001
        grounding].

Step 2  QUALIFICATION
        FC-1..FC-7 (registry-family-model-v1 §3).

Step 3  LAYER TEST
        FM-2 tests T-α (holder), T-β (partition),
        T-γ (scope) — Family vs not-Family. A failure
        never implies Type (FM-2 boundary discipline).

Step 4  GROUPING TEST
        For commission §5 inventory words raised as
        levels above Families: FM-5 grouping test.

Step 5  IMPLEMENTATION-SILENCE SCREEN
        TM-1 R-5 — is the word an implementation
        construct (facade, loader, precedence layer,
        packaging mechanism)? Structural reflection is
        suspect absent architectural justification.

Step 6  DISPOSITION
        Exactly one of: Accepted / Modified / Merged /
        Split / Rejected / Deferred — with rationale
        and, where rejected on evidence-absence, an
        explicit reopen condition.
```

**Candidate sources evaluated** (commission §5 plus §5 "additional
candidates" authority): the commission's three named lists — Existing
Registry Categories (11), Lattice Categories (4), Authority Context
Inventory (11) — **plus additional candidates identified in evidence and in
the authority record**: Interpolators and Safety (hub census/diagrams),
Plugins, Tools, Authorities, Evidence, Runtime Components, Knowledge Objects
(the opening determination's §2 enumeration of what RegistryHub serves),
Filters (carried unallocated from WS-1 TF-2), and the Sense-1 structural
registries Canonical/Runtime/Federation/Provider/Capability
`[E: families §Terminology Disambiguation]`.

---

## 2. Disposition Ledger

**Totals: 38 entries — 17 Accepted · 3 Merged · 0 Modified · 0 Split ·
18 Rejected · 0 Deferred. No candidate unclassified (AC-WS2-3, AC-T6).**

### 2.1 Existing Registry Categories — Chorais estate

| # | Candidate | Source evidence | Disposition | Rationale |
|---|---|---|---|---|
| 1 | **Personas** | `[E: topology §RA-2 census; §RA-6]` | **ACCEPTED** | Evidenced category registry holding persona-class Objects. Passes FC-1..FC-7 in full. |
| 2 | **Clusters** | `[E: topology §RA-2; §RA-6]` | **ACCEPTED** | Evidenced category registry; distinct class from Personas (FC-7). |
| 3 | **Pipes** | `[E: topology §RA-2; §RA-6]` | **ACCEPTED** | Evidenced category registry. |
| 4 | **Pipe Chains** (`pipe_chains`) | `[E: topology §RA-2]` | **ACCEPTED** | Evidenced as a distinct category from Pipes — distinct record class (FC-7). That pipe chains *compose* pipes is a relationship between Objects, not a family criterion (FM-6); composition semantics route to RA-REL:3. |
| 5 | **Scenas** | `[E: topology §RA-2; families §RA-02 Scena Registry]` | **ACCEPTED** | Evidenced category registry holding execution-composition class Objects. |
| 6 | **Providers** | `[E: topology §RA-2; §RA-6; families §RA-01]` | **ACCEPTED** | Evidenced category registry (also named "Provider Registry" in Sense-1 — see #37). |
| 7 | **Capabilities** | `[E: topology §RA-2; families §Sense 1 Capability Registry]` | **ACCEPTED** | Evidenced category registry holding capability-class Objects. Distinct from *capability advertisement*, which is an Object property (OP-5 `[RA: registry-object §2.2]`) — property vs class kept separate. See #27 for the grouping-side evaluation of the same word. |
| 8 | **Memory** | `[E: topology §RA-2]` | **ACCEPTED** | Evidenced hub category. |
| 9 | **Workspace** | `[E: topology §RA-2]` | **ACCEPTED** | Evidenced hub category. The *workspace_overlay* precedence layer is resolution mechanics (S-4) — the registry is classification, the overlay is projection order (tension recorded §5.3). |
| 10 | **Governors** | `[E: topology §RA-2 — optional category]` | **ACCEPTED** | Evidenced category registry. Its "optional" census posture is implementation provisioning (C-6 optional-class), not architectural doubt — a Domain may hold a Family an implementation does not yet realise. |
| 11 | **Ingress** | `[E: topology §RA-2 — optional category]` | **ACCEPTED** | Same posture as Governors. |
| 12 | **Safety** | `[E: topology §RA-2 — core census category]` | **ACCEPTED** | Additional candidate identified in evidence (commission §5 authority). Evidenced category registry. |
| 13 | **Interpolators** | `[E: topology §RA-6 revised diagram]` | **ACCEPTED** | Additional candidate identified in evidence. Evidenced category hanging from the Chorais domain. |

### 2.2 Lattice Categories

| # | Candidate | Source evidence | Disposition | Rationale |
|---|---|---|---|---|
| 14 | **Perspectives** | `[E: families §RA-01/§RA-02; topology §RA-6]` | **ACCEPTED** | Evidenced category registry. Ownership assignment tension recorded (§5.1) — classification unaffected. |
| 15 | **Lenses** | `[E: families §RA-01/§RA-02; topology §RA-6]` | **ACCEPTED** | Evidenced category registry; same tension as #14 (§5.1). |
| 16 | **Collections** | `[E: families §RA-01/§RA-02; topology §RA-6]` | **ACCEPTED** | Evidenced category registry (Lattice estate). Collections are logical classification holders, not storage collections `[RA: registry-core C-1 clause 6]`. |
| 17 | **Contracts** | `[E: families §RA-02; nested-lattice PSU-001 — Core-owned Contract Registry]` | **ACCEPTED** | Evidenced Contract Registry; Contract-class Records are the canonical meaning-bearing Objects `[RA: registry-object O-2]`. Core-owned posture is an ownership concentration fact (S-2) — recorded (§5.2), not resolved here. |

### 2.3 Authority Context Inventory

| # | Candidate | Source evidence | Disposition | Rationale |
|---|---|---|---|---|
| 18 | **Runtime** | `[RA: TL-1; registry-object O-1]` | **REJECTED** | "Runtime" is where, not what: runtime boundaries are S-3; runtime projections are never Registry Objects (O-1). No evidenced runtime-Objects category registry (fails FC-1, FC-5). The Sense-1 "Runtime Registry" is a substrate stratum (#35). |
| 19 | **Authority / Authorities** | `[RA: registry-core §4.1; registry-object RP-3; registry-identity I-7]` | **REJECTED** | Authority is a CORE property of every Object (RP-3) and a core concept — a property axis, not a class of Objects. No evidenced Authorities category registry. The opening determination's §2 enumeration ("Authorities") is read as the Authority *concept* served by the estate, not an evidenced object class. **Reopen condition:** a Domain may declare an Authorities Family meeting FC-1..FC-7; the taxonomy does not reserve the name. |
| 20 | **Evidence** | `[RA: registry-core §4.2; registry-object RP-4]` | **REJECTED** | Evidence is a CORE property (RP-4) carried by every Object — a property model, not a classification unit. Provenance chains are Object properties, not an evidenced evidence-Objects registry. Fails FC-1/FC-5. |
| 21 | **Knowledge** | `[E: families §Sense 2; corpus review T-14]` | **REJECTED** (family and grouping) | A domain of meaning spanning multiple evidenced Families (the Lattice record classes), not a holder of one record class (fails FC-1). As a grouping, fails FM-5. |
| 22 | **Observation** | — | **REJECTED** | No evidenced observation-Objects category registry in any consumed source. Evidence-adjacent property space (RP-4). **Reopen condition:** evidence of a declared observation-class Family. |
| 23 | **Execution** | `[RA: TL-1]` | **REJECTED** | A runtime function (S-3). Execution compositions are already held by the evidenced Scenas Family (#5); "Execution" as a family would classify by runtime function — excluded allocation basis (FM-6). Fails as grouping also. |
| 24 | **Extension** | `[RA: registry-object OP-3; E: topology §RA-2 extra_registries]` | **REJECTED** | Extension appears twice in evidence as mechanism, never as class: OP-3 (declared extension *data* on Objects — a property) and `extra_registries` (an implementation extension point). Extensibility is a capability of Families, not a record class. Fails FC-1/FC-6. |
| 25 | **Cognition** | — | **REJECTED** | No evidenced cognition-Objects registry; the word is unanchored in the consumed corpus. The evidenced cognitive-adjacent classes are already held (Personas, Perspectives). **Reopen condition:** evidence of a declared Family. |
| 26 | **Governance** | `[RA: registry-core C-3, C-7, §2; R: RD-3]` | **REJECTED** | Governance is a function: its behavioural contract is C-7; governance *records* are descriptive Registers — explicitly not the Registry and never Families (C-3); governance *evaluation* is a service, never the substrate (RD-3). Fails FC-1/FC-5/FC-6 and the grouping test (FM-5). |
| 27 | **Capability** (as grouping) | `[RA: registry-object OP-5]` | **REJECTED** (grouping only) | Fails FM-5: spans Families by a property Objects carry; no evidenced partition of the Family set. **Distinct referent from #7:** the census category *Capabilities* is an ACCEPTED Family; the ACX word *Capability* as a level above Families is rejected. The two evaluations are independent (FM-5 consequence 2). |
| 28 | **Topology** | `[RA: TL-1; WF-T3]` | **REJECTED** | Settled S-3 structure — outside the taxonomy entirely (WS-1 TL-1, accepted). Fails FC-6 decisively and the grouping test. |

### 2.4 Additional Candidates — authority record and corpus

| # | Candidate | Source evidence | Disposition | Rationale |
|---|---|---|---|---|
| 29 | **Plugins** | `[E: topology §RA-2 plugin_override layer; opening determination §2]` | **REJECTED** | "Plugin" is implementation vocabulary: a packaging/installation mechanism realised as a precedence layer (`plugin_override`) and loader-discovery surface — S-4 mechanics. The class of things it gestures at (installed extension packages) is distribution, not meaning (fails FC-6; fails FC-1 as no evidenced plugin-Objects registry). Opening-act enumeration recorded as concept-served, per #19's reading. |
| 30 | **Tools** | — | **REJECTED** | No evidenced Tools category registry in the consumed corpus; tool-ness appears as capability/contract aspect of other Objects (e.g. persona tools), not a held class. Fails FC-1. **Reopen condition:** evidence of a declared Tools Family. |
| 31 | **Runtime Components** | `[RA: TL-1 S-4; opening determination §2]` | **REJECTED** | Implementation vocabulary (S-4) naming where components run — locality and realisation, never classification (fails FC-1, FC-6). Opening-act enumeration recorded as concept-served. |
| 32 | **Knowledge Objects** | `[E: families §Sense 2; corpus review T-14]` | **MERGED** | A cross-family abstraction, not a distinct class registry: the concept is realised by the evidenced Lattice record-class Families (#14–#17). Merged into those; no separate Family exists (fails FC-7 as a distinct class). |
| 33 | **Filters** | `[RA: WS-1 TF-2 — carried unallocated; AI-23]` | **REJECTED** | Carried from WS-1's explicit non-assignment. No evidenced Filters category registry in any consumed source; "filter" appears as discovery/selection mechanics — category-filterable attributes (AI-23), not a class of Objects. Fails FC-1/FC-6. **Reopen condition:** a Domain may declare a Filters Family on evidence; the taxonomy does not reserve the name. |
| 34 | **Canonical Registry** (Sense-1) | `[E: families §Sense 1; ECOS O3 canonical layer]` | **REJECTED** | A substrate stratum, not a category: the "canonical registry layer" is the persisted-record estate itself — i.e. the Registry of C-1 clause 6 — not a holder of one record class (fails FC-1; it holds *all* classes). Completes the taxonomy-side resolution of the Sense-1 half of the family dual sense (with TF-1's Sense-2 → Domain resolution: G-10). |
| 35 | **Runtime Registry** (Sense-1) | `[E: families §Sense 1]` | **REJECTED** | Substrate stratum: the runtime projection surface. Projections are never Registry Objects `[RA: O-1]`; fails FC-1/FC-5. |
| 36 | **Federation Registry** (Sense-1) | `[E: families §Sense 1; §RA-06]` | **REJECTED** | Substrate stratum: the where-state of the federation — locator discipline territory `[RA: RD-2; ADR-0143 D-4]`. The Registry is not a discovery surface `[RA: registry-core §2]`; fails FC-1/FC-6. |
| 37 | **Provider Registry** (Sense-1) | `[E: families §Sense 1]` | **MERGED** into #6 Providers | The Sense-1 structural naming and the census category denote the same evidenced registry; one Family, not two. |
| 38 | **Capability Registry** (Sense-1) | `[E: families §Sense 1]` | **MERGED** into #7 Capabilities | Same identity as #7; merged. |

---

## 3. Rationale Detail — Why the Rejections Cluster

The 18 rejections fall into five evidence-shaped clusters. The clusters
demonstrate that the same method produces consistent results (commission
§11): every rejection is a *category error* against FC-1, not an
evidentiary judgement call.

```text
CLUSTER 1 — PROPERTY WORDS (Authority/Authorities, Evidence,
            Capability-as-grouping)
            Name a property every Object carries (RP-3, RP-4,
            OP-5). A property axis cannot be a holder of one
            class — it cuts across all classes. Rejecting the
            word as a Family does not demote the concept: all
            three are ratified CORE or Optional concepts
            [RA: registry-core §4; registry-object §2].
            They live in the object model, not the taxonomy.

CLUSTER 2 — FUNCTION WORDS (Governance, Execution, Observation)
            Name functions or activities. Functions are
            services and contracts (C-7; RD-3), their records
            are Registers (C-3) — descriptive, never
            classification holders.

CLUSTER 3 — SUBSTRATE WORDS (Runtime, Canonical Registry,
            Runtime Registry, Federation Registry,
            Topology)
            Name strata of the resolution estate or of the
            architecture (S-3/S-4). WS-1 settled that these
            structures are real but not taxonomy (TL-1).

CLUSTER 4 — PACKAGING WORDS (Plugins, Extension, Runtime
            Components)
            Name distribution, installation, and composition
            mechanics — precisely the implementation
            constructs FC-6/TM-1 R-5 refuse as taxonomy names.

CLUSTER 5 — NO-EVIDENCE WORDS (Knowledge, Cognition, Tools,
            Filters)
            No evidenced category registry exists in any
            consumed source. Each rejection carries an
            explicit reopen condition: the Family set is open
            by Domain declaration (FM-1, §2 of the model), so
            evidence or a future declaration can reopen any
            of them without contradicting this ledger.
```

**Explicit statement (FM-2 discipline):** no rejected candidate is
transferred to the Type layer. Whether any Cluster vocabulary reappears at
Type layer is WS-3's determination against the WS-3 type model.

---

## 4. Grouping Assessment Summary (FQ-5)

Full analysis: registry-family-model-v1 §8 (FM-5). Summary disposition of
every word raised as a potential level **above** Families:

| Grouping candidate | Disposition |
|---|---|
| Capability | REJECTED |
| Governance | REJECTED |
| Execution | REJECTED |
| Observation | REJECTED |
| Knowledge | REJECTED |
| Topology | REJECTED |
| Sense-1 structural registries (Canonical/Runtime/Federation) | REJECTED |

**Determination: no grouping level exists or is adopted — FM-A flat posture
adopted; FM-B and FM-C rejected** (model §10). The Family set remains open
by Domain declaration.

---

## 5. Recorded Tensions (not resolved — ownership-axis matters)

These are S-2 (ownership) questions surfaced by the inventory. None affects
any classification determination above; all are recorded per AC-WS2-4.

```text
TEN-1  Perspectives / Lenses — which Domain?

       The families analysis narrative assigns
       Perspectives and Lenses to the Chorais estate
       [E: families §RA-02]; the topology revision
       places them under the Lattice domain, inside
       the Lattice A runtime boundary
       [E: topology §RA-6]. WS-1 TF-2 marked them
       "Lattice side". The sources conflict on
       ownership, not on classification.

       Disposition: classification ACCEPTED (#14, #15);
       ownership assignment is a Domain declaration —
       recorded for the owning authorities and for
       WS-4's framing of per-Domain instantiation.
       FM-1 is indifferent to which Domain owns a
       Family; FC-3 requires only that exactly one does.

TEN-2  Contracts — Core-owned concentration

       PSU-001 assigns the Contract Registry to Lattice
       Core, and nested-lattice W-6 records that
       sub-Lattices do not own contract registries by
       default [E: nested-lattice §W-6]. A single
       highly-concentrated ownership posture.

       Disposition: classification ACCEPTED (#17); the
       concentration posture is an ownership fact —
       consistent with FC-3 (one owner) — recorded, not
       restructured here.

TEN-3  Workspace — registry vs precedence layer

       "Workspace" is both an evidenced category
       registry (#9) and a precedence layer
       (workspace_overlay) in the resolution stack
       [E: topology §RA-2]. The registry is
       classification (S-1); the overlay is projection
       order (S-4). Same word, two strata — recorded so
       the vocabulary reconciliation (WS-3, T-7) does
       not conflate them.
```

---

## 6. Open Questions Carried

| Question | Status | Destination |
|---|---|---|
| Type model; whether any Cluster vocabulary belongs at Type layer | Undetermined by design (FM-2 discipline) | WS-3 |
| Allocation rules over the FM-6 basis | Basis determined; rules reserved | WS-3 / WS-4 |
| Family advertisement record class (G-8 remainder) | Taxonomy-level content fixed (FM-4); class undecided | RA-REL:3 / RA-FED:5 |
| Per-Domain instantiation — which Domains declare which Families (incl. TEN-1/TEN-2) | Ownership declarations; not taxonomy | Owning authorities / WS-4 framing |
| Vocabulary reconciliation — three implementation vocabularies vs the accepted set (T-7) | Raw material reconciled in WS-3 against #1–#17 | WS-3 |
| Compatibility semantics — taxonomy side (T-8 per A3) | Untouched in WS-2 | WS-3 / WS-4 |
| Classification stability semantics (interview §4D direction; AC-T4) | Direction fixed (FM-6 exclusions); formal semantics reserved | WS-4 |

---

## 7. Acceptance Mapping

| AC | Requirement | Satisfied by |
|---|---|---|
| AC-WS2-3 | Every candidate dispositioned, none unclassified | §2 ledger — 38/38 dispositioned; §1 one method for all |
| AC-T6 (work-stream level) | Explicit disposition with rationale per candidate | §2 — every row carries source, disposition, rationale; rejections carry reopen conditions |
| AC-WS2-2 | Consistent Family/Type determination | §1 procedure + §3 cluster analysis; no Type assignments made (FM-2) |
| AC-WS2-5 | Grouping level determined | §4 — none exists |
| AC-WS2-4 | Overlaps removed or recorded | §5 tensions recorded |
| Commission §11 success condition | Same method, consistent results across candidates — why Persona/Perspective/Contract are Families and Governance is not | §2, §3; demonstrations in model §11 |

Companion deliverable: `registry-family-model-v1.md` (FM-1..FM-7).

---

```text
END OF ARTEFACT

registry-family-inventory-v1.md
RA-TAX:2 work stream WS-2 deliverable — SUBMITTED
Next authority event: WS-2 Family Model & Candidate Inventory Submission review
```
