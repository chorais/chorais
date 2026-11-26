# Lattice Conformance Pathway — Registry Conformance Pathways
## CAND-0161 Lattice Pathway (Deliverable D-CON-2)

**Programme:** REGISTRY-ARCHITECTURE
**Phase:** Architecture Realisation
**Assessment:** CON-01 — Registry Conformance Pathways
**Artefact:** CAND-0161-registry-conformance-pathways-lattice-pathway.md
**Commission Deliverable:** D-CON-2 (Lattice Conformance Pathway — Lattice-specific planning document) per AUTHORITY-CONFORMANCE-01-COMMISSION-01 §4
**Status:** SUBMITTED
**Date:** 2026-11-26
**Executor:** ZED
**Tech Lead:** Authority

**Provenance:**
- Origin: REGISTRY-ARCHITECTURE / Architecture Realisation / AUTHORITY-CONFORMANCE-01-COMMISSION-01, issued under AD-IMP-01-SUBMISSION-01 (Lattice = Additive Realisation)
- Consumes: CAND-0161 D-CON-1 (conformance rules CR-1..CR-9, ordering constraints OC-1..OC-9, traceability matrix, validation strategy G-1..G-5 / V-FIN); CAND-0160 IMP-01 (evidence L-1..L-30, divergences LD-1..LD-7, migration scope M-L1..M-L7, risks R-6/R-7, uncertainties U-1/U-6/U-7); frozen corpus ADR-0151..0159; estate doctrine per commission §2 (ADR-0116/0117/0125/0136/0140 — object, behaviour, collection, lifecycle, contract/record doctrine)
- Disposition Authority: external

**Voice note.** PLANNING ARTEFACT per commission §5 — not an ADR.
Creates no doctrine, amends no doctrine, overrides no doctrine,
authorises no implementation. The sequence below is a
recommendation for Authority disposition. Shared rules are cited as
CR-x (D-CON-1 §5), ordering constraints as OC-x (D-CON-1 §3.2),
stages gates as G-x (D-CON-1 §7.1).

**Pathway class.** ADDITIVE REALISATION (per AD-IMP-01-SUBMISSION-01):
Lattice's conformance gap is dominated by ABSENCE (LD-1..LD-5, LD-7)
plus one observation (LD-6); nothing in the estate contradicts
doctrine at behaviour level except pending determination. The
pathway therefore adds constructs into an already
doctrine-close estate, sequenced so no stage ever removes a
conformant property.

---

# 1. Purpose

This pathway answers CPQ-2 (risk-minimising realisation sequence),
the Lattice halves of CPQ-4 (dependencies), CPQ-6 (stable points),
CPQ-7 (runtime risk) and CPQ-8 stage detail. Governing principle:
**each stage adds one doctrine concern's semantics completely
(CR-1) and leaves every previously conformant property intact
(CR-2, CR-7).**

---

# 2. Discover Summary

Evidence base (D-IMP-1 §5.1, keys abbreviated L-x):

```text
Identity today ....... {contract class, ULID}; supersede-not-update;
                       register revision 11 (L-3..L-6)
Reference layer ...... RecordReference universal edge (L-7); locator
                       prose-only (L-8); governance authority enums +
                       attribution-never-grant invariant (L-9)
Resolution ........... per-execution revalidated local consultation;
                       register pinning; fail-closed chorais:// /
                       plugins:// seam stub (L-11, L-12, L-24)
Admission ............ five ordered fail-closed gates (L-17)
Discovery ............ full governed local pipeline; visibility
                       gate per candidate (L-13..L-16)
Trust ................ local, at-use, never cached/granted; INHERIT
                       refuses symmetry/transitivity; BOUNDARY
                       refuses transfer (L-21, L-22)
Observation .......... FB-TRUST-POSTURE-RECORD persists Trust Level
                       as declared state (L-23)
Family ............... register families = taxonomy (L-27);
                       SupportsReplication: false (L-26); 0 flatten
                       hits (L-29)
Carried uncertainty .. U-6 (Authority Class value rule unread —
                       designation analogue is inference); U-7
                       (vocabulary-resolution runtime extent)
```

Estate doctrine constraints consumed (D-CON-1 §2.2): contract
doctrine ADR-0140 (schema changes land as versioned contract changes
through the derivation rule — CR-8); lifecycle ADR-0136 and object
doctrine ADR-0116 (records supersede, never update in place);
collection doctrine ADR-0125 (family membership ≠ collection
membership — separation requirement for M-L7); behaviour doctrine
ADR-0117 (behaviour-handler table changes are gated).

---

# 3. Migration Sequence (CPQ-2)

Stages PL-0..PL-6, then completion validation. Each stage's
justification states why it sits where it does.

```text
PL-0  DETERMINATION AND VERIFICATION PREREQUISITES (no code)
      Scope:
        V-L1  Verify U-6: read the FB-GOVERNANCE-RECORDS
              "Authority Class" full value rule and determine
              whether it can serve as the ADR-0152 authority-
              designation analogue (input to M-L2 design).
        D-L1  Authority determination of LD-6: is
              FB-TRUST-POSTURE-RECORD Trust Level permissible as
              declared state consumed by local evaluation, or is
              it a trust-propagation remnant? (M-L6 disposition.)
      Justification: OC-1 design work for M-L2 depends on V-L1;
      CR-3 requires routing LD-6 to the Authority rather than
      self-classifying. Both items gate later stages cheaply and
      require no implementation.
      Exit: V-L1 verdict recorded; LD-6 determined.

PL-1  IDENTITY SCHEMA — M-L1 (DC-1)
      Work: introduce namespace + name + version as the canonical
      identity triple, derived through the register-derivation
      machinery (registergen chokepoint; class-ID family prefix is
      already "namespace, not type name" — L-27), landing as a
      register revision bump with full regeneration (CR-8).
      Records remain keyed by contract class + ULID; the triple is
      the identity OF the record, not a new key.
      Doctrine: ADR-0151; contract doctrine ADR-0140 (revisioned
      contract change); object doctrine ADR-0116 (identity
      independent of record storage).
      Justification: OC-1 — identity precedes everything additive.
      Risk-minimising because registergen + regeneration gate
      (L-28) make the change versioned, gated and mechanically
      verified.
      Exit gate: G-1..G-5.

PL-2  ADDRESSABILITY LAYERS — M-L2 (DC-2)
      Work: extend the reference layer with locator and authority
      designation layers per ADR-0152; designation consumes the
      V-L1 verdict (governance authority class as designation
      substrate if verified, otherwise a new designation record
      class via the derivation rule); preserve "designation ≠
      authority grant" (the INV-5 invariant generalises the
      doctrine). Fabric-scope designation recorded as
      addressability-class concern (per ADR-0159 §18) — realise
      only if commissioned.
      Doctrine: ADR-0152; intent "designation grants nothing"
      (P-3, P-8).
      Justification: OC-1 satisfied by PL-1; OC-2/OC-3 — this
      stage unblocks M-L3 and (with PL-5) the discovery-expression
      form. Additive: RecordReference gains fields; nothing
      existing narrows.
      Exit gate: G-1..G-5.

PL-3  NAMED ADMISSION PIPELINE — M-L4 (DC-4)
      Work: name and centralise the five ordered fail-closed gates
      (L-17) into the canonical construct → ingest → validate →
      arbitrate → coerce shape as an observable named pipeline.
      COERCION STAGE DECISION: doctrine permits fail-closed
      refusal; coercion is not mandated as an operating default.
      RECOMMENDATION: realise the coerce stage as an
      identity-preserving normalisation stage only (canonical
      forms), keeping "invalid degrades" semantics — the pipeline
      is named and canonical; behaviour does not change. This
      keeps PL-3 behaviour-neutral.
      Doctrine: ADR-0154; behaviour doctrine ADR-0117 (handler
      table changes gated).
      Justification: independent of PL-1/PL-2 (OC-4 binds it to
      discovery/resolution consumers, not to identity), so it runs
      in parallel — cheapest risk-dominant item scheduled off the
      critical path.
      Exit gate: G-1..G-5 (G-3 emphasised: failure classes
      unchanged).

PL-4  TRUST LAYER A + PROVENANCE CHAIN — M-L5 (DC-7)
      Work: introduce authority trust (Layer A: "may this authority
      claim be accepted?") as a distinct gate above the existing
      use-posture layer (Layer B, L-21); enumerate the six-element
      provenance chain (PR-1..PR-6: authority origin, authority
      domain, lineage, evidence, delegation, integrity context) in
      provenance records per the contract-derivation rule; apply
      the LD-6 determination (PL-0 D-L1) to
      FB-TRUST-POSTURE-RECORD (M-L6).
      Doctrine: ADR-0157; intent "provenance federates, trust
      remains local" (P-2, P-5).
      Justification: after PL-1 (recommended) so authority origin
      in the chain cites canonical identities; independent of
      PL-2/PL-3. Additive: Layer A gates admission of authority
      claims that today are accepted without a distinct gate —
      tightening, never loosening (CR-2).
      Exit gate: G-1..G-5 (G-4: equivalent authority-evaluation
      outcomes across the change — ADR-0157 §16).

PL-5  REGISTRY-SEAM ACTIVATION — M-L3 (DC-3)  [REQUIRES SEPARATE
      COMMISSION]
      Work: activate the fail-closed seam (L-11) into real
      registry-mode resolution — consultation of registry
      authority for chorais:// / plugins:// FROM targets, with
      typed fail-closed failures (ET taxonomy), register pinning
      and scope non-widening; RG-analogues made explicit.
      Doctrine: ADR-0153; intent "consultation, never copy"
      (P-1, P-9).
      Justification: OC-2 — needs designation (PL-2) and canonical
      identity (PL-1) to consult against. Sequenced LATE because
      it is the pathway's only RUNTIME-behaviour migration (CPQ-7):
      executor query behaviour changes for registry-mode targets.
      Per D-IMP-2, recommended as its own commission so its
      behaviour change is authorised explicitly, not bundled.
      Until commissioned, the fail-closed stub remains conformant.
      Exit gate: G-1..G-5 plus runtime conformance checks
      (CRI-LT-1 instrument recommended — D-CON-1 §7.3).

PL-6  FAMILY CONSTRUCTS — M-L7 (DC-8/DC-9)  [REQUIRES SEPARATE
      COMMISSION]
      Work: additive Family (Governance) constructs — declared
      membership, declared boundary, declared governance structure;
      Governs/Holds/Participates/Peers-With relationship records —
      strictly disjoint from the register taxonomy families
      (F-A..F-F hold record classes; ADR-0158 §7 reconciliation)
      and from collection membership (ADR-0125 doctrine: collection
      membership is never family membership). Family federation is
      NOT built: DC-9 remains conformant-by-absence until family
      structures exist AND a boundary-crossing context exists.
      Doctrine: ADR-0158, ADR-0159; collection doctrine ADR-0125.
      Justification: OC-6 — governance precedes federation; OC-1
      via PL-1/PL-2 (members are identity-bearing, references
      machinery reused). Scheduled last because nothing blocks on
      it and it introduces the largest new semantic surface.
      Exit gate: G-1..G-5.

PL-7  COMPLETION VALIDATION
      Re-grade per D-CON-1 §7.2 (V-FIN-1..V-FIN-3).
```

## 3.1 Parallelism summary

```text
Critical path:  PL-0 → PL-1 → PL-2 → (PL-5 when commissioned)
Parallel track: PL-3 (any time after PL-0), PL-4 (after PL-1),
                PL-6 (after PL-2, when commissioned)
Authority gates: PL-0 D-L1 (LD-6); PL-5 and PL-6 commissions
```

---

# 4. Dependency Ordering (CPQ-4)

```text
BLOCKS RELATIONSHIP (Lattice)

PL-0 ──blocks──► PL-1 design, PL-2 design (V-L1), PL-4 (D-L1)
PL-1 ──blocks──► PL-2 (OC-1), PL-4 (authority-origin identity),
                 PL-5 (OC-1/OC-2)
PL-2 ──blocks──► PL-5 (OC-2), PL-6 (reference machinery, OC-6)
PL-3 ──blocks──► nothing (leaf; feeds OC-4 assurance to PL-5)
PL-4 ──blocks──► nothing (leaf; feeds DC-7 posture)
PL-5 ──blocks──► nothing (leaf; future federation realisation
                 would block on it via OC-5)
PL-6 ──blocks──► nothing (leaf; future family federation would
                 block on it via OC-6)

NO CYCLES. No stage blocks on a stage later than itself.
```

---

# 5. Stable States (CPQ-6)

Intermediate states that remain architecturally valid (CR-1, CR-7,
CR-9); each is a legitimate stopping point if the Authority pauses
the pathway:

```text
S0  CURRENT ESTATE (valid today)
    Single local authority domain; discovery/trust/resolution
    conformant locally; identity/addressability/family absent;
    federation inert-aligned. Conformant-by-absence postures
    recorded (D-IMP-3 §2).

S1  AFTER PL-1 — canonical triple, records unchanged
    Valid because ADR-0151 identity is independent of storage
    (P-8): the triple identifies; ULIDs still address records.
    No consumer semantics change.

S2  AFTER PL-2 — full addressability stack, local-only resolution
    Valid: locator/designation layers exist and grant nothing;
    resolution semantics untouched. P-3 preserved.

S3  AFTER PL-4 — Layer A gate live, chain enumerated
    Valid: trust posture strictly tightened (new gate refuses
    what was previously accepted unexamined — a fail-closed
    improvement, CR-2); use-posture behaviour unchanged.

S4  AFTER PL-3 — named pipeline, same behaviour
    Valid: canonical shape, unchanged outcomes (CR-7).

S5  AFTER PL-5 — registry-mode resolution realised
    Valid: consultation semantics with typed failures; single
    domain retained. (Only state requiring runtime revalidation.)

S6  AFTER PL-6 — family governance declared structure exists
    Valid: structure grants nothing (P-6, P-7); no boundary
    crossing exists to confer anything.

COMPLETION — every NOT IMPLEMENTED grade is either realised
    (where commissioned) or carries a conformant-by-absence
    rationale (CR-9): expected residual NOT IMPLEMENTED =
    federation runtime (if never commissioned) and family
    federation (until both families and boundaries exist).
```

---

# 6. Validation Stages (CPQ-8 estate detail)

Per-stage gates G-1..G-5 (D-CON-1 §7.1) with Lattice instruments:

```text
L-V0  PL-0 outputs: V-L1 verdict + LD-6 determination recorded
      (Authority act validation).
L-V1  PL-1: registergen regeneration passes (L-28 gate);
      contracts_test green; identity triples verifiable for every
      register class; P-8 spot-check (no identity key embeds
      location/authority).
L-V2  PL-2: locator/designation contract records derived per
      ADR-0140 rule; designation-grants-nothing invariant tested;
      discovery scope gate still narrows monotonically.
L-V3  PL-3: pipeline stages named and ordered; failure classes
      identical pre/post (G-3); behaviour-handler table gated per
      ADR-0117 doctrine.
L-V4  PL-5 (when commissioned): seam targets resolve by
      consultation; scope non-widening asserted; ET failures typed;
      restartcheck/restart fixtures green.
L-V5  PL-4: Layer A refusal paths typed; chain elements PR-1..PR-6
      present on new provenance records; INHERIT/BOUNDARY refusals
      still hold (regression); G-4 equivalent-outcome check.
L-V6  PL-6 (when commissioned): membership typed/fail-closed;
      family boundary confers nothing; taxonomy families
      untouched; collection/family separation asserted.
L-V7  Completion: V-FIN-1..V-FIN-3 (D-CON-1 §7.2).
```

---

# 7. Runtime Risk Classification (CPQ-7)

```text
MIGRATION   RUNTIME   DATA      BEHAVIOUR   CONTRACT
M-L1        no        YES       no          YES (register revision)
M-L2        no        no        no          YES (new contract records)
M-L3        YES       no        YES         no
M-L4        no        no        no*         no (*named only;
                                            behaviour-neutral)
M-L5        no        no        YES         YES (provenance records)
M-L6        no        no        no          (determination-dependent)
M-L7        no        no        no          YES (new contract records)
```

Notes:

```text
RRT-1  M-L1 is the pathway's only DATA migration (register
       revision + regeneration); mechanically gated (CR-8), lowest
       risk of the contract items.
RRT-2  M-L3 is the only RUNTIME + BEHAVIOUR migration; isolated at
       PL-5, separately commissioned — blast radius contained to
       registry-mode query targets.
RRT-3  M-L5's BEHAVIOUR change is tightening-only (new refusals
       where none existed); no loosening path exists.
```

---

# 8. Risk Analysis

Carried from IMP-01 (R-6, R-7) with pathway-specific assessment:

```text
RL-1  STATIC EVIDENCE BASE (U-1, R-6) — postures could shift on
      runtime validation. Mitigation: stage gates G-1..G-5 + the
      estate's own conformance/certify tooling recommended as the
      CRI-LT-1 instrument. Severity: LOW (Lattice's contract-test
      culture makes static postures unusually reliable).

RL-2  U-6 / U-7 UNVERIFIED INFERENCE (R-7) — M-L2 design depends
      on the V-L1 verdict; if the Authority Class rule cannot
      serve as designation, a new designation record class is
      derived (contract doctrine path, no doctrine change).
      Mitigation: PL-0 gate before design. Severity: LOW.

RL-3  LD-6 DETERMINATION OUTCOME (R-7) — if the Authority
      classifies FB-TRUST-POSTURE-RECORD Trust Level as a remnant,
      M-L5 scope grows by one carrier removal (still additive-class
      work: migrate the record class, not the semantics).
      Mitigation: PL-0 determination; M-L5 scoped conditionally.
      Severity: LOW.

RL-4  REGISTER REVISION RIPPLE (M-L1) — every contract consumer
      revalidates against the new revision; downstream regeneration
      (behaviourgen, semantic-matrix) must complete atomically.
      Mitigation: CR-8 single-revision landing; regeneration gate
      is already the estate's discipline. Severity: LOW-MEDIUM.

RL-5  SEAM ACTIVATION PREMATURITY (M-L3) — activating registry-mode
      resolution before PL-1/PL-2 complete would consult against
      unnamed identities and unaddressable targets.
      Mitigation: OC-1/OC-2 ordering; separate commission.
      Severity: MEDIUM if sequencing violated, LOW if honoured.

RL-6  FAMILY/COLLECTION CONFLATION (M-L7) — the estate's strongest
      existing membership semantics are COLLECTION membership
      (L-25); a careless family build could reuse them.
      Mitigation: ADR-0125 separation requirement explicit in PL-6;
      disjoint holdings per ADR-0158 §7. Severity: LOW with the
      constraint stated.

RL-7  DOCTRINE-FREEZE DRIFT — any stage discovering that conformance
      requires a semantic not present in the frozen corpus MUST
      stop and route to the Authority (CR-3), never extend.
      Severity: process risk only.
```

---

# 9. Acceptance-Criteria Mapping

```text
AC-CON-3  Lattice pathway complete ............ §3 (sequence),
           §4 (ordering), §5 (stable states), §6 (validation),
           §8 (risk)
AC-CON-5  Sequencing justified ................ per-stage
           justification + OC citations (§3)
AC-CON-7  No architecture modified ............ voice note;
           PL-5/PL-6 flagged as requiring separate commissions;
           nothing authorised
(AC-CON-1/2/6 shared → D-CON-1; AC-CON-4 → D-CON-3)
```

---

```text
END OF LATTICE PATHWAY CAND-0161 (D-CON-2)
```
