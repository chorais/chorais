# ECOS-F:6:3 D-3 — Validation & Failure-Semantics Report

Implementation deliverable, produced under the ECOS-F:6:3 Query
Behaviour Implementation commission (S-2, AC-9..AC-12). Reports the
runtime validation surface and the fail-closed failure semantics of B-9
query execution: what is rejected, where it is rejected, and why every
rejection is fail-closed. Submitted for the ECOS-F:6:3 Disposition
Review; no self-acceptance occurs.

---

# 1. Basis

| Input | Locator |
|---|---|
| Commission | S-2 (validation), AC-9..AC-12, T-4..T-7 |
| Contract | IA-04 §2 (structure), §5 (WHERE), §6 (operators), §12 (escaping), §13 (SORT), §14 (LIMIT), §18 (advertisement), §19 (non-goals) |
| Realisation | `lattice/internal/query/request.go` (parse/validation), `evaluate.go` (filter evaluation) |
| Tests | `TestQueryParseValid`, `TestQueryParseMalformed` (37 negative cases), `TestQueryFilterOperators`, `TestQueryRegistrySurfaceFailClosed`, `TestQueryTrustFailClosedBoundaries` |

# 2. The Validation Surface (Stage 0)

Validation precedes every store access. A rejected query produces an
ET-1 error and nothing else — no partial outcome, no degraded success,
no content disclosure.

| Surface | Rule | Rejection |
|---|---|---|
| Document structure | YAML mapping only; empty, scalar and malformed documents rejected | ET-1 |
| Section key set | Closed: `from`, `using`, `where`, `sort`, `limit`, `as`; unknown keys (including IA-04-adjacent workflow keys `into`, `let`, `var`, `with`, `pipeline`) rejected | ET-1 |
| Duplicate keys | Rejected | ET-1 |
| FROM | At least one class; register class names or knowledge schemes (`assertion://**`, `assertion://*`); registry schemes (`chorais://`, `plugins://`) rejected as out-of-boundary | `E-REGISTRY-SURFACE` |
| USING | Closed scheme set: `perspective://`, `lens://`, `time://`, `viewer://`; unknown schemes rejected; computed fields (§9) without their required context rejected | ET-1 / `E-EVALUATION-CONTEXT` |
| WHERE | Conjunctive list (§5.2); `AND`/`OR` tokens rejected (§5.3) | `E-BOOLEAN-OPERATOR` |
| Filter syntax | `field=value` shape; comparison characters (`= ~ ^ $ < > ! ; [ ] ,` and `\`) inside values must be backslash-escaped; unescaped occurrences reject | ET-1 |
| Field resolution | Closed advertisement: intrinsic keys (`id`, `type`), computed keys (`trust` with context) and the FROM classes' register-declared fields; unadvertised fields rejected — nothing invented on the query's behalf | `E-UNKNOWN-FIELD` |
| SORT | Each key requires an explicit ` asc`/`desc` suffix; unadvertised sort fields rejected | ET-1 |
| LIMIT | `!!int`, non-negative; anything else rejected | ET-1 |
| AS | Closed shape set `count, ids, references, headers, records, payloads, hydrated` | ET-1 |
| Unsafe identity | `store.ContainsUnsafeComponent` gate applies to all parsed identity-bearing input | ET-1 |

# 3. Fail-Closed Posture (AC-12)

Three layers of fail-closed behaviour, each independently exercised:

1. **Parse-layer rejection** — everything in §2 fails before any store
   access; the store is untouched (37 negative parse cases, T-4).
2. **Evaluation-layer fail-closed** — a candidate with no comparable
   value for a filter field fails the filter (no value is invented); a
   visibility denial is counted content-free; a trust posture that
   cannot resolve positive resolves `None`, and suspended/terminated/
   partial-lineage/unavailable-lineage postures exclude positively-
   queried candidates (D-4 §3.3).
3. **Operational fail-closed** — a retrieved candidate that fails
   layer-1 revalidation fails the entire execution closed (operational
   inconsistency, never skipped); a trust evaluation runtime error fails
   the execution closed.

# 4. Escaping Interplay with §12 (T-7)

Because §12's shadow-field surface is a no-op in ECOS-F:6 (D-2), the
escape set applies to comparison values as data: `\=`, `\~`, `\^`,
`\$`, `\<`, `\>`, `\!`, `\;`, `\[`, `\]`, `\,` and `\\` are literal
characters after parse; a backslash skips two characters. A field name
containing an escaped comparison character (e.g. `name\~=x`) leaves
`name~` as the resolved field, which then fails advertisement and
rejects fail-closed with `E-UNKNOWN-FIELD` — recorded as accepted
fail-closed behaviour, not repaired: no field alias is invented.

# 5. Malformed-Request Equivalence (T-21 support)

`TestQueryProviderMalformedEquivalence` asserts that representative
malformed queries (boolean-operator rejection, registry-surface
rejection, context-missing rejection, unadvertised-field rejection)
produce **identical error surfaces** across filesystem, SQLite and
PostgreSQL. Failure semantics are provider-independent: rejection is a
property of the query document, never of the provider (D-5 §3).

End of D-3.
