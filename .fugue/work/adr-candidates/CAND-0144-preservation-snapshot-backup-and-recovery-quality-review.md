# CAND-0144 — Preservation, Snapshot, Backup and Recovery — ADR Quality Review

**Review Type:** ADR Quality Review (ECOS-F Method)
**Candidate Reviewed:** CAND-0144 — Preservation, Snapshot, Backup and Recovery
**Review Stage:** Post-Authoring / Pre-Readiness
**Target Ratification Identifier:** ADR-0137
**Review Date:** 2026-11-12
**Commissioned By:** ECOS-F Architecture Authority (Quality Review Commission, Wave 12)

---

## Inputs Consumed

```text
Candidate       .fugue/work/adr-candidates/CAND-0144-preservation-
                snapshot-backup-and-recovery.md
                (1,660 lines; 86 fences — even; all 11 canonical
                sections in order; Determinations 1–12; CM-5
                provenance block; no stubs; options O-1…O-5 distinct
                from alternatives AR-1…AR-6; self-check passed at
                authoring)

Commission      ECOS-F Quality Review Commission — CAND-0144
                (review objectives RQ-01…RQ-10; primary focus
                recovery mechanics; highest-risk surface engram
                regeneration and drift; anti-pattern focus list)

Ratified corpus docs/adr/ADR-0115 … ADR-0136 (twenty-two records,
                consumed by reference; critical-consumption probes
                ADR-0115, ADR-0122, ADR-0128, ADR-0133, ADR-0134,
                ADR-0135, ADR-0136)

Register        ECOS-F-01 … ECOS-F-05; Register Reconciliation Act
                2026-01

Source          F:12 Knowledge Lifecycle and Storage
                (.fugue/history/ECOS-ecosystem-expansion/ECOS-F/
                shared-understanding/operational-model.md) — unratified
                corpus, consumed by reference only
```

The commission's review objectives (RQ-01…RQ-10), the Wave 12
Commission's authority boundaries (AB-01…AB-05) and its routed inputs
(ADR-0136 Determinations 8, 9 and 12; ADR-0128 Observation O-3) served
as the structured analysis basis for this review. Every architectural
claim in the candidate was checked against the ratified corpus text and
the F:12 source findings at line level before scoring.

---

## Anchor Verification (line-level)

```text
F:12.3 persistence      Tier 1 Authoritative Knowledge must persist
tiers                   (L211–239, failure impact knowledge loss);
                        Tier 2 Materialised Understanding should
                        persist (L241–275); Tier 3 Operational
                        Knowledge optional, regenerable (L277–301);
                        Tier 4 Runtime State transient (L303–329);
                        finding "persistence requirements vary … by
                        the consequences of losing that artefact"
                        (L331) — all verified; candidate
                        Determination 2 reproduces the four tiers,
                        the consequence-of-loss principle and the
                        tier contents without extension

F:12.4 staging          "Operational storage does not participate in
                        authoritative knowledge governance" (L365);
                        six support purposes (L343–355) — verified;
                        candidate Determination 1's staging estate is
                        faithful and made structural

F:12.5 snapshot model   snapshots preserve active knowledge state
                        (L379, L513); "archived artefacts are not
                        included" (L387); six layers with contents
                        verified verbatim (Assertion L393–405,
                        Relationship L407–415, Collection L417–427,
                        Engram L429–439, Governance L441–451, Exchange
                        L453–461); Lattice Snapshot = manifest + six
                        layers (L468–490); manifest contents (metadata,
                        counts, versions, dependency ordering, archive
                        references — L493–509) — all verified; the
                        candidate's Governance Snapshot layer extends
                        the F:12.5 triple with ADR-0136's ratified
                        governance record families, explicitly
                        grounded ("per ADR-0136's classification") —
                        a correct integration, not a source promotion

F:12.6 archive model    "Archived artefacts no longer participate in"
                        the five surfaces "unless rehydrated" (L535–549);
                        "Archive is preferred over deletion" (L571);
                        "Archived knowledge remains recoverable and may
                        re-enter the active fabric through rehydration"
                        (L577) — all verified; candidate Determination 6
                        reproduces the five-surface envelope surface by
                        surface and Determination 7 the rehydration path

F:12.7 backup model     "Backups are recoverable preservation packages"
                        (L585); contents — snapshots, manifest, archive
                        references, metadata, verification data,
                        signatures, encryption metadata (L591–609);
                        operations compress/encrypt/sign/verify (L613);
                        lattice-scoped (L625); meshes coordinate,
                        lattices authoritative boundary (L631–633);
                        division-of-roles principle (L639–645) — all
                        verified; candidate Determination 4 reproduces
                        contents, operations, scope and coordination
                        without extension

F:12.8 recovery model   "Recovery is hierarchical" (L659); the
                        seven-step restoration sequence Assertions →
                        Relationships → Collections → Engrams →
                        Governance → Exchange State → Operational
                        (L665–695); ordered knowledge-layer restoration
                        rather than monolithic restore (L703) — all
                        verified; candidate Determination 5 reproduces
                        the sequence exactly and adds no step

F:12 register           F12-OQ1 (L1165), F12-OQ4 (L1203), F12-OQ5
                        (L1221 — "How should regenerated Engrams be
                        compared against historical Understanding?"),
                        F12-FC1…FC6 present in the source registers;
                        candidate dispositions match the register
                        routing (Determination 9, Follow-Ons F-3/F-4)

F:12 core principle     replication/snapshots/archives/backups/
                        governance division of roles (L1320–1328) —
                        verified; candidate Determination 1 ratifies it
                        as the division-of-roles block verbatim
```

```text
ADR-0136 verbatim       the never-recomputes list (no re-evaluation
consumption             of trust, no re-derivation of status, no
                        re-classification of visibility, no
                        re-acceptance, no resurrection, no silent
                        regeneration) verified against ADR-0136
                        Determination 8 (ADR-0136 L922–945) — executed
                        verbatim by candidate Determination 5 with each
                        prohibition grounded in its corpus source;
                        the rehydration clause (rehydrate ≠
                        governance-free; doctrinal standing never
                        re-adjudicated) verified against ADR-0136
                        Determination 1/2 (ADR-0136 L501–505) — consumed
                        verbatim by candidate Determination 7;
                        archived-artefacts-remain-authoritative and
                        dark-records-as-governance-records verified
                        against ADR-0136 Determinations 2 and 9
```

No source claim in the candidate was found unanchored, extended into
new doctrine, or reworded beyond its authority. F:12 is consumed by
reference and never ratified or redefined. One routed-contract
execution gap was found — see finding F-1.

---

## Review Objectives — Findings

```text
RQ-01  Preservation Identity — PASS
       Determination 1 gives preservation a complete identity: the
       storage/preservation distinction is structural (synchronic
       discipline over records as they are vs diachronic discipline
       across time and failure), the seam is explicit (preservation
       takes recorded state as its sole input and produces either
       restored recorded state or an act record — never new
       authoritative state), and six negations are structural. The
       commission's special questions all answer correctly:
       preservation is not storage (DD-3, the D-1 seam block);
       preservation is not governance (Not A Governance Act — only
       the governance-bound outcomes carry authority, under
       ADR-0136/ADR-0124); preservation cannot create state (the
       negation block and the D-1 seam). The staging estate
       (F:12.4) is ratified structurally with the
       nothing-authoritative-lives-only-in-staging rule.

RQ-02  Persistence-Tier Envelope — PASS
       Determination 2's four-tier envelope is coherent and complete:
       Tier 1 must-persist with failure = knowledge loss, Tier 2
       should-persist with failure = understanding drift, Tier 3
       optional/regenerable, Tier 4 transient. The one-directional
       mapping rules are explicit — contract-grade ⇒ Tier 1
       mandatory, governance records ⇒ Tier 1 always, no reverse
       mapping ("the envelope sizes preservation, it never
       reclassifies"). Persistence Tier ≠ Storage Tier is made a
       structural two-axes rule with the cross-axis examples
       (a Tier 1 record in the Archive storage tier; a Tier 3
       artefact in Hot). Envelope ≠ Record Reclassification holds.

RQ-03  Snapshot Doctrine — PASS
       Determination 3's Lattice Snapshot is the F:12.5 model
       ratified: manifest + six layers, manifest contents complete
       (metadata, counts, versions, dependency ordering, archive
       references), archived content excluded by reference and
       never inlined (O-3 rejects inlining on named grounds). The
       governance snapshot layer's extension to the ADR-0136 record
       families (trust, alignment, bridge, dark records) is
       explicitly grounded in the ratified classification and is
       necessary — recovery of the Governance layer could not
       restore contract-grade records the snapshot never captured.
       Snapshot ≠ Authoritative State is structural (capturing
       never makes the copy authoritative; the active estate never
       defers to a snapshot). Bridge scope is correctly bounded
       within the estate's own governance boundary with no
       bridge-level aggregate.

RQ-04  Backup Doctrine — PASS
       Determination 4's package identity, verification gates,
       lattice boundary and mesh coordination are coherent and
       faithful to F:12.7. Unverified Backup ≠ Recovery Input is
       explicit and fail-closed: "a backup whose verification or
       signature check fails is not a recovery input … eligibility
       is determined by verification, never by recency, convenience
       or availability." Backup doctrine introduces no governance
       semantics (Not A Governance Act; operational acts under
       estate policy). Mesh coordination changes no membership
       (DF-B read-only), creates no cross-lattice backup authority
       and never aggregates estates.

RQ-05  Recovery Mechanics (PRIMARY FOCUS) — PASS
       Determination 5 executes the ratified model exactly: the
       seven-step ordering verbatim, manifest-ordered with
       completeness verification against per-layer counts. All six
       ADR-0136 constraints are executed verbatim as binding
       mechanics constraints, each grounded in its corpus source
       (no re-evaluation — ADR-0134; no re-derivation — ADR-0117;
       no re-classification — ADR-0133; no re-acceptance —
       ADR-0124; no resurrection — ADR-0136 D-6/7/9 and ADR-0135;
       no silent regeneration — Determination 8 herein). All three
       special questions hold: Recovery ≠ Rehydration is drawn
       twice and structurally ("recovery returns the estate to what
       its records record; rehydration changes what participates");
       partial recovery fails closed (absent layers are absent,
       never presumed, never synthesised); archived material is
       restored as archived, never as active. Recovery inputs are
       fail-closed eligible (verified backups, manifests, archive
       references, recorded state — nothing else).

RQ-06  Archive Participation — PASS
       Determination 6's five-surface exclusion envelope is
       surface-complete (Discovery, Understanding, Subscriptions,
       Re-Evaluation, Placement), each surface grounded in its
       ratified discipline (ADR-0126, ADR-0115 seam, ADR-0128,
       ADR-0132, DF-C read-only). The governance carve-out is the
       sharpest move: governance review, lifecycle review, challenge
       and audit reach archived knowledge as recorded material —
       "governance always sees its own records" — with ADR-0133's
       evaluation-at-access applying to that access unchanged. All
       three special verifications hold: Archive ≠ Deletion (archived
       knowledge remains authoritative; deletion is the exceptional
       governance-authorised dark-recorded act), Archive ≠ Visibility
       Demotion (no archive state is ever a visibility input),
       Archive ≠ Governance Signal (no authority, acceptance, trust
       or capability signal).

RQ-07  Rehydration Behaviour — PASS
       Determination 7 consumes ADR-0136's rehydration doctrine
       verbatim: governance-authorised under recorded estate policy
       (rehydrate ≠ governance-free); what changes is participation,
       storage tier and lifecycle state; what does not change is
       everything doctrinal (identity, canonical content, authority,
       acceptance, classification, provenance, governance history).
       The never-list is complete: no re-acceptance, no re-derivation
       of Fact Status, no re-classification, no re-evaluation of
       trust or alignment, no resurrection (a dark record is
       terminal — deleted knowledge has no archive state to rehydrate
       from), no visibility widening. Rehydration ≠ Recovery is
       explicit, and the act record (R-2 pattern) binds who
       authorised, when and what.

RQ-08  Engram Regeneration And Drift (HIGHEST-RISK SURFACE) — PASS
       Determinations 8 and 9 form a coherent model: regeneration
       replaces only the materialised Tier 2 artefact, performed by
       Synthesis per the ratified stewardship seam, always recorded
       (a regeneration without its act record is prohibited), never
       an acceptance act. Drift detection is evidence-disciplined:
       comparison consumes recorded understanding material only
       (derivation instructions, understanding provenance,
       Understanding Events), produces a recorded drift observation,
       routes to review candidacy, and never auto-corrects or
       changes acceptance state, Fact Status, knowledge, visibility
       classifications or trust records.

       F12-OQ5 disposition verified legitimate. The candidate
       resolves the concern at exactly the grade the source question
       sits at: the question is "how should regenerated Engrams be
       compared" and the architectural answer is the admissible
       evidence, the recorded observation and the review routing —
       argued, not asserted (D-9's "why the concern is resolvable"
       paragraph grounds it in ADR-0122's regenerated-≠-identical
       guarantee and the ADR-0122/0123 record discipline). The
       quantitative standards are honestly deferred as
       CAND-0144-NQ1, recorded, deferred, unowned, with the explicit
       bar that no successor may treat the metric question as
       discharged. No silent resolution, no hidden closure.

       Verified: No Silent Regeneration (act record mandatory),
       No Auto-Correction (drift routes to review; AR-5 rejects the
       automated-correction alternative on named grounds), No
       Semantic Drift (the D-9 never-block closes every mutation
       path).

RQ-09  ADR-0128 Obligation — PASS
       Determination 11 acknowledges and executes Observation O-3 at
       operational grade: the load-discipline surface (rates,
       quotas, backpressure, batching/fan-out, retry) is positioned
       explicitly behind the ratified Notification Contract
       (ADR-0128 Determination 9's operational concerns), with the
       architectural side consumed and never redefined. All four
       special verifications hold: no discovery change (the
       canonical pipeline is untouched), no ranking change (the nine
       surfaces and the no-tenth-surface rule stand; no preservation
       or load signal is ever a ranking input), no subscription
       semantic change (matching remains subscription-matched
       discovery events over active knowledge; volume controls bound
       delivery, never what matches), no silent drop (the rule binds
       verbatim; degradation is recorded through queueing,
       backpressure and content-free denial records). The retry
       clause correctly re-evaluates visibility at the delivery
       event and never caches a past evaluation (V-1…V-4 intact).
       The commission's expected disposition answer — preservation
       activity never alters ranking, subscription or discovery
       behaviour — is affirmed explicitly.

RQ-10  Successor Sufficiency And Boundary Preservation — PASS with
       one finding (F-1)
       Outbound successor contracts (Determination 12) are explicit,
       sufficient and non-overlapping: CAND-0145 consumes
       preservation act records and observations as metric sources
       with DA-FC1 standing and no metrics feedback; DF-A/DF-B/DF-C
       are consumed read-only with refinement-through-lineage
       postures. The boundary preservation record covers all
       twenty-two consumed ADRs with per-ADR grounding.

       The commission's six critical-consumption probes were
       actively tested:
       - ADR-0122 (regeneration drift): none — regenerated ≠
         identical consumed verbatim; the record material survives;
         drift never mutates.
       - ADR-0128 (semantic drift): none — volume controls bound
         delivery behind the ratified contract; no tenth surface;
         V-1…V-4 and no-silent-drop bind every mechanism.
       - ADR-0133 (visibility drift): none — preservation machinery
         is a visibility consumer; classification travels as
         recorded; no preservation state is a class.
       - ADR-0134 (trust drift): none — records restored as
         recorded, never re-evaluated; terminated postures stay
         terminal through recovery.
       - ADR-0135 (bridge drift): none — no snapshot, backup or
         recovery construct produces a bridge-level aggregate;
         per-leg records captured and restored as the separate
         records they are; retired bridges persist as history.
       - ADR-0136 (recovery/lifecycle drift): none on doctrine —
         but the Determination 12 routed-contract execution is
         incomplete: the estate-onboarding classification support
         obligation is silently unexecuted (finding F-1).

       Recovery, lifecycle, visibility, trust and bridge drift
       probes: negative on doctrine. The F-1 execution gap is
       register-grade, not doctrinal.
```

---

## Criterion Scores

```text
Q-01  Problem Clarity              5   The problem is precise, bounded
                                       and demonstrably important: ten
                                       unanswerable questions, six
                                       stranded consequences (bridge
                                       recovery unbounded, trust-record
                                       recovery unconstrained, archive
                                       participation unevaluable,
                                       F12-OQ5 open, durability
                                       undefined, ADR-0136
                                       inoperationalisable) and two
                                       routed obligations. The problem
                                       exists because ADR-0136 D-12 and
                                       ADR-0128 O-3 created it.

Q-02  Context Sufficiency          5   A maintainer five years out can
                                       reconstruct everything: the
                                       routed obligations, the F:12
                                       positions, the tier envelope, the
                                       snapshot/backup/recovery models,
                                       the drift discipline and the
                                       successor split are self-contained
                                       with corpus references
                                       throughout.

Q-03  Alternatives Assessment      5   O-1…O-5 are genuine competitors
                                       (no-doctrine, chosen model,
                                       archive-inlining, monolithic
                                       restore, per-act governance), each
                                       rejected on named drivers, and
                                       AR-1…AR-6 extend the analysis to
                                       the failure modes (persistence as
                                       storage-tier extension, snapshot
                                       as authority, archive as
                                       pre-deletion staging, drift as
                                       auto-correction, volume governance
                                       as semantics).

Q-04  Decision Justification       5   The reasoning chain is complete:
                                       every determination traces to
                                       named drivers (DD-1…DD-8), F:12
                                       findings, or routed contracts.
                                       The two seam decisions (the
                                       doctrine/mechanics subordination;
                                       the F12-OQ5 resolvability) are
                                       argued from corpus guarantees, not
                                       asserted.

Q-05  Consequence Awareness        4   Benefits and costs are both
                                       substantive (fail-closed recovery
                                       posture, verification as a
                                       standing obligation, drift backlog,
                                       metric-deferral divergence, storage
                                       burden, visible degradation) and
                                       R-1…R-8 is honest. Reduced from 5:
                                       the consequence analysis omits the
                                       adoption posture for preservation —
                                       how an adopting estate's existing
                                       records enter the persistence-tier
                                       envelope and the backup discipline,
                                       and the cost of establishing the
                                       first verification-gated recovery
                                       baseline, is unrecorded anywhere
                                       (see finding F-1).

Q-06  Architectural Soundness      5   The decision solves the stated
                                       problem at exactly the correct
                                       architectural layer — preservation
                                       as Iceberg's executed stewardship
                                       discipline, subordinate to
                                       ADR-0136, with the doctrine/
                                       mechanics boundary restated in
                                       every relevant determination and
                                       the governance boundary (only the
                                       governance-bound outcomes carry
                                       authority) drawn exactly where
                                       ADR-0136 and ADR-0124 put it.

Q-07  Evidence Quality             5   Every load-bearing claim is
                                       anchored: F:12 §4–9 findings
                                       verified at line level and
                                       reproduced without extension; the
                                       ADR-0136 never-recomputes list and
                                       rehydration clause quoted and
                                       executed verbatim; the six ADR-0136
                                       constraints each grounded in their
                                       corpus sources; no source position
                                       promoted silently.

Q-08  Future Maintainability       5   Every construct is defined and
                                       actionable: the two-axes rule,
                                       the mapping rules, the fail-closed
                                       postures, the act-record
                                       requirements, the never-lists.
                                       The deliberately deferred drift
                                       metric is recorded as CAND-0144-NQ1
                                       with the no-discharge bar — an
                                       honest open seam, not an opaque
                                       one. Reopen conditions are recorded
                                       in the Follow-Ons.

Q-09  Traceability                 4   Traceable in almost every
                                       direction: CQ-01…CQ-10 map to
                                       determinations, routed obligations
                                       map to executing determinations,
                                       open questions carry disposition
                                       and ownership, the provenance block
                                       is complete. Reduced from 5: the
                                       candidate's own enumeration of the
                                       ADR-0136 Determination 12 routed
                                       contract (Context, L98–105) omits
                                       the estate-onboarding classification
                                       support obligation, and
                                       Determination 12's ADR-0136 line
                                       asserts the routed obligations
                                       "are executed by Determinations
                                       2–10" — an incomplete execution
                                       claim (see finding F-1).

Q-10  Governance Independence      5   The argument stands entirely on
                                       architecture: the preservation/
                                       storage distinction, recorded-state
                                       recovery, the two-axes rule and the
                                       evidence-disciplined drift model
                                       are defensible without any process
                                       knowledge. Fugue references are
                                       provenance, not reasoning.
```

```text
TOTAL SCORE:  48 / 50

DETERMINATION BAND (AS-T1-D3 §18):  40–50  →  PASS — Strong ADR
```

---

## DR-01 Decision Reproducibility Test

```text
DR-01:  PASS

A competent architect holding only the candidate and its referenced
evidence could reconstruct this decision. The chain is complete: the
routed ADR-0136 contracts force the shape (D-2's envelope over the
grades, D-5's constraints, D-10's enforcement); F:12 §4–9 fixes the
tier, snapshot, archive, backup and recovery positions as settled
source findings (DD-1); ADR-0136's never-recomputes list binds the
mechanics verbatim (DD-2); ADR-0128's O-3 fixes the volume obligation
and its boundaries (DD-6); and the successor split follows from the
commission's own boundaries (DD-8, AB-05). Each rejected option and
alternative is eliminated by named doctrine, not preference. The F12-OQ5
resolution is reconstructable from ADR-0122's regenerated-≠-identical
guarantee plus the ADR-0122/0123 record discipline alone. No
supplementary oral knowledge is required.
```

---

## Strength Assessment

```text
S-1  The never-recomputes list is executed verbatim and structurally:
     Determination 5 binds all six ADR-0136 prohibitions as mechanics
     constraints, each grounded in its corpus source, and the
     grounding makes the prohibition derivable from the corpus rather
     than asserted by this record.

S-2  Recovery ≠ Rehydration is drawn twice and structurally (D-5 and
     D-7), and the D-5 archived-restored-as-archived rule closes the
     resurrection-by-recovery path before it can open: a recovered
     estate whose records record archived artefacts has archived
     artefacts, and rehydration is a separate governance-authorised
     act.

S-3  F12-OQ5 is resolved with unusual discipline: the resolvability
     argument is made explicitly (the question sits at the grade the
     corpus can answer — evidence, record, routing — because ADR-0122
     makes identity-restoring comparison architecturally unavailable),
     the metric is honestly deferred with a recorded, unowned,
     no-discharge concern, and the review path is the only route a
     drift observation can take.

S-4  The two-axes rule (storage tiers ≠ persistence tiers) with the
     one-directional mapping seals the AR-1 collapse: the envelope
     sizes durability over ADR-0136's grades and never reclassifies,
     and the cross-axis examples make the conflation failure concrete.

S-5  The archive participation envelope's governance carve-out
     ("governance always sees its own records") is the exact shape
     DD-5 demands: real exclusion on five named operational surfaces
     without demotion, governance signal-free, visibility-invariant.

S-6  The Governance Snapshot layer's extension to the ADR-0136 record
     families is explicitly grounded in the ratified classification —
     the candidate integrates the source triple (governance state,
     trust policies, retention policies) with the ratified record
     families neither under-including (recovery could not restore
     governance records) nor silently promoting source material.
```

---

## Evidence Assessment

```text
Classification coverage is complete. Settled positions (persistence
tiers, staging, snapshot layers and manifest, archive envelope, backup
contents and operations, recovery sequence, division of roles) are
anchored to F:12 at line level and reproduced without extension.
Binding obligations are anchored to the routed ADR-0136 Determinations
8/9/12 and ADR-0128 Observation O-3 and executed verbatim. Boundary
claims are anchored to specific ratified doctrine. The one unsettled
position (F12-OQ5) is resolved at discipline grade with the metric
declared deferred and owned by a recorded, unowned concern rather than
silently closed.

Unsupported claims found: none.

One evidence-integrity defect noted under Q-09: the candidate's own
enumeration of the ADR-0136 Determination 12 routed contract omits the
estate-onboarding classification support obligation, and Determination
12 asserts the routed obligations "are executed by Determinations
2–10" — a claim the body does not fully support (see finding F-1).
The defect is in the candidate's self-description of its inputs, not
in its architecture.
```

---

## Risk Assessment

```text
The candidate under-weights one operational reality: adoption into the
preservation envelope. The doctrine governs records prospectively and
cleanly once an estate is operating under it, but the estate-onboarding
classification support obligation routed by ADR-0136 Determination 12 —
how an adopting estate's existing records enter the persistence-tier
envelope, how the first verification-gated recovery baseline is
established, how retention enforcement attaches to policy recorded
before this record — is neither executed nor dispositioned anywhere in
the candidate, and the candidate's own enumeration of its inputs drops
it. The risk is contract-compliance grade, not architectural: ADR-0136
already ratified the adoption posture doctrine; what is missing is this
record's execution and acknowledgement of the routed item. Silent
omission of a named routed obligation is the exact failure mode the
corpus's no-silent-resolution discipline exists to prevent. This is
finding F-1 — Major, contract-compliance, remediable textually.

One secondary seam was probed and is register-grade only: recovery
consumes archive references as inputs, and the durability of the
archive content those references point to is carried by the archive
tier's own Tier 1 coverage rather than by the backup package (backups
carry references, not archived content, per F:12.7). The candidate
never states that an archive reference is a recovery input only against
preserved archive state, or how an unresolvable reference behaves. The
fail-closed posture partially covers it ("absent layers are absent");
the reference-target case deserves one explicit sentence. This is
finding F-2 — Minor.

No boundary risk remains open. All five drift probes (recovery,
lifecycle, visibility, trust, bridge) returned negative on doctrine.
```

---

## Missing Alternatives Assessment

```text
The alternatives considered are sufficient for the decision's centre
of gravity. Three further options were assessed and found either
subsumed or correctly excluded:

M-1  Centralised backup authority (a fabric-level backup service
     above lattices) — excluded correctly by F:12.7's ratified
     scope: backups are lattice-scoped with meshes coordinating and
     lattices authoritative; a centralised authority would create a
     cross-estate aggregation construct the corpus does not permit.

M-2  Snapshot-carried archive content (the O-3 rejection) —
     additionally assessed against the F-2 seam: even granting the
     reference design, the alternative of backups carrying archived
     content inline was correctly rejected (it duplicates the
     archive tier's purpose and breaks the ratified snapshot
     identity); the correct treatment of the seam is the F-2
     clarification, not a redesign.

M-3  Recovery-with-recompute (restore plus re-derive missing layers
     from lineage) — excluded correctly by ADR-0136's never-recomputes
     list and by O-4's ordering argument; the candidate's
     fail-closed partial recovery is the faithful execution.

No missing alternative alters the determination.
```

---

## Anti-Pattern Register

```text
AP-01  Solution Looking For Problem      NOT FOUND — the problem is
                                         created by two routed
                                         obligations and ADR-0136's
                                         deliberate doctrine/mechanics
                                         stop (Problem Statement)
AP-02  Single Option ADR                 NOT FOUND — O-1…O-5 genuine;
                                         AR-1…AR-6 extend the field
AP-03  No Trade-Off Analysis             NOT FOUND — every option carries
                                         gains and surrenders
AP-04  Benefits Only                     NOT FOUND — costs and risks
                                         blocks are substantive
AP-05  Appeal To Authority               NOT FOUND — rejections cite
                                         doctrine and source findings,
                                         never the authority
AP-06  Architectural Vagueness           NOT FOUND — every tier, layer,
                                         gate, sequence and record is
                                         defined and actionable
AP-07  No Consequence Analysis           NOT FOUND — benefits, costs,
                                         risks all present
AP-08  Missing Evidence                  NOT FOUND — all claims anchored
                                         (one self-description defect
                                         recorded under Q-09/F-1)
AP-09  No Revisit Guidance               NOT FOUND — CAND-0144-NQ1
                                         recorded with a no-discharge
                                         bar, F12-FC1…FC6 deferred,
                                         F-1…F-7 record reopen conditions
AP-10  Governance As Justification       NOT FOUND — governance is
                                         consumed as boundary, never used
                                         as the reason
```

---

## Findings Register

```text
F-1  (MAJOR — contract-compliance, non-architectural) ADR-0136
     Determination 12 routed obligation silently unexecuted: estate-
     onboarding classification support
     Location: Context enumeration (candidate L98–105); the whole
     body (no adoption/onboarding treatment exists — zero matches for
     any adoption, onboarding, existing-record or baseline vocabulary);
     Determination 12's ADR-0136 boundary-preservation line ("the
     Determination 12 routed obligations are executed by
     Determinations 2–10").
     Reason: ADR-0136 Determination 12 routes to this candidate, among
     the executed obligations, "estate-onboarding classification
     support for adopting estates (the adoption posture,
     Consequences)". The candidate neither executes nor dispositions
     that item, its own enumeration of the routed contract omits it,
     and its D-12 execution claim is therefore incomplete. A ratified
     successor-contract item cannot be silently dropped — this is the
     no-silent-resolution discipline applied to contract execution.
     The gap is execution-grade, not doctrinal: ADR-0136 itself
     already ratified the adoption posture; what is owed here is this
     record's preservation-side execution (how existing records enter
     the Tier 1 envelope and the backup discipline, how the first
     verification-gated recovery baseline is established, how
     retention enforcement attaches to previously recorded policy)
     or, at minimum, an explicit acknowledgement and disposition of
     the routed item.
     Improvement path: (a) correct the Context enumeration to list
     the full routed contract; (b) add a short adoption/onboarding
     block — adopting estates' existing records are classified under
     ADR-0136's adoption posture (Determination 3 there) and enter
     the persistence-tier envelope by their grade at adoption; the
     estate's first verification-gated backup establishes the
     recovery baseline; retention enforcement executes recorded
     policy whenever and wherever it is recorded; no retroactive
     change to ratified doctrine occurs; (c) adjust Determination
     12's ADR-0136 line to map the onboarding obligation to its
     executing text.

F-2  (MINOR) Archive-reference recovery-input durability seam
     Location: Determination 5, "Recovery inputs (fail-closed
     eligibility)" block, archive-references entry (candidate
     L755–759); Determination 4, backup contents.
     Reason: backups carry archive references, not archived content
     (F:12.7, faithfully ratified); the durability of the referenced
     archive content rests on the archive tier's own Tier 1 coverage.
     The candidate never states that an archive reference is a
     recovery input only against preserved archive state, nor how an
     unresolvable reference behaves at recovery. The fail-closed
     posture ("absent layers are absent, never presumed") covers
     missing layers but not a present reference with an unverifiable
     target.
     Improvement path: one clarifying sentence in Determination 5's
     recovery-inputs block — an archive reference is a recovery input
     only where the archive state it references is itself preserved
     under the estate's Tier 1 discipline; a reference whose target
     cannot be verified is reported, never silently skipped, and
     recovery never substitutes active-state reconstruction for
     archived material.
```

F-1 is Major and must be remediated before Readiness Determination;
F-2 is Minor. Neither touches doctrine, boundaries, ownership or
successor contracts; both are remediable textually within the
candidate only.

---

## Improvement Recommendations

```text
IR-1  Apply F-1: correct the Context routed-contract enumeration;
      add the adoption/onboarding execution block (existing records
      enter the envelope by grade at adoption; first verification-
      gated backup as recovery baseline; retention enforcement
      attaches to recorded policy; no retroactive doctrine change);
      align Determination 12's ADR-0136 execution line.

IR-2  Apply F-2: one sentence in Determination 5's recovery-inputs
      block conditioning archive references on verified archive
      state, with unresolvable references reported fail-closed.

IR-3  Optional, non-blocking: when a successor claims
      CAND-0144-NQ1 (formal drift-comparison standards), revisit the
      deliberately estate-policy comparison method — already recorded
      in Determination 9 and the Follow-Ons; no action required in
      this candidate.
```

---

## Determination

```text
Total Score:        48 / 50
DR-01:              PASS
Anti-Patterns:      None found (AP-01…AP-10 all checked)
Critical Findings:  None
Major Findings:     One (F-1 — routed-obligation execution gap;
                    contract-compliance, non-architectural)
Minor Findings:     One (F-2 — archive-reference recovery-input
                    clarification)

DETERMINATION:      PASS — Strong ADR

READINESS RECOMMENDATION:
The candidate is recommended to proceed to Remediation of findings
F-1 and F-2, and thereafter to Readiness Determination. The
architecture is sound, the ADR-0136 prohibitions are executed
verbatim with corpus grounding, the F12-OQ5 resolution is legitimate
and honestly bounded, the ADR-0128 obligation executes without
semantic change, and the boundary preservation record survived all
five drift probes. F-1 must land before readiness: a ratified routed
obligation may not stand silently unexecuted, and the candidate's own
execution claim must be made true by the remediation. F-2 is
clarification-grade. Neither finding constrains the architecture.
```

---

## Review Independence Statement

This review was performed against the candidate text, the ratified
corpus, the Wave 12 Quality Review Commission act and the F:12 source
material. The reviewer is not the candidate's author-voice acting as
reviewer here: every score below 5 carries location, reason and
evidence; every finding carries location, reason and improvement path;
and the determination band follows AS-T1-D3 §18 mechanically from the
score. Authority remains external: this review determines nothing
beyond quality, readiness nothing, disposition nothing.
