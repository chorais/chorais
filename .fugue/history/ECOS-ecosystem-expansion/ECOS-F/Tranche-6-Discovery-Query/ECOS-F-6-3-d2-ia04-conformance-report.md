# ECOS-F:6:3 D-2 — IA-04 Conformance Report

Implementation deliverable, produced under the ECOS-F:6:3 Query
Behaviour Implementation commission (S-1, AC-6..AC-8). Reports the
clause-by-clause realisation of IA-04 §1–§18 against the authoritative
allocation matrix recorded by ECOS-F:6:0 D-3. Every realised clause is
traceable to code, tests and evidence; §11 and §12 are realised as the
allocated architectural no-ops with executable non-mutation evidence;
no clause is unimplemented and none is silently omitted. Submitted for
the ECOS-F:6:3 Disposition Review; no self-acceptance occurs.

---

# 1. Basis

| Input | Locator |
|---|---|
| Contract | `ECOS-F/implementation-architecture/IA-04-query-discovery-contract.md` (Version 1, §1–§18 + Findings + Explicit Non-Goals) |
| Allocation authority | `ECOS-F-6-0-d3-ia04-conformance-matrix.md` (Behaviour Q9-1..Q9-14 → Runtime Surface → Test Obligation → Certification Obligation) |
| Realisation | `lattice/internal/query/` (parse: `request.go`; evaluation: `evaluate.go`; pipeline: `query.go`; materialisation: `outcome.go`) |
| Tests | `query_test.go` (T-1..T-3 clause verification), `provider_test.go` (cross-provider conformance) |

# 2. Conformance Matrix — Realisation Status

| IA-04 Clause | 6:0 Allocation | 6:3 Realisation | Evidence (test / mechanism) |
|---|---|---|---|
| §1.1 Query principle (declarative; not workflows) | Q9-1, Q9-2 | Realised: closed section model; workflow constructs fail ET-1 | `TestQueryParseMalformed` (`into:`, `let:`, `pipeline:` chaining-keyword cases) |
| §1.2 Discovery = Query (shared document model) | B8-1, Q9-1 | Realised: the same IA-04 section model drives both modes; the distinction is ownership, not syntax — discovery's parse rejects IA-04 keys, query owns them | 6:2 `TestQueryShapedRequestRejected` posture inverted by this unit's parse surface; `TestQueryParseValid` |
| §1.3 Non-procedural | Q9-2 | Realised: no variables, assignments, control flow; any non-section key fails closed | closed key set `{from, using, where, sort, limit, as}`; `TestQueryParseMalformed` |
| §1.4 No query chaining | Q9-2 | Realised: INTO/LET/VAR/WITH/PIPELINE keywords rejected at parse | `TestQueryParseMalformed` chaining cases |
| §2.1–2.2 Canonical structure; sections FROM/USING/WHERE/SORT/LIMIT/AS | Q9-1, Q9-2 | Realised: closed key set, duplicate keys rejected, unknown keys rejected | `TestQueryParseValid`; `TestQueryParseMalformed` |
| §3 FROM (registry §3.2 / knowledge §3.3) | Q9-3 | Knowledge mode realised: register class names and `assertion://**`/`assertion://*` schemes resolve at construction from the register; FROM classes deduplicated and canonicalised | `TestQueryFromSchemes`; registry-mode disposition below (§16 row) |
| §4 USING (§4.2 schemes; §4.3 computed-field influence; §4.4 optionality) | Q9-4 | Realised: closed scheme set `perspective, lens, time, viewer`; context bound into the semantic engine; computed fields without their required context fail closed | `E-EVALUATION-CONTEXT` on trust-without-using; `TestQueryTrustConsumption` |
| §5 WHERE (§5.2 conjunctive; §5.3 no AND/OR) | Q9-5 | Realised: conjunctive narrowing, Stage 5; AND/OR rejected (`E-BOOLEAN-OPERATOR`) | `TestQueryParseMalformed` AND/OR cases; `TestQueryFilterOperators`; Stage 5 in D-1 §3 |
| §6 Filter operators (`= != > >= < <= ~= ^= $= in`) | Q9-6 | Realised: all ten operators with numeric-when-both-numeric comparison, else byte-wise; membership `in [a,b,c]` requires the bracketed list; escaped comparison characters are treated as data (§12 posture) | `TestQueryFilterOperators` positive/negative/boundary cases; escape set tested at parse |
| §7 Field types | Q9-7 | Realised: field resolution is register-authoritative — intrinsic keys (§8), computed keys (§9) and advertised class fields (§18), matched case-insensitively to register field names; no alias is invented | `TestQueryParseMalformed` unadvertised-field cases; advertisement built from `classFields` |
| §8 Intrinsic fields (id, type) | Q9-7 | Realised: `id` and `type` resolve from the realised envelope (§8.2: no hydration, no context); intrinsic keys register before class fields so `Id`/`Type` filters evaluate the envelope identity/class | `TestQueryFilterOperators` id/type rows; `evaluate.go` intrinsic resolution |
| §9 Computed fields (§9.4 evaluation-context rule) | Q9-4, Q9-7 | Realised: `trust` computed at use through the behaviour runtime ASSESS surface with a USING viewer context; positive resolution detected by the `TRUST-USE-DECISION` proposal — never inferred from outcome absence; without context → fail-closed | D-4 §3; `TestQueryTrustConsumption`, `TestQueryTrustNoCache`, `TestQueryTrustFailClosedBoundaries` |
| §10 Canonical query fields | Q9-7 | Realised: payload-derived canonical fields resolve through the advertisement (register field names, case-insensitive); payload authority untouched | `TestQueryFilterOperators` canonical-field rows |
| §11 Projections / shadow fields | Q9-11 — **architectural no-op** | Realised by absence: no projection store, shadow-field serialisation, secondary index or generated column exists; §11.2/§11.5 rules honoured by construction | `TestQueryNonMutation` — enumerates every register class before and after query executions; population byte-stable; no artefacts written |
| §12 Shadow-field escaping | Q9-2 — **architectural no-op** | Realised by absence: no shadow-field representation is parsed or produced; comparison-value escaping treated as data at parse (backslash skips two characters) | escape cases in `TestQueryParseMalformed`; §11 evidence covers the absence posture |
| §13 SORT (§13.2 asc/desc; §13.3 multi-level) | Q9-8 | Realised: multi-level sort, first key primary, ties fall through to the canonical store comparator — one ordering authority, provider-independent | `TestQuerySortAndLimit` multi-level + tiebreak rows; Stage 6 |
| §14 LIMIT (§14.3 no OP-5 capability) | Q9-9 | Realised: post-ordering truncation; `limit: 0` → empty deterministic result; negative values fail closed; no paging/streaming capability constructed | `TestQuerySortAndLimit` boundary rows |
| §15 Output scopes | Q9-10 | Realised: all seven shapes with contracted content (D-1 §5); `count` omits the results key entirely; empty renders `[]` | `TestQueryResultShapes` — every shape asserted |
| §16 Registry discovery | Q9-14 | **Fail-closed disposition:** knowledge mode is the ECOS-F:6 realisation; registry targets (`chorais://…`, `plugins://…`) fail closed with `E-REGISTRY-SURFACE` — registry-mode evaluation is a platform surface outside the Scoped Runtime Invocation Surface and is not silently expanded into (E-1, charter C-2 exclusions) | `TestQueryRegistrySurfaceFailClosed` |
| §17 Knowledge queries | Q9-13 | Realised: knowledge mode across intrinsic, computed, canonical and advertised field classes over realised records | `TestQueryEndToEnd`, `TestQueryFilterOperators`, `TestQueryTrustConsumption` |
| §18 Capability advertisement (§18.3 unsupported fields fail validation) | Q9-2 | Realised: advertisement = FROM classes' register-declared fields plus `id`/`type`/`trust`; lowercase advertisement key maps to the canonical register field name; no lowercase alias is invented — field authority is the register, matched case-insensitively; unadvertised fields fail closed (`E-UNKNOWN-FIELD`) | advertisement construction in `request.go`; `TestQueryParseMalformed` unadvertised cases |
| IA-04 Findings (IA-04.1–IA-04.10) | Derived | Covered by the rows above | per rows |
| §19 Explicit non-goals (JOIN/UNION/…/query reuse) | Q9-2 (rejection) | Realised: non-goal keywords fail closed at parse | `TestQueryParseMalformed` chaining-keyword cases |

# 3. Allocation Completeness Statement

Every IA-04 section §1–§18, every recorded finding and the explicit
non-goals are realised or explicitly dispositioned above. The two
architectural no-ops allocated at ECOS-F:6:0 (§11, §12) are realised by
absence with executable non-mutation evidence rather than by silent
omission. §16 is realised as an explicit fail-closed surface rather than
a registry-mode evaluation — recorded here as a realisation disposition
for the Authority's Disposition Review, consistent with the Scoped
Runtime Invocation Surface (charter C-2) and the ECOS-F:7/8/10/11
ownership boundaries.

No clause is unimplemented; no implementation inference is deferred.

End of D-2.
