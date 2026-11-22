# ECOS-F:7:3
# D-3 Re-Evaluation Foundations Report (S-4/S-5, IS-6/R-6)

## Status

Deliverable of ECOS-F:7:3 (Part II of the Combined ECOS-F:7:2
Acceptance Determination & ECOS-F:7:3 Commissioning Authority Act).
This report records the mesh re-evaluation foundations (R-6): the
re-evaluation input assembly, the provenance that makes a future
re-evaluation expressible, and the persisted lineage artefact. The
RE-EVALUATE determination lifecycle stage itself is deliberately
unimplemented — its machinery remains ECOS-F:9-routed under the
ratified WI-6 determination (charter E-10).

## What "Foundations" Means Here

A candidate's re-evaluation is expressible only when the assembled
inputs and their full lineage are recorded. The foundation surface
assembles those inputs and persists them as a
FD-RE-EVALUATION-TRIGGER-AND-OUTCOME-RECORDS **trigger-event** record:

```text
Record Class            Trigger Event (the outcome family and the
                        lifecycle stage remain ECOS-F:9)
Trigger Class           register-declared closed enum member (INV-8)
Reassessed Units        the register-typed FA-ASSERTION unit set: the
                        subject for an assertion candidate; empty for a
                        relationship candidate (recorded through
                        provenance — the typed edge is register
                        authority, ADR-0132 D-3/D-9)
Review Passes Executed  always empty (INV-3 — passes are never
                        outcomes; no pass has executed)
Outcome Class           the closed process outcome "Governance Review"
Produced State          always empty — the runtime produced no state
                        change; it assembled inputs and recorded the
                        trigger event
Provenance              the full lineage mapping (below)
Recorded At             caller-supplied instant (never wall-clock)
```

## Provenance (S-5)

The Provenance surface is the re-evaluation input assembly made
auditable. Its fixed key order carries:

```text
discipline / authority / trust / visibility   governance disciplines
register_revision                             Register Revision 11
trigger                                       closed trigger class
candidate / subject / evidence                realised input references
status_field / status_stored /                the status observation:
  status_proposed / status_direction            observed as stored, the
                                                candidate's proposal
                                                verbatim, the proposed
                                                ladder direction verbatim
determination_refs /                          governance linkage (S-3):
  determination_decisions                       canonical order, with
                                                recorded decisions
assessment_surface / digest /                 B-11 integration evidence;
  proposals / trust_resolved                    the assessment request
                                                identity never enters
                                                the record (reproduction
                                                records must stay
                                                byte-identical)
re_evaluation_executed                        always false (E-10)
```

## Two Disclosed Divergences

**Outcome Class.** The register value_rule for Outcome Class says it
"may be empty on trigger-event records". The generated contract-layer
validator (verified empirically against the generated layer) requires
every declared closed-enum field to be present with a non-empty enum
member at admission, so the empty posture is not expressible. The
record therefore carries the closed process outcome **Governance
Review** — a process outcome that decides nothing (ADR-0132 INV-2) and
carries no authority (INV-6). Epistemic outcomes (Accepted, Enriched,
Contradictory) would be authority acts and are excluded (E-1). The
divergence is register-vs-layer, resolved toward the stricter layer;
it is recorded here and in the execution record for Authority
attention.

**Reassessed Units typing.** The register types Reassessed Units as
FA-ASSERTION. An assertion subject is recorded as the one reassessed
unit; a relationship subject is recorded through provenance (subject
and evidence references) rather than by inventing an untyped edge.
Both postures are register-authoritative (ADR-0132 D-3/D-9) and are
covered by executable tests on both subject classes.

## Input Assembly Discipline

```text
no wall-clock          Recorded At is caller-supplied; identical
                       executions over identical estates render
                       byte-identical documents across every certified
                       provider (verified: cross-provider FD record
                       SHA-256 agreement, D-7)
no interpolation       the record carries references and recorded
                       content only; no derived or invented content
no advancement         the record observes state; it never changes it
round-trip verified    Persist → Retrieve → byte identity → layer-1
                       validity; any failure fails the execution closed
```

## What Foundations Deliberately Do Not Include

The RE-EVALUATE lifecycle stage, the outcome-record family, review
passes, scheduling, stimulus and any lifecycle execution machinery are
excluded (E-10, E-3, E-4, E-5). Under the ratified WI-6 determination,
ECOS-F:7 owns candidate record semantics (WHAT) and ECOS-F:9 owns
lifecycle execution machinery (HOW). The foundation preserves the
boundary by persisting a trigger-event record that a future :9
machinery can consume without reinterpretation.

## Conclusion

R-6 foundations exist as executable capability: re-evaluation inputs
are assembled from certified surfaces, assembled with full lineage
provenance, and persisted as trigger-event lineage artefacts with
round-trip verification. Two divergences are disclosed rather than
silently absorbed. S-4/S-5 (IS-6) are satisfied.
