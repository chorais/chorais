# ECOS-F:6:4 D-3 — IA-04 Traceability Report

Execution deliverable, produced under the ECOS-F:6:4 commission (S-3).
Constructs and verifies the complete traceability chain:

```text
IA-04 Clause → Runtime Behaviour → Code → Test → Fixture
             → Expected Outcome → CP-3 Component
```

Baseline: ECOS-F:6:3 D-2 (IA-04 Conformance Report, ACCEPTED). This
deliverable extends the clause → realisation mapping with corpus
fixtures and CP-3 component destinations. No clause is untraced; no
conformance assertion relies on narrative. Submitted for the
ECOS-F:6:4 Disposition Review; no self-acceptance occurs.

---

# 1. Traceability Verification Method

- **Clause → fixture**: `TestQueryCorpusIA04Coverage` proves the union
  of `ia04` tags across the query estate spans §1–§18 (regex
  `§(\d+)`); the per-fixture tables in D-2 §4 carry the clause tags.
- **Fixture → outcome**: `TestQueryCorpusConformance` executes every
  fixture and asserts the declared expectations, including ET-1/rule
  identity on every fail-closed fixture (rule families E-BOOLEAN-OPERATOR,
  E-REGISTRY-SURFACE, E-EVALUATION-CONTEXT, E-UNKNOWN-FIELD,
  E-UNKNOWN-OPERATOR, E-ENUM-MEMBERSHIP, E-MISSING-REQUIRED,
  E-DUPLICATE-KEY, E-ENVELOPE, E-MALFORMED-VALUE).
- **Behaviour → code → test**: unit-level tests in
  `internal/query/query_test.go` and `internal/discovery/discovery_test.go`
  (6:3 baseline, unchanged — C-10).
- Every row below was verified against the repository; no artefact is
  cited that does not exist.

# 2. Traceability Matrix — IA-04 §1–§18

| Clause | Runtime behaviour | Code | Test | Fixture evidence | Expected outcome | CP-3 component |
|---|---|---|---|---|---|---|
| §1.1 Declarative query principle | Closed section model; workflow constructs fail ET-1 | `internal/query/request.go` | `TestQueryParseMalformed` | qry-neg-into / qry-neg-let / qry-neg-pipeline | E-UNKNOWN-FIELD | CP3-C2, CP3-C3 |
| §1.2 Discovery = Query (shared document model) | Same section model drives both modes; ownership differs, syntax does not — discovery's parse rejects IA-04 keys | `internal/discovery/request.go`, `internal/query/request.go` | `TestQueryShapedRequestRejected` (6:2), `TestQueryParseValid` | dis-neg-ia04-from, dis-neg-ia04-using | E-UNKNOWN-FIELD on the B-8 surface | CP3-C2, CP3-C3 |
| §1.3 Non-procedural | No variables/assignments/control flow; non-section keys fail closed | `internal/query/request.go` | `TestQueryParseMalformed` | qry-neg-let | E-UNKNOWN-FIELD | CP3-C2 |
| §1.4 No query chaining | INTO/PIPELINE keywords rejected at parse | `internal/query/request.go` | `TestQueryParseMalformed` | qry-neg-into, qry-neg-pipeline | E-UNKNOWN-FIELD | CP3-C2 |
| §2 Canonical structure; duplicate/unknown keys; envelope | Closed key set; node-faithful duplicate detection; envelope enforcement | `internal/query/request.go` | `TestQueryParseValid`, `TestQueryParseMalformed` | qry-neg-empty, qry-neg-root-scalar, qry-neg-duplicate-key, qry-neg-unparseable | E-ENVELOPE / E-DUPLICATE-KEY / E-MALFORMED-VALUE | CP3-C2, CP3-C3 |
| §3 FROM (registry §3.2 / knowledge §3.3) | Knowledge mode: register class names and `assertion://**`/`assertion://*` schemes resolve from the register; union dedup + canonical order | `internal/query/request.go`, `evaluate.go` | `TestQueryFromSchemes` | qry-positive-minimal, qry-positive-from-scheme-globstar, qry-boundary-from-scheme-star, qry-positive-multi-from-canonical, qry-neg-unknown-from-class, qry-neg-unknown-scheme, qry-neg-bad-from-path, qry-neg-missing-from | Class resolution or fail-closed (E-UNKNOWN-FIELD / E-MISSING-REQUIRED / E-MALFORMED-VALUE) | CP3-C1, CP3-C2 |
| §4 USING (schemes; computed-field influence; optionality) | Closed scheme set; context bound into the semantic engine; computed fields without context fail closed | `internal/query/request.go`, `evaluate.go` | `TestQueryTrustConsumption` | qry-trust-positive-moderate, qry-neg-trust-without-using, qry-neg-sort-trust-without-using, qry-neg-using-unknown-scheme | Evaluation or E-EVALUATION-CONTEXT / E-ENUM-MEMBERSHIP | CP3-C2, CP3-C7 |
| §5 WHERE conjunctive (§5.3 no AND/OR) | Conjunctive narrowing (Stage 5); AND/OR rejected | `internal/query/evaluate.go` | `TestQueryParseMalformed`, `TestQueryFilterOperators` | qry-neg-boolean-and, qry-neg-boolean-or; positive narrowing across §6 filter fixtures | E-BOOLEAN-OPERATOR on AND/OR | CP3-C2 |
| §6 Filter operators (`= != > >= < <= ~= ^= $= in`) | All ten operators; numeric-when-both-numeric else byte-wise; membership requires bracketed list | `internal/query/evaluate.go` | `TestQueryFilterOperators` | qry-positive-membership, qry-positive-numeric-operator-ge, qry-boundary-numeric-operator-lt, qry-positive-string-prefix/contains/suffix, qry-neg-unknown-operator, qry-neg-membership-not-bracketed | Operator outcomes or fail-closed | CP3-C2, CP3-C3 |
| §7 Field types | Register-authoritative field resolution; intrinsic (§8), computed (§9), advertised (§18); case-insensitive to canonical names | `internal/query/request.go`, `evaluate.go` | `TestQueryParseMalformed`, `TestQueryFilterOperators` | qry-positive-canonical-field-filter, qry-positive-canonical-field-case-insensitive, qry-neg-unadvertised-field | Resolution or E-UNKNOWN-FIELD | CP3-C2 |
| §8 Intrinsic fields (id, type) | Intrinsic keys register before class fields; resolved from the realised envelope without hydration | `internal/query/evaluate.go` | `TestQueryFilterOperators` | qry-positive-intrinsic-id-filter, qry-positive-intrinsic-type-filter | Filter outcomes over realised envelopes | CP3-C2 |
| §9 Computed fields (§9.4 evaluation-context rule) | `trust` computed at use via the behaviour runtime ASSESS surface with a USING viewer context; positive resolution detected through the `TRUST-USE-DECISION` proposal — never inferred from outcome absence; `TR-EVAL-AT-USE` doctrine constant asserted | `internal/query/evaluate.go` | `TestQueryTrustConsumption`, `TestQueryTrustNoCache`, `TestQueryTrustFailClosedBoundaries` | qry-trust-positive-moderate, qry-trust-positive-admitted, qry-trust-suspended, qry-trust-partial-lineage, qry-trust-level-none, qry-trust-ambiguous | Positive Moderate / fail-closed None / ambiguous → None | CP3-C2, CP3-C7 |
| §10 Canonical query fields | Payload-derived fields resolve through the advertisement; payload authority untouched; multi-FROM results canonically ordered | `internal/query/request.go`, `evaluate.go` | `TestQueryFilterOperators`, `TestQuerySortAndLimit` | qry-positive-multi-from-canonical, qry-positive-canonical-field-case-insensitive | Canonical, deterministic outcomes | CP3-C2, CP3-C6 |
| §11 Projections / shadow fields — **architectural no-op** | Realised by absence: no projection store, shadow-field serialisation, secondary index or generated column exists; §11.2/§11.5 honoured by construction; per-fixture **population invariant** (same-store before/after snapshots) evidences non-mutation on every corpus execution | absence by construction; `internal/query/corpus_test.go` invariant | `TestQueryNonMutation` (see OBS-6:4-A, D-8 §3), corpus population invariant | qry-positive-shape-payloads (§11 tag) + all 62 fixtures via the invariant | Populations byte-stable; no artefacts written | CP3-C4, CP3-C7 |
| §12 Shadow-field escaping — **architectural no-op** | Realised by absence: no shadow-field representation parsed or produced; comparison-value escaping treated as data at parse; unknown escapes and trailing backslash fail closed | `internal/query/request.go` | escape cases in `TestQueryParseMalformed` | qry-neg-bad-escape, qry-neg-trailing-escape | E-MALFORMED-VALUE | CP3-C2 |
| §13 SORT (asc/desc; multi-level) | Multi-level sort; ties fall through to the canonical store comparator — one ordering authority, provider-independent | `internal/query/evaluate.go`, `internal/store` comparator | `TestQuerySortAndLimit` | qry-positive-multi-sort-tiebreak, qry-boundary-limit-exact, qry-neg-sort-bad-direction | Deterministic canonical order or E-ENUM-MEMBERSHIP | CP3-C2, CP3-C6 |
| §14 LIMIT (§14.3 no OP-5 capability) | Post-ordering truncation; 0 → empty deterministic result; negative/float fail closed; no paging constructed | `internal/query/evaluate.go` | `TestQuerySortAndLimit` | qry-boundary-limit-zero, qry-boundary-limit-over, qry-neg-limit-negative, qry-neg-limit-float | Truncation semantics or fail-closed | CP3-C2 |
| §15 Output scopes (all seven shapes) | references (default), count (omits results key), ids, headers, records, hydrated, payloads; empty renders `[]`; `len(results)==count` for non-count scopes | `internal/query/outcome.go` | `TestQueryResultShapes`; corpus per-fixture shape assertions | qry-positive-shape-* ×7, qry-boundary-empty-corpus, qry-neg-as-enum | Contracted scope content or E-ENUM-MEMBERSHIP | CP3-C2, CP3-C3 |
| §16 Registry discovery — **fail-closed disposition** | Registry targets (`chorais://…`, `plugins://…`) fail closed with E-REGISTRY-SURFACE; knowledge mode is the ECOS-F:6 realisation; not silently expanded into (OBS-6:3-A posture preserved) | `internal/query/request.go` | `TestQueryRegistrySurfaceFailClosed` | qry-neg-registry-chorais, qry-neg-registry-plugins | E-REGISTRY-SURFACE | CP3-C2 |
| §17 Knowledge queries | Knowledge-mode evaluation across intrinsic, computed, canonical and advertised field classes over realised records | `internal/query/evaluate.go` | `TestQueryEndToEnd`, `TestQueryFilterOperators`, `TestQueryTrustConsumption` | qry-positive-minimal, qry-positive-full-sections | Evaluation over realised records | CP3-C1, CP3-C2 |
| §18 Capability advertisement | Advertisement = FROM classes' register-declared fields + `id`/`type`/`trust`; lowercase advertisement key maps to the canonical register field name; no alias invented; unadvertised fails closed | `internal/query/request.go` | `TestQueryParseMalformed` unadvertised cases | qry-neg-unadvertised-field | E-UNKNOWN-FIELD | CP3-C2 |

# 3. Non-Goal Keywords (§19 posture)

JOIN/UNION/query-reuse keywords fail closed at parse (6:3 D-2 §2 §19
row, unchanged). The corpus carries the chaining-keyword family
(qry-neg-into / qry-neg-let / qry-neg-pipeline) as its §1 evidence;
§19 remains a non-goal posture, not an allocated clause.

# 4. Completeness Statement

All IA-04 §1–§18 rows carry code, test, fixture, expected-outcome and
CP-3-component destinations; §11 and §12 are evidenced **no-op
dispositions** (by absence, with executable evidence — population
invariant and escape negatives) rather than silent omission; §16 is an
evidenced fail-closed disposition (OBS-6:3-A). No clause is untraced;
no traceability claim relies on narrative alone.

End of D-3.
