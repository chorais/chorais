# ECOS-F:6:2 D-5 — Canonical Ordering Report

Implementation deliverable, produced under the ECOS-F:6:2 Discovery
Behaviour Implementation commission (S-6 — Canonical Discovery
Ordering). Reports what WAS implemented: discovery outputs are ordered
by the singular canonical ordering authority established in ECOS-F:6:1,
with no provider-specific ordering semantics anywhere. Submitted for
the ECOS-F:6:2 Disposition Review; no self-acceptance occurs.

---

# 1. Basis

| Input | Locator |
|---|---|
| Commission | `ECOS-F-6-2-commission-authority-act.md` — S-6; C-constraint: ordering authority singular |
| Inherited authority | ECOS-F:6:1 Finding F-2 (ADOPTED) — byte-wise `Class → ID` ordering is the sole ordering authority; shared comparator `store.LessRecordRef` / `store.SortRecordRefs` |
| Ordering code | `internal/discovery/discovery.go` Stage 6; `internal/discovery/outcome.go` — `OrderingDigest` |

# 2. Ordering Semantics, As Implemented

- **Admitted result references** are sorted by `store.SortRecordRefs`
  immediately before record build (Stage 6). The sort is **explicit**
  even though Stage-2 inputs already arrive in canonical enumeration
  order: one ordering decision, one authority, no reliance on
  provider-side arrival order.
- **Scope classes** are evaluated in canonical order (sorted at parse
  and re-sorted before the gate and enumeration) so candidate streams
  and evaluation order are deterministic regardless of request key
  order.
- **The discovery record** embeds the sorted `Result References` in
  order; the outcome payload carries the references plus an
  **ordering digest** — `sha256` over the `Class/ID\n` lines of the
  ordered set — so ordering is observable as evidence without
  interpreting record internals.
- **No provider-specific ordering semantics exist.** Discovery calls
  no provider ordering facility; the providers themselves re-sort with
  the same shared comparator (ECOS-F:6:1 D-4 posture carried forward).

# 3. Determinism Evidence

| Test | What it proves |
|---|---|
| `TestDiscoveryDeterminism` (T-15) | repeated executions on the same population produce identical records and identical ordering digests |
| `TestOrderingDigestStability` (T-13) | the digest is stable and input-order-independent over the ordered set |
| `TestDiscoveryCrossProviderOrderingEquivalence` (T-14) | a mixed, deliberately unordered scope submission yields the same ordering digest across Filesystem, SQLite and PostgreSQL |
| `TestDiscoveryProviderEquivalence` (T-9..T-12) | byte-identical outcome payloads (hence identical embedded ordering) across all three providers for five case shapes |
| Restart chain `discovery-compare` (T-24) | the discovery estate — including ordering — agrees across all three provider pairs after restart |

The M4-1/M4-2/M4-4 ordering obligations identified in the charter are
satisfied by the singular authority, and the ordering rules become
certification obligations under CP-3 exactly as planned in
`ECOS-F-6-0-d7-cp3-planning-matrix.md`.

# 4. Boundary Preservation

Canonical ordering remains an **evaluation concern, not an indexing
concern**: no index is created, consulted or owned (E-3 held); ordering
is a deterministic output property, not a store structure. The general
enumeration/ordering capability beyond the query-required read path
remains routed to ECOS-F:11.
