# ECOS-F:7:1
# D-6 Provider Equivalence Report (T-13..T-16)

## Status

Deliverable of ECOS-F:7:1 B-11 Assessment Runtime, commissioned under the
approved ECOS-F:7 charter (M-5 active; CP-4 active target; M5-8 provider
equivalence). This report covers the provider-equivalence evidence for
the assessment runtime across the three ratified providers.

## Equivalence Claim

Assessment execution is behaviourally equivalent across Filesystem,
SQLite and PostgreSQL: identical fixture corpora and identical requests
produce **byte-identical** assessment outcomes — every field, in fixed
order, including provenance, trust, visibility, signals, semantic
context, `governance_proposals`, the proposal sequence and the
`assessment_digest`.

## Test Evidence

### TestAssessmentProviderEquivalence (T-13..T-15)

A black-box test (in `provider_test.go`, exercising only the public
executor surface) builds each provider store from the same fixture
corpus and executes the same requests against each. The corpus spans:

- positive evolution assessment (realised subject with realised
  FF-EVOLUTION-STATE basis, including a matching trust posture);
- maturity assessment against a realised FA-ENGRAM subject (governed
  access posture, trust resolution exercised);
- dissonance assessment against a realised FA-ENGRAM subject;
- the `subject-not-realised` denial posture;
- the `visibility-denied` denial posture (mesh visibility refusing the
  subject at access);
- the ET-1 subject-class-gate fail-closed case (maturity requested
  against a non-ratified subject class → `E-REF-TYPING`).

Outcomes are compared byte-for-byte across Filesystem, SQLite and
PostgreSQL. **The PostgreSQL leg ran and passed — it was not skipped.**

### TestAssessmentCrossProviderInputOrdering (T-16)

The corpus contains two FF-EVOLUTION-STATE records for one subject,
inserted into each provider in **differing orders**. The outcomes are
byte-equal across providers: the store comparator is the singular
ordering authority, basis records are consumed in canonical order, and
proposal sequences (and therefore the assessment digest over their
`type|subject|detail` lines) are identical regardless of physical
insertion order.

## Equivalence By Construction

Provider independence is structural, not incidental:

- outcomes are node-built YAML with a **fixed field order** and no
  timestamps or provider-observable state;
- basis enumeration follows the store's canonical enumeration order
  (the same comparator certified at CP-2/CP-3);
- basis classes are consumed in a fixed, alphabetically deterministic
  order (evolution → FF-EVOLUTION-STATE; maturity →
  FF-EVOLUTION-EVIDENCE then FF-MATURITY-EVIDENCE; dissonance →
  FF-DISSONANCE-EVIDENCE);
- the assessment digest is computed over the rendered proposal lines,
  so any ordering divergence would break the byte-equality the tests
  assert;
- denial outcomes are content-free by construction (ADR-0126; ADR-0133
  D-9) and therefore identical across providers.

## Floor Preservation

The assessment package adds no store-semantics surface: `internal/store`
and its providers were untouched (DI-4 not triggered), and the
certified provider-equivalence estate of CP-1/CP-2/CP-3 remains
preserved — the full battery, including the provider suites, passed
after assessment integration (D-7).

## Exclusions Held

No registry mode (E-8), no repository operations (E-9), no persistence
of assessment artefacts (E-1/E-2/E-7), Register Revision 11 unchanged
(E-10).
