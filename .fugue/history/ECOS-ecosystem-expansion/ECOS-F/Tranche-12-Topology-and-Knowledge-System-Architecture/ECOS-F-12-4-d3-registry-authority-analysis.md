# ECOS-F-12-4-d3 — Registry Authority Analysis
## Registry Architecture Review Work Unit · ECOS-F:12:4

Tranche: ECOS-F:12 — Topology, Authority and Knowledge-System Architecture

Deliverable: D-3 of 7

Record class: **Commission analysis record.** Answers RQ-10, RQ-11 (commission §6) and review gate RG-12-4-C (does registry architecture hold authority?). Consumes RM-5 (F:11 registry posture), AA-5 (:12:3 consolidated authority register), ADR-0157 (registry-trust), ADR-0158 D-5/D-6, TR-10 (Positive Authority Attribution Gap — Priority Review Item, AD-12-0-R7). Analysis-grade until accepted by review act. Authority-axis completeness test (commission §9) applied to every determination.

---

## 1. REG-10 — No New Authority Surface (RQ-10; RG-12-4-C)

```text
REG-10  Registry architecture introduces NO NEW AUTHORITY
        SURFACE.

        DETERMINATION. The registry is an EXERCISE POINT of
        existing authority, never an authority locus:

          - The authority exercised at a registry is the
            owning Authority Domain's authority, executed
            through recorded governance (admission governance,
            canonical arbitration, conformance gating).

          - REG-1.d: a registry belongs to exactly one
            Authority Domain. No registry act is
            self-originated authority.

          - RM-5 preserved: registry posture never grants
            authority (F:11 Registry Mode constraining
            posture, unchanged).

          - ADR-0158 D-6 never-transfer triad holds at the
            registry plane: no registry act widens or narrows
            any authority scope, creates ownership, or
            creates/transfers/harmonises trust.

          - Registry-gated admission (F:11 Registry Mode)
            gates RECORD operations under recorded governance;
            it does not establish registry-governance
            authority (F12-RFC-REG-01 Observation: "does not
            establish new registry-governance authority").

        Where authority does NOT live (registry layer):

          in registries, registry categories, registry
          families, entrypoints, hubs, precedence layers,
          conformance gates, or canonical-entry selection
          considered as a surface.

        Where authority DOES live (registry layer):

          in the owning Authority Domain, exercised through
          the registry under recorded governance.

        What authority is exercised (registry layer):

          the owning domain's authority — admission
          (Declaration Admission Governance, ADR-0154),
          canonical arbitration (ADR-0140 D-6), conformance
          and revision gating (F:11 Registry Mode posture),
          scheme/routing declaration (REG-17, d4), taxonomy
          holding (REG-14, d4).

        What authority is prohibited (registry layer):

          authority creation, widening, narrowing, transfer;
          trust verdicts; federation engagement; visibility
          doctrine modification; mesh doctrine; ontology
          doctrine authorship; identity issuance (REG-3
          non-responsibilities).
```

---

## 2. REG-11 — Registry Authority vs Registry Trust (separation)

```text
REG-11  Two distinct authority-adjacent postures at the
        registry layer are kept separate (guarding the C-10
        vocabulary-collision pattern at registry scope):

        REGISTRY AUTHORITY
          The owning domain's authority exercised THROUGH the
          registry (admission, arbitration, gating). Object:
          the domain's own estate. Doctrine: RM-5, ADR-0154,
          ADR-0140 D-6.

        REGISTRY TRUST (ADR-0157)
          LOCAL EVALUATION of authority claims and capability
          use exercised AT registry operations. Object: OTHER
          parties' authority claims consumed through registry
          interactions. Doctrine: ADR-0157 TR-LAYER-1 —
          Layer A (authority trust) evaluates a claim's
          provenance; Layer B (use trust) evaluates a
          capability's use. Neither is transportable,
          harmonisable or family/federation-modifiable
          (ADR-0159 D-9).

        The two postures share the word "registry" and nothing
        else. Registry architecture is a CONSUMER of the
        trust vocabularies, never their author, holder or
        arbiter. The joint :12:6/:12:7 trust-vocabulary
        mapping obligation (C-10, TR-6) is untouched by this
        work unit.
```

---

## 3. REG-12 — TR-10 Interaction (RQ-11; Priority Review Item posture)

```text
REG-12  TR-10 (Positive Authority Attribution Gap) is
        MATERIALLY NARROWED at the registry layer.

        Narrowing achieved:

          1. EXERCISE-POINT VISIBILITY. The registry layer
             makes authority exercise explicit and
             attributable: every registry act is attributable
             to exactly one owning Authority Domain (REG-1.d).
             The apophatic chain ("authority does not live in
             registries/families/hubs/categories") is now
             joined by a positive structural fact: authority
             exercise at the meaning plane is
             domain-attributable by construction.

          2. ADMISSION IS RECORDED GOVERNANCE. Admission
             governance is Declaration Admission Governance
             (ADR-0154) — a ratified governance form operating
             under recorded authority, not a registry-invented
             power. The registry executes; the domain's
             recorded governance authorises.

          3. CANONICAL ARBITRATION IS MEANING AUTHORITY, NOT
             ESTATE AUTHORITY. Arbitrating which entry is
             canonical (ADR-0140 D-6) is the registry's
             meaning-plane responsibility; it exercises no
             authority over estates, boundaries, visibility,
             trust or participation.

        TR-10 residual (remains OPEN):

          The positive-attribution question one level up is
          untouched by :12:4: WHAT establishes that a given
          registry operates for a given domain — i.e. the
          MANDATE DECLARATION that constitutes a registry's
          governance. The estate records that admission
          governance is the form; it does not positively
          record who declares a registry into governance and
          by what mechanism. This is the same
          mandate/issuance lineage as identity issuance
          (AA-3/AA-4, deferred to GOV / F10-OQ1) and the
          TEN-03 governance-transfer question (TR-10 second
          instance).

        DISPOSITION. TR-10 remains OPEN (AD-12-0-R7
        Priority Review Item posture preserved). Narrowed at
        this layer; routed onward to :12:5 (collaboration
        boundaries), :12:7 (mesh layer) and GOV (mandate/
        issuance mechanics). No downstream work unit may
        treat the gap as closed (SD-12-1-R3 discipline).

        Authority statement (axis test satisfied): recorded
        above at REG-10 — where authority does not live, where
        it does live, what is exercised, what is prohibited.
```

---

## 4. IA-09 Consumption Note (C-3 boundary respected)

```text
REG-13  IA-09 (Registry Federation & Mesh Resolution,
        implementation-architecture contract, candidate-grade
        relative to the ratified corpus per the DM-9 posture)
        is consumed as follows:

          ALIGNED — IA-09 §3.2 (registry ownership remains
          explicit; federation does not alter ownership) and
          §3.3 (registry federation does not alter meaning;
          ownership remains authoritative for entry semantics)
          are consistent with REG-1, REG-8 and REG-10. Its
          §1.1..§1.3 single-fabric/logical-unity/topology-
          neutrality principles are mechanism-plane
          disciplines (DT-3 posture, :12:1) and consume
          cleanly.

          FENCED — IA-09 §1.4 (Mesh Authority Principle:
          "Authority belongs to the Fabric… The Mesh remains
          authoritative") remains the recorded position of
          contradiction C-3, routed to :12:7 (Mesh
          Determination) under AD-12-C-5. :12:4 neither
          adopts nor amends it. No mesh determination is
          made here.

          OWNERSHIP NOTE — ACA-07 D-6 assigned IA-03-O4
          (registry family federation) and IA-03-O5 (locator
          schemas) to IA-09. That is an IA-plane assignment;
          architectural determination of the same subjects
          remains with F:12 work units (:12:6 federation;
          scheme enumeration posture REG-16). The IA estate
          remains subordinate to ratified instruments (DM-9
          posture; F:13 entry-estate note).
```

---

## 5. Restriction Compliance

No federation determination (IA-09 §1.4 and ADR-0159 federation content fenced — REG-13, d2 REG-9), no mesh determination (:12:7), no implementation, no collaboration-boundary determination (:12:5), no pause lifted, no Register mutation, DT-1/DT-2/DT-6 unviolated (the registry is a surface within the accepted authority-boundary model).
