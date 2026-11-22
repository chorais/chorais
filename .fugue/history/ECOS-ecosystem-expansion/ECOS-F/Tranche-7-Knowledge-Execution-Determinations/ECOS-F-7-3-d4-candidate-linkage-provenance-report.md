# ECOS-F:7:3
# D-4 Candidate Linkage & Provenance Report (S-3)

## Status

Deliverable of ECOS-F:7:3 (Part II of the Combined ECOS-F:7:2
Acceptance Determination & ECOS-F:7:3 Commissioning Authority Act).
This report records the candidate-to-record linkage resolution: how a
consumed candidate is linked to its recorded governance history, how
that linkage is provenanced, and why linkage is evidence rather than
authority.

## Linkage Resolution (S-3)

For each consumed candidate, the foundation resolves the canonical
enumeration of the governance estate (FB-GOVERNANCE-RECORDS) in
order:

```text
1  enumerate FB-GOVERNANCE-RECORDS canonically
2  retrieve and layer-1 revalidate each record
   (an invalid stored governance record is an operational
   inconsistency and fails the execution closed)
3  extract the recorded Governance Act proposal and decision
   (a record whose Governance Act surface is absent or malformed
   reports not-matched — nothing is invented on the record's behalf)
4  link when the recorded act proposal equals the candidate
   reference (Class/ID)
```

Linkage output: the ordered reference set and the parallel ordered
decision set. Both are carried in the outcome's linkage evidence and
in the persisted record's Provenance (`determination_refs` /
`determination_decisions`, canonical enumeration order).

## Linkage Is Evidence, Never a Grant

The linkage is recorded governance history attached to the lineage
artefact. It triggers nothing:

```text
INV-6   the record carries no authority
INV-2   the process outcome decides nothing
E-1     no governance outcome path exists
```

A candidate with two linked governance records and a candidate with
zero are processed identically; linkage changes no control flow beyond
what is recorded in provenance.

## Deterministic Linkage in the Certified Chain

Linkage is a pure function of the governance population at execution
time. In the certified restart chain this yields a deterministic,
provider-independent posture (verified identically on filesystem,
sqlite and postgres):

```text
candidate ff-evolution-candidate-det-001
  → links 2 governance records
    FB-GOVERNANCE-RECORDS/fb-governance-records-det-001    (accepted)
    FB-GOVERNANCE-RECORDS/fb-governance-records-det-r001   (accepted)
  (the second is the determination-verify reproduction determination
  over the same proposal — present at foundation-persist time by the
  defined chain order)

candidate ff-evolution-candidate-det-002
  → links 0 governance records
```

This ordering dependency is part of the chain definition:
foundation-persist must follow determination-verify. The linkage
posture is asserted by executable tests on all three providers
(`assertFoundationLinkage`).

## Provenance Production (S-5)

Provenance is produced at two layers:

```text
outcome layer   every execution returns a deterministic outcome
                payload carrying the governance provenance block
                (discipline / authority / trust / visibility /
                register revision), the candidate, subject and
                evidence contexts, the status observation, the
                linkage evidence, the assessment integration evidence,
                the trust and visibility consumption evidence, the
                enumeration signals observed, and the persistence
                evidence (record reference, SHA-256, round-trip
                verification)
record layer    the persisted trigger-event record carries the full
                lineage mapping (D-3 §Provenance): input references,
                status observation, determination linkage, assessment
                digest and proposal count, and
                re_evaluation_executed: false
```

The assessment request identity is echoed in the outcome (auditability)
but never enters the persisted record (reproduction records must stay
byte-identical across request identities). Enumeration signals are
outcome-layer evidence only: they are population-dependent and are
deliberately excluded from the restart-chain reproduction comparison.

## Reproduction Provenance

A fresh foundation request with a distinct identity, same candidate
and same trigger reproduces the recorded execution outcome
deterministically across the restart: identical trigger, subject,
evidence, status transition, governance linkage, assessment digest and
proposal count, trust and visibility consumption, and denial posture —
identity-independent fields only. This is measured by the certified
SD-1 foundation chain on all three providers (D-6).

## Conclusion

Candidate-to-record linkage exists as executable, register-faithful
capability; it is deterministic, provider-equivalent, provenanced at
both layers, and carries no authority. S-3/S-5 are satisfied.
