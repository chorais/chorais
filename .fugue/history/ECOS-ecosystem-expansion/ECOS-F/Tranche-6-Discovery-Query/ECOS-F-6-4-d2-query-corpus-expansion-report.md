# ECOS-F:6:4 D-2 — Query Corpus Expansion Report

Execution deliverable, produced under the ECOS-F:6:4 Discovery & Query
Corpus Expansion, Conformance & CP-3 Preparation commission (S-2).
Pinned to Register Revision 11. Submitted for the ECOS-F:6:4
Disposition Review; no self-acceptance occurs.

---

# 1. Estate Location and Planning Reconciliation

The query corpus estate is located at:

```text
tests/fixtures/query/          62 fixtures (qry-*.yaml)
tests/fixtures/query/seeds/     8 estate seeds
tests/fixtures/query/index.yaml authoritative fixture index
internal/query/corpus_test.go   corpus runner + gates
```

The same planning reconciliation as D-1 §1 applies: the ECOS-F:6:0 D-7
CP3-C3 planning location (`tests/fixtures/generated/behaviour/`) was
reconciled to `tests/fixtures/query/` under WP-04/GE-1 generated-contract
discipline, with orphan-freedom preserved by the integrity gate and
`behaviourgen -verify` (0 orphans — D-7 §2). Surfaced explicitly for
disposition; not silent drift.

# 2. Design Posture

Identical to D-1 §2: declared expectations are data (RE-3), Register
Revision 11 pin, fresh store per fixture, same-store population
invariant (snapshot after seeding/before execution), execution through
the realised B-9 runtime surface (`internal/query/request.go` →
`evaluate.go` → `outcome.go`), not a test-only path.

# 3. Seed Estate (8 seeds)

| Seed | Purpose |
|---|---|
| `seeds/mesh-assertion.yaml` | Mesh-classified assertion — reservation-gate denial path |
| `seeds/second-assertion.yaml` | Second plain assertion — multi-result, canonical ordering |
| `seeds/trust-positive-moderate.yaml` | Active Moderate trust posture (fb-trust-posture-cp1) — positive trust resolution |
| `seeds/trust-suspended.yaml` | Suspended posture — evaluation completes, no positive resolution |
| `seeds/trust-partial-lineage.yaml` | Partial lineage availability — fail-closed to None |
| `seeds/trust-level-none.yaml` | None taxonomy level — completes evaluation without positive resolution |
| `seeds/trust-divergent-a.yaml` | Divergent posture A (Moderate) — ambiguity pair |
| `seeds/trust-divergent-b.yaml` | Divergent posture B (Limited) — ambiguity pair |

# 4. Fixture Inventory (62 fixtures)

## 4.1 Positive fixtures (23)

| Fixture | Surface | IA-04 | Outcome exercised |
|---|---|---|---|
| qry-positive-minimal | Q9-13 | §15, §17 | Minimal knowledge-mode query; AS defaults to references |
| qry-positive-full-sections | Q9-1 | §3, §5, §6, §8, §13, §14, §15 | Every realised section in one document |
| qry-positive-from-scheme-globstar | Q9-3 | §3 | URI FROM resolves through the Scoped Read-Path Enumeration |
| qry-positive-multi-from-canonical | Q9-3 | §3, §10 | FROM union deduplicates and canonically orders classes and results |
| qry-positive-intrinsic-id-filter | Q9-7 | §6, §8 | Intrinsic identity filter with equality |
| qry-positive-intrinsic-type-filter | Q9-7 | §6, §8 | Intrinsic class filter with equality |
| qry-positive-canonical-field-filter | Q9-7 | §6, §10 | Register-canonical field name, exact case, equality |
| qry-positive-canonical-field-case-insensitive | Q9-7 | §6, §10 | Lowercase field spelling resolves to register canonical name; no alias invented |
| qry-positive-membership | Q9-6 | §6 | `in` membership over intrinsic type across two classes |
| qry-positive-numeric-operator-ge | Q9-6 | §6 | `>=` at the exact boundary value |
| qry-positive-string-prefix | Q9-6 | §6 | `^=` prefix over register Statement |
| qry-positive-string-contains | Q9-6 | §6 | `~=` substring over register Statement |
| qry-positive-string-suffix | Q9-6 | §6 | `$=` suffix over register Statement |
| qry-positive-multi-sort-tiebreak | Q9-8 | §13 | Multi-level SORT; type ties resolved by id desc |
| qry-positive-shape-references-default | Q9-10 | §15 | Default materialisation is references |
| qry-positive-shape-count | Q9-10 | §15 | count scope omits the results key entirely (§15.2) |
| qry-positive-shape-ids | Q9-10 | §15 | ids scope emits scalar identity nodes |
| qry-positive-shape-headers | Q9-10 | §15 | headers scope emits revision/type/id |
| qry-positive-shape-records | Q9-10 | §15 | records scope emits the stored envelope document |
| qry-positive-shape-hydrated | Q9-10 | §15 | hydrated scope shares the records realisation (decoded envelope) |
| qry-positive-shape-payloads | Q9-10 | §11, §15 | payloads scope emits the object mapping only; §11 non-mutation additionally evidenced by the population invariant |
| qry-trust-positive-moderate | Q9-4 | §4, §9 | Positive Moderate posture resolves Moderate; trust=None excludes the candidate while consumption is evidenced |
| qry-trust-positive-admitted | Q9-4 | §4, §9 | Positive resolution admitted by the inequality filter (trust!=None) |

## 4.2 Boundary fixtures (9)

| Fixture | Surface | IA-04 | Outcome exercised |
|---|---|---|---|
| qry-boundary-empty-corpus | Q9-10 | §15 | Empty corpus — zero tallies; results render `[]` |
| qry-boundary-from-scheme-star | Q9-3 | §3 | Single-globstar URI FROM identical to class-ID and deep-globstar forms |
| qry-boundary-limit-exact | Q9-9 | §13, §14 | LIMIT truncates to the first canonically-ordered result |
| qry-boundary-limit-over | Q9-9 | §14 | LIMIT above corpus size is a no-op, never an error |
| qry-boundary-limit-zero | Q9-9 | §14 | LIMIT 0 is a legitimate deterministic empty outcome; results render `[]` |
| qry-boundary-numeric-operator-lt | Q9-6 | §6 | `<` excludes the exact boundary value |
| qry-trust-suspended | Q9-4 | §4, §9 | Suspended posture — fail-closed to None, admitted by trust=None |
| qry-trust-partial-lineage | Q9-4 | §4, §9 | Partial lineage — fail-closed to None |
| qry-trust-level-none | Q9-4 | §4, §9 | None level — completes evaluation without positive resolution |

## 4.3 Trust dark-path fixtures (1)

| Fixture | Surface | IA-04 | Outcome exercised |
|---|---|---|---|
| qry-trust-ambiguous | Q9-4 | §4, §9 | Divergent resolved levels are ambiguous and fail closed to None — ambiguity never resolves positive |

## 4.4 Visibility dark-path fixtures (2)

| Fixture | Surface | IA-04 | Outcome exercised |
|---|---|---|---|
| qry-visibility-gate-refusal | Q9-11 | — | Class outside the chartered ACCESS surface denies uniformly (ADR-0133 D-9); nothing evaluated or returned |
| qry-visibility-mesh-denial | Q9-11 | — | B-7 Mesh reservation gate denies one candidate fail-closed; denial content-free; denied identity never enters the outcome |

## 4.5 Fail-closed negative fixtures (27)

Every fixture: ET-1, rule recorded in the outcome, fail-closed.

| Fixture | Surface | IA-04 | Rule |
|---|---|---|---|
| qry-neg-unparseable | Q9-1 | §2 | E-MALFORMED-VALUE |
| qry-neg-empty | Q9-1 | §2 | E-ENVELOPE |
| qry-neg-root-scalar | Q9-1 | §2 | E-ENVELOPE |
| qry-neg-duplicate-key | Q9-1 | §2 | E-DUPLICATE-KEY |
| qry-neg-missing-from | Q9-1 | §3 | E-MISSING-REQUIRED |
| qry-neg-into | Q9-2 | §1 | E-UNKNOWN-FIELD (§1.4 INTO prohibited) |
| qry-neg-let | Q9-2 | §1 | E-UNKNOWN-FIELD (§1.3 LET prohibited) |
| qry-neg-pipeline | Q9-2 | §1 | E-UNKNOWN-FIELD (§1.4 PIPELINE prohibited) |
| qry-neg-unadvertised-field | Q9-2 | §7, §18 | E-UNKNOWN-FIELD |
| qry-neg-using-unknown-scheme | Q9-4 | §4 | E-ENUM-MEMBERSHIP |
| qry-neg-trust-without-using | Q9-4 | §9 | E-EVALUATION-CONTEXT |
| qry-neg-sort-trust-without-using | Q9-4 | §9 | E-EVALUATION-CONTEXT |
| qry-neg-boolean-and | Q9-5 | §5 | E-BOOLEAN-OPERATOR |
| qry-neg-boolean-or | Q9-5 | §5 | E-BOOLEAN-OPERATOR |
| qry-neg-unknown-operator | Q9-6 | §6 | E-UNKNOWN-OPERATOR |
| qry-neg-membership-not-bracketed | Q9-6 | §6 | E-MALFORMED-VALUE |
| qry-neg-unknown-from-class | Q9-3 | §3 | E-UNKNOWN-FIELD |
| qry-neg-unknown-scheme | Q9-3 | §3 | E-UNKNOWN-FIELD |
| qry-neg-bad-from-path | Q9-3 | §3 | E-MALFORMED-VALUE |
| qry-neg-sort-bad-direction | Q9-8 | §13 | E-ENUM-MEMBERSHIP |
| qry-neg-limit-float | Q9-9 | §14 | E-MALFORMED-VALUE |
| qry-neg-limit-negative | Q9-9 | §14 | E-MALFORMED-VALUE |
| qry-neg-as-enum | Q9-10 | §15 | E-ENUM-MEMBERSHIP |
| qry-neg-registry-chorais | Q9-14 | §16 | E-REGISTRY-SURFACE (OBS-6:3-A posture) |
| qry-neg-registry-plugins | Q9-14 | §16 | E-REGISTRY-SURFACE |
| qry-neg-bad-escape | Q9-12 | §12 | E-MALFORMED-VALUE |
| qry-neg-trailing-escape | Q9-12 | §12 | E-MALFORMED-VALUE |

# 5. Runner and Gates (internal/query/corpus_test.go)

Four gates, all executing every fixture against real stores:

1. **`TestQueryCorpusEstateIntegrity`** — index ↔ tree orphan check;
   fixture/seed/expectation structure validation. PASS.
2. **`TestQueryCorpusIA04Coverage`** — regex coverage proof that the
   union of `ia04` tags spans IA-04 §1–§18 with no untagged section.
   PASS.
3. **`TestQueryCorpusConformance`** — executes every fixture on a
   seeded store, asserts the full `expect` mapping (ET, rule, AS
   scope, count, enumerated, visibility evaluated/denied, trust
   consumed/matched/evaluations, result classes/IDs,
   governance proposals), enforces the **same-store population
   invariant** (before/after snapshots identical — §11 non-mutation
   evidenced per fixture), asserts `count` omits the `results` key
   while every other scope renders `[]` with `len(results)==count`,
   and asserts the doctrine constants `VIS-EVAL-AT-ACCESS` /
   `TR-EVAL-AT-USE` on evaluated outcomes. Byte-determinism
   re-execution check included. PASS (all 62).
4. **`TestQueryCorpusProviderConformance`** — same estate
   byte-identical across SQLite and PostgreSQL (Filesystem covered by
   the conformance gate's default store). PASS. PostgreSQL reachable
   (R-1 recorded — D-5 §4); no skip fired.

First-calibration note recorded for transparency: all four gates
passed on first calibration against the declared expectations — no
expectation was relaxed to make a fixture pass. No production code was
modified (C-10).

# 6. Coverage-Doctrine Mapping (CD-1..CD-6)

| Doctrine | Disposition in this estate |
|---|---|
| CD-1 (discovery surfaces) | Discharged in D-1 §6 |
| CD-2 positive/negative/boundary/dark-path per query surface | Positive ×23, boundary ×9, dark-path ×3, fail-closed ×27 across Q9-1..Q9-12 and Q9-14 |
| CD-3 every fail-closed branch tested | §4.5 — 27 negatives spanning every query rule family (E-ENVELOPE, E-DUPLICATE-KEY, E-UNKNOWN-FIELD, E-MISSING-REQUIRED, E-ENUM-MEMBERSHIP, E-MALFORMED-VALUE, E-EVALUATION-CONTEXT, E-REGISTRY-SURFACE, E-UNKNOWN-OPERATOR, E-BOOLEAN-OPERATOR) |
| CD-4 every visibility-consumption path tested | §4.4 both denial forms (uniform gate refusal, per-record reservation denial) + visibility_evaluated/denied tallies asserted on every positive/boundary fixture |
| CD-5 every trust-consumption path tested | §4.1–§4.3 trust family ×7 — positive resolution, suspended, partial lineage, none level, ambiguous divergence, consumption-while-excluding, admission by inequality; trust no-cache doctrine asserted via `TR-EVAL-AT-USE` constant on evaluated outcomes |
| CD-6 traceability over percentages | Every fixture id → surface → IA-04 → rule → outcome tabulated; assertions executable in gates 2–4; D-3 carries the clause-level traceability matrix |

# 7. Acceptance Criteria Addressed

AC-2 (query corpus expanded) — SATISFIED: 62 certification-grade
fixtures. AC-4 (no query surface omitted) — SATISFIED: Q9-1..Q9-12 and
Q9-14 covered (Q9-13 knowledge mode via qry-positive-minimal and the
realised-mode defaults). AC-5 (no fixture orphan) — SATISFIED:
integrity gate + `behaviourgen -verify` 0 orphans.

End of D-2.
