# WSG-RR01 - Registry Resolve Implementation - All Deliverables (Aggregate)

Commission: AUTHORITY-ECOS-F-17-WS-G-REGISTRY-RESOLVE-IMPLEMENTATION-01
Byte-faithful concatenation of RR-D1..RR-D7. Verification hash recorded in session-log, not here.

---

# RR-D1 — Resolution Design

> Commission: AUTHORITY-ECOS-F-17-WS-G-REGISTRY-RESOLVE-IMPLEMENTATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-REGISTRY-RESOLVE-IMPLEMENTATION-01-DISPOSITION-01)

## 1. Question of record

RegistryHub owns Meaning Stewardship through Registration, Definition Management, Revision Disclosure, Meaning Governance and Resolution. All Phase-1 capabilities are realised except Resolution. This deliverable records the design of the realised capability: deterministic resolution of registry entries into authoritative registry targets, per RR-1 through RR-7 of the commission.

Resolve means: **given an identifier, determine the authoritative registry target.** It does not mean Search, Inference, Discovery, Understanding or Recommendation (RR-6).

## 2. Design decisions of record

### D-1 — Verdict model: classification, not lookup

Resolve is an identifier classification operation, not an exact-reference lookup. Three structured verdicts are carried on `ResolveResult`:

```text
FOUND       exactly one authoritative target resolved
NOT_FOUND   the identifier matches no registry target
AMBIGUOUS   the identifier matches more than one target; no silent winner selected (CE-2)
```

NOT_FOUND and AMBIGUOUS are definitive, honest outcomes of the classification itself — they are verdicts, not errors.

Invalid identifiers are structurally different: an identifier that cannot be classified cannot produce a resolution posture at all, so invalidity is a typed ET-1 refusal (`F14-1-RESOLVE-IDENTIFIER`). This is a documented divergence from Query, whose absent reference is ET-2: Query performs an exact reference lookup, where absence is failure to find a known-shaped thing; Resolve classifies an identifier against the register, where "no target" and "no unique target" are determinate classification outcomes. The divergence is disclosed in the package header of record (`internal/registry/resolve.go`) and is behaviour, not doctrine amendment.

### D-2 — Identifier grammar (RR-1), verbatim

No trimming, no inference:

```text
CLASS/ID   qualified — exactly one separator, both segments non-empty,
           the class declared (RM-2 read path)
ID         bare — no separator, non-empty
otherwise  invalid — typed ET-1 (F14-1-RESOLVE-IDENTIFIER)
```

Undeclared classes and out-of-scope qualified identifiers also refuse typed (F14-1-CLASS / F14-1-SCOPE): scope constrains, never empowers (REG-6/REG-7).

### D-3 — Candidate population: canonical order only

Bare resolution scans `EnumerateAllState()` — the canonical listing, already in sorted order — and preserves that order in the match set. Zero matches → NOT_FOUND; one match → FOUND; more than one → AMBIGUOUS with the sorted competing set disclosed. No candidate is invented, expanded, ranked or filtered by relevance. This is the structural guarantee behind RR-6: the operation is a deterministic classification over register truth.

### D-4 — Found posture mirrors Query exactly

For a present reference, the FOUND posture reuses the Query posture machinery rather than inventing a parallel truth model:

| Posture field | Source |
|---|---|
| `State`, `Current` (tip) | `CurrentOf` |
| `RetiredBy`, `TombstoneFor` | canonical listing |
| `Superseded` | `ref != tip && TombstoneFor empty` |
| `Lineage` | `SpineOf` (root→tip) |
| `Document`, `DerivedFrom` | materialised **only** when `ChainActive` or the resolved ref is itself the tombstone |

The document materialisation rule is Query's current-truth rule verbatim, including the interior-ref behaviour: the served document is the **tip's** document even when the resolved reference is an interior (superseded) revision — resolution discloses posture; it never serves stale content as current truth (RR-D3 §4).

### D-5 — Deprecated determination (RR-3)

The registry lifecycle declares no separate deprecated state. The terminal postures are:

- **superseded-interior** — disclosed via `Superseded` with the current tip and lineage
- **retired** — disclosed via `State`/`RetiredBy` with the tombstone
- **resolved tombstone** — discloses itself as current truth of the retirement act

Revision disclosure (`RegisterRevision`) is carried on **every** verdict, per SP-4/RM-1.

### D-6 — Read-plane purity (RR-5)

`Resolve` holds no mutable state, consults no wall clock, no randomness and no environment, and writes nothing. The only records admitted anywhere in the evidence programme entered through the governed CLI write plane (RR-D6 §2). Zero-mutation is proven by digest manifest before/after (RRV-6).

### D-7 — Discovery isolation (RR-6)

Resolve shall Locate, Identify and Return. It shall not Search, Expand, Recommend, Infer or Discover. No resolve path invokes Pathfinder, generates candidates, ranks by relevance, or writes a discovery record. The boundary is structurally enforced and behaviourally proven in RR-D4.

### D-8 — Scoped views

`FamilyRegistry.Resolve` implements scoped resolution: qualified identifiers outside the family scope refuse ET-1 (`F14-1-SCOPE`); bare identifiers filter to the family's declared classes only. The unscoped surface requires declared classes (RM-2).

## 3. Rejected alternatives

| Rejected | Reason |
|---|---|
| NOT_FOUND/AMBIGUOUS as ET-2 errors | They are classification outcomes; erroring them would erase the RR-4 requirement that the caller distinguish which failure occurred from the verdict alone |
| Silent winner on ambiguity (first match) | Prohibited by CE-2; would introduce ordering-dependent truth |
| Ranking or relevance ordering of candidates | Discovery behaviour; prohibited by RR-6 |
| Trimming / normalising identifiers before grammar evaluation | Grammar is verbatim (RR-1); normalisation is inference |
| Separate truth model for resolve posture | Parallel truth models drift; Query posture is the accepted current-truth machinery |
| Persisting resolution outcomes | Resolve is stateless read plane (SP-2); outcomes are derivable on demand |

## 4. Traceability

```text
Finding:                                   Resolution is identifier classification, not reference lookup.
Evidence:  internal/registry/resolve.go header; resolve_test.go (NOT_FOUND/AMBIGUOUS as verdicts).
Determination:  Documented divergence from Query ET-2 behaviour.
Implication:    Callers distinguish failure kinds from the verdict itself (RR-4).

Finding:     Bare scan reads canonical sorted order.
Evidence:    resolveBare over EnumerateAllState; rrv3-01 sorted candidate disclosure.
Determination:  Deterministic candidate population.
Implication:    Replay equivalence and discovery isolation (RR-7, RR-6).
```

# RR-D2 — Resolution Contract

> Commission: AUTHORITY-ECOS-F-17-WS-G-REGISTRY-RESOLVE-IMPLEMENTATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-REGISTRY-RESOLVE-IMPLEMENTATION-01-DISPOSITION-01)

## 1. Core contract (RR-1)

```text
Resolve(identifier) → ResolveResult, error
```

Implemented on `*registry.Registry` (unscoped) and on `RegistryView` via `FamilyRegistry` (scoped). Outcomes:

| Outcome | Form | Exit discipline (CLI) |
|---|---|---|
| FOUND | verdict + posture + content per current-truth rule | exit 0 |
| NOT_FOUND | structured verdict, zero posture content | exit 1, loud stderr banner |
| AMBIGUOUS | structured verdict + sorted `Candidates`, no document | exit 1, loud stderr banner |
| INVALID | typed ET-1 refusal (`F14-1-RESOLVE-IDENTIFIER`, `F14-1-CLASS`, `F14-1-SCOPE`) | exit 1, no posture |

No silent fallback behaviour exists in any outcome path.

## 2. ResolveResult fields

```text
Identifier       the verbatim input identifier
Verdict          FOUND | NOT_FOUND | AMBIGUOUS
RegisterRevision governing register revision, disclosed on EVERY verdict (SP-4/RM-1)
Ref              resolved target (FOUND)
State            chain state of the resolved reference (FOUND)
Current          tip of the reference's chain (FOUND)
Superseded       resolved reference is an interior revision (FOUND)
RetiredBy        tombstone retiring the chain (FOUND, when retired)
TombstoneFor     target of the resolved tombstone (FOUND, when tombstone)
Candidates       sorted competing targets (AMBIGUOUS only)
Lineage          root→tip spine via SpineOf (FOUND)
DerivedFrom      typed Derived-From lineage of the served document (FOUND, when materialised)
Document         tip document, materialised only under the Query current-truth rule (FOUND)
```

NOT_FOUND and AMBIGUOUS carry definitive verdicts without content; only the AMBIGUOUS candidate set and `RegisterRevision` are disclosed.

## 3. Verdict semantics

- **FOUND**: exactly one authoritative target. Posture mirrors Query exactly (RR-D1 §D-4). Document materialises only when `ChainActive` or the resolved reference is itself the tombstone — a retired chain resolves to its tip posture without serving retired content as current.
- **NOT_FOUND**: qualified absent target, or bare identifier with zero matches. Definitive; never inferred, never fuzzy-matched.
- **AMBIGUOUS**: bare identifier matching more than one target. No silent winner selected (CE-2); the sorted candidate set is the disclosure.
- **INVALID**: the identifier cannot be classified — grammar violation, undeclared class, or out-of-scope qualified reference. Typed ET-1 refusal; no resolution posture exists.

## 4. Identifier grammar (RR-1, verbatim)

```text
CLASS/ID   qualified — exactly one "/", both segments non-empty, class declared
ID         bare — no "/", non-empty
otherwise  invalid → ET-1 F14-1-RESOLVE-IDENTIFIER
```

Evidence: `rrv2-03` (multi-slash `A/B/C` → F14-1-RESOLVE-IDENTIFIER), `rrv2-04` (undeclared class → F14-1-CLASS), `rrv2-05` (empty class segment → F14-1-RESOLVE-IDENTIFIER), `rrv2-06` (missing CLI argument → usage exit 2).

## 5. SDK contract (RR-8)

```text
Resolve(identifier)               → RegistryResolveResult, error
ResolveRevision(identifier)       → (RegisterRevision int, State string, Superseded bool, err)
ResolveLineage(identifier)        → (Lineage []RecordRef, DerivedFrom []RecordRef, err)
```

`RegistryResolveResult` mirrors the internal posture verbatim with verdict constants `ResolveFound` / `ResolveNotFound` / `ResolveAmbiguous`. `ResolveRevision` and `ResolveLineage` refuse **typed** on any non-FOUND verdict — the caller is never left guessing which failure occurred (RR-4). The SDK contract exposes no internal store semantics.

Evidence: `sdk/registry_test.go` `TestSDKRegistryResolve`, `TestSDKRegistryResolveRevisionLineage`, `TestSDKRegistryResolveCLIParity`; leg `rrv8-01-sdk-parity`.

## 6. Command surface (RR-9)

```text
lattice registry resolve <CLASS/ID | ID>
```

Read-plane only, revision-disclosed (`register revision N` on every banner), fail-closed (NOT_FOUND / AMBIGUOUS → exit 1 with loud stderr banner and sorted candidates; missing argument → usage exit 2). FOUND renders state, current, superseded/retired-by/tombstone posture, numbered lineage with root/tip roles, derived-from references and document byte count.

Golden output discipline is asserted by `cmd/lattice/registry_test.go` `TestRegistryResolveCommand` and `TestRegistryResolveAmbiguousCommand`, including read-plane audit before/after and ET-1 exit codes.

## 7. Error taxonomy of record

| Rule | Condition | Surface |
|---|---|---|
| `F14-1-RESOLVE-IDENTIFIER` | empty identifier; empty class/ID segment; >1 separator | ET-1, no posture |
| `F14-1-CLASS` | qualified identifier over undeclared class | ET-1, no posture |
| `F14-1-SCOPE` | scoped view, qualified identifier outside family scope | ET-1, no posture |
| lineage extraction | unparseable document / non-typed `Derived From` reference | ET-1 (`RuleClass`), fail closed |

NOT_FOUND and AMBIGUOUS are deliberately **not** in this table: they are verdicts on `ResolveResult` (RR-D1 §D-1).

## 8. Traceability

```text
Finding:      Every verdict discloses RegisterRevision.
Evidence:     rrv1-01..rrv4-03 all banners carry "(register revision 18)".
Determination: SP-4/RM-1 revision-disclosed dissemination preserved.
Implication:  Consumers identify governing revision without a second call.

Finding:      SDK refuses typed on non-FOUND for ResolveRevision/ResolveLineage.
Evidence:     sdk/registry.go refuse paths; TestSDKRegistryResolveRevisionLineage.
Determination: RR-4 fail-closed preserved at every contract layer.
Implication:  No silent fallback anywhere in the SDK surface.
```

# RR-D3 — Spine Resolution Model

> Commission: AUTHORITY-ECOS-F-17-WS-G-REGISTRY-RESOLVE-IMPLEMENTATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-REGISTRY-RESOLVE-IMPLEMENTATION-01-DISPOSITION-01)

## 1. SpineOf (RR-2)

`SpineOf(ref)` is realised additively in `internal/repository/chains.go` as the canonical resolution path for supersession identity:

```text
SpineOf(ref) → ([]store.RecordRef root→tip spine, ChainState, error)
```

Behaviour:

- absent reference → typed ET-2 refusal
- tombstone reference → single-element spine (the tombstone itself), state `RETIRED`
- otherwise → deterministic root→tip walk over the chain graph: resolve the chain root, then follow the unique successor edge from root until a tip carries no successors

The walk is deterministic: chains carry a single successor per revision by registry invariant, so the spine is a linear sequence with no branching, no ordering variance and no clock dependence.

## 2. Lineage disclosure in Resolve

Every FOUND result carries `Lineage` from `SpineOf`, rendered root→tip with root/tip roles:

```text
REGISTRY: RESOLVE FA-ASSERTION/asrt-rep-base-001 — FOUND (register revision 18)
  state: ACTIVE
  current: FA-ASSERTION/asrt-rep-succ-001
  superseded: true (resolved reference is an interior revision)
  lineage[0]: FA-ASSERTION/asrt-rep-base-001 (root)
  lineage[1]: FA-ASSERTION/asrt-rep-succ-001 (tip)
  document: 858 bytes
```

(rrv4-01, estate-superseded.) The resolved interior reference discloses: the authoritative current target (`current`), that the resolved reference is superseded, the full spine, and the tip document under the current-truth rule.

## 3. Revision-disclosed resolution (RR-3)

The three RR-3 cases and their disclosures:

| Case | Disclosure |
|---|---|
| Superseded definition | `Superseded: true` + `Current` (tip) + full spine; tip document served, not the stale interior document (rrv4-01) |
| Retired definition | `State: RETIRED` + `RetiredBy` tombstone + spine; no document served for the retired chain (rrv1-04, rrv4-02) |
| Resolved tombstone | `State: RETIRED` + `TombstoneFor` naming the retired root; the tombstone's own record is served as current truth of the retirement act (rrv1-03) |
| Derived definition | `DerivedFrom` typed references extracted from the served document (rrv4-03: `derived from: FA-ASSERTION/asrt-evidence-000`) |

**Deprecated**: the registry lifecycle declares no separate deprecated state; superseded-interior and retired are the terminal postures, both fully disclosed above. Resolution discloses posture; it never serves stale content as current truth.

## 4. DerivedFrom lineage — disclosure-only extraction

`derivedLineageOf` extracts the `Derived From` references of the served document via a shape-only envelope structure:

- **Disclosure-only**: it never asserts conformance of the reference set — conformance remains the generated validator's exclusive authority (ADR-0140 D-5)
- **Fail closed**: an unparseable document, or a lineage reference that is not a typed reference over an L1 identity (INV-9-L6: no persisted locator), refuses typed ET-1 — lineage cannot be honestly disclosed from an unparseable shape
- An absent lineage surface yields an empty set, never a conclusive nil-shape

## 5. Revision disclosure on every verdict

`RegisterRevision` is carried on every `ResolveResult` regardless of verdict (SP-4/RM-1). Every CLI banner discloses it:

```text
REGISTRY: RESOLVE <id> — <VERDICT> (register revision 18)
```

Evidence: rrv1-01 through rrv4-03, rrv7-02/04/06/08 — all banners carry `register revision 18`, matching the estates' governing register revision.

## 6. Deterministic identity of the spine

The spine is a pure function of register state: chain membership and successor edges are register truth; the walk order is forced by the single-successor invariant. `TestResolveDeterministicAcrossExecutions` and the replay battery (RRV-5) confirm identical lineage across executions and across estate copies.

## 7. Traceability

```text
Finding:      SpineOf is a linear root→tip walk forced by the single-successor invariant.
Evidence:     internal/repository/chains.go SpineOf; rrv4-01 two-element spine.
Determination: Spine resolution is deterministic without ordering rules beyond chain truth.
Implication:  RR-7 replay equivalence holds for lineage disclosure.

Finding:      Interior reference resolves to tip document with superseded posture.
Evidence:     rrv4-01 (active chain) and rrv4-02 (retired chain), both over the same base-001.
Determination: Current-truth posture preserved across both chain terminal states.
Implication:  Consumers never receive stale content presented as current truth.
```

# RR-D4 — Discovery Boundary Assessment

> Commission: AUTHORITY-ECOS-F-17-WS-G-REGISTRY-RESOLVE-IMPLEMENTATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-REGISTRY-RESOLVE-IMPLEMENTATION-01-DISPOSITION-01)

## 1. Question of record

RR-6 requires the implementation to demonstrate **Resolution ≠ Discovery**, preserving the accepted programme determination `Discovery Influence: NOT ESTABLISHED` (CF-PFR-2-DISPOSITION-01). Resolve shall Locate, Identify and Return; it shall not Search, Expand, Recommend, Infer or Discover.

## 2. Structural separation

| Axis | Resolve | Discovery (Pathfinder) |
|---|---|---|
| Operation | identifier classification over register truth | goal-ranked candidate generation over declared scope |
| Ordering | canonical listing order only | goal-token relevance ranking |
| Candidate set | the identifier's match set (0/1/N) | ranked candidates across the scope surface |
| Ambiguity | AMBIGUOUS verdict, no silent winner | candidates coexist by design |
| Absence | definitive NOT_FOUND verdict | ranked set over scope (goal absence is not refusal) |
| Writes | none (read plane, SP-2) | discovery record `FD-DISCOVERY-RESULT-RECORDS/…` persisted |
| Governance | none consulted | per-class authority consultation + B-7 visibility evaluation |
| Scope | declared register classes (RM-2) | realised discovery scope of record |

No resolve path invokes Pathfinder machinery, consults governance, or writes a discovery record. The separation is structural (different code paths, different output verbs) and behaviourally proven below.

## 3. Behavioural proof — RRV-7 legs (rrv7-01..08)

### 3.1 Distinct semantics on identical input (flat estate)

- **rrv7-01 (discovery, goal `rr-active-001`)**: ranked 3 candidates by goal relevance, persisted discovery record `FD-DISCOVERY-RESULT-RECORDS/rr-disc-001`, ordering digest `c08841b6…`, narrowing chain disclosed, exit 0.
- **rrv7-02 (resolve, `rr-active-001`)**: single FOUND verdict with posture and lineage, zero writes, exit 0.

Same estate, same identifier — **distinct semantics, distinct outputs**: 3 ranked candidates + a persisted discovery record vs one definitive posture.

### 3.2 Scope boundary (rrv7-03 / rrv7-04) — structural finding

Goal/identifier `rr-shared-001`, estate holding `rr-shared-001` in **both** FA-ASSERTION and FA-PERSPECTIVE:

- Discovery's realised scope of record is `FA-ASSERTION, FA-COLLECTION, FA-ENGRAM, FA-RELATIONSHIP` — **FA-PERSPECTIVE is excluded**. Discovery therefore ranks **1** candidate (the FA-ASSERTION record).
- Resolve classifies over declared register classes and discloses **2** competing targets → **AMBIGUOUS** (rrv7-04), refusing a silent winner.

This is a genuine semantic boundary, not a defect: resolve discloses register truth across declared classes; discovery operates within its declared realised scope. A consumer that trusted discovery's ranked set as authoritative resolution would silently lose the FA-PERSPECTIVE ambiguity — precisely the failure resolve exists to prevent.

### 3.3 Absent target (rrv7-05 / rrv7-06)

- Discovery with goal `rr-no-such-001`: empty ranked contribution, ranked set still returned over scope, no verdict, exit 0 — goal absence is a discovery input, not a refusal.
- Resolve `rr-no-such-001`: definitive `NOT_FOUND`, exit 1 — a determinate classification outcome.

### 3.4 Chain estate (rrv7-07 / rrv7-08) — structural finding

Goal/identifier `FA-ASSERTION/asrt-rep-succ-001` (a superseded interior revision over the rep chain):

- **Discovery fail-closed**: `designated candidate assertion://asrt-rep-base-001 failed resolution: resolution did not deliver content (estate inconsistency; fail closed)` — exit 1. Discovery's reference-resolution stage demands content for every designated candidate; an interior chain revision cannot deliver content as current truth, so discovery treats the estate as inconsistent and fails closed.
- **Resolve succeeds** (rrv7-08): FOUND with retired-chain posture (`state: RETIRED`, `retired by: FA-ASSERTION/asrt-rep-tomb-001`, two-element spine) — resolution delivers current-truth posture over chain revisions by design.

This is the second genuine boundary: discovery demands deliverable content per candidate; resolve discloses posture including supersession. The discovery fail-closed behaviour is correct under its own doctrine (it must not serve interior revisions as content); resolve's posture disclosure is correct under RR-3. Neither behaviour is a defect of the other.

## 4. Determination

```text
Resolution ≠ Discovery — demonstrated structurally and behaviourally.
Discovery Influence: NOT ESTABLISHED — preserved, and now sharpened:
  resolve contributes nothing to discovery candidate generation, ranking,
  or records; the two capabilities disagree productively at the scope and
  chain boundaries, which is incompatible with any shared causal path.
```

No resolve leg wrote any record (RRV-6); no discovery leg was influenced by resolve machinery.

## 5. Traceability

```text
Finding:      Discovery scope excludes FA-PERSPECTIVE; resolve discloses the cross-class ambiguity resolve finds.
Evidence:     rrv7-03 (1 ranked candidate) vs rrv7-04 (AMBIGUOUS, 2 candidates).
Determination: Genuine semantic boundary between declared register truth and realised discovery scope.
Implication:  Consumers must resolve, not discover, for authoritative targets — and ambiguity survives neither scope truncation nor ranking.

Finding:      Discovery fail-closes on interior chain candidates; resolve delivers posture.
Evidence:     rrv7-07 (exit 1, "resolution did not deliver content") vs rrv7-08 (FOUND, retired posture).
Determination: Boundary preserved without defect attribution in either direction.
Implication:  Chain-aware consumption goes through resolve; discovery's fail-closed discipline is unaffected.
```

# RR-D5 — Replay Assessment

> Commission: AUTHORITY-ECOS-F-17-WS-G-REGISTRY-RESOLVE-IMPLEMENTATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-REGISTRY-RESOLVE-IMPLEMENTATION-01-DISPOSITION-01)

## 1. Requirement of record (RR-7)

Equivalent registry state and equivalent identifier input shall produce equivalent resolution results. No acceptable variance across: identity, revision, lineage and outcome.

## 2. Determinism sources

`Resolve` is a pure function of register state:

- candidate population reads `EnumerateAllState()` — the canonical listing in sorted order; match order is inherited, not computed
- posture reads `CurrentOf`, the canonical listing's retirement disclosure, and `SpineOf` — all deterministic chain-graph walks (single-successor invariant, RR-D3 §6)
- `RegisterRevision` is a register constant disclosed on every verdict
- the operation holds no mutable state and consults no wall clock, no randomness, no environment (declared in the package header of record and honoured by construction)

Invalid paths are typed refusals on the verbatim identifier — no normalisation step that could introduce environment-dependent behaviour.

## 3. Replay evidence — RRV-5 (rrv5-01-replay-identity)

Method: both estates (`/tmp/rr-estate`, `/tmp/rr-estate-superseded`) were copied to `-replay` copies; the full battery was re-executed into `/tmp/rr-ev-replay` against the copies; every leg capture was compared byte-for-byte after normalising the estate-root path labels (`-replay` suffix) on both sides — the only pre-normalisation differences were the manifest label lines themselves.

```text
REPLAY IDENTITY: byte-identical across every leg capture; no acceptable variance
identity-exit=0
```

## 4. In-process determinism evidence

- `internal/registry/resolve_test.go` `TestResolveDeterministicAcrossExecutions`: identical results across repeated executions, including AMBIGUOUS candidate ordering and lineage.
- `sdk/registry_test.go` `TestSDKRegistryResolveCLIParity`: SDK and CLI produce equivalent resolution results for the same input.

## 5. Read-plane purity — RRV-6 (rrv6-01..03)

`shasum -a 256` digest manifests over both chain estates were captured before (rrv6-01) and after (rrv6-02) the resolve legs; the diff is empty (rrv6-03, exit 0). Zero registry mutations occurred during resolution — SP-2 stateless read plane and RR-5 read-plane purity are proven, not asserted.

## 6. Variance posture

| Dimension | Acceptable variance |
|---|---|
| Verdict | none |
| RegisterRevision | none |
| Ref / Current / State | none |
| Superseded / RetiredBy / TombstoneFor | none |
| Lineage order and content | none |
| Candidates set and order | none |
| DerivedFrom | none |
| Document bytes | none |
| CLI exit codes and golden output | none |

## 7. Boundary of this assessment

Replay here covers resolution determinism over fixed register state. Estate construction itself is outside scope: admissions run through the governed write plane with its own replay discipline, and estates were built once per battery run from identical crafted sources (RR-D6 §2), which is what makes the replay comparison well-formed.

## 8. Traceability

```text
Finding:      Full battery replay is byte-identical after estate-label normalisation.
Evidence:     rrv5-01; /tmp/rr-ev vs /tmp/rr-ev-replay cmp sweep.
Determination: RR-7 discharged with no acceptable variance on every dimension.
Implication:  Resolution outputs are recreatable from equivalent register state — no persistence of resolution outcomes is needed or permitted.

Finding:      Zero registry mutation across all resolve legs.
Evidence:     rrv6-01/02/03 identical digest manifests, diff exit 0.
Determination: SP-2 read plane purity proven behaviourally.
Implication:  Resolve cannot disturb replay of any other capability.
```

# RR-D6 — Evidence Corpus

> Commission: AUTHORITY-ECOS-F-17-WS-G-REGISTRY-RESOLVE-IMPLEMENTATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-REGISTRY-RESOLVE-IMPLEMENTATION-01-DISPOSITION-01)

## 1. Corpus of record

30 leg files under `/tmp/rr-ev/`, produced by `scripts-rr/build-estate.sh` and `scripts-rr/exercise.sh` against the lattice binary at `/tmp/rr-lattice`. Every registry admission in every estate ran through the governed CLI write plane.

## 2. Estates

| Estate | Contents |
|---|---|
| `/tmp/rr-estate` | rep chain A1: `asrt-rep-base-001` → (update) `asrt-rep-succ-001` → (removal) `asrt-rep-tomb-001`; standalone `rr-active-001` (Derived From `asrt-evidence-000`); shared pair `rr-shared-001` in FA-ASSERTION **and** FA-PERSPECTIVE |
| `/tmp/rr-estate-superseded` | same rep chain without the removal tombstone (interior superseded posture) |
| `/tmp/rr-estate-flat` | no chains (discovery comparison legs) |

Sources were crafted by identity substitution from byte-stable fixtures of record (generated fixture Supersedes stripped; perspective admitted Draft→Active with re-identification; envelope JSON via python3). No fixture of record was modified. Build log: `00-estate-build.txt`.

## 3. Leg inventory — RRV mapping

**RRV-1 Resolved definition**

| Leg | Capture |
|---|---|
| rrv1-01 | qualified active: `FA-ASSERTION/rr-active-001` FOUND, ACTIVE, lineage, derived-from, 698-byte document, exit 0 |
| rrv1-02 | bare active: `rr-active-001` FOUND (identical posture) |
| rrv1-03 | resolved tombstone: `asrt-rep-tomb-001` FOUND, RETIRED, `tombstone for: asrt-rep-base-001`, tombstone document served |
| rrv1-04 | retired-chain tip: `asrt-rep-succ-001` FOUND, RETIRED, `retired by: asrt-rep-tomb-001`, two-element spine, no document |

**RRV-2 Failure legs (incl. invalid family)**

| Leg | Capture |
|---|---|
| rrv2-01 | qualified absent: `FA-ASSERTION/rr-no-such-001` NOT_FOUND, exit 1 |
| rrv2-02 | bare absent: `rr-no-such-001` NOT_FOUND, exit 1 |
| rrv2-03 | multi-slash `A/B/C` → ET-1 `F14-1-RESOLVE-IDENTIFIER`, exit 1 |
| rrv2-04 | undeclared class `FA-NOSUCH/…` → ET-1 `F14-1-CLASS`, exit 1 |
| rrv2-05 | empty class segment `/rr-active-001` → ET-1 `F14-1-RESOLVE-IDENTIFIER`, exit 1 |
| rrv2-06 | missing CLI argument → usage failure, exit 2 |

**RRV-3 Ambiguous resolution**

| Leg | Capture |
|---|---|
| rrv3-01 | bare `rr-shared-001` AMBIGUOUS: 2 competing targets, sorted, no silent winner, exit 1 |
| rrv3-02 | qualified `FA-ASSERTION/rr-shared-001` FOUND (disambiguation) |
| rrv3-03 | qualified `FA-PERSPECTIVE/rr-shared-001` FOUND (disambiguation) |

**RRV-4 Revision-disclosed resolution**

| Leg | Capture |
|---|---|
| rrv4-01 | interior superseded: `asrt-rep-base-001` FOUND, `superseded: true`, current = tip, root→tip spine, tip document 858 bytes |
| rrv4-02 | retired chain: `asrt-rep-base-001` FOUND, RETIRED, retired-by + superseded + spine, no document |
| rrv4-03 | derived-from disclosure: `derived from: FA-ASSERTION/asrt-evidence-000` |

**RRV-5 Replay consistency** — rrv5-01: full battery re-run over `-replay` estate copies; byte-identical after estate-label normalisation; `identity-exit=0`.

**RRV-6 Read-only verification** — rrv6-01/02: digest manifests before/after resolve legs, identical; rrv6-03: diff exit 0.

**RRV-7 Discovery separation** — rrv7-01..08 (assessed in RR-D4): flat-surface pair, scope-boundary pair (discovery excludes FA-PERSPECTIVE → 1 ranked candidate vs resolve AMBIGUOUS over 2), absent-goal pair (ranked set vs NOT_FOUND), chain-estate pair (discovery fail-closed "resolution did not deliver content" vs resolve FOUND with retired posture).

**RRV-8 SDK verification** — rrv8-01: `go test -count=1` for `TestSDKRegistryResolve`, `TestSDKRegistryResolveRevisionLineage`, `TestSDKRegistryResolveCLIParity` — 3/3 PASS (timing normalised).

## 4. In-repo test battery (supporting evidence)

| Package | Resolve tests |
|---|---|
| `internal/registry/resolve_test.go` | 11 tests: qualified/bare found, superseded lineage, retired chain + tombstone, NOT_FOUND as definitive verdict, ambiguous sorted candidates, invalid identifiers fail typed, derived-from disclosure, determinism across executions, family scope constrains — plus estate-unchanged assertions |
| `sdk/registry_test.go` | 3 resolve tests (above) |
| `cmd/lattice/registry_test.go` | 2 tests: golden FOUND/interior-superseded/tombstone/exit-code matrix with read-plane audit, and AMBIGUOUS command behaviour |

Full suite `go vet` + `go test -count=1` over `./internal/registry/ ./sdk/ ./cmd/lattice/` green at execution time.

## 5. Corpus integrity

- All evidence is captured output, not transcribed.
- Estates were rebuilt from scratch (`rm -rf` at build start) — no leg reuses a mutated estate state.
- Replay copies were derived by `cp -R` from primary estates; the comparison sweep normalised only the estate-root path labels.
- No fixture of record (FX-A..F, EX-CONF, EX-EXCH, EX-LENS-101, EX-SUN) was regenerated or modified.

## 6. Traceability

```text
Finding:      Every RRV evidence family has captured legs, not assertions.
Evidence:     /tmp/rr-ev 30 files; mapping above.
Determination: Evidence corpus complete for RRV-1..8.
Implication:  RR-G8 acceptance battery is dischargeable from captured evidence alone.
```

# RR-D7 — Acceptance Report

> Commission: AUTHORITY-ECOS-F-17-WS-G-REGISTRY-RESOLVE-IMPLEMENTATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-REGISTRY-RESOLVE-IMPLEMENTATION-01-DISPOSITION-01)

## 1. Scope of record

Registry Resolve implemented as the final outstanding RegistryHub Phase-1 capability: `internal/registry/resolve.go` (core), `internal/repository/chains.go` (`SpineOf`, additive), `internal/registry/family.go` (scoped resolution), `internal/registry/registry.go` (`RegistryView` surface), `sdk/registry.go` (SDK contract), `cmd/lattice/registry.go` (`registry resolve`). No modification to Pathfinder, Synaptic, Synthesis, Tension, Governance, Trust model or LRV.

## 2. Release gates — RR-G1..G8

| Gate | Determination | Evidence |
|---|---|---|
| RR-G1 Resolve implemented | PASS | `internal/registry/resolve.go`; verdict model + grammar per RR-D1 |
| RR-G2 Spine resolution implemented | PASS | `SpineOf` additive in `internal/repository/chains.go`; RR-D3 |
| RR-G3 Revision disclosure implemented | PASS | `RegisterRevision` on every verdict; rrv1-01..rrv4-03 banners |
| RR-G4 Replay validated | PASS | rrv5-01 byte-identical replay; RR-D5 |
| RR-G5 Read-plane purity verified | PASS | rrv6-01..03 zero-mutation manifests |
| RR-G6 Discovery separation verified | PASS | rrv7-01..08; RR-D4 |
| RR-G7 SDK integration complete | PASS | `Resolve`/`ResolveRevision`/`ResolveLineage`; rrv8-01 3/3 PASS |
| RR-G8 Acceptance battery passing | PASS | RRT-1..10 below; in-repo tests green |

## 3. Acceptance tests — RRT-1..10

| Test | Determination | Evidence |
|---|---|---|
| RRT-1 Canonical definition resolves correctly | PASS | rrv1-01/02, rrv3-02/03, TestResolveQualifiedFound, TestResolveBareFound |
| RRT-2 Unknown identifier fails closed | PASS | rrv2-01/02, rrv7-06, TestResolveNotFoundIsDefinitiveVerdict |
| RRT-3 Invalid identifier fails closed | PASS | rrv2-03/04/05/06, TestResolveInvalidIdentifiersFailTyped |
| RRT-4 Ambiguous identifier disclosed correctly | PASS | rrv3-01/04, rrv7-04, TestResolveAmbiguousDisclosesSortedCandidates, TestRegistryResolveAmbiguousCommand |
| RRT-5 Revision lineage disclosed | PASS | rrv4-01/02/03, TestResolveSupersededDisclosesLineage, TestResolveRetiredChainAndTombstone, TestResolveDerivedFromDisclosed |
| RRT-6 Resolution is deterministic | PASS | rrv5-01, TestResolveDeterministicAcrossExecutions |
| RRT-7 Registry remains unchanged | PASS | rrv6-01..03, estate-unchanged test assertions, read-plane audit in CLI tests |
| RRT-8 SDK parity established | PASS | rrv8-01, TestSDKRegistryResolveCLIParity |
| RRT-9 Discovery influence not introduced | PASS | rrv7-01..08 (RR-D4); no resolve path writes discovery records or consults governance |
| RRT-10 SP-1..SP-6 remain satisfied | PASS | §4 below |

## 4. RegistryHub pattern dispositions (RRT-10)

| Pattern | Determination | Basis |
|---|---|---|
| SP-1 Stewardship Derivation | SATISFIED | All estate records admitted exclusively through the governed CLI write plane (registry create/update/remove, perspective import — 00-estate-build); resolve derives posture from stewardship-produced truth only |
| SP-2 Stateless Read Plane | SATISFIED | No mutable state in the resolve path; zero-mutation proven by digest manifests (rrv6) |
| SP-3 Governed Write Plane | SATISFIED | Resolve contains no write path; all admissions in the evidence programme ran through the governed plane |
| SP-4 Revision-Disclosed Dissemination | SATISFIED | `RegisterRevision` disclosed on every verdict including NOT_FOUND and AMBIGUOUS; spine and retirement posture disclosed on FOUND |
| SP-5 Fail Closed | SATISFIED | Invalid → typed ET-1; NOT_FOUND and AMBIGUOUS exit 1 with loud, distinguished banners; no silent fallback or inferred target anywhere |
| SP-6 Hybrid Surface Maturity | SATISFIED | SDK and CLI parity proven (rrv8-01, TestSDKRegistryResolveCLIParity); CLI golden-output discipline asserted |

## 5. Structural findings of record

1. **Scope boundary (rrv7-03/04)**: discovery's realised scope excludes FA-PERSPECTIVE; resolve discloses the full cross-class AMBIGUOUS verdict. Resolve discloses register truth across declared classes; discovery operates within its declared realised scope. Genuine semantic boundary, not a defect.
2. **Chain boundary (rrv7-07/08)**: discovery fail-closes on interior chain candidates ("resolution did not deliver content — estate inconsistency; fail closed"); resolve delivers current-truth posture with supersession disclosure. Neither behaviour is a defect of the other; chain-aware consumption goes through resolve.
3. **Verdict/error divergence from Query**: NOT_FOUND/AMBIGUOUS are verdicts (Resolve classifies); invalid identifiers are ET-1 refusals. Documented in the package header of record; behaviour, not doctrine amendment.

## 6. Cross-mapping — earlier REALISATION-01 framing

The earlier instrument (AUTHORITY-ECOS-F-17-WS-G-REGISTRY-RESOLVE-REALISATION-01) framed deliverables RR-D1..D7, evidence RRV-1..6 and acceptance AC-RR-1..7. The IMPLEMENTATION-01 set is authoritative; the mapping:

| REALISATION-01 framing | IMPLEMENTATION-01 realisation |
|---|---|
| RR-D1 Resolution Design | RR-D1 (this corpus) |
| RR-D2 Contract Specification | RR-D2 |
| RR-D3 Boundary Analysis | RR-D4 (Discovery Boundary Assessment) |
| RR-D4 Replay Assessment | RR-D5 |
| RR-D5 Pattern Compliance Review | RR-D7 §4 (SP-1..SP-6 dispositions) |
| RR-D6 Evidence Corpus | RR-D6 |
| RR-D7 Acceptance Report | RR-D7 (this document) |
| RRV-1..6 evidence families | preserved verbatim; extended with RRV-7 (discovery separation) and RRV-8 (SDK parity) per IMPLEMENTATION-01 |
| AC-RR-1 targets resolvable | RRT-1 PASS |
| AC-RR-2 explicit failures | RRT-2/3 PASS |
| AC-RR-3 revision disclosures preserved | RRT-5 PASS |
| AC-RR-4 replay reproducible | RRT-6 PASS |
| AC-RR-5 discovery excluded | RRT-9 PASS |
| AC-RR-6 patterns satisfied | RRT-10 PASS (§4) |
| AC-RR-7 Phase-1 scope complete | §7 below |

## 7. Closure objective

Upon Authority disposition, the programme may state:

```text
RegistryHub
  DEFINED · ACCEPTED · REALISED · ACCEPTED
  Phase-1 Scope: COMPLETE
```

Registry Resolve is removed from the WS-G execution backlog. This commission completes RegistryHub Phase-1 only; WS-S Trust Fabric, Governance Stewardship, P5 Service Interfaces (AG-4-blocked) and Iceberg Preservation remain separate programme activities per TRANCHE-BOUNDARY-DISPOSITION-01.

## 8. Residual obligations

None within commission scope. Delivered artefacts awaiting disposition: RR-D1..D7 (this corpus) and the aggregate `WSG-RR01-ALL_DELIVERABLES.md`.

## 9. Determination

```text
Registry Resolve: EXECUTED — evidence complete, all gates and tests PASS.
Awaiting: AUTHORITY DISPOSITION on AUTHORITY-ECOS-F-17-WS-G-REGISTRY-RESOLVE-IMPLEMENTATION-01.
```
