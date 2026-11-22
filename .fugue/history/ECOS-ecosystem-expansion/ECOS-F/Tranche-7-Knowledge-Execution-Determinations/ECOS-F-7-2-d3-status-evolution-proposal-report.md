# ECOS-F:7:2
# D-3 Status Evolution Proposal Report (S-4)

## Status

Deliverable of ECOS-F:7:2 (status evolution proposal lifecycle; charter
scope IS-3). This report records the status-evolution proposal lifecycle as
executed: what is proposed, over which ladder, with which provenance, and
the strict proposal-versus-outcome boundary that keeps the lifecycle inside
the governance doctrines.

## Proposal Lifecycle

One lifecycle, seven observable stages, mapped to the ECOS-F:7:0 D-4
determination lifecycle model:

```text
1  OBSERVE     the stored status surface of a realised subject is read
               as stored (never inferred, never advanced)
2  ASSESS      layer-2 semantic evaluation of the subject over the
               realised view (observational evidence only — counts,
               never content; the engine never excludes records and
               never applies consequences)
3  PROPOSE     exactly one STATUS-EVOLUTION-PROPOSAL is emitted with full
               provenance (see below) and persists as an
               FF-EVOLUTION-CANDIDATE
4  AUTHORITY   a determine execution transcribes a governance act over the
               candidate into FB-GOVERNANCE-RECORDS
               DETERMINES  (stage 4 executes only through a determine
               request; the runtime itself never occupies this stage)
5  RECORD      the governance artefact persists verbatim
6  RE-EVALUATE reserved to ECOS-F:7:3 (evolution candidates & mesh
               re-evaluation foundations) — no re-evaluation behaviour
               exists in this work unit
```

The subject record is never mutated by any stage: after a propose and a
determine, the subject's stored status surface is byte-identical to before
(asserted by `TestProposeCandidateRecordVerification` and
`TestZeroGrantPaths`). Record state advancement is excluded scope (E-2/E-3
of the :7:2 commission; EX-3-style exclusions held).

## Ladder Discipline

The ladder is register-derived, per subject class:

```text
FA-ASSERTION      Fact Status                   [Supposed, Accepted, Evidenced,
                                                Authorised, Incontrovertible]
FA-RELATIONSHIP   Relationship Acceptance State [Proposed, Supposed, Accepted,
                                                Evidenced, …]
```

Certified transitions exercised in this work unit:

```text
FA-ASSERTION     Evidenced → Authorised   promotion
FA-RELATIONSHIP  Proposed → Evidenced     promotion
```

Direction is computed from ladder ranks; an unknown stored value or unknown
target rung fails closed; a transition to the stored value is a structural
violation (E-REDUNDANT-TRANSITION — proposes change, never restatement).

## Proposal Provenance (Full)

Every STATUS-EVOLUTION-PROPOSAL carries:

```text
type        STATUS-EVOLUTION-PROPOSAL
subject     <class>/<identifier> of the proposed subject
governance  true (always — a governance input, never an outcome)
inputs      the subject and evidence record references in store canonical
            order
basis       the verbatim observable basis per input record:
            - the stored status field node of the subject, verbatim
            - the realised evidence Reason and Summary nodes, verbatim
detail      the deterministic reasoning-path statement naming the charter
            obligations (IS-3/IS-4), the observed surface, the direction
            and rungs, the trust resolution at use, and the Assessment
            Never Grants posture
```

The proposal digest (SHA-256 over the `type|subject|detail` lines) is
deterministic and identity-independent — verified across providers and
across the restart chain's reproduction measurements.

## Proposal Versus Outcome (Mechanically Expressible)

The boundary is enforced structurally, not declaratively:

```text
propose outcome  carries Proposals (≥1, governance:true) and persists an
                 FF-EVOLUTION-CANDIDATE; it never carries a decision
determine outcome carries a transcribed Decision and persists
                 FB-GOVERNANCE-RECORDS; its Proposals sequence is always
                 empty (asserted by TestDeterminePositive)
```

No runtime path produces a governance outcome from a proposal: the decision
must arrive in a determine request as recorded content, carried by ratified
governance fields (authority class, instrument, roles, attribution, audit
tier) enforced at parse. `TestZeroGrantPaths` verifies the full estate: after
propose + determine, enumeration counts change only by the candidate and
governance artefacts; subject, evidence, trust postures and every other
class are unmutated.

## Conclusion

The status evolution proposal lifecycle exists as executable runtime
behaviour with full provenance, register-derived ladder discipline, and a
mechanically enforced proposal-versus-outcome boundary. S-4 is satisfied;
no automatic record advancement exists anywhere in the runtime (E-1..E-3
held).
