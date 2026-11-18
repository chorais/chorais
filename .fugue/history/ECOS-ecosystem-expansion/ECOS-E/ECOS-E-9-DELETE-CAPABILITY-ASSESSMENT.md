# ECOS-E:9 — Delete Capability Assessment

Work Unit: ECOS-E:9
Status: Executed — awaiting authority disposition

Origin: PF-MEM-004 · E9-5 · INV-9-1

## Current state (evidence)

Deletion is absent from the `MemoryBackend` protocol
(`memory/backend.py:57-183` — five methods, none destructive).
Where deletion exists, it exists outside the contract:

| Backend | Delete behaviour | Evidence |
|---|---|---|
| InMemory | Full — removes entry and kv twin | `memory/backends/inmemory.py` |
| Faiss | Full — removes entry and kv twin | `memory/backends/faiss.py` |
| SQLite | Partial — kv twin only; the entry record is orphaned | `memory/backends/sqlite.py` |
| Redis | None | no destructive operation |
| Qdrant | None | no destructive operation |
| MemoryRuntime | `delete_json` is a **silent no-op** — reports success, deletes nothing | `memory/runtime.py` |

This matches PF-MEM-004: *Deletion is a first-class lifecycle operation but
not yet a first-class provider capability.* It also produces the standing
integrity hazard: a partial delete (SQLite) leaves an orphaned entry that
remains retrievable; a silent no-op (runtime) falsifies the caller's belief
that data was destroyed.

## Verdict (INV-9-1)

Delete is:

- an **Optional capability** (`supports_delete`, Class B), and
- an **optional protocol operation** (`delete`), gated by that capability.

It is **not mandatory**. Constraint C-4 requires absence to be expressible:
Redis and Qdrant legitimately do not support deletion today, and the
architecture must be able to say so rather than pretend. A mandatory
capability would force two providers out of conformance for no semantic
gain — deletion *meaning* is Boundary-owned (ADR-0113 Principle 8), so the
provider contract only needs to express the mechanics where they exist.

**Silent no-ops are prohibited.** `delete_json`'s current behaviour is the
exact anti-pattern the negotiation model's Reject stage prohibits
(Negotiation Report §5). A delete against a provider without
`supports_delete` must fail loud with a typed diagnostic naming the
capability, the backend, and the requirement source.

## Alignment with E:8E and ADR-0113

- **E:8E deletion strategy:** this assessment adopts the E:8E model —
  capability-flagged `delete` / `supports_delete`, with the **four-fact
  deletion ledger** (record existed; deletion occurred; who initiated;
  when) as deletion-fact provenance per ADR-0113 Principle 7. The ledger is
  a Boundary responsibility; providers supply only the mechanics.
- **ADR-0113 Principle 6:** the capability model preserves the distinction
  Revocation ≠ Deletion ≠ Expiration. `supports_delete` speaks only to
  record destruction mechanics; revocation and expiry remain Boundary
  semantics with no provider capability implied.
- **Ratification Act clarification:** *"Provider capabilities may expand
  without expanding provider semantics"* — delete capability adoption is
  exactly this pattern: a new mechanic, no new meaning.

## Protocol impact (DEL-3)

Adding an optional `delete` operation to `MemoryBackend` is **protocol
evolution**: one new method, non-breaking for existing backends (absence is
detectable and must be advertised via `supports_delete = false` or omission).
Per E:8E closure, protocol changes are subject to authority review at
implementation time; E:9 assesses only. The declaration model requires no
protocol change at all (`capabilities()` already carries the advertisement
surface); only the optional operation itself touches the contract.

## Provider impact (DEL-4)

| Provider | Path to `supports_delete` |
|---|---|
| InMemory | Already compliant — declare the capability |
| Faiss | Already compliant — declare the capability (after INV-9-6 misadvertisement repair) |
| SQLite | Extend the kv-twin delete to remove the entry record; declare once twin-consistent |
| Redis | Implement destructive removal or declare absence honestly; no silent path |
| Qdrant | Implement destructive removal or declare absence honestly; no silent path |

No provider is required to change; every provider is required to be honest.

## Recommendation (DEL-5)

1. `supports_delete` enters the controlled vocabulary as a Class B
   optional capability.
2. `delete` enters the contract as an optional, capability-gated protocol
   operation — **at implementation time, under authority review**, per the
   E:8E closure terms.
3. The `delete_json` silent no-op is removed (roadmap Phase 2); a delete
   against a capability-less provider rejects loud.
4. Deletion-fact provenance (four-fact ledger) is implemented Boundary-side.

## Constraint compliance

- **C-1:** delete semantics (meaning, ledger, policy) stay Boundary-owned;
  the capability expresses mechanics only.
- **C-2:** delete is execution-blind — no execution context crosses the membrane.
- **C-3:** additive; the five-method floor is untouched; optional method
  does not break conformance.
- **C-4:** absence is a first-class, advertised state for all five providers.
