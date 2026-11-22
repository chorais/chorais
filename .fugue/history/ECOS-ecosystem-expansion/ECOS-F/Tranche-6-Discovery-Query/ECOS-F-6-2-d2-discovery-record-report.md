# ECOS-F:6:2 D-2 — Discovery Record Report

Implementation deliverable, produced under the ECOS-F:6:2 Discovery
Behaviour Implementation commission (S-1 — Discovery Record Production,
S-7 evidence generation). Reports what WAS implemented: discovery
records exist as runtime artefacts, produced deterministically at
execution time, persisted, retrievable and layer-1 valid. Submitted for
the ECOS-F:6:2 Disposition Review; no self-acceptance occurs.

---

# 1. Basis

| Input | Locator |
|---|---|
| Commission | `ECOS-F-6-2-commission-authority-act.md` — S-1, S-7 |
| Contract class | `FD-DISCOVERY-RESULT-RECORDS` (Register Revision 11; discovery records are layer-1 valid lattice documents) |
| Record builder | `lattice/internal/discovery/record.go` (NEW) |
| Outcome surface | `lattice/internal/discovery/outcome.go` (NEW) |

The record document is built from the package's own ordered structs
(`recordEnvelope`, `provenance`, `filterTrail`, `visibilityContext`,
`denialContext`, `emptyObject`, `recordRef`) — NOT from the generated
contract type — so that YAML key order follows the register field
order exactly and the marshalled bytes are deterministic:

```yaml
Id, Request Linkage, Result References, Ranking Strategy,
Visibility Context, Materialisation Policy, Expiry, Provenance
```

# 2. Record Anatomy

## 2.1 Identity and linkage

| Field | Value |
|---|---|
| `Id` | The request identity, verbatim. Discovery record identity IS request identity: re-executing the same request collides fail-closed at persistence (ET-1) and the collision is surfaced — a record is never overwritten (AC-4 posture) |
| `Request Linkage` | `{target_class: FD-DISCOVERY-REQUEST, identifier: <request id>}` — the record is traceable to the request that produced it |

## 2.2 Results

`Result References` is always a YAML sequence — an empty admission set
marshals as `[]`, never `null`. Each entry is a `{Class, ID}` record
reference to an admitted realised record. Empty-scope and zero-admission
executions are legitimate outcomes, not failures.

`Ranking Strategy` is nil and marshals as `null`: ranking is not a
discovery concern (commission E-5 held; search ranking is excluded from
ECOS-F:6 scope).

## 2.3 Visibility Context

Two shapes, both always mappings (never null):

- **Result-bearing record:**
  `{discipline: VIS-EVAL-AT-ACCESS, admissions: N, denials: M,
  authority: "B-7 (ADR-0133); evaluated at access; never cached;
  runtime proposes, governance decides"}` — a tally of the gate
  outcome of THIS access event, never a content listing of denials and
  never a cached visibility determination.
- **Content-free denial record:**
  `{denial: content-free}` — the ADR-0126 posture for an out-of-scope
  request: the denied request never touches content, so the denial
  record carries no content-derived information.

## 2.4 Materialisation Policy and Expiry

`Materialisation Policy` carries the requested materialisation (closed
register enum; default `Transient` when the request omits it). `Expiry`
is the empty mapping `{}` — the additive carriage posture for the
optional Expiry surface, recorded as `{}` rather than omitted so the
document shape remains stable across executions.

## 2.5 Provenance

- **Result-bearing record:** ordered mapping
  `{Match Basis: scoped-enumeration, Scope Basis: {classes: [...],
  enumerated: N}, Filter Trail: {visibility_denied: M}}` — a
  deterministic account of how the result set was produced: which
  classes were enumerated, how many candidates were enumerated in
  total, and how many were denied by the visibility gate.
- **Denial record:** empty mapping `{}` — no provenance exists for an
  execution that never touched content.

# 3. Determinism and Byte Identity

Discovery records contain no timestamps, no host data and no
provider-identifying data. For an identical stored population and
identical request, the marshalled record bytes are identical across
Filesystem, SQLite and PostgreSQL — demonstrated by
`TestDiscoveryProviderEquivalence` (byte-identical outcome payloads
across all three providers for five case shapes, D-7) and by the
restart chain, where the same canonical requests produce identical
record sha256 digests on every provider (D-6):

| Record | Filesystem | SQLite | PostgreSQL | sha256 (leading) |
|---|---|---|---|---|
| disc-restart-001 | identical | identical | identical | `0d04b348c42bf191` |
| disc-restart-002 | identical | identical | identical | `43a06ed9f02eafca` |
| disc-restart-003 | identical | identical | identical | `fedb0f1b55b7391c` |

# 4. Validation

Every produced record is validated against the generated layer-1
validator before the execution succeeds:
`persistAndVerify` performs Persist → Retrieve (byte-identity check) →
`gen.ValidateLatticeDocument` → Outcome. A record that fails
retrieval-identity or layer-1 validation fails the execution closed
(D-4).

# 5. Outcome Payload

The execution outcome (`internal/discovery/outcome.go`) is a
deterministic, timestamp-free document describing the execution:
request identity, scope classes, enumerated/denied tallies, explicit
result references, semantic evaluation tallies (violations,
observations — observational evidence only), proposals tally, record
reference, record sha256, `RoundTripVerified` flag, denial flag and the
**ordering digest** (D-5). Outcome payloads are byte-identical across
providers for identical executions.
