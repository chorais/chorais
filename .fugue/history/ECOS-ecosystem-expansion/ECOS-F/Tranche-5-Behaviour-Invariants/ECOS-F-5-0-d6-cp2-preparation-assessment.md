# ECOS-F:5:0 — D-6 CP-2 Preparation Assessment

## Status

Submitted for Authority Acceptance Review (Commission S-6; AC-14,
AC-16).

Preparation, not execution. CP-2 is executed once, at ECOS-F:5:5, over
the complete behaviour population, non-sampled and unabbreviated
(charter X-1/X-2). This assessment identifies every future obligation
CP-2 will impose, and positions each against the work units that must
produce its evidence.

## 1. Evidence Obligations (per CP-2 component)

| CP-2 component | Future evidence obligation | Producing work unit | Preparation position |
|---|---|---|---|
| C-1 Behaviour realisation completeness | complete per-family behaviour inventory reconciling to charter scope and owning ADRs; no partially realised behaviour | 5:1 (engine + routed items + B-12), 5:2 (B-2..B-5), 5:3 (B-6/B-7/X-12); reconciled at 5:5 | D-1 inventory is the C-1 baseline; 9/9 entries pre-positioned; X-12 inclusion already folded in per the disposition act |
| C-2 Semantic evaluation correctness | per-family evaluation evidence agreeing with ratified semantic models; dark/negative suites (rejection + fail-closed) PASS | 5:1..5:3 suites; consolidated 5:5 | Doctrine boundaries fixed in D-2 EB-3; fail-closed semantics owned by ADR-0134/0133/0117 doctrines |
| C-3 Behavioural corpus expansion | fixture inventory reconciliation; index verification; no orphans | 5:4 (expansion); machinery live from 5:1 evidence onward | D-5 strategy fixes representation/generation/indexing before any fixture exists |
| C-4 Layer-boundary integrity | layer-1 byte-stability (empty-diff regeneration); boundary verification against the G-7 amendment act | standing from 5:1; verified 5:5 | D-2 §6 compatibility table is the verification checklist; layer-1 untouched posture verified this unit (no lattice writes) |
| C-5 Structural-gate stability | full CP-1 battery re-executed and held PASS over the realised model | every behaviour advance (O-5); consolidated 5:5 | CP-1 gate set (build, vet, test, register linkage, index, regeneration, error taxonomy, path, drift, certification) unchanged and in place in lattice cmd/certify |
| C-6 Persistence, provider, restart stability | pairwise provider equivalence; SD-1 restart (positive + negative) per provider; three-way restart equivalence — over behaviour surfaces | 5:1..5:3 provider-scoped populations; consolidated 5:5 | Certified providers (fs/sqlite/postgres) and restartcheck machinery inherited intact; D-5 §6 CE-3 defines populations |
| C-7 Runtime-governance evidence | per-behaviour governance-boundary evidence; B-12 non-mutation invariant evidence | 5:2 (ladder propose-only), 5:3 (trust/visibility boundaries), 5:1 (B-12 adoption) | D-2 §2/§3 define propose-vs-decide and non-mutation as binding framework rules |
| C-8 Closing repository truth | complete non-sampled closing truth inspection; documentation never counted as implementation; shadow-implementation search clean | 5:5 | ECOS-F:4:6 closing-inspection method is the precedent and will be re-applied over behaviour surfaces |

## 2. Fixture Obligations

```text
FO-1  Per behaviour: positive evaluation population; negative
      evaluation population; fail-closed population where the
      owning doctrine demands it (B-6 trust, B-7 visibility);
      boundary populations for ladder/lifecycle/collection/
      relationship transitions (5:2) and X-12 consumption (5:3).
FO-2  Routed-obligation populations: Sequence-of-ClosedEnumValue
      element membership (OBS-4:3-C/4:4-C) and TemporalInstant
      (M3-3) — engine-evaluated, layer-1 outputs untouched.
FO-3  Provider-scoped restart populations per provider (CP-2 C-6;
      P-CON-05).
FO-4  Index integrity at every expansion (0 orphans; CP-2 C-3).
```

## 3. Conformance Obligations

```text
CO-1  Per-family behavioural suites PASS (M3-4) at 5:1..5:3
      acceptance evidence.
CO-2  CP-1 floor held at every behaviour advance (X-3): any
      regression of a CP-1 element fails CP-2.
CO-3  Provider equivalence across all provider pairs over behaviour
      surfaces (AC-21); evaluation outcomes provider-invariant
      where ratified.
CO-4  SD-1 restart validation PASS per provider, positive and
      negative populations (AC-22), on every store-semantics
      change (P-CON-05).
```

## 4. Restart Obligations

```text
RS-1  SD-1 re-executes per provider at expanded corpus (charter
      Programme Alignment P-CON-05 row) — mandated by any
      store-semantics change and consolidated at CP-2 C-6.
RS-2  Three-way restart equivalence (fs/sqlite/postgres) over
      behaviour surfaces, following the ECOS-F:4:6 regime (42/42
      positive + negative populations; probes; compare-report
      hashing).
```

## 5. Provider-Equivalence Obligations

```text
PE-1  Pairwise equivalence across all provider pairs over behaviour
      surfaces: admission outcomes, retrieval outcomes, restart
      outcomes, validation outcomes, evaluation outcomes agree
      (CP-2 C-6).
PE-2  Equivalence at the realised-model-plus-behaviour level, not
      merely provider level — the ECOS-F:4:V-01 standard (Finding
      V-01-F-5) carries forward.
PE-3  No caching-based equivalence shortcuts: trust never cached,
      visibility evaluated at access — equivalence evidence must
      not itself rely on state that the doctrines prohibit (D-2
      EB-3).
```

## 6. Readiness Statement

Every CP-2 component has a named producing work unit, a prepared
evidence definition and an inherited machinery base (registergen,
certify gates, restartcheck, certified providers). Nothing required
for CP-2 remains unpositioned. CP-2 itself is NOT executed by ECOS-F:5:0
(AC-17, AC-21 hold).

## 7. Disposition

**CP-2 Preparation — COMPLETE.** The tranche path to CP-2 is fully
positioned: 8/8 components with evidence obligations; 4 fixture
obligation classes; 4 conformance obligations; 2 restart obligations;
3 provider-equivalence obligations.
