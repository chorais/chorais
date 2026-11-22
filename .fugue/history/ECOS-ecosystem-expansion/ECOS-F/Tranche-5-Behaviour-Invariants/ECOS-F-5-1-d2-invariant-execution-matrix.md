# ECOS-F:5:1 — D-2 Invariant Execution Matrix

## Status

Submitted for Authority Acceptance Review (Commission S-2; AC-2,
AC-12). The matrix below is a verbatim capture of
`go run ./cmd/semantic-matrix` over the Register Revision 11 corpus
(deterministic; identical reruns reproduce it byte-for-byte). The
capture file is retained at `chorais:.fugue/work/semantic-matrix-capture.txt`.

## 1. Reading the Matrix

- `kind` is the classified invariant kind (`internal/semantic/classify.go`).
- `disposition DIRECT` invariants are evaluated per record by the
  engine's direct evaluators (D-1 §1.2 step 3).
- `disposition DOCTRINE-BOUND` invariants are **acknowledged, not
  evaluated** at ECOS-F:5:1: each is per-record acknowledged in
  evaluation summaries with its owning-ADR lineage preserved; its
  behavioural evaluation belongs to a later behaviour surface
  (ECOS-F:5:2/5:3) or to governance authority. This is an honest
  posture — the 209 doctrine-bound surfaces are not claimed as
  evaluated.
- Routed field obligations (TemporalInstant, OBS-4:3-C/4:4-C) are
  evaluated as field surfaces in register field order and are counted
  separately in the stats footer (routed=2), not within the 259
  invariant count.

## 2. Evaluation Coverage Summary (honest)

```text
259/259 invariants classified                          (100%)
 50/259 evaluated per record as direct-kind invariants (100% of the
      direct-kind population: identity 36, ref-never-embed 7,
      epistemic 4, min-refs 2, corpus-unique 1)
209/259 acknowledged per record as doctrine-bound      (100% of the
      doctrine-bound population; destinations explicit)
  2 routed field obligations executed per record        (TemporalInstant;
      OBS-4:3-C/4:4-C reconciled)
```

Partial-binding disclosure: the two MINIMUM-REFERENCE-SURFACES
invariants (FF-MATURITY-EVIDENCE INV-5, FF-DISSONANCE-EVIDENCE INV-5)
bind by exact match over declared fields. The rule prose names a
"Supporting Evidence" surface for which the register declares no field
(declared: "Supporting Evolution Evidence"; the register states the
minimum is "carried by the evidence surfaces in combination"). The
evaluator therefore: binds the declared field (missing → VIOLATION)
and withholds (NOT-EVALUABLE) the prose-only surface — never guessing
a binding and never emitting a false violation. The combination
semantics destination is recorded in D-8 recommendations.

## 3. Matrix (verbatim, 268 lines)

```text
# Invariant corpus classification (semantic engine, ECOS-F:5:1)
# Register revision: 11 · classes: 43 · invariants: 259
# kinds: identity=36 references-never-embed=7 epistemic-key=4 minimum-refs=2 corpus-unique=1 doctrine-bound=209
#
# class | invariant | kind | disposition | owning ADR | rule | note
FA-ASSERTION | INV-1 | REFERENCES-NEVER-EMBED | DIRECT | ADR-0116 | References never embed | IR-3 lineage; declared reference fields must carry RecordReference mappings only
FA-ASSERTION | INV-2 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0116 | No Referenced-By-Engrams stored field (ADR-0116 D-3 note) | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FA-ASSERTION | INV-3 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0140 | Atomic single concern | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FA-ASSERTION | INV-4 | IDENTITY | DIRECT | ADR-0116 (Assertions) | Single canonical identity | IR-1 identity invariant; evaluated node-level over the register-marked identity field
FA-RELATIONSHIP | INV-1 | REFERENCES-NEVER-EMBED | DIRECT | ADR-0118 | References never embed | IR-3 lineage; declared reference fields must carry RecordReference mappings only
FA-RELATIONSHIP | INV-2 | EPISTEMIC-KEY-PROHIBITION | DIRECT | ADR-0118 | No Fact Status on relationships | epistemic key prohibition; object tree scanned for the prohibited key except where the class contract declares it
FA-RELATIONSHIP | INV-3 | IDENTITY | DIRECT | ADR-0118 (Relationships) | Single canonical identity | IR-1 identity invariant; evaluated node-level over the register-marked identity field
FA-RELATIONSHIP | INV-4 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0118 | Lifecycle independence | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FA-RELATIONSHIP-AGGREGATE | INV-1 | REFERENCES-NEVER-EMBED | DIRECT | ADR-0139 | References never embedded | IR-3 lineage; declared reference fields must carry RecordReference mappings only
FA-RELATIONSHIP-AGGREGATE | INV-2 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0139 | No completeness claim | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FA-RELATIONSHIP-AGGREGATE | INV-3 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0139 | Metadata inert | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FA-RELATIONSHIP-AGGREGATE | INV-4 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0139 | Derived material | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FA-COLLECTION | INV-1 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0125 | Immutable identity | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FA-COLLECTION | INV-2 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0125 | Membership is a curation act, never an epistemic act | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FA-COLLECTION | INV-3 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0125 | Independence | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FA-COLLECTION | INV-4 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0125 (Collections) | Default precedence | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FA-PERSPECTIVE | INV-1 | EPISTEMIC-KEY-PROHIBITION | DIRECT | ADR-0121 | No epistemic properties | epistemic key prohibition; object tree scanned for the prohibited key except where the class contract declares it
FA-PERSPECTIVE | INV-2 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0121 | Reuse without inheritance | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FA-PERSPECTIVE | INV-3 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0121 | Immutable versions | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FA-PERSPECTIVE | INV-4 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0121 | Preference never on records | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FA-LENS | INV-1 | EPISTEMIC-KEY-PROHIBITION | DIRECT | ADR-0121 | No epistemic properties | epistemic key prohibition; object tree scanned for the prohibited key except where the class contract declares it
FA-LENS | INV-2 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0121 | Preference is not knowledge-state | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FA-LENS | INV-3 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0121 | Vocabulary is reference-only | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FA-LENS | INV-4 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0121 | Immutable versions | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FA-LENS | INV-5 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0121 | Lens Behaviour is Understanding Behaviour | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FA-ENGRAM | INV-1 | REFERENCES-NEVER-EMBED | DIRECT | ADR-0122 | References never embed | IR-3 lineage; declared reference fields must carry RecordReference mappings only
FA-ENGRAM | INV-2 | EPISTEMIC-KEY-PROHIBITION | DIRECT | ADR-0122 | No Fact Status on Engrams | epistemic key prohibition; object tree scanned for the prohibited key except where the class contract declares it
FA-ENGRAM | INV-3 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0123 | Exactly one producing Understanding Event | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FA-ENGRAM | INV-4 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0121 | Perspective exclusivity | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FA-ENGRAM | INV-5 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0122 | Evolution through Understanding Events | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FA-ENGRAM | INV-6 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0122 | Challenge separation | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FA-UNDERSTANDING-EVENT | INV-1 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0123 | Execution artefact, not Registry Artefact | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FA-UNDERSTANDING-EVENT | INV-2 | REFERENCES-NEVER-EMBED | DIRECT | ADR-0123 (Understanding Events), with ADR-0122 | References never embed | IR-3 lineage; declared reference fields must carry RecordReference mappings only
FA-UNDERSTANDING-EVENT | INV-3 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0123 | Candidate discipline | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FA-UNDERSTANDING-EVENT | INV-4 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0123 | Context never becomes Knowledge | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FA-UNDERSTANDING-EVENT | INV-5 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0123 | Completed immutability | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FB-GOVERNANCE-RECORDS | INV-1 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0129 | The record persists as a governance record of the act itself | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FB-GOVERNANCE-RECORDS | INV-2 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0136 | Governance records are exempt from lifecycle observation | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FB-GOVERNANCE-RECORDS | INV-3 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0124 | All four taxonomies are closed | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FB-GOVERNANCE-RECORDS | INV-4 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0124 | The record records, never exercises | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FB-GOVERNANCE-RECORDS | INV-5 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0124 | Attribution and roles are provenance, never authority | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FB-GOVERNANCE-RECORDS | INV-6 | IDENTITY | DIRECT | ADR-0124 (Governance) | Single canonical identity | IR-1 identity invariant; evaluated node-level over the register-marked identity field
FB-TRUST-POSTURE-RECORD | INV-1 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0134 | Trust is not transitive | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FB-TRUST-POSTURE-RECORD | INV-2 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0134 | Fail-closed evaluation | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FB-TRUST-POSTURE-RECORD | INV-3 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0134 | No direct write | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FB-TRUST-POSTURE-RECORD | INV-4 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0134 | Governance metadata is never artefact content | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FB-TRUST-POSTURE-RECORD | INV-5 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0134 | Read-only crossing | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FB-TRUST-POSTURE-RECORD | INV-6 | IDENTITY | DIRECT | ADR-0134 (Trust Posture) | Single canonical identity | IR-1 identity invariant; evaluated node-level over the register-marked identity field
FB-ALIGNMENT-RECORD | INV-1 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0134 | Alignment is not merger | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FB-ALIGNMENT-RECORD | INV-2 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0134 | Level 0 denies entirely | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FB-ALIGNMENT-RECORD | INV-3 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0134 | Held per fabric | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FB-ALIGNMENT-RECORD | INV-4 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0134 | Mappings exist only at Level 2 and are typed, scoped and directed | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FB-ALIGNMENT-RECORD | INV-5 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0134 | The agreement anchor is evidence, never authority transfer | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FB-ALIGNMENT-RECORD | INV-6 | IDENTITY | DIRECT | ADR-0134 (Trust Posture) | Single canonical identity | IR-1 identity invariant; evaluated node-level over the register-marked identity field
FB-TRUST-EVENT-RECORDS | INV-1 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0134 | Co-occurrence discipline | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FB-TRUST-EVENT-RECORDS | INV-2 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0134 | No direct write | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FB-TRUST-EVENT-RECORDS | INV-3 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0134 (Trust Posture) | Analytics output is never evidence | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FB-TRUST-EVENT-RECORDS | INV-4 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0134 | Symmetry is never presumed | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FB-TRUST-EVENT-RECORDS | INV-5 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0134 | The event taxonomy is closed | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FB-TRUST-EVENT-RECORDS | INV-6 | IDENTITY | DIRECT | ADR-0134 (Trust Posture) | Single canonical identity | IR-1 identity invariant; evaluated node-level over the register-marked identity field
FB-BRIDGE-LATTICE-AGREEMENT | INV-1 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0135 | No bridge without an agreement | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FB-BRIDGE-LATTICE-AGREEMENT | INV-2 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0135 | The ownership-posture set is closed | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FB-BRIDGE-LATTICE-AGREEMENT | INV-3 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0135 | Joint deadlock fails closed | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FB-BRIDGE-LATTICE-AGREEMENT | INV-4 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0135 | The agreement is evidence, never authority transfer | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FB-BRIDGE-LATTICE-AGREEMENT | INV-5 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0135 | Retirement is recorded, never silent | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FB-BRIDGE-LATTICE-AGREEMENT | INV-6 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0135 | Replacement is a new relationship | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FB-BRIDGE-LATTICE-AGREEMENT | INV-7 | IDENTITY | DIRECT | ADR-0135 (Bridges) | Single canonical identity | IR-1 identity invariant; evaluated node-level over the register-marked identity field
FB-BRIDGE-PER-LEG-POSTURE-RECORDS | INV-1 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0135 | No leg derives from another | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FB-BRIDGE-PER-LEG-POSTURE-RECORDS | INV-2 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0135 | Non-transitivity across the graph | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FB-BRIDGE-PER-LEG-POSTURE-RECORDS | INV-3 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0135 | No bridge-level aggregate posture exists | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FB-BRIDGE-PER-LEG-POSTURE-RECORDS | INV-4 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0135 | Capability is per-leg | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FB-BRIDGE-PER-LEG-POSTURE-RECORDS | INV-5 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0135 | The posture graph holds a minimum of four legs (ADR-0135 D-5 minimum posture graph). | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FB-BRIDGE-PER-LEG-POSTURE-RECORDS | INV-6 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0135 | Crossing is a two-boundary act | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FB-BRIDGE-PER-LEG-POSTURE-RECORDS | INV-7 | IDENTITY | DIRECT | ADR-0135 (Bridges) | Single canonical identity | IR-1 identity invariant; evaluated node-level over the register-marked identity field
FB-BRIDGE-GOVERNANCE-AND-LIFECYCLE-RECORDS | INV-1 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0135 | No sixth event class | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FB-BRIDGE-GOVERNANCE-AND-LIFECYCLE-RECORDS | INV-2 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0124 | No new authority class or instrument | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FB-BRIDGE-GOVERNANCE-AND-LIFECYCLE-RECORDS | INV-3 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0135 | Unavailability is recorded distinctly from denial | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FB-BRIDGE-GOVERNANCE-AND-LIFECYCLE-RECORDS | INV-4 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0135 | Termination never invalidates imported knowledge | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FB-BRIDGE-GOVERNANCE-AND-LIFECYCLE-RECORDS | INV-5 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0135 | Replacement is a new relationship with no inheritance | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FB-BRIDGE-GOVERNANCE-AND-LIFECYCLE-RECORDS | INV-6 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0135 | Failure, suspension and withdrawal fail closed | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FB-BRIDGE-GOVERNANCE-AND-LIFECYCLE-RECORDS | INV-7 | IDENTITY | DIRECT | ADR-0135 (Bridges) | Single canonical identity | IR-1 identity invariant; evaluated node-level over the register-marked identity field
FC-LIFECYCLE-STATE-RECORDS | INV-1 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0136 | Signals are read-only observations | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FC-LIFECYCLE-STATE-RECORDS | INV-2 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0136 | Governance records are exempt | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FC-LIFECYCLE-STATE-RECORDS | INV-3 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0136 | The six lifecycle negations hold | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FC-LIFECYCLE-STATE-RECORDS | INV-4 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0136 | Engram lifecycle plane separation | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FC-LIFECYCLE-STATE-RECORDS | INV-5 | IDENTITY | DIRECT | ADR-0136 (Lifecycle) | Single canonical identity | IR-1 identity invariant; evaluated node-level over the register-marked identity field
FC-DARK-TIER-DELETION-RECORDS | INV-1 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0136 | Proof of deletion, not deleted knowledge | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FC-DARK-TIER-DELETION-RECORDS | INV-2 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0136 | Dark records are governance records | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FC-DARK-TIER-DELETION-RECORDS | INV-3 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0136 | Terminality | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FC-DARK-TIER-DELETION-RECORDS | INV-4 | IDENTITY | DIRECT | ADR-0136 (Lifecycle) | Single canonical identity | IR-1 identity invariant; evaluated node-level over the register-marked identity field
FC-SNAPSHOT-MANIFEST | INV-1 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0136 | Snapshot ≠ authoritative state | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FC-SNAPSHOT-MANIFEST | INV-2 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0137 | Snapshot acts are operational | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FC-SNAPSHOT-MANIFEST | INV-3 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0137 | Archived content is referenced, never inlined (ADR-0137 D-3; D-5 archive-reference eligibility). | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FC-SNAPSHOT-MANIFEST | INV-4 | IDENTITY | DIRECT | ADR-0137 (Preservation and Recovery) | Single canonical identity | IR-1 identity invariant; evaluated node-level over the register-marked identity field
FC-SNAPSHOT-LAYER-RECORDS | INV-1 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0137 | Captured as recorded, never re-derived | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FC-SNAPSHOT-LAYER-RECORDS | INV-2 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0122 | Engram layer Tier 2 material is captured where present and is not guaranteed identical on regeneration | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FC-SNAPSHOT-LAYER-RECORDS | INV-3 | IDENTITY | DIRECT | ADR-0137 (Preservation and Recovery) | Single canonical identity | IR-1 identity invariant; evaluated node-level over the register-marked identity field
FC-VERIFICATION-GATE-RECORDS | INV-1 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0137 | Fail-closed eligibility | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FC-VERIFICATION-GATE-RECORDS | INV-2 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0137 | The gate never confers authority | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FC-VERIFICATION-GATE-RECORDS | INV-3 | IDENTITY | DIRECT | ADR-0137 (Preservation and Recovery) | Single canonical identity | IR-1 identity invariant; evaluated node-level over the register-marked identity field
FC-RECOVERY-OUTCOME-RECORDS | INV-1 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0136 | The ADR-0136 never-recomputes list binds the outcome verbatim | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FC-RECOVERY-OUTCOME-RECORDS | INV-2 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0137 | Recovery is not rehydration | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FC-RECOVERY-OUTCOME-RECORDS | INV-3 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0137 | No synthesis | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FC-RECOVERY-OUTCOME-RECORDS | INV-4 | IDENTITY | DIRECT | ADR-0137 (Preservation and Recovery) | Single canonical identity | IR-1 identity invariant; evaluated node-level over the register-marked identity field
FC-REHYDRATION-RECORDS | INV-1 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0137 | Rehydration re-adjudicates nothing | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FC-REHYDRATION-RECORDS | INV-2 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0137 | Rehydration ≠ recovery | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FC-REHYDRATION-RECORDS | INV-3 | IDENTITY | DIRECT | ADR-0137 (Preservation and Recovery) | Single canonical identity | IR-1 identity invariant; evaluated node-level over the register-marked identity field
FC-DRIFT-OBSERVATION-RECORDS | INV-1 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0137 | Drift is detected and recorded, never auto-corrected | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FC-DRIFT-OBSERVATION-RECORDS | INV-2 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0137 | Drift never changes the Engram's acceptance state, Fact Status, knowledge, visibility classifications or trust/alignment records (ADR-0137 D-9 drift never-list; AB-01, AB-02, AB-03). | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FC-DRIFT-OBSERVATION-RECORDS | INV-3 | IDENTITY | DIRECT | ADR-0137 (Preservation and Recovery) | Single canonical identity | IR-1 identity invariant; evaluated node-level over the register-marked identity field
FC-RETENTION-ENFORCEMENT-RECORDS | INV-1 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0137 | Enforcement fails closed toward preservation | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FC-RETENTION-ENFORCEMENT-RECORDS | INV-2 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0124 | Enforcement never decides | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FC-RETENTION-ENFORCEMENT-RECORDS | INV-3 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0137 | Enforcement never changes doctrine | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FC-RETENTION-ENFORCEMENT-RECORDS | INV-4 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0137 | Dark records are never aged, pruned or expired by enforcement-side rules, and no enforcement schedule may dispose a dark record without the governance act behind it (ADR-0137 D-10 dark-tier operational handling). | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FC-RETENTION-ENFORCEMENT-RECORDS | INV-5 | IDENTITY | DIRECT | ADR-0137 (Preservation and Recovery) | Single canonical identity | IR-1 identity invariant; evaluated node-level over the register-marked identity field
FD-DISCOVERY-RESULT-RECORDS | INV-1 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0126 | Fail-closed | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FD-DISCOVERY-RESULT-RECORDS | INV-2 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0126 | Monotonic narrowing | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FD-DISCOVERY-RESULT-RECORDS | INV-3 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0126 | Scope never widens visibility | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FD-DISCOVERY-RESULT-RECORDS | INV-4 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0126 | Read-only reference discipline | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FD-DISCOVERY-RESULT-RECORDS | INV-5 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0126 | Provenance completeness and closure | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FD-DISCOVERY-RESULT-RECORDS | INV-6 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0126 | Canonical ordering | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FD-DISCOVERY-RESULT-RECORDS | INV-7 | IDENTITY | DIRECT | ADR-0126 (Discovery) | Single canonical identity | IR-1 identity invariant; evaluated node-level over the register-marked identity field
FD-DISCOVERY-CONTEXT-RECORDS | INV-1 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0127 | States and snapshots are immutable | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FD-DISCOVERY-CONTEXT-RECORDS | INV-2 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0127 | Weighting is a Context Property | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FD-DISCOVERY-CONTEXT-RECORDS | INV-3 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0127 | Pruning is governance-gated | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FD-DISCOVERY-CONTEXT-RECORDS | INV-4 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0127 | Fail-closed resumption | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FD-DISCOVERY-CONTEXT-RECORDS | INV-5 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0127 | A snapshot shares the journey, not the knowledge (ADR-0127 D-6). | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FD-DISCOVERY-CONTEXT-RECORDS | INV-6 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0127 | Activated-artefact references are references, never copies | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FD-DISCOVERY-CONTEXT-RECORDS | INV-7 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0127 | Additive-only composition | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FD-DISCOVERY-CONTEXT-RECORDS | INV-8 | IDENTITY | DIRECT | ADR-0127 (Context) | Single canonical identity | IR-1 identity invariant; evaluated node-level over the register-marked identity field
FD-RANKING-SELECTION-RECORDS | INV-1 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0128 | Ranking is never policy or authority | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FD-RANKING-SELECTION-RECORDS | INV-2 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0128 | Provenance-complete by construction | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FD-RANKING-SELECTION-RECORDS | INV-3 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0128 | Delivery-time visibility is fail-closed | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FD-RANKING-SELECTION-RECORDS | INV-4 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0128 | Stages never add, remove or re-filter candidates | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FD-RANKING-SELECTION-RECORDS | INV-5 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0128 | The composition modes and subscription states are closed | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FD-RANKING-SELECTION-RECORDS | INV-6 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0128 | Notification mechanics never alter Fact Status, acceptance, authority or visibility (ADR-0128 D-7). | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FD-RANKING-SELECTION-RECORDS | INV-7 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0128 | No tenth surface | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FD-RANKING-SELECTION-RECORDS | INV-8 | IDENTITY | DIRECT | ADR-0128 (Ranking and Selection) | Single canonical identity | IR-1 identity invariant; evaluated node-level over the register-marked identity field
FD-DISTRIBUTED-DISCOVERY-RECORDS | INV-1 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0129 | Partition identity is exactly the ratified tuple | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FD-DISTRIBUTED-DISCOVERY-RECORDS | INV-2 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0129 | One logical candidate set | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FD-DISTRIBUTED-DISCOVERY-RECORDS | INV-3 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0129 | Per-node enforcement is fail-closed | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FD-DISTRIBUTED-DISCOVERY-RECORDS | INV-4 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0129 | Ordering is placement-independent | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FD-DISTRIBUTED-DISCOVERY-RECORDS | INV-5 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0129 | Context is session-local | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FD-DISTRIBUTED-DISCOVERY-RECORDS | INV-6 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0129 | Subset completion and suspension are preferred over permanent failure | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FD-DISTRIBUTED-DISCOVERY-RECORDS | INV-7 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0129 | No identity or trust import | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FD-DISTRIBUTED-DISCOVERY-RECORDS | INV-8 | IDENTITY | DIRECT | ADR-0129 (Distributed Discovery) | Single canonical identity | IR-1 identity invariant; evaluated node-level over the register-marked identity field
FD-EXCHANGE-RECORDS | INV-1 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0130 | Boundary composition XB-1..XB-6 | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FD-EXCHANGE-RECORDS | INV-2 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0130 | Three independent participation gates | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FD-EXCHANGE-RECORDS | INV-3 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0130 | The provenance floor | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FD-EXCHANGE-RECORDS | INV-4 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0130 | Denial never retroactively mutates recorded results | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FD-EXCHANGE-RECORDS | INV-5 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0130 | Revocation ends future exchange without invalidating prior records | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FD-EXCHANGE-RECORDS | INV-6 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0130 | A response is complete per participant or absent | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FD-EXCHANGE-RECORDS | INV-7 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0130 | Retry invariants | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FD-EXCHANGE-RECORDS | INV-8 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0130 | Trust never crosses as authority | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FD-EXCHANGE-RECORDS | INV-9 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0130 | Snapshot visibility crossing is bounded | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FD-EXCHANGE-RECORDS | INV-10 | IDENTITY | DIRECT | ADR-0130 (Exchange) | Single canonical identity | IR-1 identity invariant; evaluated node-level over the register-marked identity field
FD-RE-EVALUATION-TRIGGER-AND-OUTCOME-RECORDS | INV-1 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0132 | Exactly one terminal outcome per reassessed unit | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FD-RE-EVALUATION-TRIGGER-AND-OUTCOME-RECORDS | INV-2 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0132 | Epistemic and process outcomes are distinct | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FD-RE-EVALUATION-TRIGGER-AND-OUTCOME-RECORDS | INV-3 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0132 | Passes are never outcomes | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FD-RE-EVALUATION-TRIGGER-AND-OUTCOME-RECORDS | INV-4 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0132 | No deletion outcome exists | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FD-RE-EVALUATION-TRIGGER-AND-OUTCOME-RECORDS | INV-5 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0132 | Fail-closed requester-relative visibility with no exemption and no new visibility class (ADR-0132 D-7). | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FD-RE-EVALUATION-TRIGGER-AND-OUTCOME-RECORDS | INV-6 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0132 | Outcomes carry no authority | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FD-RE-EVALUATION-TRIGGER-AND-OUTCOME-RECORDS | INV-7 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0132 | Re-evaluation is triggered by events, never by observation alone | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FD-RE-EVALUATION-TRIGGER-AND-OUTCOME-RECORDS | INV-8 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0119 | The closed sets are amendment-locked | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FD-RE-EVALUATION-TRIGGER-AND-OUTCOME-RECORDS | INV-9 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0132 | Recovery never bypasses review | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FD-RE-EVALUATION-TRIGGER-AND-OUTCOME-RECORDS | INV-10 | IDENTITY | DIRECT | ADR-0132 (Re-Evaluation) | Single canonical identity | IR-1 identity invariant; evaluated node-level over the register-marked identity field
FE-ANALYTICS-OBSERVATION-RECORDS | INV-1 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0131 | Fail-closed source anchoring | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FE-ANALYTICS-OBSERVATION-RECORDS | INV-2 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0131 | Recording never relaxes visibility | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FE-ANALYTICS-OBSERVATION-RECORDS | INV-3 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0131 | Never-record floor | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FE-ANALYTICS-OBSERVATION-RECORDS | INV-4 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0131 | Non-participation is a first-class outcome | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FE-ANALYTICS-OBSERVATION-RECORDS | INV-5 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0131 | Feedback prohibition | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FE-ANALYTICS-OBSERVATION-RECORDS | INV-6 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0131 | Governed-artefact posture | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FE-ANALYTICS-OBSERVATION-RECORDS | INV-7 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0131 | Observation never mutates observed state | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FE-ANALYTICS-OBSERVATION-RECORDS | INV-8 | IDENTITY | DIRECT | ADR-0131 (Analytics) | Single canonical identity | IR-1 identity invariant; evaluated node-level over the register-marked identity field
FE-AGGREGATE-OBSERVATION-RECORDS | INV-1 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0131 | Composite attribution (V-A) | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FE-AGGREGATE-OBSERVATION-RECORDS | INV-2 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0131 | Composite completeness (V-B) | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FE-AGGREGATE-OBSERVATION-RECORDS | INV-3 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0131 | Re-identification prohibited (V-C) | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FE-AGGREGATE-OBSERVATION-RECORDS | INV-4 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0131 | Composite discipline spans the ratified invariant sets | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FE-AGGREGATE-OBSERVATION-RECORDS | INV-5 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0131 | Prohibited products | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FE-AGGREGATE-OBSERVATION-RECORDS | INV-6 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0131 | Never a collection | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FE-AGGREGATE-OBSERVATION-RECORDS | INV-7 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0131 | Fail-closed, lossy by design | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FE-AGGREGATE-OBSERVATION-RECORDS | INV-8 | IDENTITY | DIRECT | ADR-0131 (Analytics) | Single canonical identity | IR-1 identity invariant; evaluated node-level over the register-marked identity field
FE-HEALTH-RECORDS | INV-1 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0138 | Fail-closed source anchoring | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FE-HEALTH-RECORDS | INV-2 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0138 | No inference from silence | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FE-HEALTH-RECORDS | INV-3 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0138 | Reproducible binding (R-2) | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FE-HEALTH-RECORDS | INV-4 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0138 | Derived never authoritative | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FE-HEALTH-RECORDS | INV-5 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0138 | MUST-NEVER-influence floor | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FE-HEALTH-RECORDS | INV-6 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0138 | Drift-consumption prohibitions | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FE-HEALTH-RECORDS | INV-7 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0138 | No health-status vocabulary | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FE-HEALTH-RECORDS | INV-8 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0131 | Aggregate discipline consumed | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FE-HEALTH-RECORDS | INV-9 | IDENTITY | DIRECT | ADR-0138 (Health and Operations) | Single canonical identity | IR-1 identity invariant; evaluated node-level over the register-marked identity field
FF-EVOLUTION-STATE | INV-1 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0140 D-6 enhancement (ECOS-F ACA-09 D-3 grant) | Support-only posture | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FF-EVOLUTION-STATE | INV-2 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0140 D-6 enhancement (ECOS-F ACA-09 D-3 grant) | Observation-derived | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FF-EVOLUTION-STATE | INV-3 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0140 D-6 enhancement (ECOS-F ACA-09 D-3 grant) | Mutable, derived and reconstructable posture | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FF-EVOLUTION-STATE | INV-4 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0140 D-6 enhancement (ECOS-F ACA-09 D-3 grant) | Non-evolvable boundary | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FF-EVOLUTION-STATE | INV-5 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0140 D-6 enhancement (ECOS-F ACA-09 D-3 grant) | Recognition is not decision | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FF-EVOLUTION-STATE | INV-6 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0140 D-6 enhancement (ECOS-F ACA-09 D-3 grant) | Mesh-artefact posture | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FF-EVOLUTION-STATE | INV-7 | IDENTITY | DIRECT | ADR-0140 D-6 enhancement (ECOS-F ACA-09 D-3 grant) | Single canonical identity | IR-1 identity invariant; evaluated node-level over the register-marked identity field
FF-EVOLUTION-EVIDENCE | INV-1 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0140 D-6 enhancement (ECOS-F ACA-09 D-3 grant) | Explainability purpose | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FF-EVOLUTION-EVIDENCE | INV-2 | REFERENCES-NEVER-EMBED | DIRECT | ADR-0140 | References never embeddings | IR-3 lineage; declared reference fields must carry RecordReference mappings only
FF-EVOLUTION-EVIDENCE | INV-3 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0140 D-6 enhancement (ECOS-F ACA-09 D-3 grant) | Record posture | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FF-EVOLUTION-EVIDENCE | INV-4 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0140 D-6 enhancement (ECOS-F ACA-09 D-3 grant) | Recorded, never ambient | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FF-EVOLUTION-EVIDENCE | INV-5 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0140 D-6 enhancement (ECOS-F ACA-09 D-3 grant) | Mesh-artefact posture | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FF-EVOLUTION-EVIDENCE | INV-6 | IDENTITY | DIRECT | ADR-0140 D-6 enhancement (ECOS-F ACA-09 D-3 grant) | Single canonical identity | IR-1 identity invariant; evaluated node-level over the register-marked identity field
FF-EVOLUTION-CANDIDATE | INV-1 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0140 D-6 enhancement (ECOS-F ACA-09 D-3 grant) | Candidate-driven principle | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FF-EVOLUTION-CANDIDATE | INV-2 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0140 D-6 enhancement (ECOS-F ACA-09 D-3 grant) | Recommendation, not decision | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FF-EVOLUTION-CANDIDATE | INV-3 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0140 D-6 enhancement (ECOS-F ACA-09 D-3 grant) | Governable posture | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FF-EVOLUTION-CANDIDATE | INV-4 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0140 D-6 enhancement (ECOS-F ACA-09 D-3 grant) | Candidate independence | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FF-EVOLUTION-CANDIDATE | INV-5 | REFERENCES-NEVER-EMBED | DIRECT | ADR-0140 | References never embeddings | IR-3 lineage; declared reference fields must carry RecordReference mappings only
FF-EVOLUTION-CANDIDATE | INV-6 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0140 D-6 enhancement (ECOS-F ACA-09 D-3 grant) | Non-evolvable boundary | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FF-EVOLUTION-CANDIDATE | INV-7 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0140 D-6 enhancement (ECOS-F ACA-09 D-3 grant) | Mesh-artefact posture | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FF-EVOLUTION-CANDIDATE | INV-8 | IDENTITY | DIRECT | ADR-0140 D-6 enhancement (ECOS-F ACA-09 D-3 grant) | Single canonical identity | IR-1 identity invariant; evaluated node-level over the register-marked identity field
FF-MATURITY-EVIDENCE | INV-1 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0140 D-6 enhancement (ECOS-F ACA-09 D-4 grant) | Evidence-derived assessment | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FF-MATURITY-EVIDENCE | INV-2 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0140 D-6 enhancement (ECOS-F ACA-09 D-4 grant) | Immutable record posture | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FF-MATURITY-EVIDENCE | INV-3 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0140 D-6 enhancement (ECOS-F ACA-09 D-4 grant) | Understanding subject posture | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FF-MATURITY-EVIDENCE | INV-4 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0140 D-6 enhancement (ECOS-F ACA-09 D-4 grant) | No direct governance mutation | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FF-MATURITY-EVIDENCE | INV-5 | MINIMUM-REFERENCE-SURFACES | DIRECT | ADR-0140 D-6 enhancement (ECOS-F ACA-09 D-4 grant) | Minimum surfaces | minimum reference surfaces; exact-match binding over declared fields, prose names without declared fields withheld (combination semantics)
FF-MATURITY-EVIDENCE | INV-6 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0140 D-6 enhancement (ECOS-F ACA-09 D-4 grant) | Reviewability chain | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FF-MATURITY-EVIDENCE | INV-7 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0140 D-6 enhancement (ECOS-F ACA-09 D-4 grant) | Mesh-artefact posture | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FF-MATURITY-EVIDENCE | INV-8 | IDENTITY | DIRECT | ADR-0140 D-6 enhancement (ECOS-F ACA-09 D-4 grant) | Single canonical identity | IR-1 identity invariant; evaluated node-level over the register-marked identity field
FF-MATURITY-CANDIDATE | INV-1 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0140 D-6 enhancement (ECOS-F ACA-09 D-4 grant) | Candidate before application | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FF-MATURITY-CANDIDATE | INV-2 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0140 D-6 enhancement (ECOS-F ACA-09 D-4 grant) | Candidate, not decision | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FF-MATURITY-CANDIDATE | INV-3 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0140 D-6 enhancement (ECOS-F ACA-09 D-4 grant) | Evaluation posture | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FF-MATURITY-CANDIDATE | INV-4 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0140 D-6 enhancement (ECOS-F ACA-09 D-4 grant) | No direct governance mutation | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FF-MATURITY-CANDIDATE | INV-5 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0140 D-6 enhancement (ECOS-F ACA-09 D-4 grant) | Evidence-backed | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FF-MATURITY-CANDIDATE | INV-6 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0140 D-6 enhancement (ECOS-F ACA-09 D-4 grant) | Reviewability chain | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FF-MATURITY-CANDIDATE | INV-7 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0140 D-6 enhancement (ECOS-F ACA-09 D-4 grant) | Mesh-artefact posture | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FF-MATURITY-CANDIDATE | INV-8 | IDENTITY | DIRECT | ADR-0140 D-6 enhancement (ECOS-F ACA-09 D-4 grant) | Single canonical identity | IR-1 identity invariant; evaluated node-level over the register-marked identity field
FF-DISSONANCE-EVIDENCE | INV-1 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0140 D-6 enhancement (ECOS-F ACA-09 D-5 grant) | Conflict-derived assessment | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FF-DISSONANCE-EVIDENCE | INV-2 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0140 D-6 enhancement (ECOS-F ACA-09 D-5 grant) | Immutable record posture | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FF-DISSONANCE-EVIDENCE | INV-3 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0140 D-6 enhancement (ECOS-F ACA-09 D-5 grant) | Understanding subject posture | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FF-DISSONANCE-EVIDENCE | INV-4 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0140 D-6 enhancement (ECOS-F ACA-09 D-5 grant) | No direct governance mutation | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FF-DISSONANCE-EVIDENCE | INV-5 | MINIMUM-REFERENCE-SURFACES | DIRECT | ADR-0140 D-6 enhancement (ECOS-F ACA-09 D-5 grant) | Minimum surfaces | minimum reference surfaces; exact-match binding over declared fields, prose names without declared fields withheld (combination semantics)
FF-DISSONANCE-EVIDENCE | INV-6 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0140 D-6 enhancement (ECOS-F ACA-09 D-5 grant) | Independence from maturity | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FF-DISSONANCE-EVIDENCE | INV-7 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0140 D-6 enhancement (ECOS-F ACA-09 D-5 grant) | Reviewability chain | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FF-DISSONANCE-EVIDENCE | INV-8 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0140 D-6 enhancement (ECOS-F ACA-09 D-5 grant) | Mesh-artefact posture | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FF-DISSONANCE-EVIDENCE | INV-9 | IDENTITY | DIRECT | ADR-0140 D-6 enhancement (ECOS-F ACA-09 D-5 grant) | Single canonical identity | IR-1 identity invariant; evaluated node-level over the register-marked identity field
FF-DISSONANCE-CANDIDATE | INV-1 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0140 D-6 enhancement (ECOS-F ACA-09 D-5 grant) | Candidate before application | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FF-DISSONANCE-CANDIDATE | INV-2 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0140 D-6 enhancement (ECOS-F ACA-09 D-5 grant) | Candidate, not decision | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FF-DISSONANCE-CANDIDATE | INV-3 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0140 D-6 enhancement (ECOS-F ACA-09 D-5 grant) | Independence from maturity | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FF-DISSONANCE-CANDIDATE | INV-4 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0140 D-6 enhancement (ECOS-F ACA-09 D-5 grant) | No direct governance mutation | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FF-DISSONANCE-CANDIDATE | INV-5 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0140 D-6 enhancement (ECOS-F ACA-09 D-5 grant) | Evidence-backed | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FF-DISSONANCE-CANDIDATE | INV-6 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0140 D-6 enhancement (ECOS-F ACA-09 D-5 grant) | Reviewability chain | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FF-DISSONANCE-CANDIDATE | INV-7 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0140 D-6 enhancement (ECOS-F ACA-09 D-5 grant) | Mesh-artefact posture | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FF-DISSONANCE-CANDIDATE | INV-8 | IDENTITY | DIRECT | ADR-0140 D-6 enhancement (ECOS-F ACA-09 D-5 grant) | Single canonical identity | IR-1 identity invariant; evaluated node-level over the register-marked identity field
FABRIC-FF-B | INV-1 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0142 | Whole-MCD granularity | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FABRIC-FF-B | INV-2 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0142 | Never silently empty | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FABRIC-FF-B | INV-3 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0142 | State changes are recorded acts | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FABRIC-FF-B | INV-4 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0142 | Fabric participation record, not a governance record | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FABRIC-FF-B | INV-5 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0143 | Lifecycle mechanics are FF-C's | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FABRIC-FF-B | INV-6 | IDENTITY | DIRECT | ADR-0142 (Capability Advertisement) | Single canonical identity | IR-1 identity invariant; evaluated node-level over the register-marked identity field
FABRIC-FF-C | INV-1 | CORPUS-COMPOSITE-UNIQUENESS | DIRECT | ADR-0143 | One record per (Fabric Id, Node Id) | corpus-level composite uniqueness; evaluated against the supplied CorpusView
FABRIC-FF-C | INV-2 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0143 | Membership is not capability advertisement | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FABRIC-FF-C | INV-3 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0143 | Silence is not retirement | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FABRIC-FF-C | INV-4 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0143 | Standing persists across planned absence | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FABRIC-FF-C | INV-5 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0143 | State changes are recorded acts | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FABRIC-FF-C | INV-6 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0143 | Membership is not trust, visibility, placement or authority | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FABRIC-FF-C | INV-7 | DOCTRINE-BOUND | DOCTRINE-BOUND | ADR-0143 | The lease is not contract grade | doctrine-bound: acknowledged, not evaluated at ECOS-F:5:1 (behaviour surface or governance authority)
FABRIC-FF-C | INV-8 | IDENTITY | DIRECT | ADR-0143 (Membership) | Single canonical identity | IR-1 identity invariant; evaluated node-level over the register-marked identity field
#
# stats: classes=43 implemented=42 determined=1 invariants=259
# direct kinds: identity=36 references-never-embed=7 epistemic-key=4 minimum-refs=2 corpus-unique=1 (total 50)
# doctrine-bound=209 routed-field-obligations=2
```

## 4. Disposition

**Invariant Execution Matrix — PRODUCED.** Deterministic, complete over
the classified corpus, honest in its coverage claims (50 direct
evaluated; 209 doctrine-bound acknowledged with destinations; 2 routed
surfaces executed). Reproduction command: `go run ./cmd/semantic-matrix`.
