# ECOS-F:6:0 D-2 — Query Inventory Report

Establishment deliverable, produced under the ECOS-F:6:0 Discovery &
Query Establishment commission (S-2). Establishes the authoritative
B-9 implementation inventory only: no implementation performed, no
runtime surface constructed, no provider or persistence contract
modified, no Register or layer-1 change, no governance authority
created. Evidence-backed only. Submitted for the ECOS-F:6:0
Disposition Review; no self-acceptance occurs.

---

# 1. Basis

| Input | Locator |
|---|---|
| Approved charter, B-9 scope | `ECOS-F-6-charter-revision-package/ECOS-F-6-charter.md` §Query Behaviour (B-9); M4-2, M4-4 |
| IA-04 contract §1–18 | `ECOS-F/implementation-architecture/IA-04-query-discovery-contract.md` |
| Scoped Read-Path Enumeration | Charter §Included (C-3 adopted); D-5 of this work unit |
| Realised semantics substrate | `lattice/internal/semantic` (Engine, CorpusView, Outcome); `lattice/internal/contract/gen` (sole validation authority) |
| Store error taxonomy | `lattice/internal/store/store.go` (ET-1 fail-closed / ET-2 explicit degradation) |

Repository truth (2026-11-20): no query capability exists in lattice
today (`cmd/lattice` is the declared placeholder, SI-1). All runtime
surfaces below are *planned* designations under this baseline,
realisable only under separately commissioned implementation units.

# 2. Query Behaviour Inventory (B-9)

| ID | Inventory Item | Owner | Runtime Surface | Evidence Destination | Acceptance Destination |
|---|---|---|---|---|---|
| Q9-1 | Document parsing — the IA-04 §2 canonical structure; sections FROM/USING/WHERE/SORT/LIMIT/AS (§2.2); malformed structure fail-closed | ECOS-F:6 (B-9) | Planned: query document parser (query realisation package) | Parsing fixtures (positive/negative/malformed); unit tests | CP3-C1, CP3-C2; M4-2 |
| Q9-2 | Validation & capability advertisement — unsupported sections rejected (§2.2); unsupported fields fail validation per the capability surface (§18.3); non-procedural rejection (§1.3: no variables/assignments/pipelines/control flow); no-chaining rejection (§1.4: INTO/LET/VAR/WITH/PIPELINE prohibited) | ECOS-F:6 (B-9) | Planned: query validator with declared capability surface (§18.1–18.2 model) | Negative/fail-closed fixtures for every rejected class; capability-declaration tests | CP3-C1, CP3-C2; M4-2, M4-4 |
| Q9-3 | FROM search space — search-space definition over realised persisted records; class/perspective-shaped FROM targets (§3); resolved through the Scoped Read-Path Enumeration only | ECOS-F:6 (B-9) | Planned: FROM resolution over enumeration (D-5) | Positive/negative FROM fixtures; boundary evidence (no enumeration beyond the scoped boundary) | CP3-C1, CP3-C2; M4-2 |
| Q9-4 | USING evaluation context — perspective/lens/viewer/time context (§4); required for computed-field queries (§9.3–9.4); optional for intrinsic-only queries (§4.4) | ECOS-F:6 (B-9) | Planned: evaluation-context binding consumed by the semantic Engine | USING fixtures (present/absent/required-missing fail-closed) | CP3-C1, CP3-C2 |
| Q9-5 | WHERE conjunctive filters — all filters conjunctive (§5.2); no explicit AND/OR in Version 1 (§5.3) — boolean-operator presence is invalid | ECOS-F:6 (B-9) | Planned: filter evaluation stage | Conjunctive-semantics fixtures; AND/OR rejection negative fixtures | CP3-C1, CP3-C2; M4-4 |
| Q9-6 | Filter operators — equality `=`/`!=` (§6.1); numeric `>`/`>=`/`<`/`<=` (§6.2); string `~=`/`^=`/`$=` (§6.3); set membership `in` (§6.4) | ECOS-F:6 (B-9) | Planned: operator evaluation | Per-operator positive/negative/boundary fixtures | CP3-C1, CP3-C2 |
| Q9-7 | Field classes — intrinsic (§8: envelope/contract-owned; no hydration, no context), computed (§9: context-sensitive; evaluation required), canonical query fields (§10: provider-independent, payload-derived; assertion/relationship/perspective exemplars) | ECOS-F:6 (B-9); field authority remains `internal/contract/gen` (Register Revision 11 — 43 classes / 426 fields / 259 invariants; nothing invented, E-1/E-7) | Planned: field resolution against the generated contract register + realised documents | Field-class fixtures; intrinsic/computed/canonical discrimination tests | CP3-C1, CP3-C2; M4-2 |
| Q9-8 | SORT — multi-level ordering applied in sequence (§13.3), asc/desc (§13.2); deterministic canonical ordering obligation | ECOS-F:6 (B-9) | Planned: ordering stage (shared with B8-7) | Determinism fixtures; multi-level sort tests | CP3-C2, CP3-C5; M4-4 |
| Q9-9 | LIMIT — result-size constraint (§14); internal paging/streaming is implementation freedom (§14.3); no OP-5 pagination capability constructed | ECOS-F:6 (B-9) | Planned: result truncation stage | Limit-boundary fixtures (0, exact, over) | CP3-C1, CP3-C2 |
| Q9-10 | AS output scopes — count/ids/references/headers/records/payloads/hydrated (§15.2–15.8); result-shape semantics per scope | ECOS-F:6 (B-9) | Planned: materialisation stage | Per-scope result-shape fixtures | CP3-C1, CP3-C2 |
| Q9-11 | Enumeration consumption — query evaluation consumes the Scoped Read-Path Enumeration (read-only, deterministic, ordered) and nothing beyond it | ECOS-F:6 (B-9) | Planned: consumption of the D-5 enumeration surface | Boundary fixtures (no out-of-bound access); read-only evidence | CP3-C7; M4-2 |
| Q9-12 | Failure semantics — fail-closed throughout: validation failures, unsupported fields (§18.3), missing required USING context, ET-1 structural / ET-2 degradation reuse from the realised store taxonomy; never success-shaped degradation | ECOS-F:6 (B-9) | Planned: error surface consistent with `store.Error` classes | Dark-path/fail-closed fixtures per failure class | CP3-C2; M4-4 |
| Q9-13 | Knowledge mode — knowledge queries evaluate intrinsic + computed + canonical + payload data (§17) over realised records, with evaluation via the layer-2 substrate | ECOS-F:6 (B-9) | Planned: knowledge-mode evaluation | Knowledge-mode fixtures | CP3-C1, CP3-C2 |
| Q9-14 | Registry mode — registry queries use the same document model with registry metadata filters; no payload-semantics evaluation (§16.3) | ECOS-F:6 (B-9) | Planned: registry-mode evaluation (shared with B8-8) | Registry-mode fixtures | CP3-C1, CP3-C2 |

# 3. Explicit Non-Goals Restated (inventory boundaries)

`JOIN`, `UNION`, `LET`, `INTO`, `PIPELINE`, scripting, variables,
subqueries, workflows, query reuse (IA-04 §19) — outside ECOS-F:6
semantics; their presence in any query document is a validation
failure (Q9-2), not an implemented capability. Registry federation,
mesh routing and candidate-selection heuristics are IA-04-defined
non-goals and are excluded by the charter (E-6); discovery answers
`VIS-CLASS-MESH` fail-closed.

# 4. Inventory Completeness Statement

Every IA-04 element mapped to B-9 by the approved charter (§1–18;
M4-2; M4-4) is inventoried above with owner, runtime-surface
designation, evidence destination and acceptance destination. No
query surface remains unitemised. Section-by-section IA-04 allocation
is D-3 of this work unit; the projection/shadow-field sections (§11–§12)
carry an explicit architectural-conformance disposition there.

End of D-2.
