# ECOS-F:7:1
# D-4 Trust Consumption Report (S-5)

## Status

Deliverable of ECOS-F:7:1 B-11 Assessment Runtime, commissioned under the
approved ECOS-F:7 charter (IS-1; M-5 active; CP-4 active target). This
report covers charter scope S-5 (Trust Consumption of the SI-1 trust
posture). E-1..E-10 held throughout; Register Revision 11 unchanged; DI-4
not triggered (no `internal/store` change was made).

## Doctrine

Trust is evaluated **at use** and **never cached** — the ECOS-F:7 charter
doctrine D-3, the inherited SI-1 trust posture, and ADR-0134 D-4
(`TR-EVAL-AT-USE`). The assessment runtime adopts the query-certified
consumption posture ratified in ECOS-F:6:3 without widening it.

## Consumption Model

Trust resolution executes inside every assessment execution, per
execution, through four stages:

1. **Enumerate** — the trust-posture estate (`FB-TRUST-POSTURE-RECORD`)
   is enumerated read-only in the store's canonical order and each
   posture document is revalidated at layer 1 before consumption.
2. **Match** — a posture matches the assessment subject when the
   posture's Subject scalar equals the subject identifier (query
   precedent). Unmatched postures are never evaluated.
3. **Evaluate at use** — one B-6 behaviour evaluation executes per
   matched posture, via `Action{Kind: "ASSESS"}` through the behaviour
   runtime, at the moment of use. Nothing is memoised: the executor
   holds no trust state between executions, and the evaluation reads the
   corpus state as it stands at execution time.
4. **Resolve** — positive resolution of a posture's declared level is
   evidenced **only** by the `TRUST-USE-DECISION` proposal emitted by the
   evaluation (Active status, taxonomy level, lineage Full). Postures
   whose evaluation does not reach positive resolution — suspended,
   terminated, partial lineage, unrecorded lineage, None level — complete
   their evaluation without failing closed and resolve `None` (query
   precedent, ECOS-F:6:3). Divergence between matching postures resolves
   `None` with `ambiguous: true`: ambiguity never resolves to a positive
   (fail-closed, INV-2 posture). `None` is a lawful completed evaluation,
   never a failure.

## Outcome Trust Block

Every completed outcome records what was consumed:

```text
discipline    TR-EVAL-AT-USE (ADR-0134 D-4)
consumed      true — the trust estate was consumed at use on every
              successful execution, including executions where the
              matched posture count is zero (an empty estate is still
              consumed, evaluated at use, and lawfully resolves None)
matched       count of postures matching the subject identity
evaluations   B-6 evaluations executed at use — equal to matched
resolved      the resolved trust level (None unless a matched posture
              positively resolved)
ambiguous     true only under posture divergence
```

Denial outcomes (subject not realised; visibility denied) record the
denial posture content-free: trust `consumed: false`, `resolved: None` —
no trust was consumed because the assessment did not reach the trust
stage (ADR-0126; ADR-0133 D-9).

The outcome also tallies the governance proposals the behaviour
evaluations consumed this execution (`governance_proposals`) — the B-7
access evaluation and the B-6 trust evaluations, each an Engines-Propose
event whose proposals are governance-bound (D-4 doctrine evidence; D-5
report).

## Never-Cached Evidence (T-7)

`TestTrustNoCacheTriPhase` executes three assessments through **the same
executor instance** against three stores whose trust estates differ in
sequence — no posture (resolves `None`), a Strong posture (resolves
`Strong`), and again no posture (resolves `None`). The resolved level
tracks the **current** store state at every execution; a cached trust
resolution would have leaked the `Strong` resolution into the third
phase. This proves per-execution, at-use consumption with no executor,
outcome or runtime caching.

Divergent-trust evidence (T-8): `TestTrustDivergenceAmbiguous` matches
two postures against one subject; both evaluate, the outcome records
`matched: 2`, `evaluations: 2`, resolution `None` and `ambiguous: true`.

Consumption evidence (T-6): `TestTrustConsumptionResolvedNone` asserts
the positive consumption path with zero matching postures — `consumed:
true`, `matched: 0`, `resolved: None`, `ambiguous: false`.

## Exclusions Held

Trust is consumed read-only: no posture record is created, mutated or
persisted (E-1..E-7 held); the trust block is outcome evidence only;
Register Revision 11 unchanged (E-10). The posture resolution semantics
are those ratified at ECOS-F:6:3 — no new trust authority, threshold or
grant path was created.
