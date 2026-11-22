# ECOS-F:6:4 D-1 — Discovery Corpus Expansion Report

Execution deliverable, produced under the ECOS-F:6:4 Discovery & Query
Corpus Expansion, Conformance & CP-3 Preparation commission (S-1).
Pinned to Register Revision 11. Submitted for the ECOS-F:6:4
Disposition Review; no self-acceptance occurs.

---

# 1. Estate Location and Planning Reconciliation

The discovery corpus estate is located at:

```text
tests/fixtures/discovery/          28 fixtures (dis-*.yaml)
tests/fixtures/discovery/seeds/     2 estate seeds
tests/fixtures/discovery/index.yaml authoritative fixture index
internal/discovery/corpus_test.go   corpus runner + gates
```

**Planning reconciliation (explicit, not silent).** ECOS-F:6:0 D-7
(CP3-C3 row) planned the corpus estate at
`tests/fixtures/generated/behaviour/` with an `index_gen.yaml`. The
estate was instead placed at `tests/fixtures/discovery/` (and the query
estate at `tests/fixtures/query/`, see D-2) with hand-maintained
`index.yaml` files. Rationale: `tests/fixtures/generated/` is
registergen/behaviourgen generated-contract territory under WP-04/GE-1
discipline — a hand-authored corpus placed there would collide with the
generation contract and blur the generated/hand-authored boundary. The
orphan-free property planned for CP3-C3 is preserved through the
estate-integrity gate (index ↔ tree bidirectional check) and through
`behaviourgen -verify` (PASS, 0 orphans — D-7 §2). This reconciliation
does not reduce the CP3-C3 obligation; it relocates its evidence
destination. Recorded as a planning reconciliation for the Disposition
Review to disposition.

# 2. Design Posture

- Declared expectations are **data, never executable logic** (RE-3
  posture): every fixture carries an `expect:` mapping asserted by the
  runner; no fixture contains code.
- Pinned to Register Revision 11 (estate header `pinned_register: 11`);
  a register advance is a corpus re-derivation event.
- Fresh store per fixture execution (identity-collision discipline);
  population invariant snapshots the **same store** after seeding and
  before execution, then re-snapshots after execution (see §5).
- Fixtures exercise runtime discovery through the realised B-8 request
  surface (`internal/discovery/request.go` → `discovery.go` pipeline),
  not a test-only path.

# 3. Seed Estate (2 seeds)

| Seed | Purpose |
|---|---|
| `seeds/mesh-assertion.yaml` | Mesh-classified assertion — exercises the B-7 reservation-gate denial path at access |
| `seeds/second-assertion.yaml` | Second plain assertion — multi-result and multi-class canonical ordering outcomes |

# 4. Fixture Inventory (28 fixtures)

## 4.1 Fail-closed parse/reject fixtures — surface B8-1 (17)

Every fixture: `et: ET-1`, no discovery record persisted, rule recorded
in the outcome.

| Fixture | Rule | Violation exercised |
|---|---|---|
| dis-neg-unparseable | E-MALFORMED-VALUE | Not parseable YAML |
| dis-neg-empty | E-ENVELOPE | Empty request document |
| dis-neg-root-scalar | E-ENVELOPE | Root is a scalar, not a mapping |
| dis-neg-duplicate-key | E-DUPLICATE-KEY | Duplicate request key (node-faithful detection) |
| dis-neg-unknown-field | E-UNKNOWN-FIELD | Unknown key outside the closed B-8 key set |
| dis-neg-unknown-scope-key | E-UNKNOWN-FIELD | Unknown key inside the scope mapping |
| dis-neg-ia04-from | E-UNKNOWN-FIELD | IA-04 FROM clause submitted to the B-8 surface (B-8/B-9 boundary) |
| dis-neg-ia04-using | E-UNKNOWN-FIELD | IA-04 USING clause submitted to the B-8 surface (B-8/B-9 boundary) |
| dis-neg-missing-identity | E-MISSING-REQUIRED | Request identity absent |
| dis-neg-null-identity | E-MISSING-REQUIRED | Null request identity |
| dis-neg-missing-scope | E-MISSING-REQUIRED | Request scope absent |
| dis-neg-empty-scope-classes | E-MISSING-REQUIRED | Scope classes empty |
| dis-neg-bad-materialisation | E-ENUM-MEMBERSHIP | Materialisation outside the ratified enum |
| dis-neg-unsafe-identity | E-MALFORMED-VALUE | Unsafe path component in identity |
| dis-neg-empty-class-entry | E-MALFORMED-VALUE | Empty scope class entry |
| dis-neg-scope-classes-not-sequence | E-MALFORMED-VALUE | Scope classes is a scalar, not a sequence |
| dis-neg-duplicate-class | E-DUPLICATE-KEY | Duplicate scope class entry |

## 4.2 Scope / pipeline fixtures — surface B8-2 (5)

| Fixture | Kind | Outcome exercised |
|---|---|---|
| dis-positive-single-class | positive | Single-class scope over one seeded assertion; full pipeline tallies; record persisted |
| dis-positive-multi-class-canonical | boundary | Scope submitted out of canonical order; scope and results canonically reordered |
| dis-boundary-empty-corpus | boundary | Empty enumeration is a legitimate deterministic outcome; record still persisted |
| dis-denial-out-of-scope | dark-path | Out-of-scope class → content-free denial record (ADR-0126 posture) |
| dis-denial-unsafe-class | dark-path | Path-unsafe class component → content-free denial record |

## 4.3 Materialisation fixture — surface B8-3 (1)

| Fixture | Kind | Outcome exercised |
|---|---|---|
| dis-positive-persisted-materialisation | positive | Explicit Persisted materialisation policy; the record round-trips persistence and retrieval |

## 4.4 Visibility / ambiguity fixtures — surface B8-4 (4)

| Fixture | Kind | Outcome exercised |
|---|---|---|
| dis-dark-mesh-denial | visibility-denial | Mesh-classified seed denied by the B-7 reservation gate at access; content-free denial |
| dis-dark-gate-refusal-engram | visibility-denial | Engram records gate-refused (B-7 fail-closed evaluation) |
| dis-dark-gate-refusal-relationship | visibility-denial | Relationship records gate-refused (B-7 fail-closed evaluation) |
| dis-ambiguity-mixed-scope | ambiguity | Mixed-scope ambiguity — one admitted record and one gate-refused candidate; denial content-free |

## 4.5 Canonical ordering fixture — surface B8-7 (1)

| Fixture | Kind | Outcome exercised |
|---|---|---|
| dis-positive-multi-result | positive | Two same-class candidates; canonical result ordering over one class |

# 5. Runner and Gates (internal/discovery/corpus_test.go)

Three gates, all executing every fixture against a real store (sqlite
by default; postgres variant gated by R-1 reachability):

1. **`TestDiscoveryCorpusEstateIntegrity`** — index ↔ tree bidirectional
   orphan check; every fixture parses; every declared seed exists.
   PASS.
2. **`TestDiscoveryCorpusConformance`** — executes every fixture,
   asserts the declared `expect` mapping (pipeline tallies, visibility
   denials, results, record persistence, ET-1/rule for fail-closed),
   and enforces the **population invariant**: store population
   snapshot after seeding/before execution equals the snapshot after
   execution — discovery never mutates knowledge records.
   PASS (all 28).
3. **`TestDiscoveryCorpusProviderConformance`** — the same estate
   byte-deterministic across Filesystem, SQLite and PostgreSQL.
   PASS. PostgreSQL was reachable (R-1 recorded — D-5 §4); no
   skip-with-precondition fired.

Runner extensions recorded for transparency: `corpusExpect` carries
three optional pointer fields (`governance_proposals`,
`semantic_violations`, `semantic_observations`) — nil means unasserted;
no fixture declares them. No production code was modified (C-10).

# 6. Coverage-Doctrine Mapping (CD-1..CD-6)

| Doctrine | Disposition in this estate |
|---|---|
| CD-1 positive/negative/boundary per surface | B8-1 negative ×17; B8-2 positive/boundary/dark ×5; B8-3 positive ×1; B8-4 denial/ambiguity ×4; B8-7 positive ×1 — every realised B-8 surface covered |
| CD-2 positive/negative/boundary/dark-path (query-side doctrine) | Dark-path carried by denial fixtures (§4.2, §4.4); query-side doctrine discharged in D-2 |
| CD-3 every fail-closed branch tested | §4.1 exercises every B-8 fail-closed rule family (E-ENVELOPE, E-DUPLICATE-KEY, E-UNKNOWN-FIELD, E-MISSING-REQUIRED, E-ENUM-MEMBERSHIP, E-MALFORMED-VALUE) |
| CD-4 every visibility-consumption path tested | §4.4 — reservation-gate denial, class-level gate refusal (engram, relationship), mixed ambiguity |
| CD-5 every trust-consumption path tested | Not applicable to B-8: discovery consumes no computed-field evaluation (B-6 observation OBS-6:2-A posture, dispositioned in 6:3); trust consumption is query-side — discharged in D-2 |
| CD-6 coverage percentages are not evidence | Traceability, not percentages: every fixture id → surface → rule → outcome is tabulated above; per-fixture assertions are executable in the conformance gate |

# 7. Acceptance Criteria Addressed

AC-1 (discovery corpus expanded) — SATISFIED: 28 certification-grade
fixtures. AC-3 (no discovery surface omitted) — SATISFIED: B8-1..B8-4
and B8-7 covered (B8-5/B8-6/B8-8/B8-9/B8-10 obligations are
record-level, invocation-level or evidence-level and are discharged by
the record, invocation and CP-3 evidence estates — D-6 §2). AC-5 (no
fixture orphan) — SATISFIED: integrity gate + `behaviourgen -verify`
0 orphans.

End of D-1.
