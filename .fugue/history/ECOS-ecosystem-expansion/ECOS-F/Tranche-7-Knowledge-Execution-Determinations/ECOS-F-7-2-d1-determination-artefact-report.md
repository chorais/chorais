# ECOS-F:7:2
# D-1 Determination Artefact Report (S-1)

## Status

Deliverable of ECOS-F:7:2 Determination Artefacts, Persistence & Status
Evolution, commissioned under Part II of the Combined ECOS-F:7:1 Acceptance
Determination & ECOS-F:7:2 Commissioning Authority Act (Fugue-Fast AF-2;
recorded in-session, AUTHORISED FOR EXECUTION). Charter scope IS-2 mapped to
commission scope S-1/S-2/S-3; milestone M-5 active; certification target
CP-4 active. This report records the determination artefact runtime: the
propose and determine execution surfaces, their artefacts, their governance
context, and the artefact structures persisted under the certified Store
seam.

## Runtime Reality

Two new behavioural kinds were realised as executable runtime capability in
the additive package `internal/determination/` (module
`github.com/chorais/lattice`):

```text
propose    B-11 status-evolution proposal execution (S-3/S-4)
determine  governance act transcription execution (S-1)
```

Both kinds are hosted on the approved invocation estate:

```text
internal/invocation/  KindPropose ("propose"), KindDetermine ("determine")
cmd/lattice           propose / determine dispatch (production CLI)
```

Invocation-reachability is demonstrated by live CLI smoke executions during
this session (D-7 §Live Invocation Evidence); neither surface is test-only.

## Propose Execution (S-3/S-4)

The propose executor (`ProposeExecutor.Execute`) serves request documents of
the closed grammar:

```text
request:
  id: <identity>
  proposal:
    subject:    {target_class, identifier}
    transition: {to}
    evidence:   {target_class, identifier}
    record:     {id, generated_at}
```

Execution stages, all through production runtime paths:

```text
1  subject retrieval            absent subject denies content-free
2  subject layer-1 revalidation admission policy never weakened
3  evidence retrieval           absent evidence denies content-free
4  evidence-subject binding     E-EVIDENCE-SUBJECT-MISMATCH gate
5  realised view build          subject + evidence, read-only
6  visibility at access         B-7 where ratified surfaces exist
7  layer-2 semantic evaluation  observational evidence only
8  trust at use                 B-6, fail-closed to None
9  ladder transition evaluation register-derived, fail-closed
10 proposal production           one STATUS-EVOLUTION-PROPOSAL
11 candidate persistence         round-trip verified, fail-closed
```

The ladder is register-derived per subject class (FA-ASSERTION `Fact Status`;
FA-RELATIONSHIP `Relationship Acceptance State`); the stored surface is
observed as stored, never inferred. An identity transition is a structural
violation (E-REDUNDANT-TRANSITION): a status-evolution proposal proposes
change, never restatement.

## Determine Execution (S-1)

The determine executor (`DetermineExecutor.Execute`) serves request
documents of the closed grammar:

```text
request:
  id: <identity>
  determination:
    proposal:      {target_class, identifier}   (realised FF-EVOLUTION-CANDIDATE)
    outcome:       accepted | rejected | escalated | challenged
    authority_class: Acceptance | Review | Approval | Escalation | Replay | Evolution
    instrument:    Visibility | Promotion | Challenge | Delegation
    roles:         sequence of ratified governance roles
    attribution:   map, at least one ratified attribution key
    audit_tier:    No Audit | Basic Audit | Governed Audit | Regulated Audit
    record:        {id, act_recorded_at}
```

The determination is clerical by construction: the decision arrives in the
request as recorded content and is transcribed into the governance record
verbatim. The runtime never mutates the proposal or subject, never advances
any record state, and never grants authority. Enum membership, ratified
roles, ratified attribution keys and audit tiers are enforced at request
parse (E-ENUM-MEMBERSHIP); the attribution map requires at least one ratified
key (F:7.9 attribution keys: Approved By / Rejected By / Reviewed By /
Escalated By / Challenged By).

## Artefact Structures

Two artefact classes persist through the ordinary store pipeline (S-2/S-3),
rendered as layer-1-valid Register Revision 11 documents:

```text
FF-EVOLUTION-CANDIDATE   produced by propose; carries Subject, Evidence,
                         Suggested Change (from/to/direction), Reason,
                         Summary, Status, Metadata
FB-GOVERNANCE-RECORDS    produced by determine; carries Subject (the
                         candidate), Decision, Authority Class, Instrument,
                         Roles, Attribution, Audit Tier, Recorded At
```

Roles transcription shape: the contract layer requires sequence elements to
be mappings (a scalar sequence element is E-MALFORMED-VALUE). Roles are
therefore persisted as deterministic single-key mappings
(`{role: <role>}` per element); the request grammar accepts scalar role
strings and the artefact layer performs the deterministic transcription.

Both artefacts are:

```text
deterministic          identical executions render identical documents
provider independent   identical bytes across fs/sqlite/postgres
auditable              provenance carried in the outcome, not the artefact
```

## Outcome Artefacts

Each execution returns a deterministic outcome payload (response, not
record) carrying the full governance context: request echo, provenance
block (discipline / authority / trust / visibility / register revision),
subject and evidence (or proposal) contexts, register-derived transition
context, trust evidence (consumed / matched / evaluations / resolved /
ambiguous), visibility evidence (gated / denied), semantic tallies
(violations / observations — counts, never content), governance proposals,
proposal digest (SHA-256 over `type|subject|detail` lines), persistence
evidence (record reference, record SHA-256, round-trip verification) and
the content-free denial posture where applicable.

No timestamp enters any outcome except caller-supplied instants echoed
verbatim: identical executions over identical estates render byte-identical
payloads across every certified provider.

## Executor Defect Found and Corrected During Certification Testing

Integration testing surfaced a real defect in the initial propose executor
realisation: the register ladder derivation resolved the status field
against the FF-EVOLUTION-CANDIDATE class instead of the realised subject
class, so every propose execution failed closed. The defect was corrected
(ladder derivation now resolves the subject class through the register
before field resolution) and the correction is covered by
`TestProposeAssertionPositive` / `TestProposeRelationshipPositive`. The
fail-closed posture worked as designed throughout: no incorrect proposal
was ever produced or persisted, and the defect was caught before any
certification execution (CP-4 remains a future commissioned stage).

## Doctrine Posture Carried by Every Artefact

Every propose and determine execution evidences:

```text
Schema ≠ Governance                    artefacts are records, never authority
Engines Propose / Governance Decides   propose emits proposals; determine
                                       transcribes recorded decisions
Assessment Never Grants                no execution path grants authority
Trust Never Cached                     trust resolved at use, per execution
Visibility Evaluated At Access         B-7 consumed at access, per execution
```

## Conclusion

Determination artefact runtime exists as executable, invocation-reachable,
provider-equivalent runtime capability. Propose produces governance-bound
STATUS-EVOLUTION-PROPOSAL evidence and persists FF-EVOLUTION-CANDIDATE
artefacts; determine transcribes recorded governance acts into
FB-GOVERNANCE-RECORDS artefacts without mutation, advancement or grant.
S-1 is satisfied.
