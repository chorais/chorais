# D5 — Duplicate and Conflict Assessment

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-MVP-RESIDUAL-CONCERNS-REGISTER-01 · **Deliverable:** D5 (commission §7)
**Programme:** Chorais MVP Execution Realisation · **Tranche:** CHORAIS-MVP-ER-01 · **Executor:** Zed · **Date:** 2026-12-14
**Classification:** Read-only reconciliation assessment. No duplicates were created and no conflict was resolved by this register; conflicts are **flagged for Authority disposition** (RC-AC-07, RC-AC-10, commission §9).

## 1. Duplicate assessment — no duplicates created

**RC-AC-07 SATISFIED.** The register introduced **zero new future-concern records**:

- Every concern with an authoritative identifier (RC-I11-1, RC-P4-1, RC-WS4-1..6, RC-FCP-1A/1B/parent, C-7b, C-8a, C-8b, RC-WS3A-1/2/5, MVP-GOV1-01) retains its existing identifier; none was invented or renamed.
- Concerns without formal IDs (aggregate-body invocation, Level-S participant work, tree-sitter aggregate strategy) were registered under their carried programme-history designations with explicit "No formal ID" field entries — no synthetic identifiers were minted.
- The ten NONE FOUND concerns (D3 §3) were **not** duplicated into `.fugue/future/`; their authoritative records remain where they are (programme history, WS-4 register, WS3-A deliverables, MVP-GOV1-01 records).
- The FCQR was not given any new row, and no existing FCQR row was forked or shadowed.

## 2. Conflicts and conflict-adjacent findings found

### 2.1 C-7b routing/record mismatch (R-09) — FLAGGED FOR AUTHORITY

The C7A closure instruments route C-7b "**→ FCQR Stream G**", but **no dedicated FCQR Stream G row for C-7b exists** in `.fugue/future/fcqr/INDEX.md`; the concern appears only via Disposition-Log mentions. This is a routing-language/record mismatch.

- **Not corrected here**: creating the missing row would be an FCQR-ownership act (RC-AC-06); the register records the catalogue position in R-09's Fugue-reference field instead.
- **Authority options** (recorded as decision inputs only): (a) direct an FCQR currency pass adding the row; (b) confirm the by-reference routing through the C7A ledger suffices.

### 2.2 Two distinct tree-sitter concerns — MUST NOT BE CONFLATED

Research verified that **two separate concerns** circulate under similar "tree-sitter" language:

1. **RC-WS4-6 tree-sitter timeout alignment** — the `timeout_clause` mirror; **DONE** (executed as part of the authorised RC-WS4-6 language commission's tree-sitter alignment, re-freeze green 2026-12-14).
2. **Tree-sitter aggregate strategy** (R-18) — the `strategy` clause mirror; **OPEN** (RC-FCP-1A D16 residual 1; a `strategy` form still parses as ERROR in tree-sitter-chord).

The register records them separately (R-06 vs R-18) and D4 keeps their gates distinct. Any successor reading "tree-sitter alignment" must verify which of the two is meant.

### 2.3 MVP-GOV1-01 vs the historical GOV programme — identifier separation preserved

`.fugue/future/gov/` (GC-01..07) is a **different, historical programme lineage**. MVP-GOV1-01 (R-15) is the **CHORAIS-MVP-ER-01** concern "Binding-Level Governance and Admission", created by the AD-12 designation and clarified by the identifier-mapping instrument (**GOV-1 → MVP-GOV1-01**, 2026-12-14).

- The mapping note is preserved and repeated in R-15's fields.
- MVP-GOV1-01 was deliberately excluded from the historical `gov/` lineage; no cross-linkage or merging was performed.
- No action required beyond the standing mapping note; flagged here so successors do not route MVP governance concerns to the retired GOV programme.

### 2.4 Shared FCQR parent row for the RC-FCP-1 split (R-07/R-08/R-19)

RC-FCP-1A and RC-FCP-1B both resolve through the single FCQR Stream G row `RC-FCP-1`, whose split disposition and the preserved underlying record carry the actual state. This is **by design** (split addendum), not a conflict, but successors must not read the single row as a single unresolved item: 1A is implementation-accepted with preservation carried, 1B is open deferred, and the parent posture is Authority-reserved (D4).

### 2.5 FCQR row staleness (documentary lag, not a record conflict)

The FCQR Stream G rows for C-8a, C-8b, and RC-FCP-1A pre-date 2026-12-14 events (WS3-A implementation acceptance, WS3-B commission recording). Under the FCQR **by-reference rule**, the underlying records govern; the rows lag only the catalogue surface. Flagged in D3 §4 as a possible Authority-directed currency pass; **not corrected** here.

### 2.6 Distinct-but-adjacent WS3-A concerns — no conflation risk found

RC-WS3A-1 (stage identity ergonomics → WS3-B), RC-WS3A-2 (binding-root permission authoring → MVP-GOV1-01), and RC-WS3A-5 (fixture corpus → discharged) are kept as three separate register entries with distinct destinations and gates, matching the acceptance disposition's §5 routing exactly.

## 3. Outcome

- **Duplicates created: none** (RC-AC-07 satisfied).
- **Conflicts corrected: none** — all corrections are Authority-owned.
- **Conflicts flagged: one genuine** (C-7b routing/row mismatch, §2.1) plus four documentary cautions (§2.2–§2.5).
- **No FCQR ownership overwritten** (RC-AC-06); **no historical records altered** (RC-AC-08); **authority-reserved decisions remain explicit** (RC-AC-09).

End of D5.
