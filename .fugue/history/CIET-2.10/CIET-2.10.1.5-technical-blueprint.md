# CIET-2.10.1.5 — Distributed Registry Lock
## Technical Blueprint

**Author**: Zed (Chorais Architect)  
**Date**: 2026-08-25  
**Version**: 1.0  
**Release Context**: RC-Journey-1.0.0 Alpha Foundations Cooldown

---

## 1. Distributed Registry Architecture Overview

The Distributed Registry Layer extends single-node registry determinism (CIET-2.10.1.1–1.4 completed) to multi-node, multi-process, and multi-cluster deployment contexts without sacrificing determinism guarantees.

### Registry Model

Four registry types operate independently and are synchronized across nodes:

- **PersonaRegistry**: Immutable persona metadata (id, name, capabilities, bindings, lifecycle rules)
- **ScenaRegistry**: Immutable scena library and template definitions (library_id, template_ids, stage bindings)
- **ProviderRegistry**: Immutable provider metadata (provider_id, operation signatures, error envelope rules)
- **RuntimeRegistry**: Mutable runtime execution state (active executors, completed runs, active requests)

The first three are **registry-locked** (immutable after loading); RuntimeRegistry supports mutable state but with deterministic snapshot guarantees.

### Transport Layer

The Distributed Registry Layer uses a **message bus abstraction** supporting:

- **Synchronous Registry Snapshot Exchange**: RPC-style snapshot requests (no acknowledgment required; idempotent)
- **Asynchronous Registry Update Propagation**: Message queue-style updates (exactly-once semantics over unbounded retries)
- **Atomic Multi-Registry Snapshot Apply**: All four registries updated together atomically; no partial states observed

Transport **must not include timestamps, UUIDs, or clock-dependent values** in payload data structures. Clock values are allowed in logging/telemetry but stripped before canonical hash computation.

### Snapshot Model

A **RegistrySnapshot** captures the canonical state of one or more registries at a logical point:

```
RegistrySnapshot {
  snapshot_id: str,              # Unique identifier (deterministic from content hash)
  persona_registry: PersonaData, # Immutable persona metadata
  scena_registry: ScenaData,     # Immutable scena metadata
  provider_registry: ProviderData, # Immutable provider metadata
  runtime_registry: RuntimeData, # Runtime state (may be mutable)
  canonical_hash: SHA256,        # Hash of sorted JSON representation
  node_id: str,                  # Source node identifier
  logical_timestamp: int,        # Logical clock (lamport-style, not wall-clock)
}
```

**Snapshot Determinism Guarantee**: Identical registry content always produces identical snapshot canonical hash, regardless of node, time, or execution context.

### Merge Model

The Distributed Registry uses a **CRDT-inspired but deterministic merge strategy**:

- **Persona/Scena/Provider Registries**: Append-only (no deletions). Merge rule is lexicographic union sorted by entity ID.
- **Runtime Registry**: Last-write-wins per executor key, but write order is deterministically resolved by logical timestamp, then by node ID (lexicographically).
- **Merge Result**: Always idempotent. Merging snapshot A with B, or B with A, produces identical result.

### Conflict-Resolution Model

Conflicts arise when:
1. Two nodes have different versions of the same persona/scena/provider entity (impossible with registry-lock model)
2. Two nodes have different runtime state for the same executor (resolved by logical timestamp + node ID)
3. A node's registry differs from the canonical source (detected by hash mismatch; triggers re-sync)

**Conflict Resolution Rules**:
- No timestamps; use logical clocks (incremented per event)
- No UUIDs in tie-breaking; use deterministic sort keys (node_id, entity_id)
- Conflicts logged deterministically (sorted by involved entities)
- Conflict winner is identical across all nodes (lexicographic ordering)

---

## 2. Distributed Snapshot Determinism

### Construction Algorithm

1. **Lock all four registries** (short-lived read lock).
2. **Serialize each registry** to JSON with deterministic rules:
   - Sort all keys (including nested keys)
   - Use compact separators (`,` and `:`, no spaces)
   - Encode strings as UTF-8
3. **Concatenate serialized registries** in fixed order: PersonaRegistry → ScenaRegistry → ProviderRegistry → RuntimeRegistry.
4. **Compute SHA256** of concatenated JSON.
5. **Assign snapshot_id** = first 16 chars of SHA256 (human-readable).
6. **Release all locks**.

**Pseudocode**:
```python
def construct_snapshot_deterministically():
  with read_lock(persona_registry, scena_registry, provider_registry, runtime_registry):
    persona_json = json.dumps(
      persona_registry.to_dict(), 
      sort_keys=True, 
      separators=(',', ':')
    )
    scena_json = json.dumps(
      scena_registry.to_dict(), 
      sort_keys=True, 
      separators=(',', ':')
    )
    provider_json = json.dumps(
      provider_registry.to_dict(), 
      sort_keys=True, 
      separators=(',', ':')
    )
    runtime_json = json.dumps(
      runtime_registry.to_dict(), 
      sort_keys=True, 
      separators=(',', ':')
    )
    
    combined = persona_json + scena_json + provider_json + runtime_json
    canonical_hash = sha256(combined.encode('utf-8')).hexdigest()
    snapshot_id = canonical_hash[:16]
    
    return RegistrySnapshot(
      snapshot_id=snapshot_id,
      persona_registry=persona_registry.freeze(),
      scena_registry=scena_registry.freeze(),
      provider_registry=provider_registry.freeze(),
      runtime_registry=runtime_registry.freeze(),
      canonical_hash=canonical_hash,
      node_id=current_node_id(),
      logical_timestamp=lamport_clock.increment(),
    )
```

### Serialization Determinism

**Rules**:
1. **Strings**: UTF-8 encoding only; no locale-specific collation.
2. **Numbers**: Decimal (not scientific notation); no padding.
3. **Booleans**: Lowercase (`true`, `false`).
4. **Nulls**: `null` keyword only.
5. **Arrays**: Sorted by element value (lexicographic for mixed types; numeric for homogeneous arrays).
6. **Objects**: Keys sorted lexicographically; nested recursively.
7. **Timestamps**: Stripped before serialization (allowed in logging only).
8. **UUIDs**: Not included in payload data structures.

**Validation**: Every snapshot serialization is verified by re-serializing and comparing canonical hash. Mismatch triggers panic (corrupted state).

### Transmission Determinism

Snapshots are transmitted via RPC with:
1. **Idempotency**: Receiving node de-duplicates by snapshot_id (exact equality).
2. **No acknowledgment**: Sender does not wait for receiver confirmation (fire-and-forget).
3. **Retry strategy**: Sender retries up to N times (N configured per deployment).
4. **Payload**: Raw snapshot JSON + canonical_hash + node_id (all deterministic).

**Network assumption**: Datagrams may be lost, reordered, or duplicated. Receiver must deduplicate and merge deterministically.

### Canonical Hash Validation

Upon receiving a snapshot:
1. **Extract snapshot_id, canonical_hash, and registry data** from payload.
2. **Reconstruct snapshot** locally (re-serialize registries deterministically).
3. **Compute canonical_hash** locally.
4. **Compare**: If hashes match, apply snapshot. If mismatch, reject and log error.

**Mutation Detection**: Any change to registry content results in hash mismatch. Guarantees end-to-end integrity.

---

## 3. Distributed Propagation Determinism

### Propagation Model

Registry updates propagate via a **message queue** with exactly-once semantics:

1. **Local Update**: Node updates its local registry (e.g., new persona loaded).
2. **Snapshot Capture**: Local snapshot computed and assigned logical timestamp.
3. **Message Enqueue**: Snapshot message enqueued to all peer nodes.
4. **Message Delivery**: Each peer receives message (possibly out-of-order).
5. **Merge & Apply**: Peer deterministically merges snapshot into local registries.
6. **Hash Verification**: Peer computes canonical hash and compares against source.

### Propagation Ordering

**Logical Clock**: Each node maintains a Lamport clock incremented on every update:
```
logical_timestamp[node_id] := logical_timestamp[node_id] + 1
```

**Propagation Order**: Messages are ordered by tuple `(logical_timestamp, node_id)` lexicographically. This ensures all nodes process updates in identical order.

**Pseudocode**:
```python
def propagate_snapshot(snapshot):
  message_id = snapshot.snapshot_id
  message_order_key = (snapshot.logical_timestamp, snapshot.node_id)
  
  for peer_node in all_peer_nodes():
    enqueue_message(
      to_node=peer_node,
      message_id=message_id,
      order_key=message_order_key,
      payload=snapshot,
    )

def receive_propagated_snapshot(message):
  message_id = message.message_id
  order_key = message.order_key
  
  # Deduplicate
  if message_id in received_messages:
    return  # Already processed
  
  # Insert into queue ordered by (logical_timestamp, node_id)
  message_queue.enqueue(order_key, message)
  process_message_queue()
```

### Propagation Batching

Messages are batched for efficiency:
- **Batch Size**: Configurable (default 100 snapshots).
- **Batch Timeout**: Configurable (default 1 second).
- **Batch Serialization**: Snapshots ordered by `(logical_timestamp, node_id)` before transmission.
- **Batch Hash**: Hash of batch payload for end-to-end integrity.

**Determinism Rule**: Batching does not affect merge result. Processing snapshots individually vs. in batches produces identical final state.

### Propagation Consistency Validation

After each propagation:
1. **Compute local canonical hash** of merged state.
2. **Collect canonical hashes** from all peer nodes (via RPC).
3. **Compare hashes**: All must match. Mismatch indicates divergence.
4. **Log result**: If all match, propagation confirmed. If mismatch, trigger re-sync.

---

## 4. Distributed Merge Determinism

### Merge Rules by Registry Type

#### Persona & Scena Registries (Append-Only)

**Merge Rule**: Union sorted by entity ID (lexicographic).

```python
def merge_append_only_registry(local, remote):
  merged = {}
  
  # Add all from local
  for entity_id, entity in local.items():
    merged[entity_id] = entity
  
  # Add all from remote (overwrites only if entity_id matches, but should not)
  for entity_id, entity in remote.items():
    if entity_id not in merged:
      merged[entity_id] = entity
    else:
      # Conflict: two versions of same entity (should not happen with registry-lock)
      assert local[entity_id] == remote[entity_id], f"Entity mismatch: {entity_id}"
  
  # Return sorted by key
  return dict(sorted(merged.items()))
```

#### Provider Registry (Append-Only)

**Merge Rule**: Identical to Persona/Scena (union sorted by provider_id).

#### Runtime Registry (Last-Write-Wins with Logical Clock)

**Merge Rule**: For each executor key, keep the version with highest `(logical_timestamp, node_id)`.

```python
def merge_runtime_registry(local, remote):
  merged = {}
  
  # Add all from local
  for executor_key, executor_state in local.items():
    merged[executor_key] = {
      'state': executor_state,
      'order_key': (executor_state['logical_timestamp'], executor_state['node_id'])
    }
  
  # Merge from remote
  for executor_key, executor_state in remote.items():
    remote_order_key = (executor_state['logical_timestamp'], executor_state['node_id'])
    
    if executor_key not in merged:
      merged[executor_key] = {
        'state': executor_state,
        'order_key': remote_order_key
      }
    else:
      local_order_key = merged[executor_key]['order_key']
      if remote_order_key > local_order_key:
        merged[executor_key] = {
          'state': executor_state,
          'order_key': remote_order_key
        }
  
  # Extract states and sort by key
  result = {k: v['state'] for k, v in merged.items()}
  return dict(sorted(result.items()))
```

### Idempotent Merge Property

**Theorem**: Merging A ∪ B = Merging B ∪ A = Merging A ∪ B ∪ A = ... (all produce identical result).

**Proof**: Merge rules depend only on entity content and logical timestamps, not on order of merges. Sorting ensures deterministic output regardless of input order.

### Conflict-Free Merge

The registry-lock model ensures Persona/Scena/Provider registries have no conflicts (entities are immutable). Only Runtime registry has conflicts (last-write-wins via logical clock).

**Merge Canonical Hash**:
```python
def merge_canonical_hash(local_snapshot, remote_snapshot):
  merged_snapshot = deterministic_merge(local_snapshot, remote_snapshot)
  return canonical_hash(merged_snapshot)
```

All nodes computing merge of identical snapshots must produce identical canonical hash.

---

## 5. Distributed Conflict-Resolution Determinism

### Conflict Types

1. **Duplicate Persona**: Two nodes register personas with same ID but different metadata.
   - **Resolution**: Impossible with registry-lock model (personas are immutable after load).
   - **Mitigation**: Enforce single-node persona loading; snapshot broadcast on load.

2. **Duplicate Scena**: Two nodes register scenas with same ID but different templates.
   - **Resolution**: Impossible with registry-lock model (scenas are immutable after load).
   - **Mitigation**: Enforce single-node scena loading; snapshot broadcast on load.

3. **Duplicate Provider**: Two nodes register providers with same ID but different signatures.
   - **Resolution**: Impossible with registry-lock model (providers are immutable after load).
   - **Mitigation**: Enforce single-node provider loading; snapshot broadcast on load.

4. **Runtime Executor Conflict**: Two nodes have different state for same executor (e.g., different completion status).
   - **Resolution**: Last-write-wins by `(logical_timestamp, node_id)`.
   - **Validation**: Ensure logical_timestamp is deterministically assigned (no wall-clock).

5. **Snapshot Divergence**: A node's canonical hash differs from peer's for same snapshot_id.
   - **Resolution**: Re-sync from source node; validate consistency.
   - **Validation**: Trigger re-snapshot and re-propagate.

### Conflict Resolution Rules

**Rule 1: Logical Clock Precedence**
- All conflicts are resolved using Lamport logical clock, not wall-clock time.
- No timestamps from system clock are included in conflict resolution.

**Rule 2: Deterministic Tie-Breaking**
- When logical_timestamp is identical, use node_id (lexicographic sort).
- Example: Executor conflict with same timestamp on nodes "node-1" and "node-3" → "node-1" wins.

**Rule 3: Immutable Entity Lock**
- Persona/Scena/Provider entities are registry-locked (immutable after load).
- Conflicts involving these entities indicate data corruption; panic with detailed logs.

**Rule 4: Runtime Mutation Log**
- All Runtime registry mutations are logged with tuple `(entity_id, old_state, new_state, logical_timestamp, node_id)`.
- Conflict resolution is applied deterministically to mutation log.

### Error Envelope for Distributed Conflicts

```python
class DistributedConflictError(Exception):
  def __init__(
    self, 
    conflict_type: str,  # "duplicate_persona", "runtime_conflict", etc.
    entity_id: str,
    local_state: dict,
    remote_state: dict,
    resolution: str,     # "local_wins", "remote_wins", "merge", etc.
    logical_timestamp: int,
    conflicting_nodes: list[str],
  ):
    self.conflict_type = conflict_type
    self.entity_id = entity_id
    self.local_state = local_state
    self.remote_state = remote_state
    self.resolution = resolution
    self.logical_timestamp = logical_timestamp
    self.conflicting_nodes = sorted(conflicting_nodes)  # Deterministic sort
```

**Error Envelope Determinism**: Identical conflicts on different nodes produce identical error envelopes (same fields, same sorted values).

### Canonical Hash of Conflict Resolution

```python
def conflict_resolution_canonical_hash(conflicts: list[DistributedConflictError]):
  conflict_dicts = [
    {
      'conflict_type': c.conflict_type,
      'entity_id': c.entity_id,
      'resolution': c.resolution,
      'logical_timestamp': c.logical_timestamp,
      'conflicting_nodes': sorted(c.conflicting_nodes),
    }
    for c in conflicts
  ]
  
  # Sort by (entity_id, logical_timestamp, conflicting_nodes) for determinism
  sorted_conflicts = sorted(
    conflict_dicts,
    key=lambda c: (c['entity_id'], c['logical_timestamp'], tuple(c['conflicting_nodes']))
  )
  
  return canonical_hash(sorted_conflicts)
```

---

## 6. Multi-Node Lookup Determinism

### Persona Lookup

**Lookup Query**: Given persona_id, return persona metadata.

**Algorithm**:
```python
def lookup_persona_deterministically(persona_id: str):
  # All nodes have identical PersonaRegistry (registry-locked)
  persona_snapshot = current_snapshot.persona_registry
  
  if persona_id in persona_snapshot:
    return {
      'persona_id': persona_id,
      'metadata': persona_snapshot[persona_id],
      'source_node': current_node_id(),
      'logical_timestamp': current_logical_timestamp(),
    }
  else:
    return {
      'persona_id': persona_id,
      'metadata': None,
      'error': 'NOT_FOUND',
      'source_node': current_node_id(),
      'logical_timestamp': current_logical_timestamp(),
    }
```

**Determinism Guarantee**: All nodes executing identical lookup query return identical metadata (same persona_id → same response), assuming all nodes have successfully synchronized snapshots.

### Scena Lookup

**Lookup Query**: Given library_id and template_id, return scena template definition.

**Algorithm**:
```python
def lookup_scena_template_deterministically(library_id: str, template_id: str):
  scena_snapshot = current_snapshot.scena_registry
  
  if library_id in scena_snapshot:
    library = scena_snapshot[library_id]
    if template_id in library['templates']:
      return {
        'library_id': library_id,
        'template_id': template_id,
        'definition': library['templates'][template_id],
        'source_node': current_node_id(),
        'logical_timestamp': current_logical_timestamp(),
      }
  
  return {
    'library_id': library_id,
    'template_id': template_id,
    'definition': None,
    'error': 'NOT_FOUND',
    'source_node': current_node_id(),
    'logical_timestamp': current_logical_timestamp(),
  }
```

**Determinism Guarantee**: Identical to Persona Lookup.

### Provider Lookup

**Lookup Query**: Given provider_id, return provider operations and signatures.

**Algorithm**:
```python
def lookup_provider_deterministically(provider_id: str):
  provider_snapshot = current_snapshot.provider_registry
  
  if provider_id in provider_snapshot:
    return {
      'provider_id': provider_id,
      'operations': provider_snapshot[provider_id]['operations'],
      'error_envelope': provider_snapshot[provider_id]['error_envelope'],
      'source_node': current_node_id(),
      'logical_timestamp': current_logical_timestamp(),
    }
  else:
    return {
      'provider_id': provider_id,
      'operations': None,
      'error': 'NOT_FOUND',
      'source_node': current_node_id(),
      'logical_timestamp': current_logical_timestamp(),
    }
```

### Runtime Lookup

**Lookup Query**: Given executor_id, return executor state and completion status.

**Algorithm**:
```python
def lookup_runtime_executor_deterministically(executor_id: str):
  runtime_snapshot = current_snapshot.runtime_registry
  
  if executor_id in runtime_snapshot:
    executor = runtime_snapshot[executor_id]
    return {
      'executor_id': executor_id,
      'state': executor['state'],
      'status': executor['status'],
      'logical_timestamp': executor['logical_timestamp'],
      'source_node': current_node_id(),
      'query_logical_timestamp': current_logical_timestamp(),
    }
  else:
    return {
      'executor_id': executor_id,
      'state': None,
      'error': 'NOT_FOUND',
      'source_node': current_node_id(),
      'query_logical_timestamp': current_logical_timestamp(),
    }
```

**Caveat**: Runtime registry is mutable. Lookups may return different results on different nodes during propagation delays. Guaranteed to converge after all propagation messages are processed.

### Multi-Node Lookup Consistency

After all snapshot propagation is complete, all nodes must return identical results for identical lookups (assuming no new updates).

**Validation Algorithm**:
```python
def validate_multinode_lookup_consistency():
  query_key = ('lookup', 'persona', 'analyst-core')  # Example
  
  results = {}
  for node in all_nodes():
    result = node.lookup_persona('analyst-core')
    results[node_id] = result
  
  # All results must be identical
  canonical_result = results[sorted(results.keys())[0]]  # First node's result
  
  for node_id, result in results.items():
    assert result == canonical_result, f"Lookup mismatch on {node_id}"
  
  return canonical_hash(canonical_result)
```

---

## 7. Distributed Canonical Hash Alignment

### Hash Collection Across Nodes

After each propagation cycle, all nodes collect their local canonical hashes:

```python
def collect_canonical_hashes_from_all_nodes():
  local_hashes = {
    'persona': canonical_hash(current_snapshot.persona_registry),
    'scena': canonical_hash(current_snapshot.scena_registry),
    'provider': canonical_hash(current_snapshot.provider_registry),
    'runtime': canonical_hash(current_snapshot.runtime_registry),
    'integration': canonical_hash(current_snapshot),  # Master hash
  }
  
  collected = {'local': local_hashes}
  
  for peer_node in all_peer_nodes():
    try:
      peer_hashes = rpc_call(peer_node, 'get_canonical_hashes')
      collected[peer_node.id] = peer_hashes
    except RpcException:
      collected[peer_node.id] = {'error': 'RPC_FAILED'}
  
  return collected
```

### Cross-Node Hash Comparison

```python
def compare_canonical_hashes(collected):
  # Expected hashes (from design/deployment)
  expected_persona_hash = '7059d004d35fd13cb8485e1784701444ee2fa7434d524bc3e0a874e624a3638e'
  expected_scena_hash = 'c0228571c0fc21996adec2364c7427a72c24c431800ab7be89869f3b0d353c0b'
  expected_provider_hash = '8f6452db59f2b6e30cb0ff80a9522bebce7e7402244c5ed37d46de59e5f362a5'
  
  mismatches = []
  
  for node_id, hashes in collected.items():
    if 'error' in hashes:
      continue
    
    if hashes.get('persona') != expected_persona_hash:
      mismatches.append(f"{node_id} persona hash mismatch")
    
    if hashes.get('scena') != expected_scena_hash:
      mismatches.append(f"{node_id} scena hash mismatch")
    
    if hashes.get('provider') != expected_provider_hash:
      mismatches.append(f"{node_id} provider hash mismatch")
  
  return {
    'aligned': len(mismatches) == 0,
    'mismatches': mismatches,
  }
```

### Drift Detection

Hash divergence indicates:
1. **Persona/Scena/Provider Drift**: Registry-lock violation (should never happen).
2. **Runtime Drift**: Expected during execution; must converge after propagation.
3. **Integration Hash Drift**: Indicates unresolved conflicts or propagation failures.

**Drift Response**:
- **Registry-Lock Drift**: Panic with detailed logs (data corruption).
- **Runtime Drift**: Trigger re-sync from source node; re-compute merged state.
- **Integration Drift**: Quarantine affected nodes; trigger cluster-wide re-sync.

### Hash Alignment Enforcement

All nodes must achieve hash alignment before accepting new updates:

```python
def enforce_hash_alignment():
  while True:
    collected = collect_canonical_hashes_from_all_nodes()
    comparison = compare_canonical_hashes(collected)
    
    if comparison['aligned']:
      return  # Aligned; proceed with updates
    
    # Misaligned; trigger re-sync
    log.warning(f"Hash misalignment detected: {comparison['mismatches']}")
    perform_cluster_wide_resync()
    time.sleep(1)  # Backoff before retrying
```

---

## 8. Expected Artefacts

CIET-2.10.1.5 must produce the following artefacts upon completion:

### 8.1 distributed-registry-determinism-report.md

**Purpose**: Executive report documenting distributed registry determinism validation.

**Content**:
- Multi-node snapshot determinism summary (N nodes tested, all hashes aligned)
- Propagation determinism summary (M propagation cycles, all converged)
- Merge determinism summary (K merge scenarios, all produced identical results)
- Conflict resolution determinism summary (L conflicts, all resolved identically)
- Canonical hash alignment report (all 5 hashes verified across nodes)
- Multi-node lookup validation (all lookup types tested)
- Performance metrics (snapshot latency, propagation latency, merge overhead)
- Alignment summary: ✓ ALIGNED (all validation checks passed)

### 8.2 distributed-registry-lock-manifest.md

**Purpose**: Official lock manifest declaring distributed registry locked for production.

**Content**:
- Distributed registry architecture summary (4 registry types, transport layer, merge model)
- Multi-node determinism guarantees (5 categories: snapshot, propagation, merge, conflict resolution, lookup)
- Integration checklist (N items, all ✓ VERIFIED)
- Lock declaration (effective date, expiration date, scope)
- Canonical hash table (all 5 hashes from baseline single-node + integration hash)
- Node topology (number of nodes, node IDs, network topology)
- Deployment readiness confirmation (✓ READY FOR DEPLOYMENT)
- Rollback procedure (if needed)

### 8.3 distributed-registry-canonical-hash-report.md

**Purpose**: Detailed canonical hash verification and drift detection analysis.

**Content**:
- Hash verification table (5 hashes with multi-node verification rows)
- Dependency mapping (integration hash depends on all 4 engine hashes + runtime state)
- Mutation detection matrix (hash coverage for all registry types)
- Drift prevention mechanisms (6 preventions: immutable entities, canonical serialization, deterministic merge, logical clocks, hash validation, consistency checks)
- Test integration (CIET-2.10.1.5 tests, coverage %, pass rate)
- Multi-node validation results (N nodes, all hashes aligned)

---

## 9. Edge Cases

### 9.1 Node Divergence

**Scenario**: Two nodes have processed different sets of updates due to network partition.

**Manifestation**:
- Node A has [persona-1, persona-2]
- Node B has [persona-1, persona-3]
- Hash mismatch detected

**Resolution**:
1. Detect hash mismatch via canonical hash comparison.
2. Identify nodes with divergent state.
3. Determine source of truth (e.g., first node to load personas).
4. Trigger re-sync from source to divergent nodes.
5. Merge deterministically using append-only rule.
6. Validate hash convergence.

**Determinism Guarantee**: Same divergence on any two nodes resolves identically.

### 9.2 Partial Propagation

**Scenario**: Update messages are lost or delayed; some nodes receive updates while others don't.

**Manifestation**:
- Node A has [persona-1, persona-2, persona-3]
- Node B has [persona-1, persona-2]
- Node C is offline

**Resolution**:
1. Propagation system detects delivery failure (retry mechanism).
2. Enqueue update message again for Node B.
3. Node B processes update and merges persona-3.
4. Node C rejoins cluster; receives all updates via catch-up mechanism.
5. All nodes eventually converge.

**Determinism Guarantee**: Eventual consistency guaranteed by message ordering (logical clock + node ID).

### 9.3 Merge Inconsistencies

**Scenario**: Merging snapshots A and B on Node 1 produces different result than merging on Node 2.

**Manifestation**:
- Node 1: merge(A, B) = Result-1
- Node 2: merge(A, B) = Result-2
- Result-1 hash != Result-2 hash

**Resolution**:
1. Merge algorithm is deterministic (tested in unit tests; see CIET-2.10.1.5 test suite).
2. If manifestation occurs, indicates bug in merge implementation.
3. Trigger panic with detailed logs; do not proceed.
4. Investigation required; rollback to last known-good state.

**Determinism Guarantee**: Should never occur; panic if it does.

### 9.4 Conflict Resolution Mismatches

**Scenario**: Conflict on two nodes is resolved differently.

**Manifestation**:
- Nodes have conflicting Runtime executor states.
- Node 1 resolves to state-A (based on logical_timestamp=10, node_id="node-1").
- Node 2 resolves to state-B (based on different logical_timestamp or node_id).

**Resolution**:
1. Logical clock assignment must be deterministic (unit tests verify).
2. Conflict resolution must use deterministic tie-breaking (lexicographic node_id).
3. If mismatch occurs, indicates clock skew or tie-breaking bug.
4. Trigger panic with detailed logs.

**Determinism Guarantee**: Should never occur with correct logical clock implementation.

### 9.5 Lookup Mismatches

**Scenario**: Lookup query returns different results on different nodes.

**Manifestation**:
- Node A: lookup_persona('analyst-core') → {metadata: {...}, node: 'node-1'}
- Node B: lookup_persona('analyst-core') → {error: NOT_FOUND, node: 'node-2'}

**Resolution**:
1. Node B is stale (snapshot not yet propagated).
2. Wait for propagation to complete.
3. Retry lookup; should now succeed on Node B.
4. If persists, trigger re-sync.

**Determinism Guarantee**: Temporary inconsistency during propagation is expected. Eventual consistency guaranteed after propagation completes.

### 9.6 Canonical Hash Drift

**Scenario**: All nodes report identical content but different canonical hashes.

**Manifestation**:
- Node 1: persona hash = 'abc...'
- Node 2: persona hash = 'def...'
- Both nodes report same persona list

**Resolution**:
1. Indicates serialization non-determinism (bug in JSON serialization).
2. Candidates: key ordering, value encoding, whitespace handling.
3. Trigger panic; investigate serialization code.
4. Run unit tests for serialization (should catch this in development).

**Determinism Guarantee**: Should never occur in production if serialization tests pass.

### 9.7 Serialization Inconsistencies

**Scenario**: Snapshot is serialized differently on two different invocations.

**Manifestation**:
- Same snapshot content serialized twice.
- Resulting JSON strings differ.

**Resolution**:
1. Verify sorting is applied consistently.
2. Verify encoding (UTF-8) is applied consistently.
3. Verify no timestamps or UUIDs leak into serialized data.
4. Add regression test for this specific scenario.

**Determinism Guarantee**: Serialization must be verified in unit tests before production deployment.

### 9.8 Network Partition Scenarios

**Scenario**: Network splits into two partitions; nodes within partition are connected, but partitions are isolated.

**Manifestation**:
- Partition A: Nodes [node-1, node-2] connected
- Partition B: Nodes [node-3] isolated
- Propagation messages can't cross partitions

**Resolution**:
1. Partition A continues to propagate updates within the partition.
2. Partition B's node-3 continues locally (no new updates received).
3. Network heals; partitions reconnect.
4. Nodes in Partition B receive backlog of updates from Partition A.
5. Merge deterministically using logical clocks.
6. Eventual consistency restored.

**Determinism Guarantee**: Merge order is deterministic (logical clock + node ID), so all nodes converge identically.

---

## 10. Risk Analysis

### 10.1 Technical Risks

**Risk 1: Logical Clock Skew**
- **Description**: Nodes' logical clocks diverge due to incorrect implementation.
- **Impact**: Conflict resolution produces different results on different nodes.
- **Probability**: Medium (logic clocks are subtle)
- **Mitigation**: 
  - Implement logical clock in centralized Lamport clock manager.
  - Unit tests verify clock never decreases.
  - Distributed tests verify clock increases monotonically across all nodes.

**Risk 2: Serialization Non-Determinism**
- **Description**: JSON serialization produces different output for same data.
- **Impact**: Canonical hashes diverge even though data is identical.
- **Probability**: Low (JSON standard is well-defined)
- **Mitigation**:
  - Enforce sorted keys and compact separators in serialization code.
  - Unit tests verify serialization of complex nested structures.
  - Fuzz tests with random data to find edge cases.

**Risk 3: Message Loss or Corruption**
- **Description**: Propagation messages are lost or corrupted in transit.
- **Impact**: Nodes diverge; eventual consistency violated.
- **Probability**: Medium (network is unreliable)
- **Mitigation**:
  - Implement message deduplication (by snapshot_id).
  - Implement message checksum (canonical hash + node_id).
  - Retry mechanism with exponential backoff.
  - Eventual consistency guarantees recovery.

**Risk 4: Concurrent Updates**
- **Description**: Two nodes simultaneously update the same entity (e.g., runtime executor).
- **Impact**: Conflict resolution on different nodes may yield different winners.
- **Probability**: Medium (concurrent execution expected)
- **Mitigation**:
  - Logical clock tie-breaking by node_id (deterministic).
  - Conflict resolution tests verify identical outcomes.
  - Distributed tests simulate concurrent updates.

### 10.2 Determinism Risks

**Risk 5: Clock-Based Values in Payloads**
- **Description**: Timestamps or wall-clock times leak into snapshot payloads.
- **Impact**: Identical content serializes to different JSON; hash divergence.
- **Probability**: Low (disciplined implementation avoids this)
- **Mitigation**:
  - Never include wall-clock timestamps in registry data.
  - Strip timestamps before serialization.
  - Unit tests verify no timestamps in serialized payloads.
  - Linting rules detect timestamp fields.

**Risk 6: Random Values in Entities**
- **Description**: UUIDs, random IDs, or pseudo-random values included in registry data.
- **Impact**: Hash divergence for semantically identical data.
- **Probability**: Low (registry entities should be deterministic)
- **Mitigation**:
  - All entity IDs must be deterministic (computed from content hash or provided).
  - Unit tests verify entity IDs are reproducible.
  - No random() calls in entity initialization.

**Risk 7: Platform-Specific Behavior**
- **Description**: Serialization or sorting behavior differs across operating systems or Python versions.
- **Impact**: Nodes on different platforms produce different hashes.
- **Probability**: Low (Python JSON is standardized)
- **Mitigation**:
  - Enforce Python version (3.12+).
  - Test on multiple platforms (Linux, macOS, Windows).
  - Containerized deployment ensures consistent environment.

### 10.3 Distributed-System Risks

**Risk 8: Byzantine Nodes**
- **Description**: A node maliciously reports false snapshots or hashes.
- **Impact**: Other nodes trust false data; system diverges.
- **Probability**: Low (assuming trusted deployment)
- **Mitigation**:
  - Assume honest-but-curious nodes (not Byzantine).
  - Cryptographic signatures on snapshots (future enhancement).
  - Majority voting on canonical hashes (future enhancement).
  - Network isolation (trusted network only).

**Risk 9: Silent Data Corruption**
- **Description**: Hardware fault or software bug silently corrupts registry data.
- **Impact**: Node diverges without detection.
- **Probability**: Low (rare but possible)
- **Mitigation**:
  - Canonical hash validation on every snapshot apply.
  - Hash mismatch triggers panic (fail-fast).
  - Periodic hash audits across nodes.
  - Checksummed persistent storage.

**Risk 10: Cascading Failures**
- **Description**: One node fails; failure cascades to others (e.g., via bad merge).
- **Impact**: Cluster-wide outage.
- **Probability**: Medium (large systems are fragile)
- **Mitigation**:
  - Failures are isolated (one node fails, others continue).
  - Merge algorithm is associative (failed node's updates don't cascade).
  - Quickstart procedure allows isolated node to rejoin.

### 10.4 Integration Risks

**Risk 11: Cross-Engine Reference Invalidation**
- **Description**: Persona/Scena/Provider references break during propagation.
- **Impact**: Lookups fail or return stale data.
- **Probability**: Low (references are registry-locked)
- **Mitigation**:
  - All references are immutable (registry-locked).
  - Unit tests verify reference validity.
  - Distributed tests verify references work across nodes.

**Risk 12: Runtime State Inconsistency**
- **Description**: Runtime executor state differs across nodes; lookups return different results.
- **Impact**: User queries get inconsistent responses.
- **Probability**: Medium (runtime is mutable)
- **Mitigation**:
  - Runtime registry uses deterministic merge (last-write-wins by logical clock).
  - Lookups document that results may vary during propagation.
  - Queries should use consistent-read semantics (wait for convergence).

---

## 11. Architectural Commentary

### What is Strong?

1. **Determinism by Design**: The distributed registry inherits determinism guarantees from single-node engines (CIET-2.10.1.1–1.4). Merge algorithm is order-independent (CRDT-like), ensuring convergence.

2. **Immutable Registry Lock**: Persona, Scena, Provider registries are append-only after load. This eliminates the hardest class of distributed conflicts (concurrent deletes, version mismatches).

3. **Logical Clock Tie-Breaking**: Using Lamport clocks instead of wall-clock timestamps avoids clock skew issues. Lexicographic node_id tie-breaking is deterministic and simple.

4. **Canonical Hash Verification**: Every snapshot includes a SHA256 hash. End-to-end integrity is verified on every receive. Mutations are 100% detectable.

5. **No External Dependencies**: The registry uses only JSON serialization and SHA256 (both deterministic, both standard). No external consensus protocol (ZooKeeper, etcd, Raft) required. Simpler, more predictable.

### What is Fragile?

1. **Network Partition Handling**: The current design assumes eventual consistency. During partition, nodes diverge. Healing is automatic but slow. No strong consistency guarantees.

2. **Single Point of Truth**: There is no authoritative source for registry data. Any node can initiate updates. Risk of circular propagation if not careful.

3. **No Versioning**: Registry snapshots do not include version numbers. If merge algorithm changes, old and new snapshots may merge incorrectly.

4. **Runtime State Mutability**: Runtime registry allows mutations, making distributed consistency harder than immutable Persona/Scena/Provider registries. Cross-node runtime lookups may be stale.

5. **Message Ordering Dependency**: Correctness depends on message ordering (by logical timestamp + node_id). If ordering is violated, merge produces incorrect results. No safety net.

### What Should Be Improved?

1. **Versioning**: Add version number to snapshots and merge algorithm. Allow safe rollout of merge algorithm changes.

2. **Byzantine Resilience**: Add cryptographic signatures to snapshots. Allow minority of faulty nodes without system-wide divergence.

3. **Stronger Consistency**: Add quorum-read and quorum-write semantics. Allow callers to choose consistency level (strong vs. eventual).

4. **Runtime Registry Snapshot**: Separate Runtime snapshot into immutable historical snapshots + mutable current state. Makes distribution easier.

5. **Multi-Tier Caching**: Add local caching of persona/scena/provider entities. Reduce propagation overhead for hot entities. Must maintain cache coherence (challenging).

6. **Partial Propagation**: Allow selective propagation (e.g., only persona-related updates). Reduces bandwidth for large deployments.

### What Should Be Deferred?

1. **Multi-Datacenter Replication**: Assume single cluster for now. Multi-datacenter adds consistency, latency, and network complexity. Defer to CIET-2.10.6+.

2. **Sharding**: Assume all nodes hold full registry. Sharding reduces memory footprint but complicates lookups. Defer to CIET-2.10.7+.

3. **Hierarchical Registry**: Assume flat registry. Hierarchical registries (master-slave, tree topologies) reduce propagation overhead. Defer to CIET-2.10.8+.

4. **Cross-Cluster Consensus**: Assume no cross-cluster coordination. Add only when multi-datacenter requirements arise. Defer.

5. **Compression and Serialization Optimization**: Current design uses uncompressed JSON. Compression (GZIP, ZSTD) reduces bandwidth but adds CPU overhead. Benchmark first; defer optimization.

---

## Appendix: Test Suite Structure (CIET-2.10.1.5)

The distributed registry test suite MUST validate all sections above. Expected structure:

- **test_distributed_snapshot_determinism_x1015.py**: Snapshot construction, serialization, transmission, validation (10+ tests).
- **test_distributed_propagation_determinism_x1015.py**: Update propagation, message ordering, batching (10+ tests).
- **test_distributed_merge_determinism_x1015.py**: Merge rules, idempotency, conflict resolution (15+ tests).
- **test_distributed_lookup_determinism_x1015.py**: Multi-node lookups, eventual consistency (10+ tests).
- **test_distributed_hash_alignment_x1015.py**: Canonical hash collection, comparison, drift detection (10+ tests).
- **test_distributed_edge_cases_x1015.py**: Network partitions, partial propagation, node divergence (10+ tests).

**Total Expected Tests**: 65+ tests covering all sections of this blueprint.

**Pass Criteria**: All tests passing; all canonical hashes aligned across simulated nodes; all edge cases handled deterministically.

---

**End of Technical Blueprint**

*This blueprint is intended to guide implementation of CIET-2.10.1.5 and inform technical decisions about the distributed registry layer. It reflects the Chorais Architect's deep analysis of the single-node engine designs (CIET-2.10.1.1–1.4) and the distributed systems challenges ahead.*
