# ECOS-F:7:1
# D-2 Assessment Pipeline Report (S-2, S-4)

## Status

Deliverable of ECOS-F:7:1 B-11 Assessment Runtime. Documents the executed
assessment pipeline from input record through assessment evaluation to
proposal output (S-2) and the runtime lifecycle position of assessment
artefacts within the chartered determination lifecycle (S-4 mapping; no
persistence — E-1/E-2).

## Pipeline (stages 0–8, `Executor.Execute`)

```text
Stage 0  Parse + validate (request.go)
         Closed root envelope (`request`), closed key sets, node-faithful
         duplicate-key detection, closed assessment enum
         {evolution, maturity, dissonance}, unsafe-component screening on
         id and identifier, register-derived subject-class gate.
         Malformed input → ET-1 on channel "assessment-request"; the
         request never partially executes and nothing is persisted.

Stage 1  Subject retrieval (read-only)
         Absent subject (ET-2) → content-free denial outcome
         "subject-not-realised" (ADR-0126 posture); the request echo is
         request-supplied identity, never record content. Other retrieval
         degradations fail the execution closed.

Stage 2  Layer-1 revalidation (gen.ValidateLatticeDocument)
         Admission policy is never weakened: a stored subject or basis
         record that fails revalidation fails the execution closed.

Stage 3  Basis enumeration + realised view build (read-only)
         Per basis class (canonical order): enumerate → retrieve →
         revalidate → decode envelope → add to semantic.CorpusView →
         tally (enumerated / subject-matched). Store enumeration order is
         the singular canonical order; matched basis records keep it.

Stage 4  Visibility consumption at access (B-7, ADR-0133 D-3)
         Where the subject class carries a ratified ACCESS handler
         (FA-ASSERTION, FA-COLLECTION), visibility is evaluated at access
         through the behaviour runtime; a refused evaluation denies the
         assessment uniformly and content-free ("visibility-denied",
         ADR-0133 D-9). Subject classes without a ratified access surface
         (FA-RELATIONSHIP, FA-ENGRAM) have a governance-configured access
         posture: recorded as unevaluated (gated=false), never resolved
         runtime-side, never a denial, never an approval.

Stage 5  Layer-2 semantic evaluation of the subject (observational)
         Violation and observation counts only — counts, never content;
         the engine never excludes records and never applies consequences.

Stage 6  Trust consumption at use (B-6, ADR-0134 D-4)
         Postures enumerated read-only, matched by Subject identity,
         evaluated per execution through Action{Kind:"ASSESS"}; positive
         resolution detected solely by the TRUST-USE-DECISION proposal;
         divergent matching postures resolve None + ambiguous (fail-closed
         ambiguity). Mirrors the certified query posture (ECOS-F:6:3).

Stage 7  Assessment surface execution (assess.go)
         Presence-based over the matched basis; zero matched signals →
         zero proposals (lawful). Proposals carry complete provenance.

Stage 8  Deterministic outcome emission (outcome.go)
         Node-built YAML, fixed field order, two-space indent, no
         timestamps. assessment_digest = SHA-256 over the
         `type|subject|detail` proposal lines in order.
```

## Determination Lifecycle Position (S-4)

Within the chartered seven-stage determination lifecycle (ECOS-F:7:0 D-4:
Observe → Assess → Propose → Authority Determines → Record → Re-Evaluate),
ECOS-F:7:1 realises the **Assess** and **Propose** stages only:

```text
Assess   — the B-11 runtime consumes trust at use and visibility at
           access, evaluates the observable basis and produces the
           assessment reasoning path.
Propose  — governance-bound proposals (governance: true) carrying inputs,
           verbatim basis and detail provenance.
```

The remaining stages (Authority Determines; Record; Re-Evaluate) are
NOT realised by this work unit: determination persistence is E-1/E-2,
status evolution is excluded (E-3/E-4), and no authority is granted
(E-5/E-6). Nothing in the pipeline mutates record status or persists any
artefact.

## Read-Only Execution Posture

Assessment persists nothing: every stage is read-only over the store.
Evidence (D-7, T-5/T-11): identical requests render byte-identical
outcomes on re-execution, and a full-register enumeration sweep (every
ratified class ID, before vs after execution) shows the store population
unchanged.
