# ECOS-F:6:2 D-1 — Discovery Behaviour Report

Implementation deliverable, produced under the ECOS-F:6:2 Discovery
Behaviour Implementation commission (S-1..S-7). Reports what WAS
implemented: B-8 Discovery exists as executable runtime behaviour,
integrated with the invocation and enumeration foundations of
ECOS-F:6:1. Submitted for the ECOS-F:6:2 Disposition Review; no
self-acceptance occurs.

---

# 1. Basis and Repository Truth

| Input | Locator |
|---|---|
| Commission | `ECOS-F-6-2-commission-authority-act.md` — S-1..S-7, exclusions E-1..E-12 |
| Scope definition | `ECOS-F-6-0-d1-discovery-inventory-report.md` (B-8 inventory: owners, surfaces, destinations) |
| Substrate | ECOS-F:6:1 acceptance — `Store.Enumerate` read-only enumeration, invocation runtime, canonical ordering (`store.SortRecordRefs`) |
| Behaviour code | `lattice/internal/discovery/` (NEW package: `discovery.go`, `request.go`, `record.go`, `outcome.go`, `util.go`) |
| Behaviour tests | `lattice/internal/discovery/discovery_test.go` (unit), `lattice/internal/discovery/provider_test.go` (provider) |

**Repository truth:** behaviour = executable runtime code + executable
tests + runtime evidence. The discovery executor is registered with the
invocation runtime under `invocation.KindDiscovery` and is reachable
through the realised INV-1 CLI surface (`lattice discovery …`, D-6/D-7).
It is not documentation, not a fixture declaration, and not test-only
code: the fresh-process restart chain executes it in separate OS
processes against all three certified providers.

# 2. The Executor Surface

```go
type Executor struct{ ... }                    // internal/discovery/discovery.go
func NewExecutor() (*Executor, error)
func (e *Executor) Kind() invocation.Kind      // invocation.KindDiscovery
func (e *Executor) Execute(st store.Store, payload []byte) ([]byte, error)
```

The executor conforms to the `invocation.Executor` contract delivered by
ECOS-F:6:1 (`Kind() Kind; Execute(store.Store, []byte) ([]byte, error)`)
and is hosted by the invocation runtime opened through the Scoped
Runtime Invocation Surface. `NewExecutor()` derives its entire
admission posture from the Canonical Contract Register source
(`registergen.LoadContractSource()`):

- the **scope set** — the closed set of classes discoverable under the
  ratified ECOS-F:6 boundary (sorted, canonical);
- the **materialisation enum** — `Materialisation Policy` permitted
  values taken from the register definition of
  `FD-DISCOVERY-RESULT-RECORDS` (default `Transient` when omitted);
- the **register revision assertion** — `RegisterRevision = 11` is a
  compile-time constant and is re-checked at executor construction.
  Register Revision 11 remains authoritative and unmodified.

# 3. The Discovery Pipeline (S-2)

`Execute` runs one request payload through seven ordered stages. Every
stage is executable runtime code exercised by tests and the restart
chain.

| Stage | Name | Behaviour |
|---|---|---|
| 0 | Request parse | Closed key set `{request, scope, materialisation}`; duplicate keys, unknown keys, unsafe request identity and IA-04-shaped keys (`from`/`using`/`where`) fail ET-1 before any store access (E-1/E-2 posture: IA-04 semantics are B-9/ECOS-F:6:3 scope) |
| 1 | Scope gate | Every requested class must sit inside the register-derived scope set; any out-of-scope class — including unknown or unsafe names, including mixed in-scope/out-of-scope submissions — produces the content-free denial record without enumerating, retrieving or evaluating any content (ADR-0126 posture) |
| 2 | Bounded enumeration | Per scope class in canonical order, through `Store.Enumerate` (ECOS-F:6:1 capability). Discovery owns no read path of its own |
| 3 | Retrieval + realised view | Each candidate retrieved and revalidated against layer 1 (`gen.ValidateLatticeDocument`); a failing candidate is an operational inconsistency and fails the execution closed. Realised view built from the admitted documents |
| 4 | Visibility gate | Per candidate in canonical order through the behaviour runtime (`Runtime.Evaluate(…, Action{Kind: "ACCESS"})`) — B-7 consumed at access, never cached (D-3) |
| 5 | Layer-2 semantic evaluation | Per admitted record through the semantic engine — observational evidence only: the engine never excludes records and never applies consequences (Engines Propose, Governance Decides) |
| 6 | Canonical ordering | Explicit `store.SortRecordRefs` over the admitted set — the singular ordering authority of ECOS-F:6:1 Finding F-2 (D-5) |
| 7 | Record build + persistence | Discovery record built, persisted, retrieved and byte-verified (D-2, D-4); record identity is the request identity verbatim |

Failure semantics are uniform: a malformed request never produces a
record; an operational inconsistency fails the execution closed; the
only successes are (a) a result-bearing record with its outcome and
(b) a content-free denial record with a denial outcome. There is no
partial or degraded success shape.

# 4. Runtime Integration (S-5)

Discovery executes through real runtime pathways only:

- **INV-1 (`lattice discovery`)** — the CLI entry point registers the
  executor when the behavioural kind is `discovery` and dispatches the
  request payload (`-payload TEXT` or `-file PATH`; mutually
  exclusive). Exit 0 with a success-shaped outcome, exit 1 fail-closed
  otherwise. The still-unrealised `query` kind degrades explicitly
  NOT REALISED (E-1 held).
- **Invocation runtime** — unknown runtime kinds are rejected by the
  substrate; the discovery kind dispatch fails closed with no payload.

The Authority will not accept dead, test-only or unreachable
behaviour; D-6 demonstrates the executor executing in fresh OS
processes against filesystem, SQLite and PostgreSQL with identical
observable outcomes.

# 5. Evidence Destinations

| Evidence | Destination |
|---|---|
| Execution evidence (outcome payload, per request) | INV-1 stdout; provider-equivalence tests; restart manifests/reports |
| Visibility evidence (admissions/denials tally) | Discovery record `Visibility Context`; D-3 |
| Ordering evidence | Outcome ordering digest + explicit result references; D-5 |
| Round-trip evidence | Outcome `RoundTripVerified` + record sha256; D-4 |
| CP-3 evidence | CP3-C1, CP3-C2, CP3-C4 (D-7) |
