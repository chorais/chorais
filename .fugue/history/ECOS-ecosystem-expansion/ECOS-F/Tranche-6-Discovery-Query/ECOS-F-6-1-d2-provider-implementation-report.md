# ECOS-F:6:1 D-2 — Provider Implementation Report

Implementation deliverable, produced under the ECOS-F:6:1 commission
(S-2 — Provider Implementations). Reports what WAS implemented: the
Read-Only Enumeration Contract is implemented across all three
certified providers with equivalent observable behaviour. No provider
was deferred; no provider carries reduced capability. Submitted for
the ECOS-F:6:1 Disposition Review; no self-acceptance occurs.

---

# 1. Basis

Commission S-2: implement enumeration for **Filesystem**, **SQLite**
and **PostgreSQL**; all providers expose equivalent observable
behaviour (AC-2..AC-4, AC-18). DI-4 is ACTIVE because this unit
touches `internal/store`: direct store tests, provider-specific
tests, negative-path tests and provider-equivalence tests are
mandatory (D-7 maps them).

# 2. Implementation Per Provider

| Provider | Mechanism | Locator | Capability declaration |
|---|---|---|---|
| Filesystem | `os.ReadDir` over `records/<class>/`; dot-prefixed entries (provider-owned atomic-write residue) skipped as non-records; any other non-record entry (directory, non-`.yaml`) is an explicit ET-1 structural failure; IDs are filename stems | `lattice/internal/store/fs/fs.go` — `(*Provider).Enumerate` | `SupportsEnumeration: true` |
| SQLite | `SELECT id FROM records WHERE class = ?`; scan failures and iteration failures are ET-1 | `lattice/internal/store/sqlite/sqlite.go` — `(*Provider).Enumerate` | `SupportsEnumeration: true` |
| PostgreSQL | `SELECT id FROM records WHERE class = $1`; scan/iteration failures ET-1 | `lattice/internal/store/postgres/postgres.go` — `(*Provider).Enumerate` | `SupportsEnumeration: true` |

Every provider follows the identical pre-flight sequence: capability
gate (`store.CheckEnumerationCapability` — ET-2 when undeclared) →
class validation (`store.ValidateEnumerationClass` — ET-1) → read →
**re-sort in Go with the shared comparator** `store.SortRecordRefs`
(no `ORDER BY` sort authority delegated to the database; D-4 §3).
Every provider returns an empty non-nil set for a class with no
records.

# 3. Observation — Case-Insensitive Storage Location (Filesystem)

The filesystem provider's record IDs are filename stems. On a
case-insensitive filesystem (macOS APFS default), two IDs that differ
only in case (`B` vs `b`) collide as storage keys: the second persist
is correctly refused ET-1 ("record already exists") because the
location cannot hold both. This is a **storage-location
characteristic, not an identity-semantics change**: `RecordRef`
identity remains case-sensitive, retrieval and validation are
unaffected, and on case-sensitive locations both records persist.
Recorded as an observation for future provider/location guidance; no
corrective action taken under this commission (finding surfacing, not
remediation). Certification test IDs were selected to avoid case-twin
collisions on the certification host.

# 4. Provider Equivalence Posture

Equivalence is measured, not asserted: the harness enumeration runner
persists the full generated corpus into each provider and compares
class populations, per-class ordered references and canonical
digests — three-way agreement over the whole corpus (D-5), plus
three-way restart equivalence after independent reopen in fresh
processes (D-6). Divergence is a conformance breach, not a provider
characteristic.

# 5. Exclusions Held

No indexing (no index structure created in any provider), no
pagination (full deterministic listing only), no mutation capability
(enumeration writes nothing in any provider), Register Revision 11
unchanged, layer-1 unchanged.
