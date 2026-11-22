# ECOS-F:7:2
# D-5 Governance Doctrine Verification Report

## Status

Deliverable of ECOS-F:7:2. This report records the executable evidence for
each governance doctrine carried by the determination runtime, satisfying
the CA-2 obligation (doctrine evidence forms explicitly bound, including
D-7 Assessment Never Grants) adopted at charter approval. The evidence
forms below are reusable as CP4-C3 (trust consumption) and CP4-C4
(governance-boundary) certification evidence.

## D-1 Schema ≠ Governance

The runtime reads register-declared structure and emits register-conforming
artefacts; no runtime construct interprets structure as permission.

```text
evidence  ladder derivation resolves register-declared status fields and
          enum ladders; every field/rung outside the register fails closed
          (TestUnknownRungFailsClosed, TestSubjectClassGate,
          TestEvidenceClassGate — ET-1 E-ENUM-MEMBERSHIP / E-REF-TYPING)
          all artefacts are layer-1-valid Register Revision 11 documents
          (round-trip verified; restart chain revalidates after restart)
```

## D-2 Engines Propose / Governance Decides

```text
evidence  propose emits STATUS-EVOLUTION-PROPOSAL with governance:true and
          persists a candidate; it never produces a decision
          determine transcribes the request-supplied decision verbatim and
          persists the governance record; its Proposals sequence is always
          empty (TestDeterminePositive)
          the subject record is never mutated by either surface
          (TestZeroGrantPaths; TestProposeCandidateRecordVerification)
```

## D-3 Trust Never Cached

```text
evidence  TestTrustNoCacheTriPhase — executor-reused tri-phase: None →
          Strong → None tracks current store state with zero cached values
          TestTrustConsumptionResolvedNone — zero matched postures resolve
          None with consumed=true
          TestTrustDivergenceAmbiguous — divergence resolves None +
          ambiguous, proposal still emitted
          positive resolution only via TRUST-USE-DECISION proposal
          restart chain: trust evidence reproduces identically across
          restart on all three providers
```

## D-4 Visibility Evaluated At Access

```text
evidence  B-7 ACCESS is consumed at subject access where a ratified access
          surface exists (propose stage 6 and determine, per execution —
          nothing cached between executions)
          TestVisibilityDeniedContentFree — a Mesh-classified subject is
          refused at access on both surfaces; the denial is content-free
          (no subject content, no proposal basis, no transition context)
          and persists nothing (enumeration counts unchanged)
          classes without a ratified access surface record the
          governance-configured posture as unevaluated, never resolved
          runtime-side
```

## D-5/D-6 Discovery Never Grants / Query Never Grants

Untouched by this work unit and preserved: the discovery and query surfaces
of ECOS-F:6 were not modified; their never-grants doctrines remain
certified by CP-3. The determination runtime adds no grant path to any
prior surface (see D-7 zero-grant-path verification).

## D-7 Assessment Never Grants

First formally chartered doctrine (charter approval act). Executable
evidence:

```text
zero grant paths      TestZeroGrantPaths — full-estate sweep: after a
                      propose and a determine, enumeration counts change
                      only by the FF-EVOLUTION-CANDIDATE and
                      FB-GOVERNANCE-RECORDS artefacts; subject, evidence,
                      trust postures and every other class are byte- and
                      count-unchanged. No runtime path advances any record
                      state or grants any authority.
production-code sweep grep-verified: zero store.Persist call sites in the
                      determination production paths other than the two
                      artefact persistences (candidate, governance record)
denial content-freedom all four denial reasons (subject-not-realised,
                      evidence-not-realised, proposal-not-realised,
                      visibility-denied) persist nothing and carry no
                      observed content (A-0126 posture)
                      (TestProposeSubjectNotRealisedDenial,
                      TestProposeEvidenceNotRealisedDenial,
                      TestDetermineProposalNotRealisedDenial,
                      TestDetermineSubjectNotRealisedDenial,
                      TestVisibilityDeniedContentFree)
fail-closed surface   every parse violation (unknown/duplicate keys,
                      malformed YAML, enum non-membership, unsafe
                      components, malformed instants, missing required
                      fields) is ET-1 before any retrieval or evaluation —
                      20+ gate tests, all failing closed on channel
                      propose-request / determine-request
```

## CA-2 Evidence-Form Binding (Disposition Evidence)

The charter-approval condition CA-2 required the mutation-adjacent doctrine
obligations to be carried as executable evidence requirements. The evidence
forms above constitute that binding:

```text
Trust No-Cache Tests              TestTrustNoCacheTriPhase
Visibility No-Cache Tests         per-execution B-7 consumption;
                                  TestVisibilityDeniedContentFree
Zero Grant-Path Searches          TestZeroGrantPaths + Persist-site sweep
Proposal Provenance Verification  basis/inputs/detail verbatim provenance
                                  (TestProposeAssertionPositive,
                                  TestProposeCandidateRecordVerification)
Assessment Never Grants Verification  TestZeroGrantPaths + empty-decision
                                  posture of propose outcomes
```

## Conclusion

All five mutation-adjacent doctrines are carried as executable, re-runnable
evidence rather than declaration. No governance authority migration was
identified; no grant path exists.
