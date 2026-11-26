# Implementation Discovery Package — Registry Architecture Implementation Assessment
## CAND-0160 Discovery Package (Deliverable D-IMP-1)

**Programme:** REGISTRY-ARCHITECTURE
**Phase:** Architecture Realisation
**Assessment:** IMP-01 — Registry Architecture Implementation Assessment
**Artefact:** CAND-0160-registry-implementation-assessment-discovery-package.md
**Commission Deliverable:** D-IMP-1 (Implementation Discovery Package) per AUTHORITY-IMP-01-COMMISSION-01 §4
**Status:** SUBMITTED
**Date:** 2026-11-26
**Executor:** ZED
**Tech Lead:** Authority

**Provenance:**
- Origin: REGISTRY-ARCHITECTURE / Architecture Realisation / AUTHORITY-IMP-01-COMMISSION-01, issued under AUTHORITY-PROGRAMME-DIRECTION-01 (Architecture Corpus FROZEN for implementation analysis)
- Consumes: AUTHORITY-PROGRAMME-DIRECTION-01; REGISTRY-ARCHITECTURE-CORPUS-SUMMARY; ADR-0151..0159 (docs/adr/); read-only inventories of /Users/calum.shaw-mackay/dev/lattice and /Users/calum.shaw-mackay/dev/chorais/chorais/ (static evidence pass; no code executed; no files modified)
- Disposition Authority: external

**Voice note.** This package discovers and records. It determines
nothing. All postures herein are discovery classifications for the
Authority's disposition at the Implementation Assessment Submission
Review.

**Assessment posture.** Static, read-only evidence pass. No build,
test execution or runtime instrumentation was performed; postures are
derived from read code and contract files only, with line-locator
evidence. The corpus (ADR-0151..0159) is FROZEN per
AUTHORITY-PROGRAMME-DIRECTION-01 and is treated as the fixed
assessment baseline; nothing herein redefines architecture
(AC-IMP-8).

---

# 1. Purpose

This package fulfils the discovery stage of the commissioned
sequence:

```text
Discover   →  this package (D-IMP-1)
Analyse    →  CAND-0160 analysis package (D-IMP-2)
Assess     →  CAND-0160 conformance report (D-IMP-3)
```

It contains, per commission §4:

```text
Implementation Inventory   (§3)
Architecture Mapping       (§4)
Evidence Matrix            (§5)
```

against the governing questions IQ-1..IQ-10 (commission §2), for
both mandated targets: Lattice and Chorais.

---

# 2. Doctrine Consumption Summary

The assessment baseline is the frozen corpus:

```text
ADR-0151  Registry Identity Model
          identity = namespace + name + version; independent of
          location/address/authority/topology
ADR-0152  Registry Addressability Model
          identity → reference → locator → discovery expression;
          designation ≠ authority grant; scope non-widening;
          fabric-scope designation = only adopted sub-lattice model
ADR-0153  Registry Resolution Model
          resolution = authority consultation; RG-1..RG-5;
          RG-6 REJECTED; scope shall not widen; failure ownership
          precedence; typed fail-closed conditions-not-records
ADR-0154  Declaration Admission Governance
          construct → ingest → validate → arbitrate → coerce;
          governance first, fail-closed; distinct from
          discovery/resolution/trust/compatibility
ADR-0155  Federation Architecture Model
          FED-4 per-interaction test; Authority Domains only;
          Multi-Authority Peer sole topology; never-transfer triad;
          visibility federates; replication ≠ federation
ADR-0156  Registry Discovery Model
          discovery = candidate knowledge construction;
          governance filter → collection filter → discovery
          execution → candidate set; discoverable ⊆ visible ∩
          operation scope; visibility precedes discoverability
ADR-0157  Trust And Provenance Model
          trust = local evaluation posture, evaluated never
          propagated; Layer A authority trust / Layer B use trust;
          six-element provenance chain; provenance federates,
          trust remains local
ADR-0158  Family Governance Model
          family = declared governance grouping; membership
          establishes structure only; Governs/Holds/Participates/
          Peers-With; families own nothing; TM-1/FM-7/TP-1/TP-3/FM-5
ADR-0159  Family Federation Model
          structural participation only; establishes no capability;
          families neither lattice nor sub-lattice in the authority
          sense; flattening not architectural; visibility/candidate
          knowledge may be held locally, authoritative state never
```

Corpus principles applied cross-cuttingly:

```text
P-1   Authority is local
P-2   Trust is local
P-3   Visibility is not authority
P-4   Participation is not trust
P-5   Provenance is not trust
P-6   Membership is not trust
P-7   Structure is not capability
P-8   Topology is not authority
P-9   Evaluation determines meaning
P-10  Architecture determines semantics, not mechanisms
```

---

# 3. Implementation Inventory

## 3.1 Lattice

```text
Repository:  /Users/calum.shaw-mackay/dev/lattice
Language:    Go 1.26 (module github.com/chorais/lattice)
             deps: pgx/v5, yaml.v3, modernc.org/sqlite
Scale:       ~727 Go/YAML files, ~44.6k lines of Go
What it is:  the ECOS-F knowledge fabric — record-authoritative
             persistence and governance for canonical knowledge
             records (FA-ASSERTION, FA-RELATIONSHIP, FA-COLLECTION,
             FA-ENGRAM, FA-PERSPECTIVE, FA-LENS,
             FA-UNDERSTANDING-EVENT) plus governance/trust/bridge
             (FB), lifecycle (FC), discovery/exchange (FD) and
             observation/evolution (FE/FF) cohorts.
Own corpus:  ADR-0115..0144 — NOT ADR-0151..0159; Tranche A
             standing pauses explicitly exclude Federation/Mesh
             runtimes.
Layout:      cmd/ (lattice, restartcheck, conformance, certify,
             registergen, behaviourgen, semantic-matrix);
             internal/ (assertion, assessment, behaviour,
             contract/gen, determination, discovery, evolution,
             fabric, harness, identity, invocation, query,
             registergen, restart, semantic, store[+fs/sqlite/
             postgres]); contracts/ (register.yaml rev 11 +
             families/ F-A..F-F); tests/ (per-WP fixtures +
             regeneration gate).
Key note:    Lattice is assessed as a MIGRATION TARGET against the
             Registry Architecture corpus, not as its governing
             corpus. The registry seam already exists as a
             fail-closed stub recognising chorais:// and plugins://
             FROM targets.
```

## 3.2 Chorais

```text
Repository:  /Users/calum.shaw-mackay/dev/chorais (application code
             under chorais/chorais/; .fugue/ governance records
             excluded from assessment scope)
Language:    Python ≥3.10 (package chorus-runtime v0.1.0)
Scale:       ~590 Python files
What it is:  a governance-first deterministic execution engine for
             the Chord language — Chord compiler pipeline
             (grammar → AST → IR → EffectiveIR), capability-based
             provider binding, strict replay semantics, MCP
             integration, SvelteKit operator dashboard (Presence).
Layout:      registry/ (BaseCategoryRegistry substrate);
             core_identity.py; registry_entry_boundary_adapter.py;
             registry_errors.py; discovery_security_gate.py;
             registry_provenance_attacher.py;
             governance_metadata_family.py; execution/ (hub.py
             2955 ln; discovery.py 3297 ln; admission_contract.py;
             admission_runtime.py; registry.py distributed state;
             distributed_registry_sync_engine.py;
             federation_metadata_bridge.py; evaluators/); cluster/,
             providers/, memory/, ingress/, governor/, pipes/
             (category registries); routing/ (distributed router);
             natos/ (persistence/envelopes); governance/ (ops);
             cli/ (registry inspector); tests/ (~134 test files/
             dirs incl. unit, admission, integration, golden).
Key note:    two registry generations coexist (BaseCategoryRegistry
             generation vs older plain-dict registries in
             ingress/ and governor/); two DIFFERENT copies of
             registry_entry_boundary_adapter.py exist (root vs
             execution/).
```

---

# 4. Architecture Mapping

Posture classes: IMPLEMENTED / PARTIALLY IMPLEMENTED /
NON-CONFORMANT (construct exists, contradicts doctrine) / NOT
IMPLEMENTED (construct absent). Full evidence in §5.

## 4.1 Lattice

```text
ADR-0151 Identity ................. PARTIALLY IMPLEMENTED
  identity = {contract class, ULID}; location-independent,
  immutable, supersede-not-update; namespace + name + version
  ABSENT; "version" exists only as register revision

ADR-0152 Addressability ........... PARTIALLY IMPLEMENTED
  identity → reference layer implemented (RecordReference
  universal edge encoding); locator layer ABSENT;
  authority designation ABSENT as construct (governance
  authority enums + "attribution is never an authority
  grant" invariant present); fabric-scope designation
  absent; Mesh visibility reserved/inactive

ADR-0153 Resolution ............... PARTIALLY IMPLEMENTED
  resolution = per-execution revalidated consultation of
  the authoritative local store; registry-mode (chorais://,
  plugins://) resolution is an explicitly fail-closed stub;
  register-revision pinning per executor (RG-analogues,
  structural); typed fail-closed ET-1/ET-2 taxonomy;
  content-free denial records; no RG-6-like federated
  resolution runtime

ADR-0154 Admission Governance ..... PARTIALLY IMPLEMENTED
  admission-governance-first fail-closed is the dominant
  pattern across all executors; NO named
  ingest→validate→arbitrate→coerce pipeline; no coercion
  stage (invalid input degrades, never coerced)

ADR-0155 Federation ............... NOT IMPLEMENTED (runtime)
  sole implemented topology = single local authority domain;
  no per-interaction FED-4 analogue; exchange/bridge/mesh
  contract schemas exist INERT (no handlers, no invocation
  kinds) and are doctrine-aligned at schema level (response
  content never-block excludes trust verdicts, content
  copies, governance acts); bridge invariant "agreement is
  evidence, never authority transfer"; BOUNDARY trust
  refuses transfer; default-deny cross-organisational

ADR-0156 Discovery ................ IMPLEMENTED (local scope)
  full governed pipeline: scope gate → bounded canonical
  enumeration → retrieval + realised view → visibility gate
  per candidate (B-7 consumed) → Layer-2 evaluation →
  canonical ordering → record build → persistence →
  round-trip verification; discoverable ⊆ visible enforced
  structurally; results are RecordReferences only (never
  copies/interpretations); provenance extended with
  Match/Scope/Filter trail; requester-relative visibility
  at access, never cached; Distributed/Federated surfaces
  schema-only (NOT IMPLEMENTED); aggregated = ALPHA-DEMO
  rendering (implementation-class, conformant posture)

ADR-0157 Trust And Provenance ..... PARTIALLY IMPLEMENTED
  trust local, evaluated at use, never cached, never
  granted (assess and propose only); symmetric/transitive
  inference refused; Layer A (authority trust) ABSENT
  (single posture layer); provenance: lineage availability
  modelling present, records carry Provenance
  StructuredRecords; six-element chain NOT enumerated
  (authority origin/domain/delegation/integrity context
  absent); trust verdicts excluded from exchange carriage

ADR-0158 Family Governance ........ NOT IMPLEMENTED
  "family" = contract-register grouping (F-A..F-F), not a
  declared governance grouping; no Governs/Holds/
  Participates/Peers-With constructs; no family boundary
  or family governance structure; FA-COLLECTION curation
  membership is typed/fail-closed and "never a mutation,
  an ownership grant or an authority grant" (spirit-
  conformant but governs collections, not families);
  families own nothing (conformant by absence)

ADR-0159 Family Federation ........ NOT IMPLEMENTED
  no family structure crosses any boundary (no boundary-
  crossing runtime); flattening absent (0 hits); replication
  absent — all providers declare SupportsReplication: false
  ("declared honestly through Capabilities"); conformant
  by absence
```

## 4.2 Chorais

```text
ADR-0151 Identity ................. PARTIALLY IMPLEMENTED
  identity structured as category:namespace:name@version,
  location-independent, hashed identity contracts
  (x13.core.identity.v1); DIVERGENCES: silent version
  defaulting to "1.0" when absent (not fail-closed);
  semver-variant identity aliasing on register (one
  identity, multiple dict keys); identity embeds adapter
  fingerprint + metadata snapshot (content-addressed
  contract rather than pure triple)

ADR-0152 Addressability ........... NOT IMPLEMENTED
  no identity → reference → locator → discovery-expression
  layer anywhere (0 hits for locator/discovery expression);
  authority designation absent — closest analogue is a
  hard-coded trusted-authority name allowlist
  {"chorus-stdlib", "chorus-runtime", "workspace-root",
  "registry-hub"} consumed by trust classification; no
  designation-not-grant machinery; no scope non-widening;
  no fabric-scope model

ADR-0153 Resolution ............... PARTIALLY IMPLEMENTED (local)
                                   NON-CONFORMANT (distributed)
  local: registry dict lookup (local registry = local
  authority, arguably conformant for single runtime);
  typed fail-closed failures present at gate/admission
  layer, absent at resolution layer (plain KeyError);
  RG-1..RG-5 ABSENT (no consultation construct anywhere);
  distributed: content-equality replication semantics
  ("Entry {id} content mismatch across nodes" violation)
  = resolution-by-copy, contradicting consultation
  doctrine

ADR-0154 Admission Governance ..... IMPLEMENTED (with caveats)
  governance-first fail-closed on both loader and register
  paths: security gate BEFORE ep.load(), admission gate
  before commit; pure deterministic admission contract;
  rotated decision log with replay oracle refs; legacy
  governance fields rejected with exception; coercion
  stages present (_coerce_category/_coerce_namespace);
  CAVEATS: ungoverned metadata contexts return
  allowed=True (fail-closed is conditional); no single
  named pipeline object (stages distributed across five
  modules)

ADR-0155 Federation ............... NON-CONFORMANT
  federation = per-entry metadata carriage + evaluator;
  locality/boundary checks per evaluation (directionally
  consistent with per-interaction testing); BUT
  participants are partitions/nodes, never Authority
  Domains; trust model is portable numeric trust_rank
  (0-7) per partition with cross-partition consensus as
  AVERAGE trust rank — incompatible with trust-remains-
  local; no FED-4 construct; no FF-8 precedence; hub is a
  strictly local immutable facade (not authority-bearing);
  mesh exists only as chaos-test tooling

ADR-0156 Discovery ................ NON-CONFORMANT
  "discovery" = loader ingestion of adapters into runtime
  registries (scan entry points → ep.load() → store in
  bucket; boundary label "discovery_ingestion") — the
  recorded historical divergence; no candidate knowledge
  construction; no visibility gating (0 hits); no
  governance/collection filter pipeline; no discovery
  surfaces; CandidateSet machinery exists but belongs to
  ADR-0104 resolution/selection, explicitly "candidate
  production remains with Matching"

ADR-0157 Trust And Provenance ..... NON-CONFORMANT
  trust IS evaluated locally (loader gate classification);
  BUT verdicts persist as portable state (security_contract
  on entries; federation_contract trust levels;
  source_trust_rank in distributed provenance with
  monotonicity rule; trust-ranked precedence ordering);
  trust travels INSIDE provenance (ProvenanceMetadata.
  trust_level, default "AUTHORIZED"); FOUR distinct trust
  vocabularies coexist; remote federated evaluation reads
  carried trust metadata; provenance chains merge/extend
  (directionally conformant) but six-element chain absent;
  provenance attacher module is PRODUCTION-UNWIRED (only
  importer is its test)

ADR-0158 Family Governance ........ NOT IMPLEMENTED
  governance_metadata_family.py is a governance-METADATA
  schema family (naming divergence, not family governance);
  no declared membership/boundary/structure; no Governs/
  Holds/Participates/Peers-With; "family" hits are error-
  code families, schema-version families and query concept
  families; family-ownership remnants have NO code carrier
  (historical position already removed)

ADR-0159 Family Federation ........ NOT IMPLEMENTED (family)
                                   NON-CONFORMANT (replication)
  family federation absent (families absent); flattening
  hits are data canonicalization only (no hierarchy
  flattening); DISTRIBUTED SUBSTRATE IS REPLICATION-FIRST:
  gossip-based registry synchronization ("maintaining
  registry consistency across distributed partitions"),
  apply_distributed_registry_update copies entry payloads
  into node state, consistency = identical entry content
  on all nodes, replication_factor and
  consistency_level:"eventual" surfaced in the CLI
  inspector — contradicts authoritative-state-never-
  replicates and the visibility-first model
```

## 4.3 Superseded-Doctrine Remnant Register (IQ-8)

```text
CLASS                          LATTICE         CHOR AIS
(a) Family ownership           absent          absent (no carrier)
(b) Trust propagation          absent          FOUND — multiple
    (one observation:                            carriers (security_
    FB-TRUST-POSTURE-RECORD                      contract, provenance
    persists Trust Level                         trust_level, source_
    as declared state —                          trust_rank, trust_
    determination needed)                        rank consensus avg)
(c) Topology-as-authority      inert vocabulary  not found (caveat:
                               remnants (mesh/    "registry-hub" token
                               bridge/exchange    in trusted-authority
                               schemas, all       allowlist — intent
                         handler-less/inactive)   undeterminable)
(d) Flattening assumptions     absent          absent (canonicaliz-
                                               ation-only hits)
(e) Replication of             absent          FOUND (gossip sync,
    authoritative state        (SupportsReplic-  content-equality,
    ation:false everywhere)     payload copy,
                                                  eventual consistency)
(f) Resolution-by-copy         absent          FOUND (structurally;
                                                  all reads local/distributed
                                                  stored state; no
                                                  consultation layer)
(g) Discovery-as-ingestion     n/a             FOUND (the recorded
    divergence, boundary label
    "discovery_ingestion")
```

---

# 5. Evidence Matrix

## 5.1 Lattice evidence

```text
L-1   go.mod:1–9 — module github.com/chorais/lattice, Go 1.26,
      deps pgx/v5, yaml.v3, modernc.org/sqlite
L-2   README.md:10–22 — own corpus ADR-0115..0144; Tranche A
      pauses exclude Federation/Mesh runtimes
L-3   internal/store/store.go:136–140 — RecordRef identifies by
      contract class + record identity (IR-1); identity
      independent of storage location
L-4   internal/identity/ulid.go:25–47 — 26-char Crockford ULID;
      lowercase rejected never normalised
L-5   internal/assertion/path.go:94–122 — supersede-not-update;
      :140–161 ULID admission policy; :215–219 envelope
      revision/type/object
L-6   contracts/register.yaml:29,38–42,89 — register revision 11;
      supported_revisions 1..11; revision fail-closed admission
L-7   internal/fabric/fabric.go:165–174 — RecordReference
      {target_class, identifier} universal edge encoding
L-8   contracts/families/fa-knowledge.yaml:88,1162 — locator only
      as prose ("provenance-grade locators, not contracted
      references"); fc-lifecycle-preservation.yaml:477
L-9   internal/determination/determination.go:21–25 — governance
      authority class enums; :61–66 "attribution provenance is
      never an authority grant (INV-5)"
L-10  internal/behaviour/visibility.go:108–120 — Mesh visibility
      reserved, fails closed; registergen/generate.go:1329
      "Mesh-reserved visibility is inactive (ADR-0136 D-5)"
L-11  internal/query/query.go:48–51 — registry-mode FROM targets
      (chorais://, plugins://) recognised and fail closed
      explicitly (§16); §18.3 posture preserved
L-12  internal/query/query.go:188–224 — Stage 2 re-enumeration and
      per-execution revalidation; :212–215 layer-1 revalidation;
      :70,112–115 RegisterRevision pinning
L-13  internal/discovery/discovery.go:43,76–79 — revision pinning;
      :144–257 governed pipeline in order; :150–161,259–271 scope
      gate + content-free denial records (:16–20)
L-14  internal/discovery/discovery.go:196–217 — visibility gate
      per candidate consuming B-7 ACCESS; denials counted, never
      content-identified
L-15  internal/discovery/record.go:66–96 — results are
      RecordReferences only; :129–141 Provenance surface
      (Match Basis / Scope Basis / Filter Trail);
      fd-discovery-exchange.yaml:129–135,157 contract fields,
      Scope never widens visibility
L-16  internal/behaviour/visibility.go:14–29,76–78,193–227 —
      visibility evaluated at access, never cached; monotonic
      narrowing along member paths, no rescue
L-17  internal/behaviour/behaviour.go:222–258 — behaviour handler
      table: no exchange/federation/bridge/mesh handlers;
      :269–343 five ordered fail-closed admission gates
L-18  internal/invocation/invocation.go:29–39,112–118 — invocation
      kinds discovery/query/assess/propose/determine/foundation
      only; unrealised kinds degrade ErrNotRealised
L-19  contracts/families/fd-discovery-exchange.yaml:989+ —
      FD-EXCHANGE-RECORDS kinds (Exchange Request/Directive/
      Response/Boundary Evaluation/Unavailability/Denial);
      Response Content value_rule never-block: never knowledge
      content copies, mutations, governance acts, interpretations,
      trust verdicts, acceptance decisions or live context state
L-20  contracts/families/fb-governance-trust-bridge.yaml:551,675,
      810 — FB-BRIDGE-LATTICE-AGREEMENT / PER-LEG-POSTURE /
      GOVERNANCE-AND-LIFECYCLE record classes; INV-4 "the
      agreement is evidence, never authority transfer — bridging
      never delegates governance authority between estates";
      INV-2/INV-3 ownership posture closed enum, joint-deadlock
      fail-closed
L-21  internal/behaviour/trust.go:14–19 — trust evaluated at use,
      binds to decision event, never cached past it; :31–32 trust
      never granted (assess/propose only); :100–106 structural
      no-cache enforcement; :289–316 INHERIT violates symmetry/
      transitivity; :323–337 BOUNDARY refuses ("trust is not
      transferable: the posture never crosses a bridge as
      transferable authority … cross-organisational exchange is
      default-deny")
L-22  trust.go:47–51,230–257 — lineage availability Full/Partial/
      Unavailable with fail-closed precedence
L-23  fb-governance-trust-bridge.yaml:173+ — FB-TRUST-POSTURE-
      RECORD persists Trust Level as record state; trust.go:142
      reads "Trust Level" (observation, not classified remnant)
L-24  internal/query/outcome.go:39–77,133–160 — outcomes carry
      SHA-256 + reference-shaped results; denied counts never
      identify denied content; :151–159 AS scopes read stored
      document fresh within same execution (local-authority read)
L-25  internal/behaviour/collection.go:13–16,22–27,31–37,39–44,
      137–141 — membership typed from closed enum, "never a
      mutation, an ownership grant or an authority grant";
      "Mesh": true in scope set (reserved)
L-26  store providers fs.go:82, sqlite.go:130, postgres.go:140,
      store.go:123 — SupportsReplication: false everywhere,
      "declared honestly through Capabilities (IA-01 §14)";
      harness.go:21 / certify.go:69,162 certification stores
      non-authoritative scratch
L-27  internal/registergen/model.go:1–8,274–277 — register-
      derivation coupling; class-ID family prefix "is namespace,
      not type name"; generate.go:1228–1233 determined-no-
      derivation guard
L-28  tests/contracts_test.go:15–18 — regeneration gate;
      internal/query/query.go:156–163 FROM-scheme family-prefix
      derivation
L-29  repo-wide grep flatten (Go/YAML, case-insensitive): 0 hits
L-30  README.md:24–35 — WP-01-era layout doc drift (internal/record/
      does not exist)
```

## 5.2 Chorais evidence

```text
C-1   README.md:1–42; pyproject.toml:1–24 — governance-first
      deterministic Chord execution engine; package chorus-runtime
      v0.1.0, Python ≥3.10
C-2   chorais/core_identity.py:88–100 — canonical_entry_identity
      = f"{category}:{name}@{version}"; split_name_and_version
      SILENT DEFAULT "1.0" when version absent
C-3   core_identity.py:122–138 — build_identity_contract:
      canonical_id, category, name, namespace, adapter
      fingerprint, metadata snapshot; schema x13.core.identity.v1;
      SHA-256 payload hash; no address/locator keys in payload
C-4   chorais/registry_entry_boundary_adapter.py:52–71 — frozen
      RegistryEntry (id, category, namespace, version:
      SemanticVersion); namespace restricted to {stdlib, plugins,
      workspace, scena}; :420–452 _coerce_category/_coerce_namespace
C-5   chorais/registry/base_registry.py:216–292 — register:
      validate → normalise → protection defaults → guards →
      config requirements → identity contract → metadata
      extensions → commit; :280–288 SEMVER-VARIANT ALIASING
      (re-register researcher@1.0 as researcher@1.0.0);
      :294–348 get/get_entry; :310–320 plain KeyError on miss
C-6   chorais/discovery_security_gate.py:293–372 — _classify_
      trust_level/_classify_signature_status/_classify_tamper_
      status (LOCAL trust evaluation); :100–123
      DiscoverySecurityMetadata.canonical_payload() serialises
      trust_level + federation_trust_anchor (PORTABLE verdict);
      :214–216 hard-coded trusted-authority allowlist
      {"chorus-stdlib","chorus-runtime","workspace-root",
      "registry-hub"}; :412 signature_authority; :424–471
      X8412–X8415 severities; :661–670 ACCEPT/WARN/BLOCK/
      FAIL_CLOSED mapping; :884–896 _TRUST_RANK overlay rule
      ("Overlay cannot elevate trust above base")
C-7   chorais/execution/discovery.py:1–29 — RegistryExtension
      Loader/RuntimeRegistryHubBuilder "auto-discovery extension
      points"; :263–299 scan_entry_points over chorus.* groups;
      :332–374 security gate BEFORE ep.load() (rejection =
      X8419 + RegistryDiscoveryError); :376 ep.load();
      :379–420 admission gate before commit; :484 security_
      contract attached; :500–508 federation metadata attached;
      :550 adapter stored in bucket; :346,396,453,468,540
      boundary label "discovery_ingestion"
C-8   chorais/execution/admission_contract.py:36–102,105–133 —
      pure deterministic admission contract; :50–57 UNGOVERNED
      metadata contexts return allowed=True (conditional fail-
      closed); chorais/execution/admission_runtime.py:25–27,160–
      213 — diagnostic codes X9.E001/E002, X9.E003-5; rotated
      decision log with replay oracle refs
C-9   chorais/governance_metadata_family.py:6,16–39,65–102 —
      governance-METADATA schema family chorais-governance:1.0.0;
      legacy fields REJECTED with exception (naming divergence)
C-10  chorais/registry_provenance_attacher.py:12–14,46–63,55,107–
      114,122,135–200,264–276,357–376 — ProvenanceMetadata with
      trust_level DEFAULT "AUTHORIZED" (trust INSIDE provenance);
      source/source_type/source_uri/import_chain/
      transformation_chain/hashes; merge extends chains;
      validation incl. trust-level enum; compute_provenance_hash;
      ONLY importer = tests/unit/test_registry_provenance_
      attachment_x72.py (PRODUCTION-UNWIRED)
C-11  chorais/execution/registry.py:228–229,260–264,326,357–411,
      393–394,440–461 — RegistryEntrySourceProvenance.source_
      trust_rank int 0..7; DistributedRegistryState.node_id/
      partition_id; trust-rank stamped from node; apply_distributed_
      registry_update COPIES payloads into node state;
      "Trust rank decrease not allowed" monotonicity rule;
      consistency = IDENTICAL entry content across nodes
C-12  chorais/execution/distributed_registry_sync_engine.py:1–7,
      31–47 — gossip-based registry synchronization protocol;
      RegistrySyncProtocol gossip_fanout, version_vector_size
C-13  chorais/execution/federation_metadata_bridge.py:20,25–53,
      239–405,416–435,466–494,541–547 — federation_contract with
      federation_boundary "local", precedence_policy
      "local-default"; DistributedFederationContext trust_rank
      0..7 per partition; cross-partition gating by rank
      thresholds; CONSENSUS = AVERAGE trust rank across
      partitions ("Average trust rank below minimum")
C-14  chorais/execution/evaluators/federation.py:37–46,83–236,
      196–236 — _TRUST_RANK scale incl. external:3, partner:4;
      per-evaluation locality enforcement X7F10–X7F13, cross-
      workspace X7F30+; remote_trust read from CARRIED node/
      provenance metadata
C-15  chorais/execution/evaluators/precedence.py:258–262 —
      trust_priority = -trust_rank(candidate.trust_level)
C-16  chorais/execution/hub.py:1–11,39–131,1737,1764,1789 —
      RuntimeRegistryHub strictly local immutable facade;
      ten-plus interleaved concerns imported; hub accessors
      return stored entries
C-17  chorais/execution/candidate_set_contract.py:1–23,70–71,
      111–138 — CandidateSet lifecycle (ADR-0104 concern);
      "Candidate production remains with Matching"
C-18  chorais/execution/collection_semantics.py:213–237,291–300 —
      MemberView.family constrained to QUERY_SURFACE_CONCEPT_
      FAMILIES (concept families, not governance families)
C-19  chorais/cli/registry_inspector.py:27–28,100–103,264–285 —
      trust_rank float on entries; replication_factor,
      consistency_level "eventual"; show_trust_ranks
C-20  repo-wide grep locator/Locator/discovery_expression/
      visibility/discoverable across chorais/chorais/**/*.py:
      no registry-related matches
C-21  grep RG-[0-9]/FED-4/FF-8/Authority Domain in chorais/
      chorais/: no matches
C-22  grep flatten: data canonicalization only (runtime/
      governance_profile_introspector.py:173–191; scena/
      canonicalisation/passes/stage_normalisation.py:28–35;
      runtime/orchestration_surface.py:3296–3309)
C-23  grep family/Peers/Governs/family_ownership: error-code
      families, schema-version families, concept families only;
      NO family-ownership code carrier (historical position
      removed)
C-24  registry generations: ingress/registry.py:4–7 and
      governor/registry.py (plain name→backend dicts, separate
      execution/registry_errors module); TWO DIVERGENT copies of
      registry_entry_boundary_adapter.py (chorais/ vs
      chorais/execution/; diff -q confirms divergence)
C-25  trust vocabularies: SecurityTrustLevel (discovery_security_
      gate.py:41–47); _TRUST_RANK 8-step scale with external/
      partner (evaluators/federation.py:37–46); federation_
      contract levels {local, trusted, shim-legacy, unknown}
      (federation_metadata_bridge.py:20); provenance trust
      {AUTHORIZED, TRUSTED, UNKNOWN, UNTRUSTED}
      (registry_provenance_attacher.py:264–276)
C-26  test coverage (static inventory): ~64 unit files matching
      registry/discovery/federation/admission/provenance/identity/
      trust patterns; distributed cluster tests
      test_distributed_registry_*_x27.py; tests/admission/,
      tests/integration/test_distributed_routing_flow_x27.py,
      tests/golden/, tests/dark/; tests/unit/
      test_semver_registry_compatibility.py (aliases the
      semver-variant lookup contract)
C-27  distributed substrate consumers: runtime/chord_executor.py,
      cli/chord_runner.py, execution/integrity_evaluation.py
      (production-wiring extent not fully traced; see
      uncertainties)
```

## 5.3 Observations

```text
OD-1  Neither target's own governing corpus is ADR-0151..0159:
      Lattice is governed by ADR-0115..0144; Chorais predates the
      Registry Architecture programme. The assessment is a
      migration-target analysis per AUTHORITY-PROGRAMME-DIRECTION-01.
OD-2  Lattice is doctrine-CLOSER than Chorais on every
      trust/federation/discovery dimension measured: local trust,
      no replication, reference-shaped results, fail-closed
      posture, boundary transfer refusal.
OD-3  Chorais contains all four remnant classes the commission
      names as examples (family ownership excepted — absent
      carrier): trust propagation, replication of authoritative
      state, resolution-by-copy, discovery-as-ingestion.
OD-4  Lattice's inert exchange/bridge/mesh schemas are already
      doctrine-aligned at the contract level (never-blocks,
      evidence-not-authority invariants) — pre-realised
      conformance assets rather than debt.
OD-5  Lattice's fail-closed registry seam (chorais://, plugins://
      stub) is the natural insertion point for registry
      resolution realisation.
OD-6  Chorais's strongest test coverage sits exactly on its most
      divergent surfaces (security gate, federation metadata,
      distributed consistency) — a regression safety net for
      migration, and simultaneously an enforcer of current
      (non-conformant) behaviour that migration must update.
OD-7  Both targets' identity schemas diverge from ADR-0151
      (Lattice {class, ULID}; Chorais category:namespace:name@
      version with silent defaulting and aliasing).
```

## 5.4 Uncertainties (carried to D-IMP-2)

```text
U-1  Static pass only — no build/test execution on either
     target; postures are read-code-derived.
U-2  Chorais production wiring of the distributed substrate
     (registry.py / sync engine / distributed router) not fully
     traced — remnants (b)/(e)/(f) may be latent (opt-in mode)
     rather than live.
U-3  registry_provenance_attacher.py production-unwired; retire-
     vs-wire intent not determinable from code.
U-4  Intent of the "registry-hub" trusted-authority allowlist
     token undeterminable from code alone.
U-5  Chorais hub.py (2955 ln) and discovery.py (3297 ln) read
     structurally, not exhaustively; behavioural delta between
     the two divergent boundary-adapter copies uncharacterised.
U-6  Lattice: FB-GOVERNANCE-RECORDS "Authority Class" full value
     rule unread; whether it can serve as an ADR-0152 authority-
     designation analogue is inference, not verified.
U-7  Lattice vocabulary-resolution runtime extent (reference-only
     vocabulary against a registry) — strong inference of
     absence, not exhaustively verified.
```

---

```text
END OF DISCOVERY PACKAGE CAND-0160 (D-IMP-1)
```
