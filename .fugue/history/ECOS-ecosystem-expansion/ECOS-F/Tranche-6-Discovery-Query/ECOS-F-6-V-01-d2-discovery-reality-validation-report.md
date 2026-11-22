# ECOS-F:6:V-01 D-2 — Discovery Reality Validation Report

Work unit ECOS-F:6:V-01. Deliverable D-2: adversarial challenge to
**B-8 Discovery reality** (VV-2; AC-2). The review specifically
attempted to identify dead behaviour, test-only behaviour and
unreachable runtime paths. Status: Submitted for Authority Acceptance
Determination (no self-acceptance).

## 1. Runtime existence and reachability

| Surface | Evidence |
|---|---|
| Production hosting | `cmd/lattice/main.go` imports `internal/invocation`, `internal/discovery`, `internal/query` — the shipped binary hosts the discovery executor through the invocation substrate established by ECOS-F:6:1 |
| Live execution | `lattice discover -file <payload>` executed × 3 providers (filesystem / sqlite / postgres), fresh process per invocation, all exit 0 |
| Invocation routing | Discovery requests route through `invocation.KindDiscovery`; IA-04 query-shaped payloads presented to the discovery surface are rejected ("IA-04 query documents belong to B-9") — the tranche boundary is enforced at the runtime gate, not in documentation |

## 2. Persistence round-trip (live)

Discovery records produced at runtime were persisted, retrieved and
verified:

- probe discoveries `v01-probe-discovery` and `v01-probe-discovery-2`
  persisted into the filesystem chain root;
- `FD-DISCOVERY-RESULT-RECORDS` population in the chain root: 9 records
  (7 chain-phase + 2 probe), enumerated through the production CLI;
- the full `discovery-persist → discovery-verify` chain phases pass on
  all three providers (D-6), demonstrating the round-trip survives
  process boundaries.

## 3. Determinism and collision posture (adversarial)

- **Determinism**: two discovery executions with distinct identities
  produced identical `ordering_digest` (`52d16878…`) — canonical
  ordering authority is singular and deterministic. A same-identity
  second execution was correctly refused (`ET-1 persist: record already
  exists`): **overwrite does not occur**; collision handling is
  fail-closed (consistent with determination 6:2-F-4).
- **No mutation leakage**: the only write path in
  `internal/discovery` is the mandated result-record persistence
  (`st.Persist(recordBytes)`, S-4 round-trip). No delete, no update, no
  pagination, no indexing surface exists (grep-verified this review).

## 4. Scope-gate architecture (register-derived)

The discovery scope set is derived exclusively from register authority:
`FD-DISCOVERY-RESULT-RECORDS` field **Result References** declares
`typed_targets: [FA-ASSERTION, FA-RELATIONSHIP, FA-ENGRAM,
FA-COLLECTION]` (`contracts/families/fd-discovery-exchange.yaml`). The
scope gate rejects any requested class outside this set
(`E-UNKNOWN-FIELD`, content-free denial record per ADR-0126).

**OBS-V01-B (recorded)**: the discovery scope (four FA knowledge
classes) is deliberately narrower than the query FROM surface (all 42
register classes). This is a ratified register-derived difference, not
a divergence: discovery locates within the knowledge corpus; query
evaluates over register classes subject to the visibility gate. Recorded
as an explanation of architecture, not a finding.

## 5. Dead-behaviour challenge result

No dead discovery surface was found:

- every discovery probe executed through the production binary;
- the discovery pipeline's seven stages (request parse, scope gate,
  bounded enumeration, retrieval, visibility gate, semantic evaluation,
  canonical ordering & round-trip) each executed with observable
  effects in probe outputs;
- test-only behaviour: none — the production CLI executes discovery
  without any test harness in the call path.

Determination VD-2 (Discovery Real) is carried in D-7/D-8.
