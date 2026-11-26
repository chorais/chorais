# Implementation Analysis Package — Registry Architecture Implementation Assessment
## CAND-0160 Analysis Package (Deliverable D-IMP-2)

**Programme:** REGISTRY-ARCHITECTURE
**Phase:** Architecture Realisation
**Assessment:** IMP-01 — Registry Architecture Implementation Assessment
**Artefact:** CAND-0160-registry-implementation-assessment-analysis-package.md
**Commission Deliverable:** D-IMP-2 (Implementation Analysis Package) per AUTHORITY-IMP-01-COMMISSION-01 §4
**Status:** SUBMITTED
**Date:** 2026-11-26
**Executor:** ZED
**Tech Lead:** Authority

**Provenance:**
- Origin: REGISTRY-ARCHITECTURE / Architecture Realisation / AUTHORITY-IMP-01-COMMISSION-01, issued under AUTHORITY-PROGRAMME-DIRECTION-01 (Architecture Corpus FROZEN for implementation analysis)
- Consumes: CAND-0160 discovery package (D-IMP-1, this cycle — inventory §3, architecture mapping §4, remnant register §4.3, evidence matrix §5 incl. observations OD-1..OD-7 and uncertainties U-1..U-7); AUTHORITY-PROGRAMME-DIRECTION-01; REGISTRY-ARCHITECTURE-CORPUS-SUMMARY; ADR-0151..0159 (docs/adr/)
- Disposition Authority: external

**Voice note.** This package analyses and recommends. It adopts
nothing, determines nothing, and redefines no architecture
(AC-IMP-8). The corpus ADR-0151..0159 is FROZEN per
AUTHORITY-PROGRAMME-DIRECTION-01 and is treated throughout as the
fixed assessment baseline: every divergence below is phrased as a
conformance gap between implementation and frozen doctrine, never as
a doctrine question. Migration proposals herein are recommendations
for Authority disposition at the Implementation Assessment Submission
Review; no implementation change is authorised by this package.

**Analysis posture.** Static read-only evidence pass (U-1). Evidence
cites reuse the D-IMP-1 keys L-1..L-30 (Lattice), C-1..C-27 (Chorais),
OD-1..OD-7 (observations) and U-1..U-7 (uncertainties). Where an
analysis conclusion rests on an unverified inference, the relevant
uncertainty is restated inline.

---

# 1. Purpose

This package fulfils the analysis stage of the commissioned sequence:

```text
Discover   →  D-IMP-1 (submitted)
Analyse    →  this package (D-IMP-2)
Assess     →  CAND-0160 conformance report (D-IMP-3)
```

It contains, per commission §4:

```text
Conformance Analysis   (§2 — IQ-1, IQ-3..IQ-7, IQ-9)
Gap Analysis           (§3 — IQ-2 divergence register)
Migration Analysis     (§4 — IQ-8 remnants, IQ-9 migration scope)
Risk Analysis          (§5 — IQ-10)
Recommendation Summary (§6 — AC-IMP-1..8 mapping)
```

The governing question answered throughout is the commission
primary question: how closely do Lattice and Chorais conform to the
ratified Registry Architecture corpus?

---

# 2. Conformance Analysis

## 2.1 IQ-1 — Architecture Coverage

### Lattice

Implemented concerns:

```text
Reference layer of addressability    (L-7)
Local resolution with per-execution
  revalidation and register pinning  (L-12)
Admission-governance-first posture   (L-17)
Local discovery pipeline             (L-13..L-16)
Local trust evaluation               (L-21, L-22)
Provenance lineage modelling         (L-22)
```

Absent concerns:

```text
Identity triple (namespace + name + version)      (L-3, L-5)
Locator layer; authority designation              (L-8, L-9)
Named admission pipeline incl. coercion stage     (L-17)
Federation runtime (exchange/bridge/mesh inert)   (L-17..L-20)
Layer A authority trust                           (L-21)
Six-element provenance chain enumeration          (L-22)
Family governance constructs                      (L-25 analogue only)
Family federation constructs                      (L-26 posture only)
```

### Chorais

Implemented concerns:

```text
Structured identity contracts (content-addressed) (C-3)
Admission governance, both register paths         (C-5, C-7, C-8)
Local trust evaluation at the security gate       (C-6)
Provenance chain merge/extend semantics           (C-10)
Local registry resolution (single runtime)        (C-5)
```

Absent concerns:

```text
Locator / discovery-expression layers             (C-20)
Authority designation machinery                   (C-6 allowlist only)
RG-1..RG-5 consultation construct                 (C-21)
Visibility gating for discovery                   (C-20)
Candidate knowledge construction                  (C-7, C-17)
Layer A / Layer B trust separation                (C-6, C-13)
Six-element provenance chain                      (C-10)
Family constructs of any governance kind          (C-23)
```

### Conformance conclusion (IQ-1)

Coverage is asymmetric. Lattice covers the discovery, resolution
and trust-locality doctrines substantially (local scope) and lacks
primarily the identity triple, addressability upper layers,
federation runtime and family corpus. Chorais covers admission
governance strongly and lacks the addressability, resolution-consultation,
discovery, trust-locality and family doctrines almost entirely.
Neither target implements a doctrine it contradicts by absence
alone; the divergences that matter are the contradicted constructs
(register in §3).

## 2.2 IQ-3 — Ownership Alignment (TM-1 / FM-7)

TM-1 (domains own) and FM-7 (families hold) analysis:

```text
LATTICE
  Domains own: conformant in spirit — the estate is a single
  local authority domain; ownership posture records exist as a
  closed enum with joint-deadlock fail-closed behaviour (L-20,
  INV-2/INV-3). No domain claims another's ownership.
  Families hold: conformant BY ABSENCE — no governance-family
  construct exists to hold anything. The "families" in the
  contract register (F-A..F-F) are register groupings, not
  declared governance groupings (L-27); they hold record
  CLASSES (a taxonomy function, ADR-0158 §7 Family
  (Taxonomy) analogue), never governance structure.
  FA-COLLECTION curation membership is typed/fail-closed and
  "never a mutation, an ownership grant or an authority grant"
  (L-25) — the strongest spirit-level conformance signal in
  either target.

CHORAIS
  Domains own: partial — ownership language exists only as
  category-scope config requirements and protection defaults
  on the register path (C-5); no authority-domain ownership
  construct.
  Families hold: absent — no family construct of any
  governance kind exists (C-23). governance_metadata_family.py
  is a governance-METADATA schema family (C-9) — a naming
  divergence, not a family-governance carrier. Family-ownership
  remnants have NO code carrier (historical position already
  removed).

CONFORMANCE RECOMMENDATION (IQ-3)
  TM-1/FM-7 alignment is ACHIEVABLE IN BOTH TARGETS without
  contradicting either estate's own corpus: Lattice needs new
  Family (Governance) constructs (additive), Chorais needs the
  same (additive). Neither estate currently VIOLATES
  families-own-nothing: Lattice holds nothing at family scope
  (nothing exists to hold), Chorais likewise. No ownership
  misalignment requiring removal was found — only ownership
  machinery that does not yet exist.
```

## 2.3 IQ-4 — Federation Alignment (FED-1 / FED-2 / FED-4)

```text
LATTICE
  FED-1 (federation = interaction across an authority
  boundary): conformant as a single-domain estate — there is
  no boundary to cross, and no boundary-crossing runtime
  exists (L-17, L-18). FED-2 (Authority Domains as the only
  participants): no other participant class exists. FED-4
  (per-interaction test): no federated interaction exists to
  test; the inert exchange/bridge/mesh schemas are
  doctrine-aligned at contract level (never-block response
  content excludes trust verdicts/content copies/governance
  acts — L-19; agreement-is-evidence-never-authority — L-20)
  and constitute pre-realised conformance assets (OD-4).
  BOUNDARY trust refusal (L-21) is a direct FED-4-compatible
  posture already in code.

CHORAIS
  FED-1: contradicted in structure — the distributed substrate
  is replication-first (gossip sync, payload copy,
  content-equality consistency, eventual consistency level:
  C-11, C-12, C-19), which makes boundary-crossing a
  state-transfer mechanism rather than an interaction test.
  FED-2: contradicted — participants are partitions/nodes
  (C-11, C-13), never Authority Domains.
  FED-4: absent as a construct (C-21 — no FED-4 analogue
  anywhere); the closest per-evaluation locality enforcement
  (C-14 X7F10..X7F13) is directionally consistent but governs
  evaluation, not federation engagement.

CONFORMANCE RECOMMENDATION (IQ-4)
  Lattice: NO migration action required for FED-1/2/4 posture
  today; the inert schemas should be held as conformance assets
  pending any future federation commission.
  Chorais: the replication-first substrate is the single
  deepest doctrinal divergence in either target and requires
  re-semantics toward interaction-across-boundary with
  visibility-first local holding (see §4.2 migration scope).
```

## 2.4 IQ-5 — Discovery Alignment (ADR-0156)

```text
LATTICE
  Local discovery conforms on every architectural axis of
  ADR-0156 measured: governed pipeline in order (scope gate →
  bounded canonical enumeration → retrieval + realised view →
  per-candidate visibility gate consuming B-7 → Layer-2
  evaluation → canonical ordering → record build), discoverable
  ⊆ visible enforced structurally, results are RecordReferences
  only (never copies or interpretations), provenance extended
  with Match/Scope/Filter trail, visibility evaluated at access
  and never cached (L-13..L-16, L-15). Distributed and
  federated surfaces are schema-only/absent (NOT IMPLEMENTED,
  not NON-CONFORMANT). The aggregated surface is ALPHA-DEMO
  rendering — implementation-class per ADR-0156 §16, conformant
  posture.

CHORAIS
  NON-CONFORMANT at the definitional level: "discovery" is
  loader ingestion of adapters into runtime registries
  (boundary label "discovery_ingestion": C-7) — the recorded
  estate divergence (conformance observation per ADR-0156 §18
  lineage). No candidate knowledge construction, no visibility
  gating (0 hits: C-20), no governance/collection filter
  pipeline, no discovery surfaces. CandidateSet machinery
  exists but belongs to the ADR-0104 resolution/selection
  concern and explicitly leaves candidate production with
  Matching (C-17).

CONFORMANCE RECOMMENDATION (IQ-5)
  Lattice: retain; the local pipeline is the in-estate template
  for any future distributed/federated discovery realisation.
  Chorais: discovery requires RE-SEMANTICS — ingestion is
  admission (ADR-0154 concern) and must be relabelled/rerouted
  as such before any ADR-0156-conformant discovery layer can be
  built on top. The relabelling is itself a migration item (§4.2).
```

## 2.5 IQ-6 — Trust Alignment (ADR-0157)

```text
LATTICE
  Conformant on the core doctrine: trust is local, evaluated at
  use, bound to the decision event, never cached past it,
  never granted (assess/propose only — L-21); symmetric and
  transitive inference refused; BOUNDARY refuses transfer with
  explicit non-transferability language and cross-organisational
  default-deny (L-21). Gaps: Layer A (authority trust) absent
  as a distinct gate (single posture layer); the six-element
  provenance chain is not enumerated (lineage availability
  modelling present: L-22). One observation requiring
  determination: FB-TRUST-POSTURE-RECORD persists "Trust Level"
  as declared record state (L-23) — whether this is
  permissible-as-declared-state (consumed by local evaluation)
  or a trust-propagation remnant is a determination for the
  Authority, not this assessment (AC-IMP-8).

CHORAIS
  NON-CONFORMANT on the core doctrine: trust verdicts persist
  as PORTABLE state in four distinct carriers — security_
  contract on entries (C-6), federation_contract trust levels
  (C-13), source_trust_rank in distributed provenance with a
  monotonicity rule (C-11), and trust-ranked precedence
  ordering (C-15); trust travels INSIDE provenance
  (ProvenanceMetadata.trust_level default "AUTHORIZED": C-10);
  remote federated evaluation reads CARRIED trust metadata
  (C-14). Four coexisting trust vocabularies (C-25) fragment
  even the local evaluation story. The provenance attacher —
  the module that would carry provenance — is
  PRODUCTION-UNWIRED (sole importer is its test: C-10).

CONFORMANCE RECOMMENDATION (IQ-6)
  Lattice: additive migration — introduce Layer A authority
  trust as a distinct gate and enumerate the six-element chain;
  resolve the FB-TRUST-POSTURE-RECORD observation.
  Chorais: trust-locality migration is the largest single
  work item in either estate: verdicts must stop being
  portable state; provenance must stop carrying trust; the
  four vocabularies must unify toward the local-evaluation
  posture; the carriage floor (what provenance must be
  answerable at a receiving domain) must be established
  without selecting serialization (explicitly deferred per
  ADR-0157 §19).
```

## 2.6 IQ-7 — Family Alignment (ADR-0158 / ADR-0159)

```text
LATTICE
  ADR-0158: NOT IMPLEMENTED — no declared governance grouping,
  no membership/boundary/structure, no Governs/Holds/
  Participates/Peers-With. The register families are taxonomy
  holdings (Family (Taxonomy) analogue, ADR-0158 §7); the
  FA-COLLECTION membership invariants are the closest
  spirit-level match (typed, fail-closed, never
  ownership/authority). ADR-0159: conformant BY ABSENCE — no
  family structure crosses any boundary (none exists), no
  flattening (0 hits: L-29), replication refused everywhere
  (SupportsReplication: false across all providers: L-26).

CHORAIS
  ADR-0158: NOT IMPLEMENTED — naming collisions only (metadata
  schema family, error-code families, concept families: C-9,
  C-18, C-23). ADR-0159: NOT IMPLEMENTED for family; NON-
  CONFORMANT for replication — the distributed substrate
  replicates entry payloads as authoritative state with
  content-equality consistency (C-11, C-12), directly
  contradicting authoritative-state-never-replicates and the
  visibility-first holding model (ADR-0159 §10).

CONFORMANCE RECOMMENDATION (IQ-7)
  Lattice: additive family-governance constructs when the
  Authority commissions realisation; no removal required.
  Chorais: replication re-semantics is a precondition of
  family-federation conformance and, more broadly, of any
  ADR-0155 conformance (the two are the same substrate
  divergence viewed from different doctrine).
```

## 2.7 IQ-9 — Migration Analysis (summary posture; detailed scope §4)

The full migration scope per estate is in §4. In summary:

```text
LATTICE   — additive-dominant: identity schema, addressability
            upper layers, named admission pipeline, Layer A,
            provenance chain enumeration, family constructs.
            One seam activation (registry-mode resolution stub).
            One observation to resolve (FB-TRUST-POSTURE-RECORD).
CHORAIS   — corrective-dominant: identity fail-closed versioning,
            addressability layer, consultation layer, discovery
            re-semantics, trust-locality migration (deepest item),
            replication re-semantics (deepest substrate item),
            family constructs (additive), plus structural
            reconciliations that must precede all of it (two
            registry generations, two divergent boundary-adapter
            copies, hub/discovery monolith risk).
```

---

# 3. Gap Analysis — IQ-2 Divergence Register

Each divergence is an implementation behaviour that contradicts
frozen doctrine. Classified by severity of doctrinal contradiction:
**C-1** (contradicts a core governing principle), **C-2**
(contradicts a determined model), **C-3** (doctrine gap — construct
required by doctrine absent without contradiction).

## 3.1 Lattice divergences

```text
LD-1  Identity is {class, ULID}, not namespace+name+version
      [C-2, ADR-0151] — location-independent and immutable
      (conformant properties), but the canonical triple is
      absent and "version" exists only as register revision
      (L-3, L-4, L-5, L-6).

LD-2  Locator layer and authority designation absent
      [C-3, ADR-0152] — RecordReference implements the
      reference layer only (L-7); locator exists as prose only
      (L-8); designation analogue not verified (U-6, L-9).

LD-3  No named admission pipeline with coercion stage
      [C-3, ADR-0154] — fail-closed posture is dominant and
      conformant, but the canonical construct→ingest→validate→
      arbitrate→coerce pipeline is unnamed and coercion absent
      (invalid degrades, never coerced) (L-17).

LD-4  Federation runtime absent [C-3, ADR-0155] — single-domain
      estate; exchange/bridge/mesh schemas INERT but
      doctrine-aligned (L-17..L-20; OD-4 assets).

LD-5  Layer A authority trust absent; six-element provenance
      chain not enumerated [C-3, ADR-0157] (L-21, L-22).

LD-6  FB-TRUST-POSTURE-RECORD persists Trust Level as declared
      state [observation, not classified divergence —
      determination needed] (L-23; U-6-adjacent).

LD-7  Family corpus absent [C-3, ADR-0158/0159] — conformant by
      absence on 0159; additive gap on 0158 (L-25, L-26).
```

## 3.2 Chorais divergences

```text
CD-1  Identity silent version defaulting to "1.0" [C-1,
      ADR-0151 fail-closed posture] — split_name_and_version
      defaults instead of failing closed (C-2); semver-variant
      aliasing on register creates one identity / multiple keys
      (C-5, and test-contracted: C-26); identity contract is
      content-addressed (adapter fingerprint + metadata
      snapshot) rather than the pure triple (C-3).

CD-2  No addressability layer; hard-coded trusted-authority
      allowlist [C-2/C-3, ADR-0152] — no locator or
      discovery-expression layer anywhere (C-20); the allowlist
      (C-6: {"chorus-stdlib","chorus-runtime","workspace-root",
      "registry-hub"}) is a static name gate consumed by trust
      classification, not designation-not-grant machinery
      (intent undeterminable: U-4).

CD-3  Resolution lacks consultation construct; distributed
      resolution is resolution-by-copy [C-1, ADR-0153] — local
      dict lookup with plain KeyError (no typed failure at the
      resolution layer: C-5); RG-1..RG-5 absent everywhere
      (C-21); distributed consistency = identical entry content
      across nodes (C-11) contradicts authority consultation
      and scope non-widening.

CD-4  Ungoverned metadata contexts return allowed=True [C-1,
      ADR-0154 fail-closed posture] — the admission gate is
      conditional-fail-closed (C-8: :50–57); no single named
      pipeline object (stages across five modules).

CD-5  Federation participants are partitions with portable
      trust_rank and AVERAGE-rank consensus [C-1, ADR-0155 +
      ADR-0157 trust-locality] — no Authority Domains, no
      FED-4 (C-11, C-13, C-21); per-evaluation locality checks
      exist (C-14) but govern evaluation, not engagement.

CD-6  Discovery-as-ingestion [C-1, ADR-0156 definitional] —
      boundary label "discovery_ingestion" (C-7); the recorded
      estate divergence; no candidate construction, no
      visibility gating (C-20).

CD-7  Trust verdicts as portable state; trust inside provenance;
      four trust vocabularies [C-1, ADR-0157] — security_
      contract (C-6), federation_contract (C-13), source_trust_
      rank with monotonicity rule (C-11), precedence ordering
      (C-15), ProvenanceMetadata.trust_level default
      "AUTHORIZED" (C-10), remote evaluation reads carried
      metadata (C-14), vocabularies enumerated (C-25).

CD-8  Replication-first distributed substrate [C-1, ADR-0159 §10
      + ADR-0155 replication≠federation] — gossip sync (C-12),
      payload copy into node state (C-11), content-equality
      consistency, replication_factor and consistency_level
      "eventual" surfaced in the CLI (C-19).

CD-9  Provenance attacher production-unwired [C-3, ADR-0157
      carriage] — sole importer is its own test (C-10); intent
      undeterminable (U-3).

CD-10 Family corpus absent; naming collisions [C-3, ADR-0158/
      0159] — governance_metadata_family.py is a metadata-
      schema family (C-9); no family constructs (C-23).
```

## 3.3 Cross-cutting divergence observations

```text
XD-1  (OD-2) Lattice is doctrine-closer than Chorais on every
      trust/federation/discovery dimension measured. The
      conformance gap is therefore asymmetric: Lattice's
      migration is dominated by additive work; Chorais's by
      corrective work.

XD-2  (OD-3) Chorais contains all four remnant classes the
      commission names as examples except family ownership
      (no carrier): trust propagation (CD-7), replication of
      authoritative state (CD-8), resolution-by-copy (CD-3),
      discovery-as-ingestion (CD-6).

XD-3  (OD-7) Both estates diverge from ADR-0151 identity — the
      only doctrine with a common migration shape across both
      targets.

XD-4  (OD-6) Chorais's strongest test coverage sits exactly on
      its most divergent surfaces (C-26) — migration must both
      rely on and rewrite that coverage (risk R-3, §5).
```

---

# 4. Migration Analysis

## 4.1 IQ-8 — Implementation Debt (superseded-doctrine remnants)

Per the remnant register (D-IMP-1 §4.3), with carriers:

```text
CLASS (a) Family ownership
  Lattice: absent. Chorais: absent — no code carrier; the
  historical family-ownership position was already removed
  (C-23). NO REMEDIATION REQUIRED in either estate.

CLASS (b) Trust propagation
  Lattice: ABSENT as propagation; one observation —
  FB-TRUST-POSTURE-RECORD persists Trust Level as declared
  state (L-23). RECOMMENDATION: carry the observation to the
  submission review for determination; do not classify as
  remnant without the Authority's ruling (AC-IMP-8 discipline).
  Chorais: FOUND, multiple carriers (CD-7 above). REMEDIATION:
  trust-locality migration — verdicts stop travelling,
  provenance stops carrying trust, vocabularies unify.

CLASS (c) Topology-as-authority
  Lattice: inert vocabulary remnants only (mesh/bridge/
  exchange schemas, all handler-less and inactive: L-17, L-18,
  L-19, L-20). RECOMMENDATION: retain as conformance assets
  (OD-4); no removal.
  Chorais: not found as a carrier; caveat — the "registry-hub"
  allowlist token (C-6) may embed topology-authority intent
  that is undeterminable from code (U-4). RECOMMENDATION:
  resolve intent during trust-locality migration.

CLASS (d) Flattening assumptions
  Lattice: absent (0 hits: L-29). Chorais: absent as hierarchy
  flattening (canonicalization-only hits: C-22). NO
  REMEDIATION REQUIRED.

CLASS (e) Replication of authoritative state
  Lattice: absent — SupportsReplication: false declared
  honestly everywhere (L-26). Chorais: FOUND (CD-8).
  REMEDIATION: replication re-semantics toward the
  visibility-first holding model; gossip/content-equality
  substrate must stop treating replicated payloads as
  authoritative.

CLASS (f) Resolution-by-copy
  Lattice: absent — all reads are local-authority reads with
  per-execution revalidation (L-12, L-24). Chorais: FOUND
  structurally (CD-3). REMEDIATION: consultation layer
  introduction; distributed resolution re-semantics.

CLASS (g) Discovery-as-ingestion
  Lattice: n/a. Chorais: FOUND (CD-6) — the recorded
  divergence. REMEDIATION: relabel/re-route ingestion as
  admission governance; build ADR-0156 discovery layer
  separately.
```

## 4.2 IQ-9 — Migration Scope

### Lattice (additive-dominant)

```text
M-L1  Identity schema (ADR-0151)
      Add namespace + name + version to the identity model.
      The register-derivation machinery (registergen, register
      revision 11, regeneration gate: L-6, L-27, L-28) is the
      natural chokepoint: class-ID family prefix is already
      "namespace, not type name" (L-27). Migrating identity
      schema implies a register revision bump and regeneration
      pass — strictly versioned, gate-guarded, low blast
      radius relative to Chorais items.

M-L2  Addressability upper layers (ADR-0152)
      Extend RecordReference (L-7) with locator and authority
      designation layers. Prerequisite check: whether the
      FB-GOVERNANCE-RECORDS "Authority Class" value rule can
      serve as the designation analogue (U-6 — VERIFY FIRST).

M-L3  Registry-seam activation (ADR-0153)
      The fail-closed stub at query.go §16 (L-11) is the
      insertion point for real registry-mode resolution
      (OD-5). Activation is a scoped, explicit decision point
      — recommend it be commissioned separately rather than
      bundled, since it changes runtime behaviour of the
      executor.

M-L4  Named admission pipeline (ADR-0154)
      Name and (optionally) centralise the five ordered gates
      (L-17) into the canonical construct→ingest→validate→
      arbitrate→coerce shape; decide whether a coercion stage
      is wanted at all (doctrine permits fail-closed refusal —
      coercion is not mandated as an operating default).

M-L5  Trust Layer A + provenance chain (ADR-0157)
      Introduce authority trust as a distinct gate above the
      existing use-posture layer (L-21); enumerate the
      six-element chain in provenance records (L-22).

M-L6  FB-TRUST-POSTURE-RECORD observation
      Resolve per Authority determination (LD-6).

M-L7  Family constructs (ADR-0158/0159)
      Additive only when commissioned; the taxonomy families
      remain untouched (disjoint holdings, ADR-0158 §7).

SEQUENCING NOTE: M-L1 (identity) is the prerequisite for
M-L2 and M-L3; M-L5 and M-L7 are independent of M-L1..M-L4.
```

### Chorais (corrective-dominant)

```text
M-C0  Structural reconciliation (precondition for ALL items)
      Two registry generations coexist (BaseCategoryRegistry vs
      plain-dict ingress/governor registries: C-24) and TWO
      DIVERGENT copies of registry_entry_boundary_adapter.py
      exist (root vs execution/; diff -q confirms divergence:
      C-24). hub.py (2955 ln) and discovery.py (3297 ln) are
      monolithic (C-16, C-7; behavioural delta between adapter
      copies uncharacterised: U-5). Recommend: reconcile the
      generations and adapter copies FIRST — every downstream
      migration item otherwise has to be executed twice or
      risks fixing only one generation.

M-C1  Identity fail-closed versioning + de-aliasing (ADR-0151)
      Remove silent "1.0" defaulting (C-2); remove semver-
      variant aliasing (C-5). NOTE: aliasing is test-contracted
      (test_semver_registry_compatibility.py: C-26) — the
      migration redefines a current contract (risk R-2).
      Decide the content-addressed contract question (C-3):
      whether fingerprint+snapshot stays as integrity context
      alongside, not inside, the identity triple.

M-C2  Addressability layer (ADR-0152)
      Introduce the reference → locator → discovery-expression
      layering (currently 0 hits: C-20) and replace the
      hard-coded allowlist (C-6) with designation-not-grant
      machinery; resolve the "registry-hub" token intent (U-4).

M-C3  Consultation layer (ADR-0153)
      Introduce RG-1..RG-5 analogue consultation (0 hits:
      C-21); typed fail-closed failures at the resolution
      layer (plain KeyError today: C-5); distributed
      resolution must move from content-equality to
      consultation semantics (with M-C4).

M-C4  Trust-locality migration (ADR-0157) — the deepest item
      (i) verdicts stop persisting as portable state
      (security_contract, federation_contract, source_trust_
      rank carriers: C-6, C-11, C-13);
      (ii) provenance stops carrying trust
      (ProvenanceMetadata.trust_level removed; default
      "AUTHORIZED" eliminated: C-10);
      (iii) the four trust vocabularies unify toward a single
      local-evaluation posture (C-25) — blast radius is wide
      (risk R-3): the vocabularies feed the security gate,
      federation evaluator, precedence ordering and CLI
      display;
      (iv) establish the carriage floor for what provenance
      must be answerable at a receiving domain — WITHOUT
      selecting serialization/envelope/transport (explicitly
      deferred per ADR-0157 §19);
      (v) decide retire-vs-wire for the provenance attacher
      (U-3): wire it as the carriage implementation or remove
      it.

M-C5  Discovery re-semantics (ADR-0156)
      Relabel/re-route ingestion as admission governance
      (boundary label "discovery_ingestion" → admission-class
      labels: C-7); then build the candidate-knowledge layer
      (visibility gating, filters, surfaces) as a NEW concern
      — the CandidateSet machinery (C-17) belongs to ADR-0104
      resolution/selection and should not be silently reused.

M-C6  Replication re-semantics (ADR-0155/0159)
      The gossip/content-equality/eventual-consistency
      substrate (C-11, C-12, C-19) must move to
      interaction-across-boundary with visibility-first local
      holding. This is the same substrate divergence as CD-5
      and CD-8 and should be executed as ONE coordinated
      re-semantics, not two. Scope depends on U-2 (whether the
      distributed substrate is live or latent): if latent,
      re-semantics is a design-time change; if live, it is an
      operational migration with data-movement implications.

M-C7  Family constructs (ADR-0158/0159)
      Additive only when commissioned; rename disambiguation
      for governance_metadata_family.py recommended to prevent
      future confusion (naming divergence: C-9).

SEQUENCING NOTE: M-C0 gates everything. M-C1 → M-C2 → M-C3/M-C5
form the identity/addressability spine. M-C4 and M-C6 are the
two deep re-semantics items and are partially entangled (both
touch the distributed substrate); recommend M-C6 posture be
settled before M-C4's carriage floor is finalised, since
carriage semantics depend on what crosses boundaries.
```

---

# 5. Risk Analysis — IQ-10

```text
R-1  LATENT-VS-LIVE DISTRIBUTED SUBSTRATE (U-2)
     The Chorais remnants (b)/(e)/(f) live in the distributed
     substrate whose production wiring is not fully traced
     (C-27). If live, M-C4/M-C6 are operational migrations
     with data-movement and availability implications; if
     latent, they are design-time re-semantics. RESOLUTION
     PATH: trace production wiring before commissioning M-C4/
     M-C6 execution. Severity: HIGH if live, MEDIUM if latent.

R-2  IDENTITY CONTRACT BREAKAGE (Chorais M-C1)
     Removing silent version defaulting and semver-variant
     aliasing changes externally observable identity
     behaviour; the aliasing is test-contracted (C-26) and
     downstream compatibility logic may depend on it.
     Severity: MEDIUM — contained to identity surfaces but
     requires a deliberate contract-change act.

R-3  TRUST VOCABULARY UNIFICATION BLAST RADIUS (Chorais M-C4)
     Four vocabularies (C-25) feed the security gate, federation
     evaluator, precedence ordering and CLI inspector; unification
     touches all of them plus their tests. Additionally, the
     strongest test coverage sits exactly on these surfaces
     (OD-6) — the regression net is also the enforcer of
     non-conformant behaviour, so tests must be rewritten, not
     just kept green. Severity: HIGH.

R-4  DECISION-LOG / GOLDEN-TEST ENCODING OF CURRENT BEHAVIOUR
     (Chorais) — the rotated decision log with replay oracle
     refs (C-8) and golden tests encode current (partially
     non-conformant) behaviour; migrations that change
     behaviour must version or regenerate these records.
     Severity: MEDIUM.

R-5  MONOLITH MIGRATION RISK (Chorais M-C0) — hub.py and
     discovery.py are large, multi-concern modules (U-5);
     re-semantics items (M-C4/M-C5/M-C6) all touch them.
     Without the M-C0 reconciliation, every fix risks double
     execution or half-execution across registry generations.
     Severity: HIGH for sequencing failure, LOW if M-C0
     executes first.

R-6  NO-RUNTIME-VALIDATION RISK (both targets) — this
     assessment is static-only (U-1); postures may shift once
     builds/tests run (e.g. lattice postures confirmed by its
     conformance tooling; chorais behaviour confirmed by its
     ~134-file test suite). Recommend runtime conformance
     validation be part of any realisation commission (and is
     anticipated by CRI-LT-1 Empirical Validation, still
     ungated). Severity: MEDIUM — affects confidence, not the
     direction of findings.

R-7  DETERMINATION-DEPENDENT ITEMS — LD-6 (FB-TRUST-POSTURE-
     RECORD) and U-4/U-6 resolutions could reclassify items
     as remnants or assets. Severity: LOW.
```

---

# 6. Recommendation Summary — AC-IMP-1..8 Mapping

```text
AC-IMP-1  ADR-0151..0159 mapped to implementation
          → SATISFIED: D-IMP-1 §4 maps every ADR per target
            with evidence; D-IMP-3 restates per-concern grades.

AC-IMP-2  All architectural divergences identified
          → RECOMMENDED SATISFIED: divergence register §3
            (LD-1..LD-7, CD-1..CD-10, XD-1..XD-4), subject to
            uncertainties U-1..U-7 carried forward.

AC-IMP-3  Superseded doctrine remnants identified
          → RECOMMENDED SATISFIED: remnant register §4.1
            (classes a–g, per target, with carriers and
            remediation recommendations); LD-6 carried as an
            observation for Authority determination rather
            than self-classified (AC-IMP-8 discipline).

AC-IMP-4  Required migrations recorded
          → RECOMMENDED SATISFIED: migration scope §4.2
            (M-L1..M-L7, M-C0..M-C7 with sequencing).

AC-IMP-5  Implementation risks assessed
          → RECOMMENDED SATISFIED: risk register §5
            (R-1..R-7).

AC-IMP-6  Conformance posture determined for Lattice
          → RECOMMENDED: overall posture CLOSE-TO-DOCTRINE,
            additive migration class; full per-concern grades
            in D-IMP-3 §2.

AC-IMP-7  Conformance posture determined for Chorais
          → RECOMMENDED: overall posture DIVERGENT-ON-CORE
            (trust-locality, federation, discovery, replication
            semantics), corrective migration class; full
            per-concern grades in D-IMP-3 §3.

AC-IMP-8  No architecture redefined
          → SATISFIED by construction: the corpus is consumed
            as FROZEN baseline throughout; every finding is
            phrased as implementation-vs-doctrine conformance;
            no doctrine amendment, no new mechanism proposed
            as architecture, no implementation authorised.
```

**Overarching recommendation.** The assessment recommends the
Authority treat the two estates as distinct realisation tracks:
Lattice as an additive realisation track (identity spine first),
Chorais as a corrective realisation track (structural
reconciliation first, then the trust-locality and replication
re-semantics as the two deep items). No migration should be
commissioned until the uncertainties U-1..U-7 are either resolved
or explicitly accepted, and U-2 (latent-vs-live substrate) should
be resolved before any Chorais deep-item commission. All
dispositions remain Authority acts.

---

```text
END OF ANALYSIS PACKAGE CAND-0160 (D-IMP-2)
```
