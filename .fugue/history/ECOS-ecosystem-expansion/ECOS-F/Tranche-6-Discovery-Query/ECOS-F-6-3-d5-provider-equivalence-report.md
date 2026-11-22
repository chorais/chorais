# ECOS-F:6:3 D-5 — Provider Equivalence Report

Implementation deliverable, produced under the ECOS-F:6:3 Query
Behaviour Implementation commission (S-3..S-6 support, AC-19..AC-24).
Reports the provider-equivalence evidence for B-9 query execution:
identical seeds, identical requests and byte-identical outcomes across
Filesystem, SQLite and PostgreSQL, including filter semantics,
canonical ordering, trust consumption posture and failure semantics.
Submitted for the ECOS-F:6:3 Disposition Review; no self-acceptance
occurs.

---

# 1. Basis

| Input | Locator |
|---|---|
| Commission | AC-19..AC-23, T-18..T-22 |
| Equivalence measure | Byte equality of outcome payloads — the query outcome surface carries no timestamp and persists no record, so byte identity is the strictest equivalence measure |
| Tests | `lattice/internal/query/provider_test.go` (`TestQueryProviderEquivalence`, `TestQueryProviderMalformedEquivalence`); unit-level `TestQueryDeterminism` |

# 2. Equivalence Cases (T-18..T-20)

Every provider receives the identical seed population (assertion,
collection, relationship and engram positives plus the trust-posture
positive) and executes the identical request set:

| Case | Request surface | What it proves equivalent |
|---|---|---|
| `full-union-ids` | Four-class FROM union, `as: ids` | Union enumeration order, visibility denial posture (relationship/engram gate refusal), canonical ordering of ids |
| `filtered-references` | Two-class FROM, intrinsic `type` filter, `id asc` sort, `as: references` | Conjunctive filter semantics and reference shape across providers |
| `multi-sort-headers` | Multi-level sort (`type asc`, `id desc`) with `limit: 10`, `as: headers` | §13 multi-level sort determinism, §14 truncation, header shape |
| `trust-count` | `using: [viewer://ecos-f]`, `where: [trust=None]`, `as: count` | Trust consumption posture: the fixture posture's subject is itself, so every realised assertion resolves None and the count is corpus-determined — identical across providers |
| `payload-shapes` | Scheme FROM (`assertion://*`), `as: payloads` | Knowledge-scheme resolution and payload materialisation |

**Result: all five outcome payloads are byte-identical across
filesystem, SQLite and PostgreSQL** (`TestQueryProviderEquivalence`).
The test asserts each outcome carries its `query_sha256` request
identity before comparing.

# 3. Failure-Semantics Equivalence (T-21 support)

`TestQueryProviderMalformedEquivalence` executes four representative
malformed queries per provider — boolean-operator rejection,
registry-surface rejection, missing evaluation context, unadvertised
field — and asserts the **error strings are identical** across all
three providers. Rejection is a property of the query document, never
of the provider (D-3 §5).

# 4. Ordering Equivalence (T-22)

Because the outcome embeds results in canonical order, byte equality
subsumes ordering equivalence: the singular ordering authority
(`store.LessRecordRef` as the final tiebreak, D-1 §3 Stage 6) produces
one ordering across all providers. No provider-specific ordering logic
exists in the query package; the 6:1 Finding F-2 canonical-ordering
handoff is honoured unchanged.

# 5. Determinism

`TestQueryDeterminism` re-executes an identical multi-class,
multi-shape query and asserts byte-identical outcomes. Combined with
the outcome surface's timestamp-free design (D-1 §5) and the
fresh-process restart chain (D-6), determinism holds within process,
across providers, and across process restarts.

# 6. Summary

| Obligation | Evidence | Status |
|---|---|---|
| Filesystem behaviour validated (AC-19) | §2 | MET |
| SQLite behaviour validated (AC-20) | §2 | MET |
| PostgreSQL behaviour validated (AC-21) | §2 | MET |
| Provider equivalence demonstrated (AC-22) | §2, §3 | MET |
| Ordering equivalence demonstrated (AC-23) | §4 | MET |
| Restart equivalence demonstrated (AC-24) | D-6 | MET |

End of D-5.
