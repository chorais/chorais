# ECOS-F:6:1 D-5 — Provider Equivalence Report

Implementation deliverable, produced under the ECOS-F:6:1 commission
(S-5 — Provider Equivalence Foundation). Reports what WAS implemented:
the verification machinery proving Cross-Provider Equivalence for
enumeration operations — the measurement foundation for CP3-C6.
Submitted for the ECOS-F:6:1 Disposition Review; no self-acceptance
occurs.

---

# 1. Machinery

Locator: `lattice/internal/harness/enumeration.go` (NEW);
tests `lattice/internal/harness/enumeration_test.go` (T-8..T-11).

`RunEnumeration(corpus, provider, opener)` measures one provider's
enumeration surface contract-driven, mirroring the certified
`RunCorpus` primitive (E2-R1 posture applied to the enumeration
surface):

1. persists every accepted fixture of the generated corpus into a
   fresh provider instance (corpus exclusively from the generated
   artefacts, IF-4);
2. enumerates every populated class and verifies **canonical
   ordering** (output must already be sorted by the shared
   comparator) and **self-consistency** (enumeration output must
   equal the persisted population, in canonical order);
3. probes the **absent-class path** — empty set, no error, never
   success-shaped absence of capability;
4. digests the outcome (SHA-256 over one `class/id` line per
   reference, classes and references in canonical order) so results
   compare **byte-for-byte** across providers and across time.

`EnumerationsAgree(a, b)` reports equivalence: identical class
populations, identical ordered references per class, identical
digests. **Any divergence is a conformance breach, not a provider
characteristic.**

# 2. Results (T-8..T-11)

Fresh execution over the full generated corpus (401 fixtures; 42
accepted, 359 rejected — the accepted set spans 42 contract classes):

| Test | Measure | Result |
|---|---|---|
| T-8 three-way equivalence | filesystem vs sqlite vs postgres — class populations, per-class ordered references, digests | **PASS** |
| T-9 provider equivalence (per-provider runner) | each provider's enumeration = persisted population, canonical order, absent probe empty | **PASS** (all three providers, no skip — PostgreSQL reachable under R-1) |
| T-10 cross-provider determinism | repeated runs produce identical digests; digests agree across providers | **PASS** |
| T-11 canonical ordering equivalence | identical canonical order across providers over the whole corpus | **PASS** |

Absent-class probe (`FA-ENUMERATION-ABSENT-PROBE`): empty set, exit
clean, on all three providers.

# 3. CP3-C6 Foundation

The machinery is provider-agnostic and contract-driven: when CP-3
certification runs (future work unit), CP3-C6 consumes this same
harness surface rather than a bespoke certification path — the
certification evidence and the development evidence are produced by
one measurement instrument, and no second implementation of the
equivalence question can drift.

# 4. Boundary

The equivalence question answered here is the **enumeration surface
only** — the capability this unit implemented. Record-surface
equivalence (persist/retrieve/exists) remains certified by the
existing CP-2 machinery (`internal/harness` RunCorpus, exercised by
`cmd/certify` and `cmd/conformance`) and was re-verified in the fresh
battery (D-7). Query-behaviour equivalence belongs to the future
behaviour work units.
