# ECOS-F:6:1 D-1 — Enumeration Contract Report

Implementation deliverable, produced under the ECOS-F:6:1 Discovery
Infrastructure & Enumeration Foundation commission (S-1 — Read-Only
Enumeration Contract). Reports what WAS implemented: the authoritative
Read-Only Enumeration Contract exists as executable runtime code.
Submitted for the ECOS-F:6:1 Disposition Review; no self-acceptance
occurs.

---

# 1. Basis and Repository Truth

| Input | Locator |
|---|---|
| Adopted boundary | ECOS-F:6 Charter Approval Determination, Finding AP-F6-5 — Scoped Read-Path Enumeration (C-3 CLOSED) |
| Definition implemented | `ECOS-F-6-0-d5-read-path-enumeration-definition.md` (the 6:0 boundary definition this unit implements within) |
| Commission | `ECOS-F-6-1-commission-authority-act.md` — S-1, DI-4 ACTIVE, exclusions E-1..E-10 |
| Contract code | `lattice/internal/store/enumeration.go` (NEW); `lattice/internal/store/store.go` — `Store.Enumerate` interface method + `Capabilities.SupportsEnumeration` |
| Contract tests | `lattice/internal/store/enumeration_test.go` (T-1..T-3), `lattice/internal/store/fs/enumeration_test.go` (T-5) |

**Repository truth:** the contract is executable code, not
documentation. `Store.Enumerate` is an interface method with
implementations in all three certified providers; `go vet`, the unit
battery and the fresh CLI chain (`cmd/restartcheck enumerate-verify`,
`cmd/lattice enumerate`) all exercise it directly (D-6, D-7).

# 2. The Contract Surface

```go
Enumerate(class string) ([]RecordRef, error)
```

Contract semantics, as implemented and documented on the interface:

- **Per-class presence listing.** Enumeration lists the persisted
  record references of exactly one contract class, in canonical
  order. It is a resolution concern, not a conformance concern —
  matching `Exists`: stored documents are NOT revalidated by
  enumeration; retrieval revalidation still governs document access.
- **Empty set is a legitimate outcome.** A class with no persisted
  records yields an empty (non-nil) set with no error — a
  deterministic outcome, distinct from an undeclared capability,
  which is an explicit ET-2 degradation (never success-shaped).
- **Capability-declared posture (IA-01 §14).** A provider must
  declare `Capabilities.SupportsEnumeration: true`. Enumeration
  support is declared, never implied. All three certified providers
  declare it; the capability gate (`CheckEnumerationCapability`)
  degrades ET-2 otherwise.
- **Read-only, strictly additive.** Enumeration writes nothing,
  indexes nothing, paginates nothing. The only permitted write path
  in the store layer remains validated `Persist`.

# 3. Ordering Doctrine

Enumeration yields record references in **ascending byte-wise
lexicographic order by record reference** (Class, then ID) — the
**canonical enumeration order** — via the shared comparator
`store.LessRecordRef` / `store.SortRecordRefs`
(`internal/store/enumeration.go`). Every provider applies the same
comparator, so enumeration outcomes are identical across providers
for identical stored populations (D-4, D-5 evidence).

The store's enumeration order is a **deterministic evaluation input
only**: canonical result ordering for query evaluation (IA-04 §13
SORT) remains a query-evaluation responsibility and is never a store
index. No index structures are created or consulted (commission
E-5 held; OP-4 excluded).

# 4. Error Taxonomy

| Degradation | Rule | Trigger | Shape |
|---|---|---|---|
| ET-1 | `ValidateEnumerationClass` | empty class argument; class containing an unsafe component (path separators, `..`, dot-prefixed) — shapes that cannot be storage keys | explicit structural failure, never success-shaped |
| ET-2 | `CheckEnumerationCapability` | provider has not declared `SupportsEnumeration` | explicit capability degradation, never success-shaped |

The unsafe-component rule (`ContainsUnsafeComponent`) is the identical
rule the providers already apply to record-reference components —
enumeration introduces no second admission standard.

# 5. Read-Only Properties (commission S-1 shall-not list)

| Prohibited | Status |
|---|---|
| Index | NOT implemented — no index structure exists; OP-4 excluded |
| Mutate / update / delete | NOT implemented — OP-1/OP-2 excluded; enumeration touches no stored bytes |
| Paginate | NOT implemented — OP-5 excluded; full deterministic listing only |
| Sort authority in store | NOT taken — providers re-sort with the shared comparator; no `ORDER BY` sort delegation (D-4 §3) |

# 6. Commission Exclusions Honoured

E-1..E-10 held: no B-8/B-9 behaviour (enumeration is presence
listing, not discovery or query), no IA-04 execution semantics, no
ranking, no indexing, no pagination, Register Revision 11 unchanged
(`registergen -verify` PASS, D-7), layer-1 unchanged, no governance
authority created, no ECOS-F:11 generalisation (the general
enumeration capability remains routed to ECOS-F:11; only the
query-required read path was realised).
