# ECOS-F:11:4 — D-5: Provider Equivalence Report

> Work unit: ECOS-F:11:4 — Repository Capability Verification.
> Programme: ECOS (ECOS-ecosystem-expansion) · Tranche: ECOS-F:11.
> Executed 2026-12-01 against lattice `56e0536`, tree clean,
> Register Revision 14.

## 1. Scope

Demonstration that the realised F:11 repository-capability estate
behaves byte-comparably across the three supported providers —
filesystem, sqlite and postgres — for identical populations and inputs
(INV-11-7; UPS-10, DEL-9, GE-14, PAG-3, RM-10), per the equivalence
standard lineage (ECOS-F:2:4 posture: pairwise and multi-baseline
comparison).

## 2. Execution Evidence

| Leg | Result |
|---|---|
| Filesystem | PASS — all corpus scenarios |
| SQLite | PASS — all corpus scenarios |
| PostgreSQL | PASS — all corpus scenarios (live server) |
| Cross-provider digest equivalence | PASS — `TestCrossProviderEstateEquivalence` |

- `TestRepositoryCorpus` executes every scenario (12 positive + 17
  dark) on each provider as a subtest; the postgres leg ran against the
  live server during the uncached full-suite run (`internal/store/
  postgres` 7.336s; `internal/repository` 11.067s).
- `TestCrossProviderEstateEquivalence` admits identical document
  sequences on all three providers and asserts equal estate digests —
  the equivalence standard applied to the extended repository surface.
- INV-11-5 atomicity digests were compared per refusal attempt on every
  provider (VO-11-6) — refusal outcomes are provider-uniform.

## 3. Operation-Level Coverage

| Operation class | Equivalence demonstrated |
|---|---|
| OC-1 Mutation — `Persist` / `Update` / `Retire` | `rep-pos-persist`, `rep-pos-update-*`, `rep-pos-retire-*` × 3 providers; refusals provider-uniform (dark corpus) |
| OC-2 Read — `CurrentRecords` / `CurrentOf` / enumeration | `rep-pos-enumerate-*` × 3 providers; canonical ordering identical |
| OC-3 Derived — `BuildIndex` / `RebuildIndex` / `Page` | `rep-pos-index-consume`, `rep-pos-page-walk` × 3 providers; build==rebuild and page walks identical |
| OC-4 Registry — gating + `Posture` | `rep-pos-registry-admit` + dark registry scenarios × 3 providers; refusal typing identical |

## 4. Restart-Boundary Equivalence

The restart-chain discharge (RC-11-1..3, AD-11-3-R1, evidence by
recorded reference — ECOS-F-11-3-d5) established cross-provider
RESTART EQUIVALENCE: AGREE across fs↔sqlite, fs↔postgres and
sqlite↔postgres, with report digests recorded in D-2 §4. No
Store-semantics change has occurred since discharge, so the chain is
not re-triggered at verification.

## 5. Determination

**VC-D1 filesystem: VERIFIED · VC-D2 sqlite: VERIFIED ·
VC-D3 postgres: VERIFIED · VC-D4 cross-provider equivalence: VERIFIED.**

Three-provider equivalence holds for every specified operation at
verification grade. No provider-specific semantic divergence was
observed or remains open.
