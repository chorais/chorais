# ECOS-F:6:0 D-3 — IA-04 Conformance Matrix

Establishment deliverable, produced under the ECOS-F:6:0 Discovery &
Query Establishment commission (S-3). Establishes the complete
IA-04 → Behaviour → Runtime Surface → Test Obligation → Certification
Obligation mapping only: no implementation performed, no runtime
surface constructed. No IA-04 clause is left unallocated; no
implementation inference is deferred to later work units beyond
realising the designated surfaces. Submitted for the ECOS-F:6:0
Disposition Review; no self-acceptance occurs.

---

# 1. Basis and Notation

Contract: `ECOS-F/implementation-architecture/IA-04-query-discovery-contract.md`
(Version 1, sections §1–§18 plus Findings and Explicit Non-Goals).

Column key:

- **Behaviour** — inventory item from D-1 (B8-*) / D-2 (Q9-*).
- **Runtime Surface** — planned designation under this baseline
  (nothing constructed by this work unit). "Architectural (no-op)" =
  conformance achieved by not constructing the surface, with tests
  proving the absence posture.
- **Test Obligation** — the executable verification that must exist at
  the implementation unit (unit + behavioural corpus fixtures).
- **Certification Obligation** — CP-3 component(s) the evidence feeds.

# 2. Matrix (§1–§18)

| IA-04 Clause | Behaviour | Runtime Surface | Test Obligation | Certification Obligation |
|---|---|---|---|---|
| §1.1 Query principle (search space + evaluation rules + output expectations; not workflows) | Q9-1, Q9-2 | Query document model + validator (planned) | Workflow-shaped documents rejected; declarative documents accepted | CP3-C2 |
| §1.2 Discovery = Query (shared document model; distinction is target provider and cardinality) | B8-1, B8-2, Q9-1 | Shared document model consumed by discovery pipeline (planned) | Same document parses for both modes; mode distinction verified | CP3-C1, CP3-C2 |
| §1.3 Non-procedural (no variables, assignments, pipelines, control flow) | Q9-2 | Validator (planned) | Each prohibited construct rejected fail-closed | CP3-C2; M4-4 |
| §1.4 No query chaining (INTO/LET/VAR/WITH/PIPELINE excluded; independent execution) | Q9-2 | Validator (planned) | Chaining-keyword rejection fixtures | CP3-C2; M4-4 |
| §2.1–2.2 Canonical structure; supported sections FROM/USING/WHERE/SORT/LIMIT/AS; additional sections require architecture approval → not present, hence invalid | Q9-1, Q9-2 | Parser + validator (planned) | Positive parse per section; unknown-section rejection | CP3-C1, CP3-C2 |
| §3 FROM (search space; registry §3.2 and knowledge §3.3 examples) | Q9-3, B8-2 | FROM resolution over Scoped Read-Path Enumeration (planned) | FROM resolution fixtures; out-of-boundary FROM rejected | CP3-C1, CP3-C2; M4-2 |
| §4 USING (evaluation context; §4.2 perspective/lens/time/viewer; §4.3 computed-field influence; §4.4 optionality) | Q9-4 | Evaluation-context binding into semantic Engine (planned) | Context present/absent; required-context missing → fail-closed | CP3-C2 |
| §5 WHERE (§5.2 conjunctive; §5.3 no AND/OR in v1) | Q9-5 | Filter stage (planned) | Conjunctive narrowing fixtures; AND/OR rejection | CP3-C2; M4-4 |
| §6 Filter operators (`=`, `!=`, `>`, `>=`, `<`, `<=`, `~=`, `^=`, `$=`, `in`) | Q9-6 | Operator evaluation (planned) | Per-operator positive/negative/boundary fixtures incl. escaping interplay with §12 | CP3-C1, CP3-C2 |
| §7 Field types (four classes) | Q9-7 | Field resolution vs generated contract register (planned) | Class-discrimination tests | CP3-C1 |
| §8 Intrinsic fields (§8.1 id/type/created/modified/version/lifecycle/storageClass exemplars; §8.2 no hydration, no context) | Q9-7 | Intrinsic-field resolution from realised envelope + contract register (planned; fields exist only where Register Revision 11 defines them — nothing invented, E-1/E-7) | Intrinsic-only query executes without USING; per-class intrinsic availability from the register | CP3-C1, CP3-C2; M4-2 |
| §9 Computed fields (§9.1–9.3 context-sensitive; §9.4 evaluation-context rule) | Q9-4, Q9-7, B8-5 | Computed-field evaluation via semantic Engine + trust/visibility consumption (planned; Trust Never Cached preserved) | Computed query without required context → fail-closed; with context → evaluated at use, never cached | CP3-C2, CP3-C7; M4-3 |
| §10 Canonical query fields (§10.1–10.2 provider-independent, payload-derived; §10.3 assertion exemplars; §10.4 relationship exemplars; §10.5 perspective exemplars; §10.6 queryable without full hydration where practical) | Q9-7 | Canonical-field resolution from realised payload-derived surfaces (planned) | Canonical-field query fixtures per exemplar family; no payload-authority override | CP3-C1, CP3-C2 |
| §11 Query projections / shadow fields (§11.2 implementation-specific; §11.3 projection never authoritative; §11.5 Projection not Index; §11.7 lightweight representation) | Q9-11 | **Architectural (no-op):** ECOS-F:6 realises querying via bounded enumeration over realised documents; no projection store, shadow-field serialisation, secondary index or generated column is constructed (would be OP-4-adjacent → E-4/ECOS-F:11) | Negative tests: no projection artefacts written (read-only, non-mutation evidence); payload authority untouched | CP3-C4, CP3-C7 |
| §12 Shadow-field escaping (backslash; §12.4 parse escapes before extraction) | Q9-2 | **Architectural (no-op):** no shadow-field representation is parsed or produced by ECOS-F:6; escaping rules apply only if/when a projection surface is authorised elsewhere | Operator/filter value tests include `\;`/`\=`/`\\` literals treated as data, parsed per YAML contract | CP3-C4 |
| §13 SORT (§13.2 asc/desc; §13.3 multi-level in sequence) | Q9-8, B8-7 | Ordering stage in evaluation (planned; canonical ordering in evaluation, not via store indexing) | Multi-level sort fixtures; deterministic repeated execution | CP3-C2, CP3-C5; M4-4 |
| §14 LIMIT (§14.3 internal paging/streaming freedom; no OP-5 capability) | Q9-9 | Result truncation (planned) | Limit boundary fixtures (0, exact, over) | CP3-C1, CP3-C2 |
| §15 Output scopes (count/ids/references/headers/records/payloads/hydrated) | Q9-10 | Materialisation stage (planned) | Per-scope shape fixtures; cost-difference evidenced (headers vs records) | CP3-C1, CP3-C2 |
| §16 Registry discovery (§16.1 same model; §16.2 registry filters; §16.3 no payload semantics) | Q9-14, B8-8 | Registry-mode evaluation (planned); mesh/federation execution excluded (IA-04 non-goals; charter E-6; IA-09) | Registry-filter fixtures; payload-semantics absence verified; `VIS-CLASS-MESH` fail-closed dark path | CP3-C1, CP3-C2, CP3-C7 |
| §17 Knowledge queries (§17.1 same model; §17.2 all field classes + payload, subject to provider capabilities) | Q9-13 | Knowledge-mode evaluation over realised records (planned) | Knowledge-mode fixtures across field classes | CP3-C1, CP3-C2 |
| §18 Query capability advertisement (§18.1–18.2 expose supported capabilities; §18.3 unsupported fields fail validation) | Q9-2 | Capability declaration exposed by the query realisation (planned) | Capability-declaration tests; unsupported-field rejection per declared surface, fail-closed | CP3-C2; M4-2, M4-4 |
| IA-04 Findings (IA-04.1–IA-04.10) | Derived from the rows above | — | Each finding covered by the row(s) it summarises | Per rows above |
| IA-04 §19 Explicit non-goals (JOIN/UNION/LET/INTO/PIPELINE/scripting/variables/subqueries/workflows/query reuse) | Q9-2 (rejection) | Validator (planned) | Non-goal-keyword rejection fixtures | CP3-C2 |

# 3. Allocation Completeness Statement

Every IA-04 section §1–§18, every recorded finding (IA-04.1–IA-04.10)
and the explicit non-goals are allocated above. Two sections carry an
explicit architectural (no-op) disposition rather than a construction
obligation:

- **§11 (projections/shadow fields)** — ECOS-F:6's query realisation
  consumes realised documents through the Scoped Read-Path
  Enumeration; projections are provider optimisation surfaces whose
  construction is neither required for conformance (§11.2 makes them
  implementation-specific; §11.5 makes them Projection, not Index) nor
  authorised here (E-4; OP-4 → ECOS-F:11). Conformance = the
  architectural rules (projection never authoritative; payload
  authoritative) are honoured by absence, evidenced by read-only and
  non-mutation tests.
- **§12 (shadow-field escaping)** — applies to a shadow-field
  representation ECOS-F:6 does not construct; allocated as no-op with
  value-literal handling covered under operator/filter tests.

No clause is unallocated; no later work unit must re-derive where any
IA-04 obligation lands.

End of D-3.
