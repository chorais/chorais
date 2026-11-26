# Implementation Conformance Report — Registry Architecture Implementation Assessment
## CAND-0160 Conformance Report (Deliverable D-IMP-3)

**Programme:** REGISTRY-ARCHITECTURE
**Phase:** Architecture Realisation
**Assessment:** IMP-01 — Registry Architecture Implementation Assessment
**Artefact:** CAND-0160-registry-implementation-assessment-conformance-report.md
**Commission Deliverable:** D-IMP-3 (Implementation Conformance Report) per AUTHORITY-IMP-01-COMMISSION-01 §4
**Status:** SUBMITTED
**Date:** 2026-11-26
**Executor:** ZED
**Tech Lead:** Authority

**Provenance:**
- Origin: REGISTRY-ARCHITECTURE / Architecture Realisation / AUTHORITY-IMP-01-COMMISSION-01, issued under AUTHORITY-PROGRAMME-DIRECTION-01 (Architecture Corpus FROZEN for implementation analysis)
- Consumes: CAND-0160 discovery package (D-IMP-1 — inventory, architecture mapping, remnant register, evidence matrix); CAND-0160 analysis package (D-IMP-2 — divergence register, remnant remediation, migration scope M-L1..M-L7 / M-C0..M-C7, risk register R-1..R-7); AUTHORITY-PROGRAMME-DIRECTION-01; REGISTRY-ARCHITECTURE-CORPUS-SUMMARY; ADR-0151..0159 (docs/adr/)
- Disposition Authority: external

**Voice note.** This package assesses and grades. It adopts nothing,
determines nothing, and redefines no architecture (AC-IMP-8). Every
grade below is a recommendation to the Authority for disposition at
the Implementation Assessment Submission Review. The corpus
ADR-0151..0159 is FROZEN per AUTHORITY-PROGRAMME-DIRECTION-01 and is
the fixed grading baseline.

**Grading vocabulary** (per commission §4):

```text
IMPLEMENTED             doctrine concern realised conformantly
PARTIALLY IMPLEMENTED   concern present, conformant in part,
                        absent in part
NON-CONFORMANT          construct exists and contradicts doctrine
NOT IMPLEMENTED         construct absent (absence may itself be
                        conformant for prohibitions — noted per row)
```

**Assessment posture.** Static read-only evidence pass (U-1 — no
build/test execution on either target). Evidence cites reuse D-IMP-1
keys (L-*, C-*, OD-*) and D-IMP-2 keys (LD-*, CD-*, M-*, R-*).
Uncertainties U-1..U-7 are carried to the submission review.

---

# 1. Scope

Every doctrine concern of the frozen corpus is graded for both
mandated targets:

```text
Doctrine concerns:  ADR-0151..ADR-0159 (nine ADRs, each graded)
Corpus principles:  P-1..P-10 (graded as cross-cutting postures)
Remnant register:   classes (a)..(g) per target (§4)
Summary postures:   per-target overall conformance posture (§5)
```

---

# 2. Lattice Conformance Grades

```text
ADR-0151  Registry Identity Model
          PARTIALLY IMPLEMENTED
          Identity is location-independent and immutable with
          supersede-not-update — conformant properties — but the
          canonical triple (namespace + name + version) is
          absent; "version" exists only as register revision.
          Evidence: L-3, L-4, L-5, L-6. Divergence LD-1.
          Migration: M-L1.

ADR-0152  Registry Addressability Model
          PARTIALLY IMPLEMENTED
          Reference layer implemented (RecordReference universal
          edge encoding); locator layer and authority designation
          absent; no fabric-scope designation; scope non-widening
          present in discovery scope gate. Evidence: L-7, L-8,
          L-9, L-13. Divergence LD-2. Migration: M-L2.

ADR-0153  Registry Resolution Model
          PARTIALLY IMPLEMENTED
          Local resolution = per-execution revalidated authority
          consultation with register-revision pinning and typed
          fail-closed ET-1/ET-2 failures — conformant locally;
          registry-mode (chorais://, plugins://) resolution is
          an explicit fail-closed stub (insertion point, not a
          violation); RG-analogues structural rather than named;
          no federated resolution runtime. Evidence: L-11, L-12,
          L-24. Divergence LD-3/LD-5-adjacent. Migration: M-L3.

ADR-0154  Declaration Admission Governance
          PARTIALLY IMPLEMENTED
          Admission-governance-first fail-closed is the dominant
          pattern across all executors (five ordered gates);
          governance distinct from discovery/resolution/trust;
          no named canonical pipeline and no coercion stage
          (invalid input degrades, never coerced). Evidence:
          L-17. Divergence LD-3. Migration: M-L4.

ADR-0155  Federation Architecture Model
          NOT IMPLEMENTED (runtime)
          Sole implemented topology is a single local authority
          domain; no boundary-crossing runtime; exchange/bridge/
          mesh schemas INERT and doctrine-aligned at contract
          level (never-block response content, agreement-is-
          evidence-never-authority, BOUNDARY trust refusal,
          default-deny cross-organisational) — pre-realised
          conformance assets, not debt. Absence is conformant
          for a single-domain estate. Evidence: L-17..L-21.
          OD-4. Divergence LD-4 (gap, not contradiction).

ADR-0156  Registry Discovery Model
          IMPLEMENTED (local scope)
          Full governed pipeline in canonical order; discoverable
          ⊆ visible enforced structurally; results are
          RecordReferences only (never copies/interpretations);
          provenance extended with Match/Scope/Filter trail;
          visibility evaluated at access, never cached;
          requester-relative. Distributed/federated surfaces
          NOT IMPLEMENTED (schema-only); aggregated surface is
          ALPHA-DEMO rendering — implementation-class, conformant
          posture. Evidence: L-13, L-14, L-15, L-16.

ADR-0157  Trust And Provenance Model
          PARTIALLY IMPLEMENTED
          Core doctrine conformant: trust local, evaluated at
          use, never cached past the decision event, never
          granted; symmetric/transitive inference refused;
          BOUNDARY refuses transfer; trust verdicts excluded
          from exchange carriage. Gaps: Layer A authority trust
          absent (single posture layer); six-element provenance
          chain not enumerated; lineage availability modelling
          present. Observation: FB-TRUST-POSTURE-RECORD
          persists Trust Level as declared state — determination
          needed (LD-6), not self-classified (AC-IMP-8).
          Evidence: L-21, L-22, L-23. Migration: M-L5, M-L6.

ADR-0158  Family Governance Model
          NOT IMPLEMENTED
          Register families (F-A..F-F) are taxonomy holdings,
          not declared governance groupings; no Governs/Holds/
          Participates/Peers-With constructs; no family boundary
          or governance structure. FA-COLLECTION curation
          membership is typed/fail-closed and "never a mutation,
          an ownership grant or an authority grant" — spirit-
          conformant, governs collections not families. Families
          own nothing: conformant by absence. Evidence: L-25,
          L-27. Divergence LD-7 (additive gap). Migration: M-L7.

ADR-0159  Family Federation Model
          NOT IMPLEMENTED — CONFORMANT BY ABSENCE
          No family structure crosses any boundary (no boundary-
          crossing runtime); flattening absent (0 hits);
          replication refused everywhere (SupportsReplication:
          false across all providers, declared honestly through
          Capabilities). The doctrine's prohibitions are
          satisfied by non-existence. Evidence: L-26, L-29.
```

### Lattice corpus-principle postures (P-1..P-10)

```text
P-1  Authority is local .................. CONFORMANT (single
     local domain; no authority transfer anywhere: L-20, L-21)
P-2  Trust is local ...................... CONFORMANT (L-21)
P-3  Visibility is not authority ......... CONFORMANT (visibility
     gate per candidate, never an authority act: L-14, L-16)
P-4  Participation is not trust .......... CONFORMANT (no
     participation construct exists to conflate: L-18)
P-5  Provenance is not trust ............. CONFORMANT with one
     open observation (L-23 / LD-6 — Authority determination)
P-6  Membership is not trust ............. CONFORMANT (collection
     membership never authority/trust: L-25)
P-7  Structure is not capability ......... CONFORMANT (register
     families hold classes, grant nothing: L-27)
P-8  Topology is not authority ........... CONFORMANT (inert
     topology schemas confer nothing: L-17..L-20)
P-9  Evaluation determines meaning ....... CONFORMANT (per-use
     evaluation, no cached posture: L-21)
P-10 Architecture determines semantics, not mechanisms
                                          CONFORMANT (typed
     fail-closed semantics throughout: L-13, L-17, L-24)
```

---

# 3. Chorais Conformance Grades

```text
ADR-0151  Registry Identity Model
          PARTIALLY IMPLEMENTED
          Identity structured (category:namespace:name@version),
          location-independent, SHA-256 identity contracts —
          conformant shape. DIVERGENCES: silent version
          defaulting to "1.0" (not fail-closed); semver-variant
          aliasing on register (one identity, multiple dict
          keys, test-contracted); identity contract is
          content-addressed (adapter fingerprint + metadata
          snapshot) rather than the pure triple. Evidence:
          C-2, C-3, C-5, C-26. Divergences CD-1. Migration: M-C1.

ADR-0152  Registry Addressability Model
          NOT IMPLEMENTED
          No identity → reference → locator → discovery-
          expression layer anywhere (0 hits); authority
          designation absent — closest analogue is a hard-coded
          trusted-authority name allowlist consumed by trust
          classification, not designation-not-grant machinery;
          no scope non-widening; no fabric-scope model.
          Evidence: C-6, C-20. Divergence CD-2. Migration: M-C2.

ADR-0153  Registry Resolution Model
          PARTIALLY IMPLEMENTED (local)
          NON-CONFORMANT (distributed)
          Local: registry dict lookup; local registry as local
          authority is arguable for a single runtime, but the
          resolution layer has plain KeyError (no typed
          fail-closed failure) and no consultation construct
          (RG-1..RG-5 absent everywhere). Distributed:
          content-equality semantics ("Entry {id} content
          mismatch across nodes") = resolution-by-copy,
          contradicting authority consultation and scope
          non-widening. Evidence: C-5, C-11, C-21. Divergence
          CD-3. Migration: M-C3.

ADR-0154  Declaration Admission Governance
          IMPLEMENTED (with caveats)
          Governance-first fail-closed on both loader and
          register paths: security gate BEFORE ep.load(),
          admission gate before commit; pure deterministic
          admission contract; rotated decision log with replay
          oracle refs; legacy governance fields rejected;
          coercion stages present. CAVEATS: ungoverned metadata
          contexts return allowed=True (fail-closed is
          conditional — a fail-closed posture contradiction);
          no single named pipeline object (stages distributed
          across five modules). Evidence: C-5, C-7, C-8.
          Divergence CD-4.

ADR-0155  Federation Architecture Model
          NON-CONFORMANT
          Participants are partitions/nodes, never Authority
          Domains; portable numeric trust_rank (0-7) per
          partition with cross-partition consensus as AVERAGE
          trust rank — incompatible with trust-remains-local;
          no FED-4 construct; no FF-8 precedence; hub is a
          strictly local immutable facade (not authority-
          bearing); mesh exists only as chaos-test tooling.
          Per-evaluation locality enforcement is directionally
          consistent but governs evaluation, not engagement.
          Evidence: C-11, C-13, C-14, C-21. Divergence CD-5.
          Migration: M-C6 (coordinated with trust migration).

ADR-0156  Registry Discovery Model
          NON-CONFORMANT
          "Discovery" = loader ingestion of adapters into
          runtime registries (boundary label
          "discovery_ingestion") — the recorded estate
          divergence. No candidate knowledge construction; no
          visibility gating (0 hits); no governance/collection
          filter pipeline; no discovery surfaces. CandidateSet
          machinery belongs to ADR-0104 resolution/selection
          and explicitly leaves candidate production with
          Matching. Evidence: C-7, C-17, C-20. Divergence CD-6.
          Migration: M-C5.

ADR-0157  Trust And Provenance Model
          NON-CONFORMANT
          Trust IS evaluated locally at the security gate
          (directionally conformant), BUT verdicts persist as
          PORTABLE state in four carriers (security_contract,
          federation_contract trust levels, source_trust_rank
          with monotonicity rule, trust-ranked precedence
          ordering); trust travels INSIDE provenance
          (ProvenanceMetadata.trust_level, default
          "AUTHORIZED"); FOUR distinct trust vocabularies
          coexist; remote federated evaluation reads CARRIED
          trust metadata; six-element chain absent; the
          provenance attacher module is PRODUCTION-UNWIRED
          (sole importer is its test). Evidence: C-6, C-10,
          C-11, C-13, C-14, C-15, C-25. Divergence CD-7, CD-9.
          Migration: M-C4.

ADR-0158  Family Governance Model
          NOT IMPLEMENTED
          governance_metadata_family.py is a governance-METADATA
          schema family (naming divergence, not family
          governance); no declared membership/boundary/
          structure; no Governs/Holds/Participates/Peers-With;
          "family" hits are error-code families, schema-version
          families and query concept families. Family-ownership
          remnants have NO code carrier (historical position
          removed). Evidence: C-9, C-18, C-23. Divergence CD-10.
          Migration: M-C7.

ADR-0159  Family Federation Model
          NOT IMPLEMENTED (family)
          NON-CONFORMANT (replication)
          Family federation absent because families are absent
          (no structure to federate — absence, not violation).
          Flattening hits are data canonicalization only (no
          hierarchy flattening). BUT the distributed substrate
          IS REPLICATION-FIRST: gossip-based registry
          synchronization, apply_distributed_registry_update
          copies entry payloads into node state, consistency =
          identical entry content on all nodes,
          replication_factor and consistency_level "eventual"
          surfaced in the CLI inspector — contradicting
          authoritative-state-never-replicates and the
          visibility-first holding model. Evidence: C-11, C-12,
          C-19, C-22. Divergence CD-8. Migration: M-C6.
```

### Chorais corpus-principle postures (P-1..P-10)

```text
P-1  Authority is local .................. NON-CONFORMANT
     (partitions carry portable trust posture; consensus
     AVERAGES trust across partitions: C-13)
P-2  Trust is local ...................... NON-CONFORMANT
     (trust verdicts travel as portable state: CD-7)
P-3  Visibility is not authority ......... NOT EVALUABLE
     (no visibility construct exists: C-20)
P-4  Participation is not trust .......... NON-CONFORMANT
     (partition participation is graded BY carried trust rank:
     C-13, C-14)
P-5  Provenance is not trust ............. NON-CONFORMANT
     (trust INSIDE provenance, default "AUTHORIZED": C-10)
P-6  Membership is not trust ............. NOT EVALUABLE
     (no membership construct exists: C-23)
P-7  Structure is not capability ......... NOT EVALUABLE
     (no declared structure exists: C-23)
P-8  Topology is not authority ........... NON-CONFORMANT
     (replication-first topology acts as the authority
     mechanism; "registry-hub" token intent unresolved:
     C-11, C-12; U-4)
P-9  Evaluation determines meaning ....... PARTIALLY CONFORMANT
     (local gate evaluation genuine; remote evaluation reads
     carried verdicts instead of evaluating: C-14)
P-10 Architecture determines semantics, not mechanisms
                                          NON-CONFORMANT
     (replication/content-equality mechanics substitute for
     consultation semantics: C-11)
```

---

# 4. Remnant Register (AC-IMP-3)

Per D-IMP-1 §4.3 and D-IMP-2 §4.1, per target, with recommended
remediation:

```text
CLASS                          LATTICE          CHORAIS
(a) Family ownership           ABSENT           ABSENT (no
                                 — no action       carrier) —
                                                   no action
(b) Trust propagation          ABSENT as        FOUND, multiple
                                 propagation;     carriers —
                                 ONE open         remediate via
                                 observation      M-C4
                                 (FB-TRUST-
                                 POSTURE-RECORD:
                                 L-23; Authority
                                 determination
                                 required — LD-6)
(c) Topology-as-authority      INERT vocabulary NOT FOUND as
                                 remnants only    carrier; caveat
                                 (handler-less    "registry-hub"
                                 schemas —        allowlist token
                                 retain as        (U-4) — resolve
                                 conformance      during M-C2/
                                 assets, OD-4)    M-C4
(d) Flattening assumptions     ABSENT           ABSENT
                                 (0 hits)         (canonicalization-
                                                   only) — no
                                                   action
(e) Replication of             ABSENT           FOUND — remediate
   authoritative state           (SupportsRep-    via M-C6
                                 lication:false
                                 everywhere)
(f) Resolution-by-copy         ABSENT           FOUND (struc-
                                 (per-execution   turally) —
                                 revalidated      remediate via
                                 local reads)     M-C3 (with M-C6)
(g) Discovery-as-ingestion     n/a              FOUND (the
                                                  recorded diver-
                                                  gence) —
                                                  remediate via
                                                  M-C5
```

---

# 5. Summary Posture

## 5.1 Per-ADR grade matrix

```text
DOCTRINE       LATTICE                    CHORAIS
ADR-0151       PARTIALLY IMPLEMENTED      PARTIALLY IMPLEMENTED
ADR-0152       PARTIALLY IMPLEMENTED      NOT IMPLEMENTED
ADR-0153       PARTIALLY IMPLEMENTED      PARTIAL (local) /
                                            NON-CONFORMANT (distributed)
ADR-0154       PARTIALLY IMPLEMENTED      IMPLEMENTED (with caveats)
ADR-0155       NOT IMPLEMENTED (runtime;  NON-CONFORMANT
                 schemas inert + aligned)
ADR-0156       IMPLEMENTED (local)        NON-CONFORMANT
ADR-0157       PARTIALLY IMPLEMENTED      NON-CONFORMANT
ADR-0158       NOT IMPLEMENTED            NOT IMPLEMENTED
ADR-0159       NOT IMPLEMENTED            NOT IMPLEMENTED (family) /
                 (conformant by absence)    NON-CONFORMANT (replication)
```

## 5.2 Overall conformance postures (recommendation)

```text
LATTICE — posture: CLOSE-TO-DOCTRINE (additive migration class)
  Conforms on trust locality, fail-closed posture, discovery,
  resolution semantics and every corpus prohibition; diverges
  principally by ABSENCE (identity triple, addressability upper
  layers, federation runtime, Layer A, provenance chain
  enumeration, family constructs). No NON-CONFORMANT grade in
  the per-ADR matrix. One open observation (LD-6) requires
  Authority determination. Migration M-L1..M-L7 is additive-
  dominant with one seam-activation decision (M-L3).

CHORAIS — posture: DIVERGENT-ON-CORE (corrective migration class)
  Strong on admission governance; NON-CONFORMANT on four core
  doctrine axes: trust locality (ADR-0157), federation model
  (ADR-0155), discovery definition (ADR-0156) and replication
  semantics (ADR-0159 §10 / ADR-0155). Four of nine ADRs carry
  a NON-CONFORMANT grade (one split-graded). Six of ten corpus
  principles NON-CONFORMANT, three NOT EVALUABLE (constructs
  absent). Migration M-C0..M-C7 is corrective-dominant, gated
  by structural reconciliation (M-C0) and the latent-vs-live
  substrate question (U-2 / R-1).
```

## 5.3 Assessment validity

```text
Confidence: HIGH on direction, MEDIUM on completeness.
  Static pass only (U-1); distributed substrate wiring not
  fully traced (U-2); provenance attacher intent unresolved
  (U-3); allowlist token intent unresolved (U-4); monolith
  modules read structurally not exhaustively (U-5); two
  Lattice inference items unverified (U-6, U-7). All
  uncertainties are carried to the submission review; none,
  in the assessment's judgement, is likely to reverse a grade
  direction — they bound completeness, not the findings.
```

---

# 6. Acceptance-Criteria Mapping

```text
AC-IMP-1  ADR-0151..0159 mapped to implementation ........ §2, §3
AC-IMP-2  All architectural divergences identified ....... §2, §3
          (divergence register in D-IMP-2 §3; carried here
           via per-grade divergences)
AC-IMP-3  Superseded doctrine remnants identified ........ §4
AC-IMP-4  Required migrations recorded ................... §2–§3
          (migration pointers; full scope D-IMP-2 §4.2)
AC-IMP-5  Implementation risks assessed .................. D-IMP-2 §5
          (R-1..R-7; restated in D-IMP-2, referenced here)
AC-IMP-6  Conformance posture determined for Lattice ..... §5.2
AC-IMP-7  Conformance posture determined for Chorais ..... §5.2
AC-IMP-8  No architecture redefined ...................... by
          construction — corpus consumed as FROZEN baseline;
          all grades are implementation-vs-doctrine findings;
          no doctrine amendment proposed; no implementation
          authorised; all dispositions remain Authority acts
```

**Closing recommendation.** The assessment recommends the Authority
receive this conformance report as the Assess-stage deliverable of
CAND-0160, disposition the open observation (LD-6), resolve or
accept the carried uncertainties (U-1..U-7), and determine the
realisation-track structure for both estates at the Implementation
Assessment Submission Review. Nothing herein authorises any
implementation change.

---

```text
END OF CONFORMANCE REPORT CAND-0160 (D-IMP-3)
```
