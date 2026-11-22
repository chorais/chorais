# ECOS-F:5:1 — D-3 Routed Obligation Implementation Report

## Status

Submitted for Authority Acceptance Review (Commission S-3; AC-5, AC-6,
AC-7, AC-13). Every routed obligation is implemented and evidenced
independently. Nothing is implicit.

## 1. OBS-4:3-C and OBS-4:4-C — Reconciled Single Obligation (AC-5, AC-6)

Per ECOS-F:5:0 D-3, the duplicated routing of OBS-4:3-C and OBS-4:4-C
was reconciled into a single implementation obligation. The engine
implements it as one surface (`evaluateClosedEnumSequences`), recorded
under Rule `OBS-4:3-C` with the reconciliation cited in the outcome
evidence note ("ECOS-F:5:0 D-3").

Obligation: every element of a `Sequence-of-ClosedEnumValue` field
must record a ratified closed-set member.

Locked element semantics (per the reconciliation spec):

```text
scalar element                          -> closed-set member check
mapping with exactly one scalar value   -> member check on that value
mapping with no scalar value            -> VIOLATION
mapping with two or more scalar values  -> NOT-EVALUABLE (no ratified
                                           element key; withheld, never
                                           guessed)
empty sequence                          -> PASS (vacuous)
per-field aggregate                     -> VIOLATION dominates
                                           NOT-EVALUABLE dominates PASS
```

The member check binds each field's own declared closed-set enum from
the register; no cross-field or inferred set is used.

Evidence: `TestRoutedObligationsExecuted` (routed surface present and
executed over the corpus), `TestClosedEnumSequenceNegative` (element
outside the declared closed set → VIOLATION), and the
`fb-governance-routed-positive` fixture (positive member → PASS) and
`fb-governance-closed-set-negative` fixture (non-member → VIOLATION)
in the behavioural corpus (D-5).

## 2. TemporalInstant Bare-Shape Enforcement (AC-7)

Per ECOS-F:5:0 D-3, a temporal instant is an ISO-8601 instant with an
explicit offset. The engine implements bare-shape enforcement
(`evaluateTemporalInstants`): a temporal field value must satisfy the
RFC3339 grammar, which requires an explicit offset.

```text
"2026-01-01T00:00:00Z"          -> PASS
"2026-01-01T00:00:00"           -> VIOLATION (no explicit offset)
"yesterday"                      -> VIOLATION (not an instant)
```

Layer-1 carriage untouched: it was empirically verified (test-evidenced,
not assumed) that the layer-1 validator accepts offset-less and
non-instant temporal values, so these values genuinely reach layer-2
and are detected there as semantic violations. Layer-1 admission policy
was not altered (C-8).

Evidence: `TestTemporalInstantNegative` ("yesterday" → VIOLATION),
`TestTemporalInstantRequiresExplicitOffset` (offset-less instant →
VIOLATION), and the `fb-governance-temporal-negative` behavioural
fixture.

## 3. X-12 Estate Policy Pack — Untouched, Destination Restated (AC-13)

The X-12 Estate Policy Pack was routed to ECOS-F:5:3 Trust & Visibility
Behaviours by recorded authority disposition (X-12 Disposition Review
authority act, 2026-11-20). ECOS-F:5:1's commission is B-1 scope; X-12
consumption behaviour was therefore **not implemented at 5:1**. Its
destination remains `ECOS-F:5:3`, per the accepted disposition; the
ECOS-F:5:0 D-1 inventory entry INV-X-12 and D-6 C-1 baseline remain
the traceability anchors. No silent inheritance, omission or
pre-implementation occurred.

## 4. OBS-V-01-D Ghost-Identifier Posture (AC-8)

Implemented as review-and-behaviour within authorised scope; full
assessment in D-4. Summary: typed-reference fields unresolved against
a supplied CorpusView produce OBSERVATION outcomes (Engines Propose,
Governance Decides; G-7 A-3 posture); layer-1 admission policy is
untouched; no view supplied → ghost evaluation skipped with zero
counts (no false evidence).

## 5. Disposition

**Routed Obligations — IMPLEMENTED.** OBS-4:3-C/OBS-4:4-C reconciled
into one evidenced obligation with locked element semantics;
TemporalInstant enforced with empirical layer-1 boundary evidence;
X-12 destination restated and untouched; OBS-V-01-D posture
established. All evidenced independently through dedicated tests and
behavioural fixtures (D-5, D-6).
