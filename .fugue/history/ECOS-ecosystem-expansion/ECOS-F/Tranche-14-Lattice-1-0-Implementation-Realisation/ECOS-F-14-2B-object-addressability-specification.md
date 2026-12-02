# ECOS-F-14-2B — Object Addressability Specification

Deliverable: F14-2B-D1 Object Addressability Model (BL-A-9)
Sub-commission: AUTHORITY-ECOS-F-14-2B-COMMISSION-01
Addendum: AUTHORITY-ECOS-F-14-2-ADDENDUM-01 (AC-21..AC-26)
Charter: F14-CHARTER-TOPOLOGY.md (EG-14-F discharged by AUTHORITY-ECOS-F-14-CHARTER-APPROVALS-01)

Status: REVIEW-READY — INEFFECTIVE UNTIL AUTHORITY-ECOS-F-14-2-REVIEW-01

Specification date: 2026-12-02
Lattice HEAD at specification: 62296fa (all WS-14-B changes additive and uncommitted — review-ready, no preservation grant executed)
Implementation realisation: `internal/addressing/objectmodel.go` (mechanically derived matrix), `internal/addressing/identity.go`, `internal/addressing/address.go`, `internal/addressing/resolution.go`, `cmd/lattice/address.go`

---

## 1. Purpose and Scope

This specification defines the object addressability model for the Lattice
knowledge and execution estate, realising the addendum requirement that
**every durable lattice object be identifiable, addressable, locatable,
discoverable, queryable and resolvable** through the authorised registry and
addressability systems, unless explicitly exempted by doctrine.

The model covers all 45 declared register classes of Register Revision 14.
It is **derived mechanically from register authority** — nothing is
hand-listed; the matrix tracks the register byte-for-byte, and a register
change is a re-derivation event. Where the register declares no lattice
record class for a conceptual object raised by the addendum, that fact is
**disclosed and routed to Authority** — never synthesised (record-model
amendments are RM-12/CR-8 matters and are outside the commissioned scope).

Deliverable mapping (F14-2B-D1..D5):

| Deliverable | Realisation |
|---|---|
| F14-2B-D1 Object Addressability Model | This specification + `internal/addressing/objectmodel.go` |
| F14-2B-D2 Registry Mapping Matrix | §5 (45-class matrix) + `ObjectModel()` (executable derivation) |
| F14-2B-D3 Resolution Engine | `internal/addressing/resolution.go`, `internal/addressing/address.go` — §4 |
| F14-2B-D4 Object Query Capability | `Resolver.LookupAddresses` + `lattice address list` (operator-visible) |
| F14-2B-D5 Object Verification Suite | `internal/addressing/objectmodel_test.go`, `internal/addressing/addressing_test.go`, `cmd/lattice/topology_addressing_test.go`, `tests/topology_addressing_integration_test.go` — §6 |

## 2. Identity Model

Object identity follows the F:12 identity discipline (ADR-0146) as realised
in `internal/addressing/identity.go`:

- **Opaque identities** — `name` — the default; no designation declared.
- **Locally designated identities** — `core/name` — the `core` designation
  names the single authority domain established by the topology realisation
  (DT-6). Designation is disclosed by the register, never invented.
- **Versioned identities** — `ns/name@version` — parseable, carried, and
  **never canonical**: the register declares no version dimension, so the
  version is omitted from the canonical rendering (`String()`), preserving
  record-model fidelity.

Identity rules enforced at parse:

- empty, `ns/`, `/name`, `a/b/c` (multi-designation) and `name@` (bare
  version) are refused;
- the designation boundary is **structural** (AA-1): authority is never
  consulted at parse, and addressability never confers authority (AM-7).

Every object address names exactly one identity, and every identity maps to
at most one active record chain in the repository estate. Identity
precedence is identity-first: the identity is parsed and validated before
any registry consultation occurs.

## 3. Address Model

### 3.1 Object addresses

The canonical object address pattern is:

```
<scheme>://<identity>
```

where `<scheme>` is the **knowledge scheme** of the object's declared
class, rendered mechanically by `SchemeForClass`: the declared class id
with its family prefix removed and the remainder lower-cased
(`FA-ASSERTION` → `assertion`, `FB-GOVERNANCE-RECORDS` →
`governance-records`, `ECOS-LIFECYCLE` → `lifecycle`). One class yields
exactly one scheme; one scheme yields exactly one class.

### 3.2 Non-object planes

The addressing model distinguishes three address kinds (AM-4/AM-6/AA-1),
and only the object plane is governed by this specification's matrix:

| Kind | Rendering | Governing doctrine |
|---|---|---|
| Object | `<scheme>://<identity>` | ADR-0146 object addressability; this specification |
| Registry mode | `registry://<class>` | Class-designation consultation (A-2 posture) |
| Locator | `lattice://...` | Declared implementation rendering, **never an adopted global grammar** (AM-6) |

The locator plane carries the scope posture `lattice://core/scope/<name>`
(TD-7R/SL-1): organisation and visibility only, never authority, never a
topology node. The sub-lattice residual sense is therefore locator-plane
only and does not appear as a class in the matrix (§7, routed item
Sub-Lattice).

### 3.3 Addressability ≠ authority

Addressability is distinct from authority (AM-7), evidenced structurally:
every resolution consults authority through the Registry Seam (RG-1)
**before** any lookup, and content delivery is governed by the B-7
visibility gate at access. A well-formed address that cannot demonstrate
authority and visibility delivers nothing. §6 evidences this with
executable refusal and denial tests.

## 4. Resolution Model

The resolution engine (`internal/addressing/resolution.go`) is uniform for
every mapped class, because authority, lookup, revalidation and visibility
are uniform. The declared resolution mechanism for all 45 classes is:

```
seam RG-1 scheme consultation -> registry chain lookup (active tip) ->
layer-1 revalidation -> B-7 visibility gate
```

Stages, in order:

1. **RG-1 seam consultation** — the scheme is resolved through the Registry
   Seam to its governing class and family. Authority is consulted before
   any content lookup.
2. **Registry chain lookup** — the identity is looked up in the registry
   chain over the class; the active tip is the resolution target. Retired
   chains are located by resolution (state RETIRED) but their content is
   never materialised.
3. **Layer-1 revalidation** — the located record is revalidated against
   register authority before delivery; estate inconsistencies fail closed
   (`ESTATE-INCONSISTENCY`).
4. **B-7 visibility gate** — content delivery is gated per-record at
   access. A visibility denial is an **honest outcome**
   (`VISIBILITY-DENIED`, exit 0 in the CLI), disclosed but content-free.

Typed failure kinds (all fail closed, CLI exit 1):

| Kind | Meaning |
|---|---|
| `INVALID-ADDRESS` | address fails structural parse or designation validity |
| `AUTHORITY-BOUNDARY` | the designation crosses an authority boundary |
| `NO-AUTHORITY` | no authority can be established for the class/identity |
| `UNRESOLVED` | identity has no record in the estate (IR-1) |
| `ESTATE-INCONSISTENCY` | located record fails layer-1 revalidation |

Resolution is **deterministic**: resolving the same address twice against
an unchanged estate yields equivalent outcomes (resolve-twice equivalence
is a declared verification mechanism and an operator-visible check via
`lattice address verify`).

## 5. Registry Mapping Matrix (F14-2B-D2)

The matrix below is the authoritative disclosure of the executable
derivation in `ObjectModel()` (`internal/addressing/objectmodel.go`). It
was re-derived from live code at specification time (Register Revision 14,
45 declared classes). Mechanism columns carry the declared constants of
§4; the Note column carries the conceptual-overlay disclosure.

**Mechanism legend** (uniform for all rows):
- Resolution: `seam RG-1 scheme consultation → registry chain lookup (active tip) → layer-1 revalidation → B-7 visibility gate`
- Verification: `identity validation, canonical address parse, resolution determinism (resolve-twice equivalence), layer-1 revalidation, VG-2 visibility posture`

| # | Class | Family | Scheme | Address Pattern | Resolution | Verification | Note |
|---|---|---|---|---|---|---|---|
| 1 | ECOS-LIFECYCLE | REG-18-UNSCOPED | `lifecycle` | `lifecycle://<id>` | M | V | REG-18 unscoped: fully operable through the unscoped Registry surface |
| 2 | ECOS-REEVAL | REG-18-UNSCOPED | `reeval` | `reeval://<id>` | M | V | REG-18 unscoped |
| 3 | ECOS-UNDERSTANDING | REG-18-UNSCOPED | `understanding` | `understanding://<id>` | M | V | REG-18 unscoped |
| 4 | FA-ASSERTION | AUTHORITY | `assertion` | `assertion://<id>` | M | V | declared FA- class: register AUTHORITY family scope (placement mechanical per REG-17; no new family designation created) |
| 5 | FA-COLLECTION | AUTHORITY | `collection` | `collection://<id>` | M | V | declared FA- class (AUTHORITY, REG-17) |
| 6 | FA-ENGRAM | AUTHORITY | `engram` | `engram://<id>` | M | V | declared FA- class (AUTHORITY, REG-17) |
| 7 | FA-LENS | AUTHORITY | `lens` | `lens://<id>` | M | V | declared FA- class (AUTHORITY, REG-17) |
| 8 | FA-PERSPECTIVE | AUTHORITY | `perspective` | `perspective://<id>` | M | V | declared FA- class (AUTHORITY, REG-17) |
| 9 | FA-RELATIONSHIP | AUTHORITY | `relationship` | `relationship://<id>` | M | V | declared FA- class (AUTHORITY, REG-17) |
| 10 | FA-RELATIONSHIP-AGGREGATE | AUTHORITY | `relationship-aggregate` | `relationship-aggregate://<id>` | M | V | declared FA- class (AUTHORITY, REG-17) |
| 11 | FA-UNDERSTANDING-EVENT | AUTHORITY | `understanding-event` | `understanding-event://<id>` | M | V | declared FA- class (AUTHORITY, REG-17) |
| 12 | FABRIC-FF-B | CAPABILITY | `ff-b` | `ff-b://<id>` | M | V | declared FABRIC- class (CAPABILITY, REG-17) |
| 13 | FABRIC-FF-C | CAPABILITY | `ff-c` | `ff-c://<id>` | M | V | declared FABRIC- class (CAPABILITY, REG-17) |
| 14 | FB-ALIGNMENT-RECORD | IDENTITY | `alignment-record` | `alignment-record://<id>` | M | V | declared FB- class (IDENTITY, REG-17) |
| 15 | FB-BRIDGE-GOVERNANCE-AND-LIFECYCLE-RECORDS | IDENTITY | `bridge-governance-and-lifecycle-records` | `bridge-governance-and-lifecycle-records://<id>` | M | V | declared FB- class (IDENTITY, REG-17) |
| 16 | FB-BRIDGE-LATTICE-AGREEMENT | IDENTITY | `bridge-lattice-agreement` | `bridge-lattice-agreement://<id>` | M | V | declared FB- class (IDENTITY, REG-17) |
| 17 | FB-BRIDGE-PER-LEG-POSTURE-RECORDS | IDENTITY | `bridge-per-leg-posture-records` | `bridge-per-leg-posture-records://<id>` | M | V | declared FB- class (IDENTITY, REG-17) |
| 18 | FB-GOVERNANCE-RECORDS | IDENTITY | `governance-records` | `governance-records://<id>` | M | V | governance acts over the lattice estate record as FB-GOVERNANCE-RECORDS: commissions, reviews, resolutions, dispositions and directives that are lattice records |
| 19 | FB-TRUST-EVENT-RECORDS | IDENTITY | `trust-event-records` | `trust-event-records://<id>` | M | V | declared FB- class (IDENTITY, REG-17) |
| 20 | FB-TRUST-POSTURE-RECORD | IDENTITY | `trust-posture-record` | `trust-posture-record://<id>` | M | V | declared FB- class (IDENTITY, REG-17) |
| 21 | FC-DARK-TIER-DELETION-RECORDS | TOPOLOGY | `dark-tier-deletion-records` | `dark-tier-deletion-records://<id>` | M | V | declared FC- class (TOPOLOGY, REG-17) |
| 22 | FC-DRIFT-OBSERVATION-RECORDS | TOPOLOGY | `drift-observation-records` | `drift-observation-records://<id>` | M | V | declared FC- class (TOPOLOGY, REG-17) |
| 23 | FC-LIFECYCLE-STATE-RECORDS | TOPOLOGY | `lifecycle-state-records` | `lifecycle-state-records://<id>` | M | V | declared FC- class (TOPOLOGY, REG-17) |
| 24 | FC-RECOVERY-OUTCOME-RECORDS | TOPOLOGY | `recovery-outcome-records` | `recovery-outcome-records://<id>` | M | V | declared FC- class (TOPOLOGY, REG-17) |
| 25 | FC-REHYDRATION-RECORDS | TOPOLOGY | `rehydration-records` | `rehydration-records://<id>` | M | V | declared FC- class (TOPOLOGY, REG-17) |
| 26 | FC-RETENTION-ENFORCEMENT-RECORDS | TOPOLOGY | `retention-enforcement-records` | `retention-enforcement-records://<id>` | M | V | declared FC- class (TOPOLOGY, REG-17) |
| 27 | FC-SNAPSHOT-LAYER-RECORDS | TOPOLOGY | `snapshot-layer-records` | `snapshot-layer-records://<id>` | M | V | declared FC- class (TOPOLOGY, REG-17) |
| 28 | FC-SNAPSHOT-MANIFEST | TOPOLOGY | `snapshot-manifest` | `snapshot-manifest://<id>` | M | V | declared FC- class (TOPOLOGY, REG-17) |
| 29 | FC-VERIFICATION-GATE-RECORDS | TOPOLOGY | `verification-gate-records` | `verification-gate-records://<id>` | M | V | declared FC- class (TOPOLOGY, REG-17) |
| 30 | FD-DISCOVERY-CONTEXT-RECORDS | ROUTING | `discovery-context-records` | `discovery-context-records://<id>` | M | V | declared FD- class (ROUTING, REG-17) |
| 31 | FD-DISCOVERY-RESULT-RECORDS | ROUTING | `discovery-result-records` | `discovery-result-records://<id>` | M | V | declared FD- class (ROUTING, REG-17) |
| 32 | FD-DISTRIBUTED-DISCOVERY-RECORDS | ROUTING | `distributed-discovery-records` | `distributed-discovery-records://<id>` | M | V | declared FD- class (ROUTING, REG-17) |
| 33 | FD-EXCHANGE-RECORDS | ROUTING | `exchange-records` | `exchange-records://<id>` | M | V | declared FD- class (ROUTING, REG-17) |
| 34 | FD-RANKING-SELECTION-RECORDS | ROUTING | `ranking-selection-records` | `ranking-selection-records://<id>` | M | V | declared FD- class (ROUTING, REG-17) |
| 35 | FD-RE-EVALUATION-TRIGGER-AND-OUTCOME-RECORDS | ROUTING | `re-evaluation-trigger-and-outcome-records` | `re-evaluation-trigger-and-outcome-records://<id>` | M | V | declared FD- class (ROUTING, REG-17) |
| 36 | FE-AGGREGATE-OBSERVATION-RECORDS | REG-18-UNSCOPED | `aggregate-observation-records` | `aggregate-observation-records://<id>` | M | V | REG-18 unscoped |
| 37 | FE-ANALYTICS-OBSERVATION-RECORDS | REG-18-UNSCOPED | `analytics-observation-records` | `analytics-observation-records://<id>` | M | V | REG-18 unscoped |
| 38 | FE-HEALTH-RECORDS | REG-18-UNSCOPED | `health-records` | `health-records://<id>` | M | V | REG-18 unscoped |
| 39 | FF-DISSONANCE-CANDIDATE | REG-18-UNSCOPED | `dissonance-candidate` | `dissonance-candidate://<id>` | M | V | REG-18 unscoped |
| 40 | FF-DISSONANCE-EVIDENCE | REG-18-UNSCOPED | `dissonance-evidence` | `dissonance-evidence://<id>` | M | V | REG-18 unscoped |
| 41 | FF-EVOLUTION-CANDIDATE | REG-18-UNSCOPED | `evolution-candidate` | `evolution-candidate://<id>` | M | V | REG-18 unscoped |
| 42 | FF-EVOLUTION-EVIDENCE | REG-18-UNSCOPED | `evolution-evidence` | `evolution-evidence://<id>` | M | V | REG-18 unscoped |
| 43 | FF-EVOLUTION-STATE | REG-18-UNSCOPED | `evolution-state` | `evolution-state://<id>` | M | V | REG-18 unscoped |
| 44 | FF-MATURITY-CANDIDATE | REG-18-UNSCOPED | `maturity-candidate` | `maturity-candidate://<id>` | M | V | REG-18 unscoped |
| 45 | FF-MATURITY-EVIDENCE | REG-18-UNSCOPED | `maturity-evidence` | `maturity-evidence://<id>` | M | V | REG-18 unscoped |

Family distribution: AUTHORITY 8, IDENTITY 7, TOPOLOGY 9, CAPABILITY 2,
ROUTING 6 (32 REG-17-scoped); REG-18-UNSCOPED 13 (ECOS-, FE-, FF-).

### 5.1 Placement justifications

- **Knowledge-family concepts (Assertion, Perspective, Lens, Engram,
  Relationship, Collection, Understanding)** are declared FA- classes: the
  register's AUTHORITY family scope governs them. Placement follows the
  register mechanically (REG-17). **No new family is created**: family
  designation is register authority, and manual designation would violate
  REG-17 declared-scope discipline (the same posture accepted at
  AUTHORITY-ECOS-F-14-1-REVIEW-01, F14-R-1). Routed to Authority (§7).
- **Governance objects** (ADR, Commission, Review, Resolution, Directive,
  Mandate, Charter, Workstream, Gate): governance acts over the lattice
  estate record as FB-GOVERNANCE-RECORDS (IDENTITY family). Programme
  governance objects — ADRs, commissions, reviews, charters — live in the
  programme governance estate, not the lattice record estate; only those
  that are declared lattice record classes are mapped. Partially mapped;
  routed (§7).
- **Observations** are declared FE- class records (REG-18 unscoped).
- **Findings** are declared FF-DISSONANCE-CANDIDATE / FF-DISSONANCE-EVIDENCE
  classes (REG-18 unscoped).
- **Evidence records** are declared FF-*EVIDENCE classes (REG-18 unscoped).
- **Dispositions and decisions** over the lattice estate record as
  FB-GOVERNANCE-RECORDS (IDENTITY family).
- **REG-18 unscoped classes** (ECOS-, FE-, FF-) are fully operable through
  the unscoped Registry surface; the disclosed family
  `REG-18-UNSCOPED` is an operability disclosure, not a new family
  designation.

## 6. Verification Model

The declared verification mechanism for every mapped class is:

```
identity validation, canonical address parse, resolution determinism
(resolve-twice equivalence), layer-1 revalidation, VG-2 visibility posture
```

### 6.1 Executable verification suite (F14-2B-D5)

| Layer | File | Coverage |
|---|---|---|
| Unit — matrix | `internal/addressing/objectmodel_test.go` — `TestObjectModelMatrix` | exact 45-class coverage against `gen.ContractClassIDs`; family counts (8/7/9/2/6/13); every row complete (family, scheme, pattern, mechanisms, note); sorted, stable; overlay-note disclosures present (AC-21/AC-22) |
| Unit — overlay | `internal/addressing/objectmodel_test.go` — `TestRoutedOverlayRegister` | routed overlay is a closed 9-item register with explicit statuses and directions; nothing routed is implemented as a record |
| Unit — lookup | `internal/addressing/objectmodel_test.go` — `TestLookupAddresses` | canonical addresses; deterministic ordering (call-twice equivalence); active-tips-only disclosure; retired chains listed never; class/scheme filters narrow; undeclared classes refused honestly (IR-1) (AC-24) |
| Unit — identity/address | `internal/addressing/addressing_test.go` | identity round trips (opaque/designated/versioned), parse refusals, AA-1 parse-time authority abstinence, scheme-per-class discipline (AC-22) |
| Unit — resolution | `internal/addressing/addressing_test.go` | delivery, VISIBILITY-DENIED honest negative, UNRESOLVED, NO-AUTHORITY, registry-mode, locator-plane, retired-chain location without materialisation, resolve-twice determinism (AC-23, AC-25) |
| CLI — operator | `cmd/lattice/topology_addressing_test.go` | `address list/show/resolve/verify/trace` and `node *` golden + dark corpora: exit-code discipline (refusals exit 1, honest denials exit 0, usage exit 2), real-state operation, node create/remove fail-closed refusals (AC-26) |
| Integration — providers | `tests/topology_addressing_integration_test.go` | filesystem/sqlite provider shake: identical resolutions, retired-chain posture, chain ordering digests — provider-independent addressability (AC-25) |

### 6.2 Operator-visible demonstration (AC-26)

For any mapped object family, the Authority can demonstrate lookup,
resolution, inspection and verification through the operator CLI:

```
lattice address list   -class FA-ASSERTION            # lookup (AC-24)
lattice address show   -address assertion://<id>      # inspection (parse-time, AA-1)
lattice address resolve -address assertion://<id>     # resolution (AC-23)
lattice address verify -address assertion://<id>      # verification (resolve-twice)
lattice address trace  -address assertion://<id>      # procedure disclosure
```

All commands operate on real implementation state on both certified
providers. Mock-only demonstration is not used anywhere in the estate.

## 7. Routed Items

The following conceptual objects raised by the addendum are **disclosed and
routed to Authority** rather than synthesised. The routed overlay is
executable and testable (`RoutedOverlay()`, `TestRoutedOverlayRegister`).

| Object | Addendum proposal | Status | Routed direction |
|---|---|---|---|
| KNOWLEDGE registry family (new) | Knowledge Family objects proposed to CAPABILITY or a new KNOWLEDGE family | not implemented | Placement follows the register mechanically (REG-17): FA- classes are AUTHORITY-family, FF-/FE-/ECOS- classes are REG-18 unscoped. A new family designation is a register amendment (RM-12/CR-8) and is routed to Authority, not implemented. |
| Governance objects (ADR, Commission, Review, Resolution, Directive, Mandate, Charter, Workstream, Gate) | Governance Family, registry placement to be defined | partially mapped | Governance acts over the lattice estate record as FB-GOVERNANCE-RECORDS (IDENTITY family). Programme governance objects live in the programme governance estate, not the lattice record estate; only declared lattice record classes are mapped. |
| Memory | Knowledge Family object | unroutable | No declared lattice record class named Memory exists in Register Revision 14; the object cannot be mapped without a record-model amendment (RM-12/CR-8). Routed to Authority. |
| Recorded Artefact | Knowledge Family object | universal | Every persisted lattice record is a recorded artefact under the Canonical Contract Register envelope; the concept is realised by the record model itself rather than by a dedicated class. |
| Evidence Record | Knowledge Family object | mapped | Declared FF-EVOLUTION-EVIDENCE / FF-MATURITY-EVIDENCE / FF-DISSONANCE-EVIDENCE classes (REG-18 unscoped operability estate). |
| Observation | Knowledge Family object | mapped | Declared FE- class records (REG-18 unscoped). |
| Finding | Knowledge Family object | mapped | Declared FF-DISSONANCE-CANDIDATE / FF-DISSONANCE-EVIDENCE classes (REG-18 unscoped). |
| Disposition / Decision | Knowledge Family object | mapped | Dispositions and decisions over the lattice estate record as FB-GOVERNANCE-RECORDS (IDENTITY family). |
| Sub-Lattice | Topology Family object | locator-plane only | Per TD-7R/SL-1 the lawful residual sense of sub-lattice is the locator/organisation/visibility plane (Addressable Governed Knowledge Space), rendered as `lattice://core/scope/<name>`. It is never an authority construct and never a topology node (AC-17 discipline). |

## 8. Acceptance Criteria Coverage

| Criterion | Disposition | Evidence |
|---|---|---|
| AC-21 every durable object family has a declared registry mapping | PASS | §5 matrix over all 45 declared classes; `TestObjectModelMatrix` exact-coverage assertion |
| AC-22 every mapped family has a canonical address format | PASS | §3.1 pattern `<scheme>://<id>`; per-row assertion in `TestObjectModelMatrix`; `TestSchemeForClass` |
| AC-23 every mapped family resolvable through the addressing system | PASS | §4 uniform resolution mechanism; resolution tests incl. determinism and typed failures |
| AC-24 every mapped family locatable through registry queries | PASS | `Resolver.LookupAddresses` (class/scheme filters over all 45 classes); `lattice address list` |
| AC-25 object addressability demonstrated through executable verification | PASS | §6.1 suite across unit, CLI and provider-shake integration layers |
| AC-26 any object family demonstrable via operator-visible interfaces | PASS | §6.2 command set on real state, both certified providers |

## 9. Governance Compliance

No architectural determination was made or reopened: the model derives
mechanically from register authority (Register Revision 14) and the
realised estate. ADR-0145..ADR-0150 untouched. No D-3 candidate activated.
No standing pause lifted. No Store-semantics change (RC-11 not triggered).
The routed overlay preserves record-model authority: nothing outside
declared classes was synthesised.

## 10. Disclosed Limitations

- The routed overlay (§7) requires Authority disposition: the KNOWLEDGE
  family proposal and Memory mapping cannot proceed without RM-12/CR-8
  record-model amendment.
- Governance-object coverage is partial by design: programme governance
  objects (ADRs, commissions, reviews) are not lattice record classes and
  are intentionally unmapped.
- Address resolution is estate-local: cross-estate federation addressing
  remains a structural absence (F14-R-1 posture; F14-ARCH-1 Option B).
- Discovery effective scope (FA-ASSERTION, FA-COLLECTION, FA-ENGRAM,
  FA-RELATIONSHIP) is unchanged from the certified F:13 posture; classes
  outside that scope are addressable and resolvable but are not discovery
  candidates (DM-8 narrowing), an honest and disclosed asymmetry.

---

REVIEW-READY — this specification is ineffective until accepted under
AUTHORITY-ECOS-F-14-2-REVIEW-01.
