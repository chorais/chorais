# ECOS-F:6:0 D-5 — Read-Path Enumeration Definition

Establishment deliverable, produced under the ECOS-F:6:0 Discovery &
Query Establishment commission (S-5). Establishes the execution
boundaries of the Authority-adopted Scoped Read-Path Enumeration
(ECOS-F:6 Charter Approval Determination, Finding AP-F6-5 — ownership
boundary: Read-Path Enumeration Required For Query → ECOS-F:6;
General Enumeration Capability → ECOS-F:11). Definition only: no
enumeration capability is constructed by this work unit (commission
E-4); no provider is modified (commission E-5). Submitted for the
ECOS-F:6:0 Disposition Review; no self-acceptance occurs.

---

# 1. Basis and Repository Truth

| Input | Locator |
|---|---|
| Adopted boundary | Charter §Included — Scoped Read-Path Enumeration (C-3 adopted) |
| Store contract (IA-01 §14) | `lattice/internal/store/store.go` — `Store` interface: `Capabilities`, `Persist`, `Retrieve`, `Exists`; `RecordRef{Class, ID}`; ET-1/ET-2 taxonomy |
| Providers | `internal/store/fs`, `internal/store/sqlite`, `internal/store/postgres` |
| M-4 requirement | M4-2 — query executes within the Scoped Read-Path Enumeration boundary |
| SD-1 / DI-4 | SI-3 carriage; charter Design Inputs DI-4 |

**Repository truth:** no enumeration operation exists in the `Store`
interface or in any provider today. The capability defined here is a
boundary designation; its construction belongs to future
serial-commissioned implementation units. This definition is the
authoritative boundary those units implement within.

# 2. Ownership

| Element | Owner |
|---|---|
| The minimal, deterministic, ordered, read-only enumeration capability over realised persisted records that query evaluation requires | **ECOS-F:6** |
| General enumeration capability — any generalisation beyond the query-evaluation requirement | **ECOS-F:11** (O-1, NOT OPENED) |
| OP-1 (update), OP-2 (delete), OP-4 (indexing), OP-5 (pagination) | **ECOS-F:11** (charter E-4) — preserved |

# 3. Capability Shape (boundary designation)

The Scoped Read-Path Enumeration is a **read-only listing surface over
stored records**: for a given contract class (or across classes where
the query document requires), produce the set of persisted record
references — and, where evaluation requires, the persisted documents —
without mutation, without ordering guarantees delegated to the store
beyond determinism, and without index structures.

Boundary properties the implementation shall satisfy:

| Property | Requirement |
|---|---|
| Read-only | No mutation semantics of any kind; the operation writes nothing (B-12 preserved) |
| Deterministic | Repeated executions over an unchanged corpus yield identical listings (evidence stability) |
| Ordered | A deterministic, documented per-provider iteration order (e.g. canonical lexicographic by `RecordRef`); canonical result ordering remains a query-evaluation responsibility (IA-04 §13), never store indexing (OP-4 excluded) |
| Minimal | Only what query evaluation requires; no projection stores, no secondary indexes, no generated columns (IA-04 §11 no-op posture, D-3) |
| Fail-closed | Unsupported enumeration is ET-2 explicit degradation, never success-shaped; structural non-conformance is ET-1 |
| Capability-declared | Enumeration support is declared, not implied (IA-01 §14 capability model posture) |

# 4. Interface Implication (repository-truth finding)

Realising this capability requires extending the realised `Store`
interface (`internal/store/store.go`) and all three providers
(`fs`, `sqlite`, `postgres`). Consequences recorded now, binding at
the implementation unit:

1. **DI-4 TRIGGERED** — modification of `internal/store` makes direct
   provider tests mandatory (OBS-V-01-F). The rule is carried as a
   live obligation, not presumed inapplicable (charter DI-4 posture).
2. **SD-1 MANDATORY** — store read semantics change; the SD-1 restart
   chain shall be re-executed on all certified providers
   (Filesystem, SQLite, PostgreSQL), mandatory, never assumed
   (CP3-C6; SI-3). The R-1 PostgreSQL-availability precondition
   (reachable local maintenance server; `LATTICE_PG_BASE_DSN`
   override) carries with SD-1.
3. **Layer-1 unchanged** — `internal/contract/gen` and Register
   Revision 11 are untouched by enumeration (E-1/E-7); validation
   authority remains the generated layer exclusively.
4. **Provider semantics preserved** — Persist/Retrieve/Exists
   behaviour and the WP-04 envelope are unmodified; enumeration is
   additive read-path capability only.

# 5. Ordering Requirements

1. Enumeration iteration order shall be deterministic and documented
   per provider (fresh-roots equivalence at CP3-C6 depends on it).
2. Canonical result ordering (IA-04 §13 SORT) is satisfied **within
   query evaluation**, not via store indexing — the store's
   enumeration order is an evaluation input, never a sort authority.
3. Ordering shall not require provider-side index structures (OP-4
   excluded).

# 6. Read-Only Constraints

1. No update, delete, upsert or TTL semantics — OP-1/OP-2 excluded.
2. No index, projection or materialised-view maintenance — OP-4
   excluded; IA-04 §11/§12 no-op posture holds.
3. No pagination capability — OP-5 excluded (LIMIT is evaluation-side,
   IA-04 §14).
4. The only permitted write path in ECOS-F:6 remains realised,
   validated `Persist` (discovery-record round-trip, B8-3).

# 7. OP Routing Confirmation

| Operation | Status | Destination |
|---|---|---|
| OP-1 (update) | **EXCLUDED** | ECOS-F:11 — preserved |
| OP-2 (delete) | **EXCLUDED** | ECOS-F:11 — preserved |
| OP-4 (indexing) | **EXCLUDED** | ECOS-F:11 — preserved |
| OP-5 (pagination) | **EXCLUDED** | ECOS-F:11 — preserved |

No generalisation of enumeration beyond the query-evaluation
requirement is authorised; any such generalisation routes to
ECOS-F:11 (General Enumeration Capability), NOT OPENED.

# 8. SD-1 Implications (summary)

Wherever the implementation unit modifies store read semantics:

- SD-1 restart validation executes on **all three certified providers**
  with fresh storage roots and fresh processes (ECOS-F:5:V-01
  discipline; no provider exclusion; no inherited result reuse);
- three-way provider equivalence and three-way restart equivalence
  are re-evidenced for the enumeration and query surfaces;
- the R-1 PostgreSQL-availability precondition status is recorded in
  the execution evidence;
- DI-4 direct provider tests accompany the change as mandatory
  design-input execution.

End of D-5.
