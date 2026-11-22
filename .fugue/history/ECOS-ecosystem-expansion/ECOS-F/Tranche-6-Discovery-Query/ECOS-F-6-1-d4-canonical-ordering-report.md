# ECOS-F:6:1 D-4 — Canonical Ordering Report

Implementation deliverable, produced under the ECOS-F:6:1 commission
(S-4 — Canonical Ordering Foundation). Reports what WAS implemented:
deterministic ordering semantics across all three certified providers,
as required by M4-1, M4-2 and M4-4. The resulting rules become
certification obligations under CP-3. Submitted for the ECOS-F:6:1
Disposition Review; no self-acceptance occurs.

---

# 1. The Rule

**Canonical enumeration order: ascending byte-wise lexicographic by
record reference — Class first, then ID.**

Implemented once, shared by every provider:

```go
func LessRecordRef(a, b RecordRef) bool {
    if a.Class != b.Class { return a.Class < b.Class }
    return a.ID < b.ID
}
```

Locator: `lattice/internal/store/enumeration.go`
(`LessRecordRef`, `SortRecordRefs`).

Byte-wise comparison (Go `<` on strings) means the total order is
`digits < uppercase < lowercase` and is stable across runtimes,
locales and collations — no collation-sensitive ordering is taken
anywhere.

# 2. Where Ordering Is Applied

| Provider | Storage read | Ordering authority |
|---|---|---|
| Filesystem | `os.ReadDir` (directory order — NOT ordered) | `store.SortRecordRefs` in Go |
| SQLite | `SELECT id FROM records WHERE class = ?` (no `ORDER BY` sort semantics relied upon) | `store.SortRecordRefs` in Go |
| PostgreSQL | `SELECT id FROM records WHERE class = $1` (no `ORDER BY`) | `store.SortRecordRefs` in Go |

Every provider re-sorts in Go with the single shared comparator.
**No database `ORDER BY` is used as a sort authority**: database
collations are locale-dependent and would silently break
cross-provider byte-for-byte comparability. The sort happens after
the read, in one place, under one rule.

# 3. Doctrine Alignment (ECOS-F:6:0 D-5)

The 6:0 Read-Path Enumeration Definition fixed the boundary: the
store's enumeration order is a **deterministic evaluation input
only**; canonical result ordering for query evaluation (IA-04 §13
SORT) remains a query-evaluation responsibility. This unit
implements exactly that: the store yields a deterministic, canonical
input ordering and takes no evaluation or index authority. No index
structure exists or is consulted.

# 4. Evidence

- **T-2 / T-11 (unit + cross-provider determinism):**
  `internal/store/enumeration_test.go` pins comparator boundaries
  (digit/uppercase/lowercase bands, class-then-ID tie-breaks) and
  determinism under repeated enumeration.
- **T-9 / T-10:** the harness equivalence runner measures the full
  generated corpus through all three providers — identical class
  populations, identical per-class ordered references, identical
  canonical SHA-256 digests (D-5).
- **T-15:** three-way restart equivalence — identical canonical
  enumeration order after independent reopen, in fresh processes,
  measured by `CompareEnumerationReports` (D-6).
- **CLI surface:** `lattice enumerate` prints references in the
  canonical order; `restartcheck enumerate-verify` asserts
  `canonical=PASS` per class.

# 5. CP-3 Handoff

The canonical order is now an executable, measured property. Under
CP-3 it becomes a certification obligation: CP3-C5 (query
result-shape semantics) and CP3-C6 (provider equivalence) will
certify against this order as the deterministic evaluation input.
The rule, its locator and its verification machinery are recorded
here as the certification input.
