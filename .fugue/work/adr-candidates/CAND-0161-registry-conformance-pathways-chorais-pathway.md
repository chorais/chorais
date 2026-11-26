# Chorais Conformance Pathway — Registry Conformance Pathways
## CAND-0161 Chorais Pathway (Deliverable D-CON-3)

**Programme:** REGISTRY-ARCHITECTURE
**Phase:** Architecture Realisation
**Assessment:** CON-01 — Registry Conformance Pathways
**Artefact:** CAND-0161-registry-conformance-pathways-chorais-pathway.md
**Commission Deliverable:** D-CON-3 (Chorais Conformance Pathway — Chorais-specific planning document) per AUTHORITY-CONFORMANCE-01-COMMISSION-01 §4
**Status:** SUBMITTED
**Date:** 2026-11-26
**Executor:** ZED
**Tech Lead:** Authority

**Provenance:**
- Origin: REGISTRY-ARCHITECTURE / Architecture Realisation / AUTHORITY-CONFORMANCE-01-COMMISSION-01, issued under AD-IMP-01-SUBMISSION-01 (Chorais = Corrective Realisation)
- Consumes: CAND-0161 D-CON-1 (CR-1..CR-9, OC-1..OC-9, traceability matrix, validation strategy); CAND-0160 IMP-01 (evidence C-1..C-27, divergences CD-1..CD-10, migration scope M-C0..M-C7, risks R-1..R-5, uncertainties U-2..U-5); frozen corpus ADR-0151..0159; Chorais own corpus (ADR-0002, ADR-0018, ADR-0019, ADR-0047/0048, ADR-0104, ADR-0105 — the doctrine-of-record for behaviour being reconciled, D-CON-1 §2.3); estate doctrine per commission §2 as semantic target
- Disposition Authority: external

**Voice note.** PLANNING ARTEFACT per commission §5 — not an ADR.
Creates no doctrine, amends no doctrine, overrides no doctrine,
authorises no implementation. The sequence below is a
recommendation for Authority disposition. Shared rules cited as
CR-x (D-CON-1 §5), constraints as OC-x (D-CON-1 §3.2), gates as
G-x (D-CON-1 §7.1). Where reconciliation supersedes behaviour that
the estate's own corpus records (ADR-0019, ADR-0048, ADR-0105),
the behavioural supersession is an implementation change only; the
estate records themselves require conformance re-alignment by the
Authority (§8 note) — never by this pathway.

**Pathway class.** CORRECTIVE REALISATION (per
AD-IMP-01-SUBMISSION-01): Chorais's conformance gap is dominated by
CONTRADICTION (CD-3, CD-5..CD-8 at core-doctrine level). The
pathway reconciles semantics — removing contradicted behaviour and
building absent constructs — sequenced so the estate remains
operational and fail-closed at every stage boundary (CR-1, CR-2).

---

# 1. Purpose

This pathway answers CPQ-3 (risk-minimising reconciliation sequence
for semantic divergence), the Chorais halves of CPQ-4/CPQ-6/CPQ-7
and CPQ-8 stage detail. Governing principle: **reconcile the
substrate first, the identity spine second, the semantics third —
no stage rewrites behaviour that a later stage would rewrite again.**

---

# 2. Discover Summary

Evidence base (D-IMP-1 §5.2, keys abbreviated C-x):

```text
Substrate split ...... two registry generations (ingress/governor
                       plain-dict vs BaseCategoryRegistry) + TWO
                       divergent boundary-adapter copies; hub.py
                       2955 ln / discovery.py 3297 ln monoliths
                       (C-16, C-24; delta uncharacterised — U-5)
Identity ............. category:namespace:name@version; silent
                       "1.0" default; semver-variant aliasing
                       (test-contracted); content-addressed
                       contract (C-2, C-3, C-5, C-26)
Addressability ....... none; hard-coded trusted-authority
                       allowlist {"chorus-stdlib","chorus-runtime",
                       "workspace-root","registry-hub"} (C-6, C-20;
                       intent of "registry-hub" unknown — U-4)
Resolution ........... dict lookup; plain KeyError; no RG-analogue;
                       distributed = content-equality (C-5, C-11,
                       C-21)
Admission ........    governance-first both paths; UNGOVERNED
                       contexts allowed=True; no named pipeline
                       (C-5, C-7, C-8)
Federation ........... partitions not Authority Domains; portable
                       trust_rank 0-7; consensus = AVERAGE rank;
                       no FED-4 (C-11, C-13, C-21)
Discovery ............ ingestion ("discovery_ingestion"); no
                       visibility/candidates/filters/surfaces
                       (C-7, C-17, C-20)
Trust ................ verdicts portable in four carriers; trust
                       INSIDE provenance default "AUTHORIZED"; FOUR
                       vocabularies; remote evaluation reads
                       carried metadata; attacher unwired (C-6,
                       C-10..C-15, C-25; U-3)
Replication .......... gossip sync; payload copy; content-equality;
                       replication_factor + "eventual" in CLI
                       (C-11, C-12, C-19)
Families ............. naming divergences only; no constructs
                       (C-9, C-18, C-23)
Substrate liveness ... distributed substrate production wiring NOT
                       fully traced (C-27; U-2) — latent vs live
                       undetermined
```

Own-corpus doctrine consumed (D-CON-1 §2.3): ADR-0018 (the security
gate whose portable verdicts must become local), ADR-0019 (registry
trust model — vocabulary source), ADR-0047/0048 (federation
metadata/trust — partition-rank source), ADR-0104 (CandidateSet
owner — discovery must NOT repurpose it), ADR-0105 (provenance
trust integrity — the trust-inside-provenance source), ADR-0002
(register contract — identity change surface).

---

# 3. Reconciliation Sequence (CPQ-3)

Stages PC-0..PC-9, then completion validation. Justification per
stage.

```text
PC-0  VERIFICATION PREREQUISITES (read-only; no code)
      Scope:
        V-C1  Resolve U-2: trace production wiring of the
              distributed substrate (registry.py, sync engine,
              distributed router — consumers C-27) and determine
              LATENT vs LIVE. Decides whether PC-7 (trust) and
              PC-8 (replication) are design-time re-semantics or
              operational migrations (R-1).
        V-C2  Characterise the behavioural delta between the two
              boundary-adapter copies (U-5) — input to PC-1.
        V-C3  Resolve U-4: intent of the "registry-hub" allowlist
              token (design history/Authority recollection; not
              determinable from code).
        V-C4  Frame U-3: provenance attacher retire-vs-wire —
              assembled as a decision input for PC-7 TC-5.
      Justification: OC-7/OC-8 sequencing cannot be finalised
      without V-C1 (D-IMP-2 risk R-1 resolution path); CR-3 —
      no stage may guess. All four are read-only.
      Exit: verdicts recorded; sequence re-confirmed or re-justified.

PC-1  STRUCTURAL RECONCILIATION — M-C0  [OC-8; blocks ALL]
      Work: reconcile to ONE registry generation (extend
      BaseCategoryRegistry substrate or retire the plain-dict
      generations with mapping), ONE boundary-adapter copy
      (V-C2-informed merge), and carve out of the monoliths ONLY
      the surfaces the pathway touches (discovery boundary in
      discovery.py; registry access seams in hub.py) — no
      speculative decomposition.
      Doctrine: none created — this is estate hygiene; the
      canonical registry contract (ADR-0002) is the target shape.
      Justification: OC-8 — divergent semantics cannot be applied
      twice; every later stage has exactly one substrate to change
      (R-5 mitigation).
      Exit gate: G-1..G-5 with behaviour-equivalence emphasis
      (G-4: outcomes identical pre/post — pure structure change).

PC-2  IDENTITY FAIL-CLOSED + DE-ALIASING — M-C1 (DC-1)
      Work: (i) split_name_and_version fails closed on absent
      version (no "1.0" default); (ii) remove semver-variant
      aliasing — one identity, one key (the aliasing is
      test-contracted: the contract test is REWRITTEN as part of
      the explicit contract-change act, CR-8); (iii) resolve the
      content-addressed contract question — RECOMMENDATION: keep
      the fingerprint/snapshot hash as INTEGRITY CONTEXT carried
      alongside, never inside, the identity triple (ADR-0157 PR-6
      placement); the triple (category:namespace:name@version)
      becomes the pure identity.
      Doctrine: ADR-0151; own-corpus ADR-0002 (register contract
      surface).
      Justification: OC-1 — everything downstream designates
      identities; R-2 contained by doing it as one versioned act.
      Exit gate: G-1..G-5; compatibility-suite rewrite verified.

PC-3  DISCOVERY-TO-ADMISSION RELABEL — M-C5 phase 1
      Work: reclassify the ingestion pipeline as ADMISSION
      GOVERNANCE — boundary labels "discovery_ingestion" become
      admission-class labels; loader/ingestion surfaces named as
      admission; no behaviour change.
      Doctrine: ADR-0154 (ingestion IS admission); ADR-0156 §18
      conformance-observation lineage closed by implementation.
      Justification: cheapest divergence-elimination in the estate
      (CD-6's definitional half); independent of identity; removes
      the recorded divergence's NAMING before the real discovery
      layer exists — and prevents any new code from inheriting the
      wrong label. OC-4: admission now correctly precedes (and
      names) what discovery will later consume.
      Exit gate: G-1..G-5 (G-4: zero outcome change).

PC-4  ADDRESSABILITY LAYER + DESIGNATION — M-C2 (DC-2)
      Work: build identity → reference → locator →
      discovery-expression layering (currently 0 hits); replace
      the hard-coded allowlist with designation-not-grant
      machinery per the V-C3 verdict (the allowlist's four tokens
      become declared designations or are retired); scope
      non-widening asserted at the designation layer.
      Doctrine: ADR-0152; intent "designation grants nothing"
      (P-3, P-8).
      Justification: OC-2/OC-3 — unblocks consultation (PC-5) and
      discovery expressions (PC-8); OC-9 adjacent — designation is
      also the substrate visibility gating will refuse through.
      Exit gate: G-1..G-5.

PC-5  CONSULTATION LAYER (LOCAL) — M-C3 phase 1 (DC-3)
      Work: introduce the consultation construct for local
      resolution — resolution = asking the local authority, with
      typed fail-closed failures replacing plain KeyError
      (registry_errors unification with the execution-layer
      module), and the RG-1..RG-5 analogues made explicit
      (per-execution revalidation posture where revalidation
      applies; register/contract pinning).
      Doctrine: ADR-0153; intent "consultation, never copy"
      (P-1, P-9).
      Justification: OC-2 satisfied (PC-4); distributed
      consultation (phase 2) is DELIBERATELY deferred into PC-8 —
      reconciling distributed resolution before the replication
      posture is settled would reconcile twice (OC-7).
      Exit gate: G-1..G-5 (G-3: typed failures on every resolution
      path).

PC-6  REPLICATION POSTURE SETTLEMENT — M-C6 decision gate
      [REQUIRES AUTHORITY DIRECTION]
      Work: no code. Present the V-C1 verdict (latent vs live) and
      the target semantic (interaction-across-boundary with
      visibility-first local holding; authoritative declarations,
      grants, verdicts, acceptance decisions never replicate —
      ADR-0159 §10, ADR-0155 replication≠federation) for Authority
      direction on: execution mode (design-time vs operational
      migration), sequencing relative to PC-7, and scope of any
      data-state transition.
      Doctrine: ADR-0155, ADR-0159; principles P-1, P-7, P-8.
      Justification: OC-7 — the carriage floor (PC-7 TC-4) depends
      on what actually crosses boundaries; D-IMP-2 entanglement
      note honoured; R-1/R-3 exposure bounded by deciding before
      building.
      Exit: Authority direction recorded; PC-7/PC-8 sequence
      confirmed.

PC-7  TRUST-LOCALITY MIGRATION — M-C4 (DC-7)  [DEEPEST ITEM;
      sub-steps TC-1..TC-5]
      TC-1  STOP VERDICTS TRAVELLING (local carriers): precedence
            ordering (C-15) and CLI trust display (C-19) consume
            evaluation-time posture, not stored verdicts;
            security_contract trust fields become evaluation-time
            classification only.
      TC-2  DE-CARRY TRUST FROM PROVENANCE: remove
            ProvenanceMetadata.trust_level and the "AUTHORIZED"
            default (C-10) — provenance carries origin/lineage/
            evidence per the six-element chain, never verdicts
            (P-5). Trust inside provenance (own-corpus ADR-0105
            behaviour) is superseded in behaviour.
      TC-3  VOCABULARY UNIFICATION: collapse the four vocabularies
            (C-25) into ONE local-evaluation posture vocabulary;
            the security gate (ADR-0018 behaviour), federation
            evaluator (ADR-0048 behaviour) and remote-evaluation
            path (C-14) all evaluate locally instead of reading
            carried rank. Blast-radius item (R-3) — executed
            atomically per CR-1.
      TC-4  CARRIAGE FLOOR: define what provenance MUST be
            answerable at a receiving domain and what MUST NOT
            travel as provenance (trust verdicts, authority
            grants, acceptance decisions — ADR-0157 §11); NO
            serialization/envelope/transport selection (explicitly
            deferred, ADR-0157 §19; AC-TRUST-10 posture preserved).
      TC-5  ATTACHER WIRE-OR-RETIRE: per V-C4, either wire
            registry_provenance_attacher.py as the carriage
            implementation (production path) or retire it — no
            third state (U-3 closed).
      Doctrine: ADR-0157; own-corpus ADR-0019/ADR-0105/ADR-0048
      behaviour superseded in implementation (§8 note).
      Justification: after PC-6 posture settlement (OC-7); after
      PC-4/PC-5 so evaluation consumes designation and
      consultation, not name-matching (the allowlist would
      otherwise survive inside the new evaluation vocabulary).
      CR-2 throughout: every removal of a portable verdict tightens.
      Exit gate: G-1..G-5 (G-4: equivalent authority-evaluation
      outcomes; equivalent use decisions NOT required — ADR-0157
      §16).

PC-8  DISTRIBUTED RECONCILIATION + DISCOVERY PHASE 2
      Work (two coordinated movements, one stage because they share
      the substrate):
        (a) M-C6 execution per PC-6 direction: replication-first
            substrate → interaction-across-boundary; distributed
            resolution completes M-C3 phase 2 (consultation across
            boundaries, RG-5 analogue) replacing content-equality
            (CD-3 distributed half closed); consistency semantics
            move from payload-identity to declared-state +
            visibility-first holding.
        (b) M-C5 phase 2: candidate knowledge construction —
            visibility substrate consumption (OC-9: a visibility
            determination source is built or consumed per the
            effectual visibility doctrine — ADR-0133 remains the
            semantic target), governance filter (OC-4: admission
            state from PC-3's correctly-named pipeline) →
            collection filter → discovery execution → candidate
            set of REFERENCES; discovery expressions from PC-4;
            surfaces (local first; distributed/federated only as
            commissioned). CandidateSet machinery (ADR-0104) NOT
            repurposed — the discovery layer owns its own candidate
            construction per ADR-0156 §3.
      Doctrine: ADR-0153, ADR-0155, ADR-0156, ADR-0159; visibility
      doctrine ADR-0133 (effectual substrate).
      Justification: OC-5/OC-7/OC-9 all converge here — carriage
      floor settled (TC-4) before exchange semantics; replication
      posture settled (PC-6) before distributed resolution; both
      after the identity spine. Largest single stage; MAY be
      split into PC-8a/PC-8b commissions if the Authority prefers.
      Exit gate: G-1..G-5 + runtime conformance checks
      (CRI-LT-1 instrument recommended).

PC-9  FAMILY CONSTRUCTS — M-C7 (DC-8/DC-9)  [REQUIRES SEPARATE
      COMMISSION]
      Work: additive Family (Governance) constructs — declared
      membership, boundary, governance structure;
      Governs/Holds/Participates/Peers-With; disjoint from the
      governance-METADATA schema family (C-9 — rename
      disambiguation recommended to prevent confusion); family
      federation NOT built (DC-9 conformant-by-absence until
      families and boundaries exist).
      Doctrine: ADR-0158, ADR-0159.
      Justification: OC-6; scheduled last (nothing blocks on it);
      depends on PC-4 reference machinery.
      Exit gate: G-1..G-5.

PC-10  COMPLETION VALIDATION
       Re-grade per D-CON-1 §7.2 (V-FIN-1..V-FIN-3).
```

## 3.1 Parallelism summary

```text
Critical path:  PC-0 → PC-1 → PC-2 → PC-4 → PC-5 → PC-6 → PC-7
                → PC-8
Parallel track: PC-3 (after PC-1, any time), PC-9 (after PC-4,
                when commissioned)
Authority gates: PC-0 verdicts; PC-6 direction; PC-9 commission;
                 PC-8 possibly split into two commissions
```

---

# 4. Dependency Ordering (CPQ-4)

```text
BLOCKS RELATIONSHIP (Chorais)

PC-0 ──blocks──► PC-1 (V-C2), PC-6 (V-C1), PC-7 TC-5 (V-C4),
                 allowlist handling in PC-4 (V-C3)
PC-1 ──blocks──► ALL of PC-2..PC-9 (OC-8)
PC-2 ──blocks──► PC-4 (OC-1), PC-5 (identities to consult)
PC-3 ──blocks──► PC-8(b) (OC-4: governance filter consumes
                 admission state)
PC-4 ──blocks──► PC-5 (OC-2), PC-8(b) (OC-3: expressions),
                 PC-9 (reference machinery)
PC-5 ──blocks──► PC-8(a) (distributed consultation completes it)
PC-6 ──blocks──► PC-7 TC-4 (OC-7), PC-8(a) (execution mode)
PC-7 ──blocks──► PC-8(a) (OC-5: carriage floor before exchange)
PC-8 ──blocks──► nothing (leaf)
PC-9 ──blocks──► nothing (leaf)

NO CYCLES. PC-3/PC-4 are intentionally sequenced PC-3 first where
both could start post-PC-1: the relabel is hours-scale and removes
the recorded divergence name from every surface new code touches.
```

---

# 5. Stable States (CPQ-6)

Architecturally valid intermediate states (CR-1, CR-2, CR-7).
NOTE: stable ≠ conformant on untouched axes — an intermediate state
is valid when it is operational, fail-closed, introduces NO NEW
corpus violation, and completes its own semantics (CR-1):

```text
S-C0  CURRENT (valid today, divergent) — operational estate with
      recorded divergences (D-IMP-3 §3).

S-C1  AFTER PC-1 — one generation, one adapter, carved seams.
      Current semantics intact; every later change has one target.

S-C2  AFTER PC-2 — strict identity: fail-closed versioning, no
      aliasing, pure triple with integrity context alongside.
      Stricter admission (some previously-accepted registrations
      now refuse) — a fail-closed tightening.

S-C3  AFTER PC-3 — ingestion named admission everywhere; discovery
      name reserved for the future concern. No behaviour change.

S-C4  AFTER PC-4 — designation machinery; allowlist gone (or
      declared per V-C3). Resolution still name-based locally
      (unchanged semantics) — valid because no NEW violation is
      introduced.

S-C5  AFTER PC-5 — local resolution consults with typed failures.
      Distributed surfaces untouched (still content-equality —
      the recorded divergence persists THERE until PC-8, bounded
      by V-C1's liveness verdict).

S-C6  AFTER PC-7 — trust is local everywhere it is evaluated;
      provenance carries no verdicts; one vocabulary; carriage
      floor defined. Distributed substrate semantics unchanged
      until PC-8 — valid per the same bounded-persistence rule,
      PROVIDED PC-6 direction confirmed the ordering.

S-C7  AFTER PC-8 — distributed substrate interaction-based;
      discovery builds candidate knowledge from visible declared
      state; resolution consults across boundaries. The estate's
      core divergences (CD-3, CD-5, CD-6, CD-8) are closed.

S-C8  AFTER PC-9 — family structure exists; grants nothing.

COMPLETION — per CR-9: no NON-CONFORMANT grade; residual NOT
      IMPLEMENTED items (federated discovery surfaces beyond
      local, family federation) carry conformant-by-absence
      rationale until commissioned.
```

---

# 6. Validation Stages (CPQ-8 estate detail)

Per-stage gates G-1..G-5 with Chorais instruments:

```text
C-V0  PC-0 verdicts recorded (U-2..U-5 closed or explicitly
      accepted by the Authority).
C-V1  PC-1: single-generation assertion (no plain-dict registry
      hits outside retired paths); single adapter (diff -q clean);
      behaviour-equivalence suite green unchanged.
C-V2  PC-2: absent-version registration REFUSES (typed); aliasing
      lookups fail; compatibility contract test rewritten and
      green; identity triple pure (fingerprint outside).
C-V3  PC-3: zero "discovery_ingestion" boundary labels; admission
      labels present; decision log/golden records regenerated per
      R-4 discipline.
C-V4  PC-4: locator/expression layer present; designation grants
      nothing (negative tests); scope non-widening asserted.
C-V5  PC-5: no plain KeyError on resolution paths; typed failures
      classified through FR-CAN-1; revalidation posture asserted.
C-V6  PC-6: Authority direction recorded (act validation).
C-V7  PC-7: no trust field in any provenance payload; no stored
      verdict read by any evaluator (C-14 remote path now
      evaluates locally); ONE vocabulary in code; carriage floor
      documented without format selection; attacher state resolved.
C-V8  PC-8: no payload-copy consistency semantics; consultation
      across boundaries typed; visibility gate precedes candidate
      build; results are references; ADR-0104 machinery untouched.
C-V9  PC-9 (when commissioned): family constructs typed/fail-
      closed; metadata-schema family renamed/disambiguated.
C-V10 Completion: V-FIN-1..V-FIN-3 (D-CON-1 §7.2).
```

---

# 7. Runtime Risk Classification (CPQ-7)

```text
MIGRATION      RUNTIME   DATA      BEHAVIOUR   CONTRACT
M-C0 (PC-1)    no        no        no*         no (*structure only)
M-C1 (PC-2)    no        no        YES         YES (identity contract
                                               act)
M-C5p1 (PC-3)  no        no        no          no (labels/log only)
M-C2 (PC-4)    no        no        YES         YES (new layers)
M-C3p1 (PC-5)  YES       no        YES         no (typed failures)
M-C4 (PC-7)    YES       YES       YES         YES (carriage floor;
                                               verdict-state
                                               deprecation)
M-C6+M-C3p2    YES       YES       YES         YES (if LIVE per
  +M-C5p2 (PC-8)                               V-C1: replicated
                                               state transition)
M-C7 (PC-9)    no        no        no          YES (new constructs)
```

Notes:

```text
RCT-1  PC-8 is the pathway's maximum-exposure stage (all four
       classes) IF the substrate is LIVE (V-C1). If LATENT, its
       data/runtime exposure collapses to design-time. This is why
       PC-0/PC-6 precede it absolutely (R-1 mitigation).
RCT-2  PC-7's DATA component is deprecation of persisted verdict
       state (security_contract fields, source_trust_rank) —
       requires a migration-or-tombstone decision per carrier,
       with provenance monotonicity preserved (CR-5: historical
       chains are never destroyed, only no longer trusted).
RCT-3  PC-2/PC-3/PC-5 each rewrite decision-log, golden or
       contract-test records that encode current behaviour
       (R-4) — regeneration is part of the stage, not cleanup.
```

---

# 8. Risk Analysis

```text
RC-1  LATENT-VS-LIVE SUBSTRATE (U-2, R-1) — dominates PC-8
      exposure. Mitigation: PC-0 V-C1 gate + PC-6 Authority
      direction; PC-8 explicitly never starts before both.
      Severity: HIGH if unaddressed; controlled by the gates.

RC-2  IDENTITY CONTRACT BREAKAGE (R-2) — fail-closed versioning
      and de-aliasing change externally observable identity
      behaviour; the compatibility test is the enforcer being
      rewritten. Mitigation: single versioned contract-change act
      (CR-8); downstream consumers inventoried at PC-2 design.
      Severity: MEDIUM.

RC-3  TRUST UNIFICATION BLAST RADIUS (R-3, OD-6) — four
      vocabularies feed gate, evaluator, precedence, CLI; the
      strongest tests encode the divergent behaviour. Mitigation:
      TC-3 atomic per CR-1; test rewrite planned INTO the stage
      (RCT-3); G-4 equivalent-outcome check scoped per ADR-0157
      §16 (equivalent authority-evaluation outcomes required;
      equivalent use decisions not). Severity: HIGH — the
      pathway's principal risk, scheduled deliberately mid-pathway
      so PC-1..PC-5 de-risk the substrate first.

RC-4  MONOLITH SEQUENCING (R-5) — hub.py/discovery.py touched by
      PC-3, PC-5, PC-7, PC-8. Mitigation: PC-1 carve-outs limited
      to touched seams; each later stage re-reads the carved
      seam only. Severity: LOW if PC-1 honoured.

RC-5  DECISION-LOG/GOLDEN ENCODING (R-4) — rotated decision log
      with replay oracle refs (C-8) encodes current admission and
      gate behaviour. Mitigation: versioned regeneration at
      PC-2/PC-3/PC-5; oracle refs updated in the same act.
      Severity: MEDIUM.

RC-6  ESTATE-CORPUS RE-ALIGNMENT EXPOSURE — PC-2/PC-7/PC-8
      supersede behaviour recorded in the estate's own corpus
      (ADR-0002 identity surface, ADR-0018/0019 trust, ADR-0047/
      0048 federation, ADR-0105 provenance-trust, ADR-0104
      boundary). This pathway supersedes BEHAVIOUR only; the
      estate records themselves require conformance
      re-alignment, which is an AUTHORITY matter (the frozen
      Registry Architecture corpus governs; the estate corpus is
      not amended by planning artefacts — CR-3).
      RECOMMENDATION: bundle an estate-corpus conformance
      re-alignment act into whichever realisation commission
      executes PC-2/PC-7/PC-8, so doctrine-of-record and
      behaviour converge in one authority act per concern.
      Severity: process risk; flagged, not executable here.

RC-7  STATIC EVIDENCE BASE (U-1) — as RL-1; Chorais's suite is
      large but behaviour-encoding; static postures less reliable
      than Lattice's. Mitigation: CRI-LT-1 instrument at PC-8 and
      completion. Severity: MEDIUM.

RC-8  DOCTRINE-FREEZE DRIFT (CR-3) — any stage discovering that
      conformance requires corpus-absent semantics (e.g. a
      visibility substrate form for PC-8(b)) MUST stop and route
      to the Authority. PC-8(b)'s visibility substrate is the
      most likely trigger: ADR-0133 is the semantic target; its
      realisation form is an implementation choice UNLESS it
      would require doctrinal content — then it routes.
      Severity: process risk; flagged.
```

---

# 9. Acceptance-Criteria Mapping

```text
AC-CON-4  Chorais pathway complete ............ §3 (reconciliation
           sequence), §3 per-stage semantic migration plan
           (inline), §4 (ordering), §5 (stable states),
           §6 (validation), §8 (risk)
AC-CON-5  Sequencing justified ................ per-stage
           justification + OC citations (§3); OC-7/OC-8 shape
           the whole sequence
AC-CON-7  No architecture modified ............ voice note;
           PC-6/PC-8/PC-9 flagged as requiring Authority
           direction or separate commissions; estate-corpus
           re-alignment routed, not executed (RC-6); nothing
           authorised
(AC-CON-1/2/6 shared → D-CON-1; AC-CON-3 → D-CON-2)
```

---

```text
END OF CHORAIS PATHWAY CAND-0161 (D-CON-3)
```
