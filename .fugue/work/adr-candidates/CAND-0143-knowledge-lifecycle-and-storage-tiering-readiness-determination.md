# Readiness Determination
## CAND-0143 — Knowledge Lifecycle and Storage Tiering

**Determination Stage:** Readiness Determination
**Target Promotion Identifier:** ADR-0136
**Commissioning Basis:** Successful Quality Review (48/50 PASS, DR-01 PASS) and Verified Remediation (F-1/F-2/F-3)
**Review Date:** 2026-11-12
**Commissioned By:** ECOS-F Architecture Authority (Readiness Determination Commission, Wave 11)

---

# Determination Inputs

## Candidate Artefacts

```text
Candidate               .fugue/work/adr-candidates/CAND-0143-knowledge-
                        lifecycle-and-storage-tiering.md
                        (1,528 lines; 80 fences — even; all 11 canonical
                        sections plus Non-Goals; Determinations 1–12;
                        CM-5 provenance block)

Quality Review          .fugue/work/adr-candidates/CAND-0143-knowledge-
                        lifecycle-and-storage-tiering-quality-review.md
                        (48/50 PASS; DR-01 PASS; AP-01…AP-10 none found;
                        findings F-1, F-2, F-3 — all minor)

Remediation Record      The remediation act executed against the
                        candidate; the remediated text is re-tested
                        independently in this determination
```

## DECOR Status

```text
No DECOR Assessment Present.
Path A applies (quality-only determination).
```

## Inputs Consumed

```text
Ratified corpus         docs/adr/ADR-0115 … ADR-0135 (twenty-one records,
                        consumed by reference); particular attention paid
                        to ADR-0117, ADR-0120, ADR-0124, ADR-0133,
                        ADR-0134 and ADR-0135 per the commission

Register                ECOS-F-01 … ECOS-F-05; Register Reconciliation
                        Act 2026-01

Source                  F:12 Knowledge Lifecycle and Storage — unratified
                        corpus, consumed by reference only; verified in
                        this determination that no source material is
                        ratified or promoted herein
```

## Quality Record

```text
Total Score             48 / 50
Determination Band      40–50 → PASS — Strong ADR (AS-T1-D3 §18)
DR-01                   PASS
Anti-Patterns           AP-01…AP-10 — none found
Critical Findings       None
Major Findings          None
Minor Findings          Three — F-1, F-2, F-3 (all remediated)

Score reductions        Q-05 = 4 (adoption posture, remediated as F-3);
                        Q-08 = 4 (default precedence + signal-set
                        informality; the first remediated as F-1, the
                        second recorded standing via F12-FC2)
```

---

# Remediation Re-Test (Post-Remediation Verification)

All three remediations were independently re-tested against the
current candidate text, not against the remediation record's claims.

```text
F-1  Record Classification Default Precedence — VERIFIED
     Determination 3 closing paragraph (candidate L595–601) now
     reads: "Where a record family's governance character is unclear
     — a hybrid or boundary-crossing family — the default is
     contract-grade: uncertainty resolves toward preservation. No
     default path leads to ephemeral, and no governance record is
     ever ephemeral."
     Commission verification table confirmed:
       Governance Record          → Contract Grade   ✓ (L595)
       Operational Record         → Retained
                                    Operational      ✓ (L596)
       Unclear Governance
       Character                  → Contract Grade   ✓ (L597–599)
       No Default Path            → Ephemeral        ✓ (L599–600)
     The hybrid-family ambiguity the quality review identified is
     closed. The default is unambiguous for every input class and no
     longer presupposes the classification it supplies.

F-2  Rehydration Authorisation Clarification — VERIFIED
     Determination 2, archive-excludes-nothing block (candidate
     L446–462) now reads: "rehydration itself remains governance-
     authorised (Determination 1) — rehydrate ≠ governance-free —
     and the no-re-authorisation clause means only that the
     knowledge's doctrinal standing (identity, authority, acceptance
     and classification) is never re-adjudicated at rehydration: it
     remains exactly as recorded."
     Commission verification table confirmed:
       Rehydration Requires
       Authorisation              ✓ (L455–456, cross-bound to
                                    Determination 1)
       Knowledge Does Not Require
       Re-Acceptance              ✓ (L459–460)
       Knowledge Does Not Require
       Re-Classification          ✓ (L460)
       Knowledge Does Not Require
       Re-Authorisation           ✓ (L457–458)
     No contradiction with Determination 1 exists — the two
     determinations now cross-bind explicitly and the misreading the
     review identified (governance-free rehydration) is foreclosed in
     the text.

F-3  Adoption Posture Clarification — VERIFIED
     Two locations, both verified:
       Consequences, Costs and trade-offs (candidate L1373–1384):
       a new "Adoption posture" entry — existing records classified
       at adoption under Determination 3; no retroactive change to
       ratified doctrine; no new lifecycle state or persistence grade
       created by adoption.
       Determination 12, CAND-0144 contract (candidate L1158–1159):
       "estate-onboarding classification support for adopting estates
       (the adoption posture, Consequences)" added to the owes list.
     Commission verification table confirmed:
       Pre-Existing Records
       Are Classified             ✓ (L1374–1377)
       Determination 3 Remains
       Authoritative              ✓ (L1377)
       No Retroactive
       Doctrine Change            ✓ (L1379–1380)
       No New Lifecycle State     ✓ (L1380–1381)
       No New Persistence Grade   ✓ (L1381)
     The adoption gap the quality review identified under Q-05 is
     closed; the optional CAND-0144 routing was applied and is
     non-overlapping with the existing contract terms.

Document integrity after remediation: 80 fences (even); 12
determinations, numbering unchanged; all canonical sections present,
none removed or reordered; provenance block unchanged; no stubs. No
architectural regression: lifecycle negations, tier negations,
recovery never-recomputes list, retention doctrine, F12-OQ3
resolution, open-question ownership and successor contracts are all
byte-preserved outside the three remediated locations.
```

```text
REMEDIATION RE-TEST RESULT:  F-1 VERIFIED · F-2 VERIFIED · F-3 VERIFIED
```

---

# Readiness Findings

## RD-01 Lifecycle Identity Integrity — PASS

Determination 1's six-state lifecycle (Active → Ageing → Decaying →
Review → Archive → Rehydrate-or-Delete) is complete, coherent and
internally consistent, driven by the nine-signal read-only set
verified verbatim against F:12.2 in the quality review.

Special verification:

```text
Decay ≠ Deletion                      ✓ — the signal block states the
                                        only lifecycle consequence of
                                        decay is review candidacy;
                                        deletion is governance-
                                        authorised and dark-recorded
                                        (Determinations 1, 9)

Lifecycle ≠ Fact Status               ✓ — Not A Fact Status Change is
                                        structural; lifecycle stages
                                        never appear as status signals
                                        and never re-derive status

Lifecycle ≠ Acceptance                ✓ — Not An Acceptance Act;
                                        acceptance remains governance's

Governance Records ≠
Lifecycle Participants                ✓ — the closing paragraph
                                        exempts governance records
                                        explicitly: retained records,
                                        never aged, decayed or archived
                                        by the operational lifecycle,
                                        no signal ever applied to them;
                                        a terminated trust posture is
                                        terminal by ADR-0134 doctrine,
                                        not "deleted" by lifecycle
                                        doctrine
```

No lifecycle drift, no status drift, no governance-records erosion.

## RD-02 Tiering Doctrine Integrity — PASS (Primary Readiness Focus)

Determination 2's five-tier model (Hot, Warm, Cold, Archive, Dark) is
stable and ratifiable. Every tier transition doctrine clause is
present: transitions are operational; transitions change no truth
(identity, canonical content, authority, governance state, provenance,
Fact Status, visibility classification and participation rights
invariant); archive excludes nothing doctrinally; dark is terminal and
recorded.

Special verification:

```text
Tiering ≠ Truth                       ✓ — the change-no-truth clause
                                        enumerates the invariants

Tiering ≠ Visibility                  ✓ — Not A Visibility Mechanism;
                                        no tier is or becomes a class

Tiering ≠ Governance                  ✓ — Not A Governance Act;
                                        migration requires no governance
                                        act except where it realises a
                                        governance-bound outcome

Tiering ≠ Trust                       ✓ — Not A Trust Input; tier is
                                        never an evaluation failure or
                                        capability signal

Dark Tier = Deletion
Metadata Only                         ✓ — reason, authority, timestamp;
                                        "but not the deleted knowledge"
                                        is preserved from F:12.10;
                                        dark-as-recoverable is
                                        independently foreclosed by AR-3
                                        and by the deletion-record
                                        discipline (Determination 9)
```

The Dark Tier does not become a recoverable archive under any reading
of the ratified text: dark records persist as governance records of
the deletion event, and recovery's no-resurrection clause
(Determination 8) prohibits restoring deleted knowledge.

## RD-03 Record Classification Integrity — PASS

Determination 3's three-grade classification (contract-grade /
retained operational / ephemeral-derived) is complete across the
corpus record families and closed by the record. The F-1 remediated
precedence doctrine makes the default table total:

```text
Governance Record            → Contract Grade        ✓
Operational Record           → Retained Operational  ✓
Unclear Governance Character → Contract Grade        ✓
No Default Path              → Ephemeral             ✓
```

No record family is left without a determined default. The
classification, not the storage technology, remains the doctrine.

## RD-04 Governance Persistence — PASS

Determination 4's what-persists/what-storage-never-does structure
treats governance records, authority outcomes, review records, audit
trails and policy state at contract grade with the correct
prohibitions: storage never decides (no replay, re-derivation or
recomputation of governance state), never promotes (no authority
class, no instrument), never expires (disposal is a governance act),
and challenge survives.

```text
Storage Follows Governance            ✓ — ADR-0124 unchanged; AB-01
Storage Never Creates Governance      ✓ — enforced in D-2, D-4, D-11
                                        and the Non-Goals
```

## RD-05 Visibility Persistence — PASS

Determination 5 consumes ADR-0133 unchanged: classification persists
as governance metadata attached to its artefacts across every tier
transition; classification history persists and is never rewritten;
the dark record grants nothing.

Special verification:

```text
Retention / Archive / Tiering /
Recovery never alter
Classification                        ✓ — classification invariant
                                        across every tier transition;
                                        recovery restores, never
                                        re-derives (Determination 8)

Retention / Archive / Tiering /
Recovery never alter
Visibility Outcomes                   ✓ — retention duration, tier
                                        position and archive state are
                                        invisible to visibility
                                        evaluation; evaluation at
                                        access, current governance
                                        state, never cached past event

Archive ≠ Visibility Demotion         ✓ — "archive is not a visibility
                                        demotion and rehydration is not
                                        a visibility grant"
```

The derived-artefact discipline (ADR-0133 Determination 7) is consumed
without exemption — persistence machinery is an operational consumer
of visibility, never an exempt one.

## RD-06 Trust And Alignment Persistence — PASS (High-Risk Surface)

Determination 6 executes the ADR-0134 Determination 12 contract
verbatim: every Trust Posture Record, Alignment Record and event
history persists at contract grade with lineage reconstructability;
the F11-OQ1 and F11-OQ8 resolutions are preserved in the record text;
terminated postures remain recorded as terminal history.

Special verification:

```text
Storage ≠ Trust Evaluation            ✓ — preserved, never re-evaluated:
                                        no recomputation, no symmetric
                                        or transitive inference, no
                                        re-derivation of terminated
                                        capability

Recovery ≠ Trust Recalculation        ✓ — recovery restores recorded
                                        state and never re-evaluates it
                                        (the exact routed obligation,
                                        cross-bound to Determination 8)

Tiering ≠ Capability Change           ✓ — Not A Trust Input (D-2);
                                        storage operations are
                                        operational acts with no trust
                                        semantics

No Storage-Side Events                ✓ — tier migration, replication
                                        and compaction never generate
                                        trust events; the five-event
                                        taxonomy remains closed and only
                                        governance acts produce events
```

Evaluation at use reads the preserved current record state — storage's
obligation is faithful, event-bound preservation so evaluation reads
what governance actually recorded. The ADR-0134 discipline is
unchanged.

## RD-07 Bridge Record Persistence — PASS

Determination 7 executes the ADR-0135 Determination 12 contract: the
Bridge Lattice Agreement (with amendments persisted as recorded
amendments, never silent rewrites), the per-leg Alignment Records and
Trust Posture Records, the bridge estate's governance records and the
bridge lifecycle records all persist at contract grade with lineage
reconstructability.

```text
No Bridge-Level Aggregate             ✓ — "no bridge-level aggregate is
                                        ever persisted in place of them"
                                        (ADR-0135 Determination 5
                                        discipline unchanged)

Retired Bridge = History              ✓ — a retired bridge's records
                                        persist as provenance only,
                                        never consumed as current-state
                                        posture (ADR-0135 Determination
                                        10 unchanged)

Termination Persists                  ✓ — recovery never resurrects
                                        terminated postures, retired
                                        agreements or withdrawn legs

No Bridge Semantics Altered           ✓ — bridge records are classified
                                        and persisted, never redefined
                                        (Non-Goals)
```

## RD-08 Recovery-State Doctrine — PASS (Highest-Risk Surface)

Determination 8 fixes authoritative state = recorded state and the
never-recomputes list is explicit, complete and binding on CAND-0144's
successor contract:

```text
Re-Evaluation                         ✗ prohibited (no re-evaluation of
                                        trust; D-6 cross-bound)
Re-Derivation                         ✗ prohibited (Fact Status never
                                        re-assigned; ADR-0117)
Re-Classification                     ✗ prohibited (visibility
                                        classifications restored, never
                                        re-derived; D-5 cross-bound)
Re-Acceptance                         ✗ prohibited (recorded acceptance
                                        state governs)
Resurrection                          ✗ prohibited (terminated postures,
                                        retired bridges, withdrawn legs,
                                        deleted knowledge never
                                        resurrected)
Silent Regeneration                   ✗ prohibited (regeneration of
                                        ephemeral/derived state is
                                        recorded as regeneration; a
                                        regenerated Engram is not
                                        guaranteed identical — ADR-0122;
                                        drift mechanics are CAND-0144's)
```

The R-2 binding (ADR-0129) is adopted for the restored record trail.
The doctrine/mechanics boundary is stated twice in the determination
and honoured throughout: this record fixes what is authoritative and
what recovery restores; how preservation, snapshot, backup and restore
are performed is CAND-0144's workload (AB-04) — no recovery procedure,
availability target or resilience mechanism is authored here. The
seam was probed and holds.

## RD-09 Retention, Archive And Disposal — PASS

Determination 9's preservation doctrine is structural and F:12.1
faithful: preserve history, lineage and provenance; prefer
re-evaluation, archive and recovery over destruction; deletion is an
exceptional, governance-authorised, dark-recorded operation.

Special verification:

```text
Archive Preferred Over Deletion       ✓ — archive is the default
                                        disposition of declining
                                        knowledge, recoverable by design

Recovery Preferred Over Recreation    ✓ — recovery restores recorded
                                        state rather than recreating

Deletion Is Exceptional               ✓ — never a lifecycle automatic;
                                        requires explicit governance
                                        authority; deletion without a
                                        dark record is prohibited

F12-OQ3 disposition complete          ✓ — resolved as policy-determined:
                                        dark records are governance
                                        records; duration is recorded
                                        estate policy; disposal is a
                                        governance act; the corpus fixes
                                        no schedule; the operational
                                        dimension routes to CAND-0144;
                                        internally consistent with D-2's
                                        dark-is-terminal clause and D-4's
                                        storage-never-expires clause

Archived Artefacts Remain
Authoritative                         ✓ — stated verbatim in D-2;
                                        classification invariance
                                        confirmed in D-5

Rehydration Requires Governance
Authorisation                         ✓ — remediated doctrine (F-2)
                                        explicit; rehydrate ≠
                                        governance-free

Knowledge Does Not Require
Re-Acceptance                         ✓ — doctrinal standing never
                                        re-adjudicated at rehydration
```

## RD-10 Open Questions, Successors And Promotion Suitability — SUITABLE

Open-question dispositions verified unchanged and correct:

```text
F12-OQ3   RESOLVED (policy-determined, Determination 9)   ✓
F12-OQ1   REMAINS OPEN — jointly owned CAND-0143/CAND-0144,
          ADR-0117 boundary fixed, not discharged          ✓
F12-OQ4   REMAINS OPEN — jointly owned CAND-0143/CAND-0144,
          template mechanics composing with CAND-0145      ✓
F12-OQ5   ROUTED TO CAND-0144                              ✓
F12-OQ2   NOT THIS RECORD'S — ADR-0120/CAND-0121 family    ✓

No Silent Resolution                    ✓
No Ownership Drift                      ✓
No Venue Reassignment                   ✓
No Implied Closure                      ✓
```

Successor obligations verified explicit, sufficient and
non-overlapping:

```text
CAND-0144   Owes mechanics: persistence-tier envelope per record
            class, snapshot/backup/recovery restoring recorded state
            (D-8 prohibitions inherited as constraints), archive
            participation envelope and rehydration model, engram
            regeneration and drift detection (F12-OQ5), estate-
            onboarding classification support (F-3), retention
            enforcement including dark-tier retention (F12-OQ3
            operational dimension)                    ✓
CAND-0145   Consumes signals/states/grades as metric sources; DA-FC1
            stands; AI-assistance gates under the governance-bound-
            transition doctrine                       ✓
DF-A/B/C    Consumed read-only; no dependency created; lineage
            inherits any DF-A refinement, never retroactive rewrite   ✓
```

Promotion suitability:

```text
Quality Passed              ✓  48/50 PASS, DR-01 PASS
Remediation Verified        ✓  F-1/F-2/F-3 independently re-tested
Dependencies Satisfied      ✓  ADR-0115…0135 consumed unchanged
Successor Contracts
Complete                    ✓  D-12 + boundary preservation record

ADR-0136 eligibility: the next free corpus identifier is ADR-0136
(highest ratified is ADR-0135); promotion introduces no register
inconsistency. Register updates (ECOS-F-01…04, the F12-OQ3
disposition class, successor-contract lines) are authority matters at
the next reconciliation, per F-7 of the candidate.
```

---

# Readiness Summary

```text
RD-01  Lifecycle Identity Integrity              PASS
RD-02  Tiering Doctrine Integrity                PASS
RD-03  Record Classification Integrity           PASS
RD-04  Governance Persistence                    PASS
RD-05  Visibility Persistence                    PASS
RD-06  Trust And Alignment Persistence           PASS
RD-07  Bridge Record Persistence                 PASS
RD-08  Recovery-State Doctrine                   PASS
RD-09  Retention, Archive And Disposal           PASS
RD-10  Open Questions, Successors, Promotion     SUITABLE

Remediation Re-Test    F-1 VERIFIED · F-2 VERIFIED · F-3 VERIFIED

Determination:  READY
```

The commission's five focus surfaces — tiering doctrine, trust
persistence, bridge persistence, recovery-state doctrine and
retention/rehydration — all returned clean. The principal promotion
risks named by the commission were each directly tested:

```text
Dark Tier Semantics           deletion metadata only; never recoverable
Recorded-State Recovery       authoritative state = recorded state
No Recomputation              never-recomputes list complete and
                              binding on CAND-0144
Contract-Grade Governance
Records                       default table total; no ephemeral path
Rehydration Authorisation     governance-authorised; knowledge never
                              re-adjudicated
Adoption Posture              recorded in Consequences and D-12; no
                              retroactive doctrine change
```

## Authority Recommendation

The candidate is recommended to the ECOS-F Architecture Authority for
Category C Acceptance, Authority Disposition, Ratification and
Promotion as **ADR-0136 — Knowledge Lifecycle and Storage Tiering**,
with the standing open-item postures recorded at promotion: F12-OQ1
and F12-OQ4 open (jointly owned CAND-0143/CAND-0144), F12-OQ5 routed
to CAND-0144, F12-OQ2 standing with the ADR-0120/CAND-0121 family,
and F12-FC1…FC6 deferred.

## Promotion Eligibility Statement

CAND-0143 is eligible for promotion. The quality record is PASS
(48/50, DR-01 PASS), all three remediations are independently
verified landed, no critical or major findings remain, all ratified
dependencies are consumed unchanged, the routed ADR-0134 and ADR-0135
Determination 12 contracts are executed verbatim, the successor
contracts for CAND-0144, CAND-0145, DF-A, DF-B and DF-C are explicit
and non-overlapping, and ADR-0136 is the next free corpus identifier.

---

# Determination

```text
CAND-0143
Knowledge Lifecycle and Storage Tiering

READINESS DETERMINATION:  READY

Path Used:    A (quality only)
DECOR Status: No DECOR Assessment Present.
```

## Rationale

The quality review scored the candidate 48/50 (PASS — Strong ADR) with
DR-01 PASS and no anti-patterns; the three minor findings were
remediation-grade and have been independently re-tested and verified
landed in the candidate text. The readiness review's ten questions
each returned PASS or SUITABLE, including the five highest-risk
surfaces the commission directed: the tiering model is ratifiable with
the Dark Tier semantically sealed; trust and bridge persistence
execute the routed contracts verbatim with no re-evaluation anywhere
and no storage-side events; recovery-state doctrine makes
recomputation structurally impossible and preserves the doctrine/
mechanics boundary with CAND-0144; and retention/rehydration doctrine
is internally consistent post-F-2 with archived artefacts explicitly
authoritative. Boundary probes against ADR-0117, ADR-0120, ADR-0124,
ADR-0133, ADR-0134 and ADR-0135 found no drift; F:12 is consumed by
reference and never ratified herein. Nothing is missing. Nothing must
change.

This determination is advisory. Authority — acceptance, ratification
and promotion — remains with the ECOS-F Architecture Authority.

---

# Commission Status

```text
CAND-0143
Knowledge Lifecycle and Storage Tiering

READINESS DETERMINATION
COMPLETE — READY

Next expected artefact:  ADR-0136 Authority Disposition Commission
Potential promotion:     ADR-0136 — Knowledge Lifecycle and Storage
                         Tiering
```
