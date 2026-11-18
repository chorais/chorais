# CAND-0143 — Knowledge Lifecycle and Storage Tiering — ADR Quality Review

**Review Type:** ADR Quality Review (ECOS-F Method)
**Candidate Reviewed:** CAND-0143 — Knowledge Lifecycle and Storage Tiering
**Review Stage:** Post-Authoring / Pre-Readiness
**Target Ratification Identifier:** ADR-0136
**Review Date:** 2026-11-12
**Commissioned By:** ECOS-F Architecture Authority (Quality Review Commission, Wave 11)

---

## Inputs Consumed

```text
Candidate       .fugue/work/adr-candidates/CAND-0143-knowledge-lifecycle-and-
                storage-tiering.md
                (1,501 lines; 80 fences — even; all 11 canonical sections
                plus Non-Goals per house precedent; Determinations 1–12;
                CM-5 provenance block; no stubs; options O-1…O-5 distinct
                from alternatives AR-1…AR-5)

Commission      ECOS-F Wave 11 Commission — CAND-0143 Knowledge Lifecycle
                and Storage Tiering (review objectives RQ-01…RQ-12;
                authority boundaries AB-01…AB-05; routed inputs
                ADR-0134 Determination 12 and ADR-0135 Determination 12)

Ratified corpus docs/adr/ADR-0115 … ADR-0135 (twenty-one records, consumed
                by reference)

Register        ECOS-F-01 … ECOS-F-05; Register Reconciliation Act 2026-01

Source          F:12 Knowledge Lifecycle and Storage
                (.fugue/history/ECOS-ecosystem-expansion/ECOS-F/
                shared-understanding/operational-model.md) — unratified
                corpus, consumed by reference only
```

The commission's review objectives (RQ-01…RQ-12) and the Wave 11
Commission's authority boundaries served as the structured analysis
basis for this review. Every architectural claim in the candidate was
checked against the ratified corpus text and the F:12 source findings
at line level before scoring.

---

## Anchor Verification (line-level)

```text
F:12.2 lifecycle         Active → Ageing → Decaying → Review → Archive →
                         Rehydrate or Delete — verified verbatim
                         (operational-model.md L98–123)

F:12.2 decay indicators  last used, last referenced, last traversed,
                         confidence decline, relationship decline,
                         supersession, contradiction pressure,
                         governance status, review age — verified
                         (L135–151); candidate's Determination 1 signal
                         set reproduces all nine, none added

F:12.2 review process    human, AI or governance review depending on
                         policy — verified (L153–167); outcomes Remain
                         Active / Increase Confidence / Decrease
                         Confidence / Archive / Delete — verified
                         (L171–179)

F:12.2 principle         "Decay indicates a need for review. Decay does
                         not imply deletion." — verified (L183–187);
                         candidate DD-4 and Determination 1 encode it
                         exactly

F:12.1 preservation      knowledge loss exceptional (L77); deletion an
                         exceptional operational activity (L87) —
                         verified; Determination 9 encodes both

F:12.9 scale             "Operational scale should be evaluated through
                         knowledge density, metadata volume and
                         relationship complexity rather than object
                         counts alone" — verified (L793); lattice
                         profiles Deep Audit / Research / Lightweight
                         Knowledge verified (L748–752)

F:12.10 five tiers       Hot (L805), Warm (L811), Dark (L829); Dark Tier
                         contents are deletion metadata — reason,
                         authority, timestamp — "but not the deleted
                         knowledge itself" (L831–845); "The Dark Tier
                         preserves proof of deletion rather than deleted
                         knowledge" (L851); tiers-govern-treatment
                         finding (L855–857) — all verified; candidate
                         Determination 2 reproduces the tier set and the
                         dark-tier posture without extension

F:12.11 integrity floor  invalid optimisations — removing provenance,
                         contradictions, relationships, governance
                         history for performance (L885–896); "Optimisation
                         may reduce resource consumption. Optimisation
                         must not reduce knowledge integrity" (L901–907);
                         semantics-unchanged finding (L909–911) — all
                         verified; candidate Determination 10's floor is
                         faithful and made structural

F:12 open questions      F12-OQ1…OQ5 present in the source register
                         (F12-OQ3 at L1197–1199); candidate dispositions
                         match the register routing (Determination 11)
```

No source claim in the candidate was found to be unanchored, extended
or reworded into new doctrine. F:12 is consumed by reference and never
ratified or redefined.

---

## Review Objectives — Findings

```text
RQ-01  Lifecycle Identity — PASS
       Determination 1 gives the lifecycle a complete identity: six
       states (Active, Ageing, Decaying, Review, Archive,
       Rehydrate-or-Delete), a nine-signal read-only input set, six
       structural negations and an explicit governance-records carve-out.
       Special questions answered correctly: decay never implies
       deletion (Determination 1 signal block; DD-4); governance records
       do NOT follow the lifecycle — they are retained records under
       Determinations 4/6/7 (Determination 1 closing paragraph); the
       lifecycle is distinct from truth (Not A Fact Status Change, Not
       An Acceptance Act negations).

RQ-02  Tiering Doctrine (PRIMARY FOCUS) — PASS
       Determination 2's five-tier model is coherent and complete.
       Tiering ≠ Truth (transitions change no truth — identity,
       authority, governance state, provenance, Fact Status, visibility
       classification and participation rights invariant), Tiering ≠
       Visibility (Not A Visibility Mechanism), Tiering ≠ Governance
       (Not A Governance Act) are all explicit. The Dark Tier is NOT a
       recoverable archive: it holds deletion metadata only, deletion
       without a dark record is prohibited, and dark-as-recoverable is
       independently rejected in AR-3. No sixth tier, no tier class.

RQ-03  Record Classification — PASS
       Determination 3's three-grade classification (contract-grade /
       retained operational / ephemeral-derived) is complete across the
       corpus record families and closed by the record. Governance
       records receive contract grade by default explicitly, and "no
       governance record is ever ephemeral" is structural. The
       commission's "Persistent Grade" nomenclature maps exactly to the
       candidate's "retained operational" grade — no gap.

RQ-04  Governance Persistence — PASS
       Determination 4's what-persists/what-storage-never-does structure
       is correct: storage never decides, never promotes, never expires;
       challenge survives. Storage Follows Governance is preserved
       throughout (AB-01 intact).

RQ-05  Visibility Metadata Persistence — PASS
       Determination 5 consumes ADR-0133 unchanged: classification
       persists as governance metadata, evaluation remains at access
       under current governance state, never cached past event. The
       preservation invariants (retention never alters outcomes; archive
       changes nothing; no tier class; derived-artefact discipline
       consumed without exemption) directly answer the commission's
       retention/archive/tiering question.

RQ-06  Trust And Alignment Persistence (HIGH RISK) — PASS
       Determination 6 executes the ADR-0134 Determination 12 contract
       verbatim. Special questions answered correctly: storage cannot
       alter trust (preserved, never re-evaluated — no re-evaluation, no
       recomputation, no symmetric/transitive inference, no
       re-derivation of terminated capability); recovery cannot recompute
       trust (Determination 8 never-recomputes list); tiering cannot
       change capability (Not A Trust Input; no storage-side events —
       the five-event taxonomy remains closed and only governance acts
       produce events). Terminated postures persist as terminal history
       and are never resurrected.

RQ-07  Bridge Record Persistence — PASS
       Determination 7 executes the ADR-0135 Determination 12 contract:
       the Bridge Lattice Agreement, per-leg records, bridge governance
       records and bridge lifecycle records all persist at contract
       grade. The agreement as a governing record is explicit. No
       bridge-level aggregate is ever persisted in place of per-leg
       records (ADR-0135 Determination 5 discipline unchanged);
       retirement persists as history and is never consumed as current
       posture (ADR-0135 Determination 10 unchanged).

RQ-08  Recovery-State Doctrine (HIGHEST-RISK SURFACE) — PASS
       Determination 8 fixes authoritative state = recorded state, with
       an explicit never-recomputes list: no re-evaluation of trust, no
       re-derivation of status, no re-classification of visibility, no
       re-acceptance, no resurrection, no silent regeneration. Recovery
       ≠ Recomputation is structural. The doctrine/mechanics boundary is
       explicit — this record fixes what recovery restores; how is
       CAND-0144's (AB-04 honoured). The doctrine/mechanics seam was
       probed and holds: no recovery procedure, availability target or
       resilience mechanism is authored here.

RQ-09  Retention And Archival — PASS
       Determination 9 resolves F12-OQ3 explicitly as policy-determined:
       dark records are governance records, duration is recorded estate
       policy, disposal is a governance act, the corpus fixes no
       schedule, and the operational dimension routes to CAND-0144.
       Archived artefacts remain authoritative — Determination 2 states
       it verbatim ("archived knowledge remains authoritative knowledge
       of its estate") and Determination 5 confirms classification
       invariance. The candidate's answer to the commission's special
       question is explicit and correct: YES, archived artefacts remain
       authoritative.

RQ-10  Scale, Integrity And Open Questions — PASS
       Determination 10 preserves the F:12.11 integrity floor as
       structural, not advisory. Determination 11 dispositions the open
       questions correctly: F12-OQ3 RESOLVED (policy-determined);
       F12-OQ1 and F12-OQ4 REMAIN OPEN jointly owned
       CAND-0143/CAND-0144 with the ADR-0117 boundary fixed; F12-OQ5
       ROUTED to CAND-0144; F12-OQ2 NOT THIS RECORD'S (ADR-0120/
       CAND-0121 family). No silent resolution, no ownership drift, no
       hidden venue change.

RQ-11  Successor Sufficiency — PASS
       Determination 12's successor contracts are explicit and
       non-overlapping: CAND-0144 owes mechanics (persistence-tier
       envelope, snapshot/backup/recovery, archive participation and
       rehydration, engram drift F12-OQ5, retention enforcement) with
       Determination 8's prohibitions inherited as constraints;
       CAND-0145 consumes signals/states/grades as metric sources with
       DA-FC1 standing and AI-assistance gates under the
       governance-bound-transition doctrine; DF-A/DF-B/DF-C are consumed
       read-only with no dependency created. The ADR-0134 record classes
       and ADR-0135 bridge record classes have unambiguous ownership
       (Determination 6 and Determination 7 respectively).

RQ-12  Boundary Preservation — PASS
       The Determination 12 boundary preservation record covers all
       twenty-one consumed ADRs. The commission's five named critical
       ADRs were actively tested:
       - ADR-0117 (truth drift): none — lifecycle is not status; Fact
         Status never re-derived; confidence signals consumed read-only
         with the confidence-representation boundary fixed.
       - ADR-0120 (truth drift): none — the ephemeral/derived grade
         rests on storage-represents-never-defines; aggregates remain
         materialised forms with F12-OQ2 unclaimed.
       - ADR-0133 (visibility drift): none — no tier class, no
         retention effect on outcomes, no derived-artefact exemption.
       - ADR-0134 (trust drift): none — persistence only; no
         re-evaluation anywhere; the event taxonomy stays closed.
       - ADR-0135 (bridge drift): none — records classified and
         persisted, never redefined; no aggregate; retirement stays
         history.
       Governance drift (ADR-0124): none — storage follows governance,
       no new authority class or instrument. No drift finding of any
       kind was located.
```

---

## Criterion Scores

```text
Q-01  Problem Clarity              5   The problem statement is precise,
                                       bounded and demonstrably important:
                                       nine unanswerable questions, five
                                       stranded consumers, and two
                                       binding routed contracts (DD-2).
                                       The problem is not invented — it
                                       exists because ADR-0134/0135
                                       Determination 12 created it.

Q-02  Context Sufficiency          5   A maintainer five years out can
                                       reconstruct everything: the routed
                                       obligations, the F:12 posture, the
                                       tier set, the classification and
                                       the successor split are all
                                       self-contained in the candidate
                                       with corpus references.

Q-03  Alternatives Assessment      5   O-1…O-5 are genuine competitors
                                       (no-doctrine, lifecycle-as-
                                       governance, corpus-fixed retention,
                                       performance-first tiering), each
                                       rejected on named drivers, and
                                       AR-1…AR-5 extend the analysis to
                                       the failure modes (lifecycle-as-
                                       status, tier-as-visibility,
                                       dark-as-recoverable, uniform
                                       grade, recovery-recompute).

Q-04  Decision Justification       5   The reasoning chain is complete:
                                       every determination traces to
                                       named drivers (DD-1…DD-8), F:12
                                       findings, or routed contracts, and
                                       the two seam decisions (governance-
                                       bound vs operational transitions;
                                       doctrine vs mechanics) are argued,
                                       not asserted.

Q-05  Consequence Awareness        4   Benefits and costs are both
                                       substantive (contract-grade
                                       breadth, policy variation, the
                                       two-record tension, no schedule
                                       certainty) and the risks register
                                       R-1…R-7 is honest. Reduced from 5:
                                       the consequence analysis omits the
                                       adoption posture for estates whose
                                       records predate the classification
                                       — no existing-estate onboarding
                                       cost or transitional consideration
                                       is recorded (see finding F-3).

Q-06  Architectural Soundness      5   The decision directly solves the
                                       stated problem at the correct
                                       architectural layer — operational
                                       doctrine over ratified knowledge,
                                       governance and visibility
                                       disciplines, with the governance
                                       boundary (only archive and delete
                                       are governance-bound) drawn
                                       exactly where ADR-0124 puts it.

Q-07  Evidence Quality             5   Every load-bearing claim is
                                       anchored: F:12 findings verified at
                                       line level, routed contracts
                                       quoted verbatim, corpus floors
                                       (ADR-0130 D-5, ADR-0132, ADR-0118,
                                       ADR-0124) cited where the
                                       integrity floor needs them.

Q-08  Future Maintainability       4   Strong overall. Reduced from 5: the
                                       D-3 closure rule's dual silence
                                       default ("contract-grade for
                                       governance records, retained
                                       operational for operational
                                       records") requires a future author
                                       to classify a new record family as
                                       governance-or-operational before
                                       the default can apply — a hybrid
                                       family has no determined default
                                       (see finding F-1); and the signal
                                       set is deliberately informal
                                       pending F12-FC2, which is recorded
                                       but leaves an interpretive gap a
                                       future maintainer must navigate.

Q-09  Traceability                 5   Fully traceable in every direction:
                                       commission questions CQ-01…CQ-10
                                       map to determinations; open
                                       questions carry disposition and
                                       ownership; successor contracts
                                       mirror the routed obligations; the
                                       provenance block is complete.

Q-10  Governance Independence      5   The argument stands entirely on
                                       architecture: preservation floor,
                                       recorded-state recovery and
                                       tier-invariance are defensible
                                       without any process knowledge. The
                                       Fugue references are provenance,
                                       not reasoning.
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
routed ADR-0134/0135 contracts force contract-grade persistence (DD-2);
F:12 fixes the lifecycle, tier set, dark-tier posture and integrity
floor as settled source positions (DD-1, DD-3…DD-6); ADR-0124 fixes
where governance begins and ends (DD-7); and the successor split
follows from the commission's own boundaries (DD-8, AB-04, AB-05).
Each rejected option and alternative is eliminated by named doctrine,
not preference. No supplementary oral knowledge is required.
```

---

## Strength Assessment

```text
S-1  The doctrine/mechanics seam is handled better than in most
     prior candidates: Determination 8 states the boundary twice
     (in the determination and in its closing paragraph), and the
     commission's AB-04/AB-05 boundaries are reflected in the Non-
     Goals section item by item.

S-2  The governance-records carve-out in Determination 1 is the
     candidate's sharpest move: it prevents the two-record tension
     (operators ageing terminated postures or archiving live
     agreements) before it can occur, and the Consequences section
     names the tension honestly as a standing cost.

S-3  The integrity floor is made structural rather than advisory by
     grounding each named invalid optimisation in a specific ratified
     floor (ADR-0130 D-5, ADR-0132, ADR-0118, ADR-0124) — the
     prohibition is derivable from the corpus, not merely asserted.

S-4  F12-OQ3's resolution is disciplined: resolved exactly far enough
     (dark records are governance records; duration is recorded
     policy) without straying into the operational dimension that
     belongs to CAND-0144.

S-5  The Recovery never-recomputes list closes every recovery-side
     drift path the corpus has fought before: no re-evaluation, no
     re-derivation, no re-classification, no re-acceptance, no
     resurrection, no silent regeneration.
```

---

## Evidence Assessment

```text
Classification coverage is complete. Settled positions (lifecycle,
tiers, dark-tier posture, integrity floor) are anchored to F:12 at
line level and reproduced without extension. Binding obligations are
anchored to the routed ADR-0134 and ADR-0135 Determination 12 contracts
and executed verbatim. Boundary claims are anchored to specific
ratified doctrine. Unsettled positions (F12-OQ1, F12-OQ4, F12-OQ5) are
declared open with ownership recorded rather than resolved silently.

Unsupported claims found: none. One soft spot noted under Q-08: the
signal set's informality is acknowledged (F-5) but a future reader
must nonetheless apply it operationally before F12-FC2 formalises
vitality standards; the candidate would benefit from one sentence
noting that estates applying the signals before F12-FC2 do so under
their own recorded policy. This is folded into finding F-1's
improvement path scope and does not alter the score.
```

---

## Risk Assessment

```text
The candidate under-weights one operational reality: adoption. The
doctrine governs records prospectively and cleanly, but an adopting
estate's existing records (already in storage, predating the
classification) must be classified under Determination 3 and brought
under the retention discipline with no transitional posture recorded
anywhere. The risk is not architectural (the classification applies at
adoption by construction) but operational-legal: an estate may hold
record material whose grade is ambiguous until first classified, and
the candidate's silence default requires the governance-or-operational
judgement to be made first. Recording the adoption posture explicitly
(one sentence in Consequences or a routed line in Determination 12)
would close it. This is finding F-3 — minor, non-architectural.

No boundary risk remains open. All five drift probes (truth,
governance, visibility, trust, bridge) returned negative.
```

---

## Missing Alternatives Assessment

```text
The alternatives considered are sufficient for the decision's
centre of gravity. Three further options were assessed and found
either subsumed or correctly excluded:

M-1  Retention schedules as recorded-policy templates with a corpus
     default — a middle position between O-2 and O-4. Subsumed by
     Determination 9's policy-determined resolution plus F12-OQ4's
     recorded deferral (profile/template mechanics jointly owned);
     ratifying a corpus default now would pre-empt exactly the
     governance-profile space the corpus deliberately leaves open.

M-2  Recovery-rebuild doctrine (recovery reconstructs from lineage
     rather than restoring snapshots) — excluded correctly: it is a
     CAND-0144 mechanics question (AB-04), and Determination 8's
     recorded-state doctrine deliberately constrains it without
     choosing it.

M-3  Lifecycle exemptions for high-churn operational records —
     excluded correctly: the exemption already exists structurally
     (retained operational and ephemeral grades, Determination 3), and
     a lifecycle-side exemption would duplicate the classification.

No missing alternative alters the determination.
```

---

## Anti-Pattern Register

```text
AP-01  Solution Looking For Problem      NOT FOUND — the problem is
                                         created by two binding routed
                                         contracts and five stranded
                                         consumers (Problem Statement)
AP-02  Single Option ADR                 NOT FOUND — O-1…O-5 genuine;
                                         AR-1…AR-5 extend the field
AP-03  No Trade-Off Analysis             NOT FOUND — every option carries
                                         gains and surrenders
AP-04  Benefits Only                     NOT FOUND — Costs and trade-offs
                                         block is substantive
AP-05  Appeal To Authority               NOT FOUND — rejections cite
                                         doctrine, not the authority
AP-06  Architectural Vagueness           NOT FOUND — every grade, tier,
                                         state and transition is defined
                                         and actionable
AP-07  No Consequence Analysis           NOT FOUND — benefits, costs,
                                         risks all present
AP-08  Missing Evidence                  NOT FOUND — all claims anchored
AP-09  No Revisit Guidance               NOT FOUND — F12-OQ1/OQ4/OQ5
                                         standing, F12-FC1…FC6 deferred,
                                         F-4/F-5 record reopen conditions
AP-10  Governance As Justification       NOT FOUND — governance is
                                         consumed as boundary, never used
                                         as the reason
```

---

## Findings Register

```text
F-1  (MINOR) Determination 3 closure rule — dual silence-default
     precedence ambiguity
     Location: Determination 3, closing paragraph (candidate
     L584–588).
     Reason: the rule "silence defaults to contract-grade for
     governance records and to retained operational for operational
     records" presupposes the classification it is meant to supply. A
     future record family that is neither clearly governance nor
     clearly operational (for example, a shared observation-governance
     hybrid) has no determined default, and two successor authors
     applying the rule in good faith could reach different grades.
     Improvement path: add one precedence sentence — where a record
     family's governance character is unclear, the default is
     contract-grade; never ephemeral. This preserves the rule's intent
     and closes the hybrid case without new doctrine.

F-2  (MINOR) Determination 2 archive clause — rehydration
     authorisation wording
     Location: Determination 2, "archive excludes nothing" block,
     final sentence (candidate L446–454), read against Determination 1
     Rehydrate state (L313–315).
     Reason: "restoration of participation never requires re-
     authorisation of the knowledge itself" is correct doctrine (no
     re-acceptance of the knowledge) but can be misread as governance-
     free rehydration, contradicting Determination 1's "governance-
     authorised rehydration". The two determinations are consistent;
     the wording invites the misreading.
     Improvement path: clarify that rehydration remains a governance-
     authorised act per Determination 1, and that the clause means only
     that the knowledge's doctrinal standing (identity, authority,
     acceptance, classification) is never re-adjudicated at
     rehydration.

F-3  (MINOR) Consequences — adoption posture unrecorded
     Location: Consequences, Costs and trade-offs block (candidate
     L1327–1358); Determination 12 (successor contracts).
     Reason: the consequence analysis covers prospective operation
     thoroughly but does not record how an adopting estate's existing
     records (predating the classification) are brought under the
     grades and the retention discipline; combined with F-1's default
     ambiguity, an adopting estate faces an unrecorded first-
     classification judgement.
     Improvement path: add one cost/trade-off line recording the
     adoption posture — existing records are classified at adoption
     under Determination 3, with the silence default applying where a
     family's grade is undeclared; no retroactive reclassification of
     ratified doctrine occurs. Optionally route estate-onboarding
     classification support to CAND-0144's operational envelope.
```

All three findings are minor, textual and non-architectural. None
touches doctrine, boundaries, ownership or successor contracts.

---

## Improvement Recommendations

```text
IR-1  Apply F-1: one precedence sentence in Determination 3's closing
      paragraph (governance-unclear defaults contract-grade, never
      ephemeral).

IR-2  Apply F-2: one clarifying sentence in Determination 2's archive
      clause tying rehydration to Determination 1's governance-
      authorised act and scoping the no-re-authorisation clause to
      doctrinal standing only.

IR-3  Apply F-3: one adoption-posture line in Consequences (Costs)
      and, optionally, one routed line in Determination 12 giving
      CAND-0144 estate-onboarding classification support.

IR-4  Optional, non-blocking: when F12-FC2 formalises vitality
      standards, revisit the deliberately informal signal set
      (already recorded in F-5) — no action required in this candidate.
```

---

## Determination

```text
Total Score:        48 / 50
DR-01:              PASS
Anti-Patterns:      None found (AP-01…AP-10 all checked)
Critical Findings:  None
Major Findings:     None
Minor Findings:     Three (F-1, F-2, F-3 — all textual)

DETERMINATION:      PASS — Strong ADR

READINESS RECOMMENDATION:
The candidate is recommended to proceed to Remediation of findings
F-1, F-2 and F-3, and thereafter to Readiness Determination. The
architecture is sound, the routed contracts are executed verbatim,
the integrity floor is structural and the boundary preservation record
survived all five drift probes. The findings are clarification-grade
and do not constrain readiness.
```

---

## Review Independence Statement

This review was performed against the candidate text, the ratified
corpus, the Wave 11 Commission act and the F:12 source material. The
reviewer is not the candidate's author-voice acting as reviewer here:
every score below 5 carries location, reason and evidence; every
finding carries location, reason and improvement path; and the
determination band follows AS-T1-D3 §18 mechanically from the score.
Authority remains external: this review determines nothing beyond
quality, readiness nothing, disposition nothing.
