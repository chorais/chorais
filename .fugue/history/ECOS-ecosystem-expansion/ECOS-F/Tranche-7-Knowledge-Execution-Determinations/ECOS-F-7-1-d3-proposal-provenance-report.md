# ECOS-F:7:1
# D-3 Proposal & Provenance Report (S-3, S-4)

## Status

Deliverable of ECOS-F:7:1 B-11 Assessment Runtime, commissioned under the
approved ECOS-F:7 charter (IS-3; M-5 active; CP-4 active target). This
report covers charter scope S-3 (Proposal Artefact Generation) and S-4
(Provenance Production). E-1..E-10 held throughout; Register Revision 11
unchanged; DI-4 not triggered.

## Proposal Artefacts (S-3)

The runtime produces assessment proposals — the artefacts through which
knowledge proposes change — as part of every completed assessment outcome.
Three proposal kinds exist, one per assessment surface:

```text
EVOLUTION-ASSESSMENT-PROPOSAL    evolution surface
MATURITY-ASSESSMENT-PROPOSAL     maturity surface
DISSONANCE-ASSESSMENT-PROPOSAL   dissonance surface
```

Artefact properties, per charter S-3:

- **Deterministic** — identical corpus, request and register produce
  byte-identical outcomes, including the proposal sequence (verified by
  re-execution byte-equality, T-5; and cross-provider byte-equality,
  T-13..T-16, reported in D-6).
- **Provider independent** — outcomes are node-built YAML in a fixed field
  order with no timestamps and no provider-observable state; the store
  comparator is the singular ordering authority (canonical input ordering
  verified across providers).
- **Auditable** — every proposal carries its full evidence chain: the
  store-canonical inputs it was derived from, the verbatim basis, and the
  register/instructional citations that authorise its shape.
- **Not determinations** — proposals are records of what the runtime
  observed and suggests. They carry `governance: true`, bind no authority,
  and the runtime never persists them (zero `Persist` calls in production
  code, grep-verified; E-1/E-5 held).

## Proposal Structure

Each proposal carries five evidence components:

```text
type        the proposal kind (one of the three surfaces above)
subject     the assessed subject (store-canonical target class +
            identifier — the request subject, never record content
            re-derived runtime-side)
governance  always true — the proposal is a governance-bound proposal,
            never a decision, never a grant (D-2, D-7)
inputs      the store-canonical record references of the realised basis
            records the proposal was derived from
basis       the verbatim basis fields of those records, in document
            order — presence-based, never numeric, never graded
detail      the instructional provenance: the register/instructional
            sections that define the surface (IA-07 §1.1/§8.2/§8.3 for
            evolution; IA-08 §4/§5/§7.4 for maturity and dissonance),
            closing with the doctrine line
            "Assessment never grants; the runtime proposes, governance
            decides"
```

Presence-based discipline: a proposal exists because realised basis
records exist against the subject — never because a numeric threshold was
crossed. The Magnitude-grade fields present in the IA-07 §5.3 example
(Usage Count, Unique Users, Challenge Count, Corroboration Count) are
carried verbatim into the evolution basis; the runtime never grades them.
A surface with no realised basis proposes nothing: a zero-proposal
assessment is a lawful completed outcome, never a failure.

## Provenance Production (S-4)

Two provenance layers are produced per execution:

### Outcome provenance block

The outcome's `provenance` block binds the execution to its governance
disciplines and register authority:

```text
discipline          ASMT-EVAL-AT-USE
authority           Engines Propose, Governance Decides; Assessment
                    Never Grants (ECOS-F:7 charter D-2/D-7; IA-07 §8.3;
                    IA-08 §7.4)
trust               TR-EVAL-AT-USE (ADR-0134 D-4)
visibility          VIS-EVAL-AT-ACCESS (ADR-0133 D-3)
register_revision   11
```

### Assessment digest

The outcome's `assessment_digest` is the SHA-256 over the
`type|subject|detail` lines of the proposal sequence, in canonical order:

```text
assessment_digest = SHA-256( "type|subject|detail\n" ... per proposal,
                             in sequence order )
```

The digest is the deterministic fingerprint of what the runtime proposed.
It covers the full proposal identity — kind, subject and instructional
provenance — so any change to the proposal set changes the digest. A
zero-proposal assessment digests the empty proposal set deterministically
(fixed 64-hex-character value), keeping the digest total: every completed
outcome carries one.

The digest is audit evidence for future determination review (S-4: "the
runtime shall produce evidence rather than authority"): a reviewer can
re-execute the same request against the same corpus and register and
reproduce the digest byte-for-byte.

## Evidence

- T-1/T-2/T-3 positive-path tests assert proposal kind, subject,
  governance binding, inputs, verbatim basis and instructional detail per
  surface (`TestEvolutionAssessmentPositive`,
  `TestMaturityAssessmentPositive`, `TestDissonanceAssessmentPositive`).
- T-10 provenance: `TestEvolutionAssessmentPositive` asserts the outcome
  digest equals `digestProposals(o.Proposals)` and that proposal detail
  carries the doctrine closing line.
- T-5 determinism: `TestDeterminismAndZeroGrantPaths` re-executes the
  request and asserts byte-equal outcomes.
- `TestNoSignalsZeroProposals` asserts the lawful zero-proposal outcome:
  empty (never null) proposal sequence and a present 64-character digest.
- T-13..T-16 (D-6) assert proposal artefacts byte-equal across
  filesystem, SQLite and PostgreSQL.

## Exclusions Held

Proposals are produced as outcome content only: no determination
persistence (E-1), no F-F persistence (E-2), no evolution-candidate
persistence (E-7), no governance outcome (E-5/E-6), Register Revision 11
unchanged (E-10).
