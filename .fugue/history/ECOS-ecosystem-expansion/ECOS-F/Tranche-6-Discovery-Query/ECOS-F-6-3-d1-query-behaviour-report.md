# ECOS-F:6:3 D-1 — Query Behaviour Report

Implementation deliverable, produced under the ECOS-F:6:3 Query Behaviour
Implementation commission (S-1..S-10). Reports what WAS implemented: B-9
Query exists as executable runtime behaviour conforming to IA-04, built
over the invocation, enumeration and canonical-ordering foundations of
ECOS-F:6:1 and the discovery behaviour of ECOS-F:6:2. Submitted for the
ECOS-F:6:3 Disposition Review; no self-acceptance occurs.

---

# 1. Basis and Repository Truth

| Input | Locator |
|---|---|
| Commission | `ECOS-F-6-3-commission-authority-act.md` — S-1..S-10, exclusions E-1..E-12 |
| Scope definition | `ECOS-F-6-0-d2-query-inventory-report.md` (Q9-1..Q9-14), `ECOS-F-6-0-d3-ia04-conformance-matrix.md` |
| Contract | IA-04 Query & Discovery Contract, Version 1, §1–§18 |
| Foundations | ECOS-F:6:1 — `Store.Enumerate`, invocation runtime, canonical ordering (`store.SortRecordRefs`) |
| Behaviour code | `lattice/internal/query/` (NEW package: `query.go`, `request.go`, `evaluate.go`, `outcome.go`) |
| Behaviour tests | `lattice/internal/query/query_test.go` (unit), `lattice/internal/query/provider_test.go` (provider) |

**Repository truth:** behaviour = executable runtime code + executable
tests + runtime evidence. The query executor is registered with the
invocation runtime under `invocation.KindQuery` and is reachable through
the realised INV-1 CLI surface (`lattice query …`, §4 below). It is not
documentation, not a fixture declaration, and not test-only code: the
fresh-process restart chain executes it in separate OS processes against
all three certified providers (D-6), and the INV-1 entry-point test
exercises it end to end through the CLI (`TestQueryCommandRealised`).

# 2. The Executor Surface

```go
type Executor struct{ ... }                    // internal/query/query.go
func NewExecutor() (*Executor, error)
func (e *Executor) Kind() invocation.Kind      // invocation.KindQuery
func (e *Executor) Execute(st store.Store, payload []byte) ([]byte, error)
```

The executor conforms to the `invocation.Executor` contract delivered by
ECOS-F:6:1 and is hosted by the invocation runtime opened through the
Scoped Runtime Invocation Surface. `NewExecutor()` derives its entire
admission posture from the Canonical Contract Register source
(`registergen.LoadContractSource()`):

- the **FROM resolution table** — knowledge FROM schemes (lowercased)
  resolved to register class IDs at construction. Nothing is hardcoded:
  schemes and classes are register-derived, drift-proof by construction;
- the **capability advertisement** — per-class register-declared field
  names (IA-04 §18), the closed field surface on which filters resolve;
- the **register revision assertion** — `RegisterRevision = 11` is a
  compile-time constant, re-checked at construction. Register Revision
  11 remains authoritative and unmodified (E-9 held).

# 3. The Query Pipeline (S-1..S-6)

`Execute` runs one IA-04 query document through a parse stage and seven
ordered pipeline stages. Every stage is executable runtime code exercised
by tests and the restart chain.

| Stage | Name | Behaviour |
|---|---|---|
| 0 | Request parse | Closed key set `{from, using, where, sort, limit, as}` (IA-04 §2.2); section validation, operator validation, escape handling, advertisement binding, context rules — full surface in D-3. A malformed query never touches the store |
| 1 | Bounded enumeration | Per FROM class in canonical order, through `Store.Enumerate` (ECOS-F:6:1 capability). Query owns no read path of its own (C-3 disposition preserved) |
| 2 | Retrieval + realised view | Each candidate retrieved and revalidated against layer 1 (`gen.ValidateLatticeDocument`); a failing candidate is an operational inconsistency and fails the execution closed. The realised view is handed to behaviour evaluation — the engine never sees raw documents |
| 3 | Visibility gate | Per candidate in canonical order through the behaviour runtime (`Runtime.Evaluate(…, Action{Kind: "ACCESS"})`) — B-7 consumed at access, never cached (D-4 §2) |
| 4 | Trust consumption at use | Only where the computed trust field is queried (§9.4 USING rule). Postures of `FB-TRUST-POSTURE-RECORD` are enumerated read-only, matched to the candidate identity, and evaluated through the behaviour runtime's ASSESS surface (B-6 consumed at use, never cached — D-4 §3). Proposals tallied into `governance_proposals` |
| 5 | Conjunctive filter evaluation | Each WHERE clause narrows the candidate set conjunctively (§5.2); a candidate with no comparable value for a filter field fails the filter — nothing is invented on its behalf |
| 6 | Multi-level SORT (§13) | First listed key is primary; ties fall through subsequent keys and finally to the store comparator (`store.LessRecordRef`) — the singular canonical ordering authority of ECOS-F:6:1 Finding F-2. No provider-specific ordering logic exists anywhere in the package |
| 7 | LIMIT (§14) | Applied after ordering; `limit: 0` yields an empty result set — a legitimate deterministic outcome, never an error |
| 8 | Outcome materialisation | The §15 result shape is built (`count`/`ids`/`references`/`headers`/`records`/`payloads`/`hydrated`) and rendered as a deterministic, timestamp-free YAML outcome (D-1 §5) |

**Discovery ≠ Query (Authority clarification, S-0).** Discovery locates;
query evaluates. The query package imports no discovery code: the two
behaviours are independently executable and independently testable, and
the tranche boundary between them is preserved (E-1 held — D-8 §3).

Failure semantics are uniform and fail-closed: a malformed or unsafe
query produces an ET-1 error before any store access; an operational
inconsistency fails the execution closed; the only success shape is a
deterministic outcome. There is no partial or degraded success shape.

# 4. Runtime Integration (S-9)

Query executes through real runtime pathways only:

- **INV-1 (`lattice query`)** — the CLI entry point registers the
  executor when the behavioural kind is `query` and dispatches the query
  payload (`-payload TEXT` or `-file PATH`; mutually exclusive). Exit 0
  with a success-shaped outcome, exit 1 fail-closed otherwise
  (`TestQueryCommandRealised`, `TestQueryEmptyPayloadFailClosed`).
  The previous NOT REALISED placeholder posture for `query` is retired
  by this unit; `ErrNotRealised` remains the contracted degradation for
  kinds still without a registered executor.
- **Invocation runtime** — unknown runtime kinds are rejected by the
  substrate; the query kind dispatch fails closed with no payload.

The Authority will not accept dead, test-only or unreachable behaviour;
D-6 demonstrates the executor executing in fresh OS processes against
filesystem, SQLite and PostgreSQL with byte-identical outcomes.

# 5. The Outcome Surface (S-5)

The outcome document is deterministic and timestamp-free: `kind`,
`query_sha256` (SHA-256 of the served IA-04 document — the request
identity, since query persists no record), `as`, `classes`, `count`,
`enumerated`, `governance_proposals`, `visibility {discipline,
evaluated, denied}` and `trust {discipline, consumed, matched,
evaluations}`. `results` is omitted only for `as: count` and renders as
`[]` when empty. Result shapes:

| Shape | Content |
|---|---|
| `ids` | scalar envelope identities |
| `references` | `{target_class, identifier}` per result |
| `headers` | `{revision, type, id}` |
| `records` / `hydrated` | the stored mapping (key order preserved) |
| `payloads` | the realised payload object |
| `count` | the post-LIMIT count only |

Discipline strings bind the outcome to its governing ADR determinations:
visibility carries `VIS-EVAL-AT-ACCESS (ADR-0133 D-3)` and trust carries
`TR-EVAL-AT-USE (ADR-0134 D-4)` — the doctrines are visible on every
outcome, not merely implemented.

# 6. Evidence Destinations

| Evidence | Destination |
|---|---|
| Execution evidence (outcome payload, per request) | INV-1 stdout; provider-equivalence tests; restart manifests/reports |
| Visibility evidence (evaluated/denied tallies) | Outcome `visibility` context; D-4 |
| Trust evidence (consumed/matched/evaluations) | Outcome `trust` context; D-4 |
| Governance proposals | Outcome `governance_proposals` tally |
| Ordering evidence | Canonical-order stage over the singular comparator; D-5 |
| CP-3 evidence | CP3-C1, CP3-C2, CP3-C3, CP3-C4, CP3-C7 (D-7) |

End of D-1.
