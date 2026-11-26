# Registry Vocabulary Reconciliation — v1

```text
Artefact:    registry-vocabulary-reconciliation-v1.md (RA-TAX:2 work stream WS-3 deliverable)
Programme:   REGISTRY-ARCHITECTURE
Tranche:     RA-TAX:2 — Registry Taxonomy
Work stream: WS-3 — Type Model & Vocabulary Reconciliation
Status:      SUBMITTED — pending WS-3 Type Model & Vocabulary Reconciliation Submission review
Date:        2026-11-25
Inputs:      Ratified RA-CORE:1 outputs (registry-core-v1, registry-object-v1,
             registry-identity-v1 — not re-derived, R-TAX-3);
             taxonomy-foundations-v1.md (ACCEPTED — TM-1 ADOPTED);
             registry-family-model-v1.md and registry-family-inventory-v1.md
             (ACCEPTED — FM-7 ADOPTED; accepted 17-family set);
             registry-type-model-v1.md (companion WS-3 deliverable — TY-1..TY-8);
             Authoritative Input Set v1 (corpus review — R-TAX-4; tension T-7);
             implementation estate observation (RA-P1 grade — read-only);
             WS-3 Authority Work Stream Commission (Type Model & Vocabulary
             Reconciliation).
Scope note:  This document recovers the T-7 category vocabularies at source,
             maps them against the accepted 17-family set, and allocates
             EVERY examined vocabulary item per VR-2 (AC-WS3-5). It treats
             vocabulary as evidence supporting the Type determination, not
             as the determination itself (commission §12) — the Type
             determination is registry-type-model-v1.md. It does NOT alter
             Family doctrine, reopen the inventory, construct allocation
             rules (WS-4), define cross-family reference semantics
             (RA-REL:3), or define discovery/federation semantics.
```

## Provenance marking

| Tag | Meaning |
|---|---|
| `[RA: source]` | Restates ratified or executed authority. Binding already. |
| `[R: RD-n / WF-n / TF-n / TM-n / FM-n / TY-n]` | Formalises a recovered decision or binding finding from the Authoritative Input Set, the ratified Registry Core, the accepted WS-1/WS-2 outputs, or the companion Type model. |
| `[F]` | New WS-3 formalisation — requires the Authority's WS-3 review acceptance; acceptance of this document as a whole constitutes that acceptance unless the Authority excepts individual clauses. |
| `[E: source §loc]` | Evidence citation from the reviewed architecture corpus or direct implementation observation (RA-P1 grade — observation of the reference implementation, never normative). |

---

## 1. Purpose and Method

WS-3's VR-1/VR-2 mandate: evaluate the remaining implementation vocabularies
against the accepted Family set, FM-7 and TM-1, and allocate every examined
term to

```text
Type / Object / Attribute / Relationship / Implementation /
Unknown / Rejected
```

with rationale — no reconciled vocabulary may remain unallocated.

**Placement note on "Family".** VR-2's enumerated category list omits the
Family layer, but the commission's success condition (§11) explicitly
requires every reconciled item to be placeable into "Family, Type, Object,
Attribute, Relationship, Implementation". WS-3 therefore treats VR-2's list
as a floor, not a ceiling, and uses **Family** as a ledger category for
items that are Family-layer classification vocabulary — reading the two
provisions together rather than leaving Family-layer terms stranded.

**Method.** T-7 names three category vocabularies. This document recovers
all three at source (§2 — verified by direct read, RA-P1 grade), maps them
against the accepted 17-family set (§3), and allocates every item (§4).
Vocabulary is evidence: the ledger's shape corroborates the companion
Type model (§6) — one Family-layer vocabulary estate, one type-shaped
token.

---

## 2. T-7 Recovery — The Three Vocabularies at Source

The corpus review recorded T-7 as a tension of three category vocabularies
without listing the values `[RA: corpus review §6 T-7]` and cited the
source files `[RA: corpus review §2.6]`. All three are now recovered and
verified by direct read `[E: implementation observation, RA-P1 grade]`.

### VR-A — Canonical `RegistryCategory` enum (8 values, singular)

`[E: chorais/execution/canonical_registry_contract.py L39–49]`

```text
PROVIDER    MEMORY     SAFETY     PERSONA
CLUSTER     INGRESS    GOVERNOR   SCENA
```

A second, byte-identical copy exists in the boundary adapter
`[E: chorais/registry_entry_boundary_adapter.py L15–23]`; the duplication is
a deliberate self-contained shadow to avoid runtime import cycles, verified
as such by the census (C-R5 test applied and passed)
`[E: ECOS-C:1 §4 F4, §7 obs 5]`.

### VR-B — Chorais hub built-in categories (11 values, plural runtime keys)

`[E: chorais/execution/hub.py L143–156; facade composition L264–284]`

```text
providers   memory       safety       personas
clusters    pipes        pipe_chains  workspace
ingress     governors    scenas
```

Core nine plus optional ingress/governors; extensible via
`extra_registries` plugin injection. A singular→plural canonical alias
mechanism normalises entry-taxonomy values onto holder keys
`[E: hub.py _CANONICAL_CATEGORY_ALIASES]`.

### VR-C — sutarti `FAMILY_ORDER` (closed, 11 values)

`[E: sutarti/engine/registry/contracts.py L10–22]`

```text
personas            scenas             pipes
pipe_chains         workspace          providers
memory_providers    ingress_providers  governor_providers
clusters            safety
```

Accompanied by `FAMILY_ALIASES` (normalisation, including
`safety_rules→safety`, `workspaces→workspace`) and `FAMILY_ID_KEYS`
(per-family identity key naming: `persona_id`, `scena_id`, …)
`[E: contracts.py L24–60]`.

---

## 3. Mapping to the Accepted 17-Family Set

The accepted set `[RA: registry-family-inventory; AD-WS2 §4]`:

```text
Chorais estate (13):  Personas, Clusters, Pipes, Pipe Chains, Scenas,
                      Providers, Capabilities, Memory, Workspace,
                      Governors, Ingress, Safety, Interpolators
Lattice estate (4):   Perspectives, Lenses, Collections, Contracts
```

### Coverage matrix `[F]`

| Accepted Family | VR-A (canonical 8) | VR-B (hub 11) | VR-C (sutarti 11) |
|---|---|---|---|
| Personas | `PERSONA` | `personas` | `personas` |
| Clusters | `CLUSTER` | `clusters` | `clusters` |
| Pipes | — | `pipes` | `pipes` |
| Pipe Chains | — | `pipe_chains` | `pipe_chains` |
| Scenas | `SCENA` | `scenas` | `scenas` |
| Providers | `PROVIDER` | `providers` | `providers` |
| Capabilities | — | — | — |
| Memory | `MEMORY` | `memory` | `memory_providers` |
| Workspace | — | `workspace` | `workspace` |
| Governors | `GOVERNOR` | `governors` | `governor_providers` |
| Ingress | `INGRESS` | `ingress` | `ingress_providers` |
| Safety | `SAFETY` | `safety` | `safety` |
| Interpolators | — | — | — |
| Perspectives | — | — | — |
| Lenses | — | — | — |
| Collections | — | — | — |
| Contracts | — | — | — |

**Findings:**

- **F-V1.** All three vocabularies cover the **same 11 accepted Families**
  with different labels — VR-B and VR-C are label-variants of one
  classification partition; VR-A is that partition minus
  Pipes / Pipe Chains / Workspace (the canonical enum predates those
  holders' canonical standing — X.6.0-scope history
  `[E: ECOS-C:1 §4 F4; X.6.0 ingestion log]`). The differences are
  vocabulary, not classification: T-7 is confirmed as "taxonomy raw
  material, not architecture defect" `[RA: corpus review §6 T-7]`.
- **F-V2.** Six accepted Families are absent from all three vocabularies:
  Capabilities and Interpolators (Chorais estate) and all four Lattice
  families. Absence from implementation enums is not absence from the
  taxonomy — Family membership is open by Domain declaration (WF-F6), and
  these Families were accepted from corpus evidence, not enum membership.
  Capabilities is consistent with capability advertisement being an
  Object property (OP-5) rather than a hub category: the Capabilities
  Family holds capability-definition records; advertising is declaration.
- **F-V3.** sutarti's `memory_providers` / `ingress_providers` /
  `governor_providers` labels map onto Memory / Ingress / Governors —
  the provider suffix encodes a provenance connotation in the label but
  creates no additional Families. Tested as a possible sub-holder Type
  model in the companion document and rejected (TY-8 evaluation, TM-TD).
- **F-V4.** Singular (VR-A entry taxonomy) vs plural (VR-B holder keys)
  naming is a deliberate, documented difference, not a fork
  `[E: ECOS-C:1 §7 obs 6]`. One label space, two expression surfaces.

---

## 4. Vocabulary Allocation Ledger (VR-2) `[F]`

Every examined item, allocated. Categories: **Family / Type / Object /
Attribute / Relationship / Implementation / Unknown / Rejected** (§1
placement note).

| # | Vocabulary item | Allocation | Rationale |
|---|---|---|---|
| VR-1 | Canonical `RegistryCategory` values (8: provider, memory, safety, persona, cluster, ingress, governor, scena) | **Family** | Classification vocabulary — singular entry-taxonomy labels for eight accepted Families. Passes T-β: these values name the estate's classification partitions (holders), not kinds within holders `[RA: FM-2; E: topology §RA-2]`. |
| VR-2 | Boundary-adapter duplicate enum (identical 8 values, `registry_entry_boundary_adapter.py`) | **Implementation** | Deliberate shadow copy for import-cycle avoidance — a mechanism fact, not a second taxonomy `[E: ECOS-C:1 §7 obs 5]`. |
| VR-3 | Chorais hub built-in keys (11 plural: providers … scenas) | **Family** | Holder keys — the runtime label surface of the same 11 accepted Families (F-V1). One registry per category `[E: topology §RA-2]`. |
| VR-4 | Hub singular→plural alias mechanism (`_CANONICAL_CATEGORY_ALIASES`) | **Implementation** | Label normalisation between entry taxonomy (VR-A) and holder keys (VR-B) — mechanics, not classification. |
| VR-5 | Hub optional-category and `extra_registries` extension mechanics | **Implementation** | Holder composition mechanics; consistent with open Family membership (WF-F6) but carrying no taxonomy content of their own. |
| VR-6 | sutarti `FAMILY_ORDER` (11 closed values) | **Family** | Family-layer vocabulary — labels for the same 11 accepted Families (F-V1). Its closed enumeration is an implementation posture; taxonomy membership remains open (WF-F6). |
| VR-7 | sutarti `FAMILY_ALIASES` (incl. `safety_rules→safety`, `workspaces→workspace`) | **Implementation** | Label normalisation. `safety_rules` as an alias confirms Safety is the holder and "rules" a connotation — not a distinct Family or Type. |
| VR-8 | sutarti `FAMILY_ID_KEYS` (`persona_id`, `scena_id`, …) | **Implementation** | Per-family identity-key naming — a projection of RP-1 identity into record field naming. Identity ownership remains with the Object `[RA: registry-object RP-1; registry-identity]`. |
| VR-9 | `memory_providers` / `ingress_providers` / `governor_providers` labels | **Family** (as labels) | Map to Memory / Ingress / Governors (F-V3). The suffix encodes provenance connotation, not classification. Tested as sub-holder evidence and rejected (TM-TD, companion §11). |
| VR-10 | `ContractType` (in RP-2 declarations; in O-5 `{ContractType, RecordId}` references) | **Type** | The only type-shaped token in the entire estate — the evidenced expression channel of the Type attribute (TY-3). Its presence inside the identity-bearing reference pair (O-5) evidences the attribute's load-bearing role. |
| VR-11 | Discovery category filter (OP-2 filterable attributes; AI-23 registry-mode filter set) | **Attribute** | A Family-layer filterable discovery attribute — consumers filter holders by classification label. Discovery metadata is an Optional Object property `[RA: registry-object OP-2]`; the filter itself is attribute semantics, not a taxonomy tier. |
| VR-12 | "runtime instance" sense | **Implementation** | A projection derived from a Registry Object; excluded from the taxonomy by O-1 (companion TY-5, sense a). |
| VR-13 | `instance_id` (sutarti claim envelope) | **Implementation** | Cross-estate participation projection token — how an Object from one implementation presents to another estate `[RA: registry-object §4 row 2]` (companion TY-5, sense b). |
| VR-14 | "a (singular) Chorais instance" (deployment estate) | **Implementation** | Deployment-estate/locality reading (S-3/S-4) — a where-fact, never a classification `[RA: RD-2; TF-3]` (companion TY-5, sense c). |
| VR-15 | Canonical `CompatibilityPolicy` (version rules, levels, deprecation stages) | **Object** | A declared Object property (OP-6) whose meaning is interpreted against the declared Contract (TY-7). The specific rule content is implementation vocabulary; rule selection routed → RA-API:4 (EP-7). |
| VR-16 | sutarti same-major / minor≥ compatibility rule | **Object** | Same slot as VR-15 — a candidate interpretation rule for the declared/interpreted compatibility layers. The T-8 divergence is a rule-selection question, not a taxonomy contradiction (companion §10); routed → RA-API:4. |
| VR-17 | "Capabilities" as absent hub category (while Capabilities is an accepted Family) | **Family** (note) | The Capabilities Family holds capability-definition records; capability advertisement is an Object property (OP-5). The absence from VR-A/B/C is consistent (F-V2) — advertisement is declaration, not a hub holder. |
| VR-18 | "Filters" | **Rejected** | No evidenced registry anywhere in the corpus; rejected at WS-2 inventory with reopen conditions `[RA: registry-family-inventory]`. Carried unchanged. |
| VR-19 | "Knowledge Objects" / "Provider Registry" / "Capability Registry" (Sense-1 strata names) | **Rejected** (as standalone terms) | Merged at WS-2 (→ Lattice record-class Families / Providers / Capabilities respectively) `[RA: AD-WS2 §4]`. The names do not survive as taxonomy terms; the dispositions stand. |
| VR-20 | "Registry" polysemy (governance-programme registry vs runtime registry estate) | **Unknown → carried** | T-3 tension in the input set; its Registry-side term was fixed by C-3 (Register/Registry distinction) `[RA: registry-core C-3]`. The residual T-10 naming reconciliation is not VR-2 vocabulary and remains unchanged per WS-1 §9 — WS-4/authority-record territory. Recorded here only to show it was examined and deliberately not allocated. |

**Ledger completeness (AC-WS3-5):** 20 items examined; 19 allocated; VR-20
examined and deliberately carried with its recorded destination (T-10 was
never in WS-3 scope — this is an explicit non-allocation, not an omission).
No examined item is stranded.

---

## 5. Rationale Clusters

The allocations group into five evidence-shaped clusters, mirroring the
WS-2 inventory's method:

```text
1. FAMILY-LAYER LABELS   (VR-1, VR-3, VR-6, VR-9, VR-17)
   Three vocabularies, one classification partition,
   two label surfaces (singular entry / plural holder)
   plus one provenance-suffixed variant. All map onto
   the accepted set; none creates new taxonomy.

2. NORMALISATION MECHANICS   (VR-2, VR-4, VR-5, VR-7, VR-8)
   Aliases, shadow copies, extension plumbing, identity-
   key naming — implementation projections that keep the
   label surfaces coherent. None carries classification.

3. THE TYPE TOKEN   (VR-10)
   ContractType is the estate's only type-shaped
   vocabulary, and it appears exactly where the ratified
   model puts it: in declarations (RP-2) and in identity-
   bearing references (O-5).

4. PARTICIPATION & DISCOVERY ATTRIBUTES   (VR-11..VR-14)
   Category filters and instance tokens are attribute or
   implementation projections of participation — never
   classification.

5. DIVERGENT RULE VOCABULARY   (VR-15, VR-16)
   Two compatibility rule vocabularies occupying one
   declared/interpreted slot — a rule-selection question
   routed to RA-API:4, not a taxonomy tension.
```

---

## 6. The Type-Layer Finding

The ledger's shape is itself the vocabulary-side evidence for the companion
Type model:

```text
Across all three T-7 vocabularies and every examined
token, the classification vocabulary of the estate is
entirely Family-layer. The Type layer contributes
exactly one vocabulary item — ContractType — and it
lives in Object declarations and identity-bearing
references, not in any registry, enum, or per-family
type table.

If Types were a structural tier, the estate would
carry type registries, type entities, or per-family
type vocabularies. It carries none.
```

This corroborates TY-2 (attribute, not structural layer) and TY-3 (the
declared Contract as the evidenced Type expression). Vocabulary is
evidence, not determination `[RA: commission §12]` — the determination
itself stands on the architecture corpus in the companion document.

---

## 7. Residual Unknowns and Open Questions

| # | Item | Grade | Destination |
|---|---|---|---|
| RU-1 | Why the canonical enum lacks Pipes / Pipe Chains / Workspace (X.6.0-scope history inferred from the census, not stated in any source) | Observation | Historical record; no taxonomy action. If a Domain re-canonicalises, the enum is implementation vocabulary |
| RU-2 | Whether future Domains will declare per-Family type vocabularies beyond ContractType | Open by design | Domain declarations under open criteria (WF-F6); TY-3 honesty boundary (companion §13) |
| RU-3 | Compatibility rule selection (T-8 divergence: VR-15 vs VR-16) | Open, routed | RA-API:4 (EP-7); between-object evaluation → RA-REL:3 |
| RU-4 | Whether plugin-injected hub categories (`extra_registries`) have exercised instances in the live estate | Implementation census gap (recorded in the census as U-C1-2) | Implementation estate concern; no taxonomy effect — new holders would be Family declarations under FC-1..FC-7 |
| RU-5 | T-10 Register/Registry residual naming | Unchanged | WS-4 / authority records (examined, deliberately not allocated — VR-20) |

---

## 8. Acceptance Mapping

| Acceptance criterion | Satisfied by |
|---|---|
| AC-WS3-5 — vocabulary reconciliation complete; every examined term allocated | §4 ledger: 20 items, 19 allocated + 1 examined-and-carried with destination (VR-20/T-10 out of scope); no stranded item |
| AC-WS3-3 (support) — no category overlap | §5 clusters; each item placed in exactly one category |
| AC-WS3-1/2 (support) — Type definition and model | §6 Type-layer finding corroborates TY-2/TY-3 (companion document holds the determination) |
| AC-WS3-6 (support) — compatibility allocated or routed | VR-15/VR-16 allocated to the Object-declared/Type-interpreted slot; selection routed → RA-API:4 |
| AC-WS3-8 (support) — basis for WS-4 | §3 coverage matrix + §4 ledger give WS-4 the complete label surface for the D-5/D-6/D-7 specifications |

---

```text
END OF ARTEFACT — registry-vocabulary-reconciliation-v1.md

Status:               SUBMITTED
Next authority event: WS-3 Type Model & Vocabulary Reconciliation Submission
```
