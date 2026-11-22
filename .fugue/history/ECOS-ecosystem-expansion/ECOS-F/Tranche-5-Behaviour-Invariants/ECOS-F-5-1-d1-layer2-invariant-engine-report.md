# ECOS-F:5:1 — D-1 Layer-2 Invariant Engine Report

## Status

Submitted for Authority Acceptance Review (Commission S-1, S-2; AC-1,
AC-2). Implementation deliverable. All claims are grounded in the
executed implementation in the realised-model repository `lattice`
(uncommitted working tree; no commit made) and in the verification
battery recorded in D-6.

## 1. Realised Architecture

The engine is implemented as a new package
`lattice:internal/semantic` (1,686 lines across six files) plus two
command-line surfaces (`cmd/semantic-matrix`, `cmd/behaviourgen`) and
a mechanical corpus generator (`internal/behaviourgen`, D-5). No
existing layer-1 file was created or modified.

```text
internal/semantic/outcome.go    Outcome taxonomy and evaluation envelope
internal/semantic/corpus.go     Register-corpus load and classification
internal/semantic/classify.go   Invariant-kind classification (InvKind)
internal/semantic/view.go       CorpusView / ViewDocument (corpus-level
                                evaluation substrate)
internal/semantic/engine.go     The evaluation engine (B-1)
cmd/semantic-matrix             Deterministic classification matrix
                                (source of D-2)
cmd/behaviourgen                Behavioural-corpus generation/verify
```

### 1.1 Outcome taxonomy (closed)

```text
OutcomeKind    PASS | VIOLATION | NOT-EVALUABLE | FAIL-CLOSED |
               OBSERVATION
Disposition    DIRECT | ROUTED-OBLIGATION | CORPUS | DOCTRINE-BOUND |
               OBSERVATION | ENGINE-GATE
```

Every outcome records: the surface (class, field or invariant id, or
engine-gate identity), the kind, the disposition (why the engine held
the authority it exercised), and a deterministic evidence note. The
taxonomy is closed: no outcome kind outside the set above can be
emitted, and no governance outcome kind exists (AC-19).

### 1.2 Evaluation pipeline (deterministic order)

`Engine.Evaluate(doc []byte, view *CorpusView)` proceeds:

```text
1  Engine gates (fail-closed envelope)
     malformed YAML            -> FAIL-CLOSED (ENGINE-GATE)
     layer-1 conformance check -> FAIL-CLOSED (ENGINE-GATE) unless
                                  gen.ValidateLatticeDocument accepts
     unknown class             -> FAIL-CLOSED (ENGINE-GATE)
   A gate refusal terminates the evaluation with a single fail-closed
   outcome. Gate refusals are recorded, never corrected: layer-1
   admission policy is presupposed and never altered.

2  Routed field surfaces (register field order)
     TemporalInstant bare-shape enforcement (ISO-8601 instant with
     explicit offset; RFC3339 grammar)
     OBS-4:3-C / OBS-4:4-C reconciled closed-enum-sequence membership

3  Per-invariant direct evaluators (register invariant order)
     IDENTITY                     (36 instances)
     REFERENCES-NEVER-EMBED       (7)
     EPISTEMIC-KEY-PROHIBITION    (4)
     MINIMUM-REFERENCE-SURFACES   (2)
     CORPUS-COMPOSITE-UNIQUENESS  (1, view-scoped)

4  Ghost-identifier observations (register field order; view only)
     typed-reference fields (RecordReference / RecordReferenceSet)
     unresolved against a supplied CorpusView -> OBSERVATION outcome
```

Identical inputs produce identical evaluations (T-5; evidenced by
`TestEvidenceDeterminism`).

### 1.3 Authority posture (embedded, binding)

The engine header records the binding posture, carried from ADR-0140
D-5 and the G-7 Layer-2 Validation Posture Amendment:

- the engine evaluates meaning over realised, contract-conformant
  records; it presupposes layer-1 conformance and fails closed when
  conformance cannot be established;
- every outcome is a proposal or observation. The engine grants no
  governance outcome, changes no status, confers no trust or
  visibility, and never alters register truth;
- layer-1 admission policy is never altered: gate refusals are
  recorded, not corrected.

Engines Propose / Governance Decides and Schema ≠ Governance are
therefore structural properties of the code, not commentary.

## 2. Corpus Classification (S-2)

`corpus.go` loads the Register Revision 11 corpus and classifies every
invariant by kind (`classify.go`). Classification operates on the
loaded rule strings (folded `>-` register blocks resolved), producing
the D-2 matrix:

```text
43 classes (42 implemented + 1 determined) · 259 invariants
direct kinds:   identity=36  references-never-embed=7  epistemic-key=4
                minimum-refs=2  corpus-unique=1          (total 50)
doctrine-bound: 209  (acknowledged, not evaluated at 5:1)
routed field obligations: 2 (evaluated as surfaces, outside the
                            invariant count)
```

The classification is deterministic and reproducible via
`cmd/semantic-matrix` (D-2 is a verbatim capture).

## 3. Identity Resolution — Register-Authority Discipline Extension (disclosure)

The ECOS-F:5:0 assumption that each implemented class carries exactly
one `IR-1 identity field` marker proved incomplete: the register
carries 37 such markers for 42 implemented classes. Resolution is
therefore tiered, each tier exhausting the register's own authority
markers before falling back:

```text
T1  register IR-1 identity-field marker        -> 37 classes
T2  field named Id (derived-class convention)  ->  4 classes
T3  sole exactly-one Identifier field          ->  1 class
       (FA-RELATIONSHIP-AGGREGATE: Aggregate Identity)
                                                = 42/42 implemented
```

No identity target was guessed: every tier binds to a register-stated
property (marker, declared field name, or declared multiplicity), and
the extension is disclosed here for Authority review as an
identity-resolution discipline extension consistent with register
authority. No register content was changed (AC-15).

## 4. Identity Evaluated Node-Level (genuine layer-2 detection)

Duplicate YAML identity keys (e.g. two `Id:` keys in one document)
were empirically verified to pass the layer-1 validator
(`gen.ValidateLatticeDocument` accepts them — test-evidenced, not
assumed). The engine evaluates identity node-level and detects the
duplicate as a semantic VIOLATION. This is genuine layer-2 detection
of a case layer-1 does not reject; layer-1 was deliberately not fixed
(E-8/C-8 posture: gate refusals recorded, surfaces never corrected in
this unit).

## 5. Doctrine-Bound Acknowledgment Posture

209 doctrine-bound invariants are acknowledged per-record with
disposition DOCTRINE-BOUND, evidence note stating acknowledgement
without evaluation at ECOS-F:5:1, and preservation of their owning-ADR
lineage. They are never silently skipped: each appears in the D-2
matrix and in per-record evaluation summaries as an acknowledged
surface whose evaluation belongs to a behaviour surface (5:2/5:3) or
to governance authority. This prevents silent inheritance while
respecting the commission's B-1 scope.

## 6. Boundary Verification

| Boundary | Verification |
|---|---|
| Register Revision 11 unchanged | byte-identical; `registergen -verify` empty diff (D-6) |
| Layer-1 unchanged | no layer-1 file created or modified; validator output byte-stable; corpus gate PASS |
| ADR-0140 boundaries preserved | §1.3 posture embedded; no governance outcome kind exists |
| G-7 posture preserved | L1 conformance presupposed, never re-judged; L2 evaluates meaning only |
| No governance authority created | outcome kinds carry no status, trust, visibility or authority semantics |
| CP-1 floor held | full certification battery PASS at the behaviour advance (D-6) |

## 7. Disposition

**Layer-2 Invariant Engine — IMPLEMENTED.** Evaluation is operational
over the realised corpus (50 direct-kind invariants evaluated per
record; 209 doctrine-bound acknowledged; 2 routed surfaces executed);
evidence outputs are deterministic and traceable. Submitted for
Authority Acceptance Review with D-2..D-8.
