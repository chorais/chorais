# Release v1.0 sutarti.engine.communication.contract-definition Contract

Category: Sutarti Lane Macro-Tranche Design
Branch: sutarti
Tranche: sutarti.engine.communication.contract-definition
Theme: engine
Semantic Name: communication.contract-definition
Status: Authoritative Draft (Design Complete)
Date: 2026-05-31
Authority Order:
- Release v1.0 Governance Charter
- Sutarti Engine Distributed Contract
- Persona Layer Architecture Diagram
- Chorais Engine Architecture Overview
- Path-persona Overview
- Release v1.0 Path-B SIDAS surface
- Sutarti namespace reservation in distributed-runtime ADRs

## 1. Scope and Non-Goals

This tranche defines the Sutarti communication contract for distributed, cross-instance communication between Sutarti instances and their local Chorais-bound distributed engine surfaces.

This tranche defines contract semantics only.

This tranche does not define:
- execution semantics
- provider, tool, or memory semantics
- persona, scena, or IR semantics
- transport implementation details
- registry implementation details
- consensus or replication internals

## 2. Transport Abstraction

### 2.1 Transport Surface

The canonical transport abstraction is `sutarti.transport`.

It MUST support these transport families:
- HTTP/REST over TLS 1.3 or QUIC
- message queues: Kafka, NATS, RabbitMQ, SQS
- peer-to-peer channels: WebSockets, QUIC streams
- local IPC: Unix sockets, pipes

The transport contract exposes these operations:
- send(message, metadata)
- receive()
- ack()
- nack()
- retry_policy()
- timeout_policy()
- verify_integrity()

### 2.2 Transport Capability Metadata

Every transport advertises deterministic capability metadata:
- transport_id
- transport_family
- transport_version
- security_mode
- delivery_semantics
- ordering_guarantee
- integrity_guarantee
- privacy_mode_support
- ack_support
- nack_support
- timeout_profile

### 2.3 Transport Selection Rules

Transport selection is deterministic:
1. select the transport that satisfies the required security mode
2. prefer the smallest capability surface that satisfies the message contract
3. prefer transports with stronger ordering guarantees when multiple choices are valid
4. tie-break by canonical tuple:
   - transport_family
   - transport_id
   - transport_version

### 2.4 Deterministic Fallback Behavior

Fallback behavior MUST be deterministic and fail-closed:
- if the preferred transport is unavailable, choose the next valid transport in canonical order
- if no transport satisfies the required security mode, the message MUST fail with a deterministic transport failure envelope
- fallback MUST preserve message identity, correlation, and audit lineage

## 3. Serialization Rules

### 3.1 Supported Formats

The canonical serialization contract MUST support:
- JSON
- CBOR
- MessagePack
- Protobuf
- Cap’n Proto

### 3.2 Canonicalization Rules

All serialized messages MUST be canonicalized before hashing or signing.

Canonicalization rules:
- map keys are sorted lexically
- object fields are emitted in contract-defined order when the format permits field ordering
- list ordering is preserved only when the contract defines list order as semantic
- binary payloads are base64 or format-native binary only when explicitly required by the envelope schema
- timestamps are normalized to canonical UTC form
- numeric representations are normalized to a single contract-defined encoding per format

### 3.3 Schema Evolution Rules

Schema evolution is governed by deterministic compatibility rules:
- additive fields MAY be introduced as optional fields
- required field removal is a breaking change
- semantic renames require versioned aliases
- unsupported schema versions fail closed
- unknown extension fields are preserved only when explicitly marked forward-compatible

### 3.4 Message Versioning Rules

Serialized messages MUST include `version` and `serialization_format`.

Versioning rules:
- major version changes are incompatible unless explicitly aliased
- minor version changes MAY remain compatible when canonical decoding is preserved
- version comparison MUST be lexical-semver aware and deterministic

### 3.5 Deterministic Hashing Rules

Hashing MUST use canonical serialized content after redaction and canonicalization.

Hashing rules:
- identical logical messages produce identical hashes across supported formats
- hashes MUST be computed over the canonical envelope projection, not raw in-memory objects
- transport metadata excluded from the hash unless marked hash-bound in the envelope contract

## 4. Encryption, Authentication, and Signature Requirements

### 4.1 Transport-Layer Security

Transport-layer requirements:
- HTTP/REST MUST use TLS 1.3 or QUIC
- instance-to-instance communication MUST use mTLS
- certificate pinning MUST be supported for trusted instance sets
- key rotation MUST be explicit, deterministic, and auditable

### 4.2 Message-Layer Security

Message-layer requirements:
- payloads MUST support authenticated encryption using AES-GCM or ChaCha20-Poly1305
- envelopes MUST support signatures using Ed25519 or ECDSA
- every signed message MUST include nonce, timestamp, and replay-protection metadata

### 4.3 Signature Verification Rules

Signature verification MUST be deterministic:
1. verify message version and serialization format
2. verify envelope hash against the canonical payload hash
3. verify the signature against the canonical signed envelope bytes
4. verify nonce uniqueness within the replay window
5. verify timestamp freshness against the deterministic clock policy

### 4.4 Tamper Detection Behavior

Tamper detection is fail-closed:
- invalid signatures produce an authentication failure envelope
- hash mismatches produce an integrity failure envelope
- replay detections produce a replay failure envelope
- tampered payloads MUST not be forwarded to downstream contract consumers

### 4.5 Invalid Signature Failure Envelopes

Invalid signature failures MUST include:
- failure_code
- failure_family
- signature_algorithm
- signing_key_id
- message_id
- correlation_id
- receiver_instance
- deterministic remediation hint

## 5. Message Envelope Contract

### 5.1 Canonical Envelope Fields

The canonical Sutarti message envelope MUST include:
- message_id
- correlation_id
- causation_id
- sender_instance
- receiver_instance
- timestamp
- payload_hash
- signature
- transport_metadata
- serialization_format
- version

### 5.2 Envelope Ordering Rules

Envelope fields are ordered canonically as follows:
1. version
2. message_id
3. correlation_id
4. causation_id
5. sender_instance
6. receiver_instance
7. timestamp
8. serialization_format
9. payload_hash
10. signature
11. transport_metadata

### 5.3 Deterministic Hashing Rules

Envelope hashing MUST use the canonical envelope projection without the signature field.

The payload hash MUST be derived from the canonical serialized payload after canonicalization and redaction.

### 5.4 Deterministic Signature Rules

Signature inputs MUST include:
- canonical envelope fields
- canonical payload hash
- version
- serialization_format

Signature inputs MUST exclude transport-specific transient state unless explicitly designated as signature-bound metadata.

### 5.5 Timestamp Rules

Timestamps MUST be canonical UTC values with deterministic precision.

Timestamp ordering MUST be stable for equivalent events and MAY be tied to a contract-defined monotonic sequence when available.

## 6. Registry Synchronization Protocols

### 6.1 Sync Modes

The contract defines these synchronization modes:
- push: local to distributed
- pull: distributed to local
- gossip: peer-to-peer
- event-driven: queue-based

### 6.2 Sync Message Types

Synchronization uses deterministic message families:
- registry_snapshot
- registry_delta
- registry_ack
- registry_revocation
- registry_conflict
- registry_checkpoint

### 6.3 Sync Frequency Rules

Sync frequency is contract-controlled and deterministic:
- push MAY be periodic or threshold-triggered
- pull MUST be explicit or scheduled under a deterministic cadence
- gossip MUST respect bounded fanout and bounded hop rules
- event-driven sync MUST preserve event ordering within the queue contract

### 6.4 Conflict Resolution Rules

Conflict resolution is fail-closed unless the contract defines a deterministic precedence rule.

Conflict precedence:
1. explicit revocation
2. current-instance authoritative claim
3. latest valid signed claim
4. canonical tie-break by instance_id then claim_hash

### 6.5 Partial Update Rules

Partial updates MUST be explicitly marked partial.

Partial update behavior:
- preserve unchanged claims
- atomically apply all validated claim fragments in the batch
- reject partially invalid batches unless the contract defines segmented commit semantics

### 6.6 Revocation Propagation Rules

Revocations MUST propagate deterministically across all sync modes.

Revocation rules:
- revoked claims are tombstoned with deterministic retention metadata
- revoked claims MUST not re-enter the registry through stale gossip or replayed events
- revocation acknowledgements MUST include the revocation hash and source instance

## 7. Failure Semantics

### 7.1 Failure Families

The contract defines these deterministic failure families:
- E-SUT-COMM-NETWORK
- E-SUT-COMM-TIMEOUT
- E-SUT-COMM-DROP
- E-SUT-COMM-SIGNATURE
- E-SUT-COMM-HASH
- E-SUT-COMM-VERSION
- E-SUT-COMM-REGISTRY
- E-SUT-COMM-REPLAY

### 7.2 Retry Semantics

Retry behavior MUST be deterministic and policy-bound:
- retries occur only for retryable failures defined by contract policy
- retry intervals use exponential backoff with deterministic bounds
- jitter, if allowed, MUST be seeded deterministically from message_id and attempt number
- retries MUST preserve message identity and correlation identifiers

### 7.3 Backoff Rules

Backoff progression MUST be canonical:
- attempt 1: base interval
- attempt n: base interval multiplied by the deterministic exponent schedule
- maximum retry count and maximum elapsed time MUST be explicit in policy metadata

### 7.4 Deterministic Fallback Behavior

When retries exhaust or a failure is non-retryable:
- return a deterministic failure envelope
- preserve audit lineage and causal metadata
- mark the message as terminal failure or terminal rejection according to failure family

## 8. Observability, Lineage, and Audit

### 8.1 Message-Level Lineage

Every communication event MUST record:
- message_id
- correlation_id
- causation_id
- instance_path
- registry_path

### 8.2 Audit Requirements

All distributed communications MUST be auditable.

Audit requirements:
- log all sends, receives, acks, nacks, retries, and failures
- include deterministic digests for envelope, payload, and routing decisions
- support replay for audit review and deterministic reconstruction

### 8.3 Audit Record Schema

An audit record MUST include:
- audit_id
- event_type
- timestamp
- message_id
- correlation_id
- causation_id
- sender_instance
- receiver_instance
- transport_id
- serialization_format
- payload_digest
- envelope_digest
- decision_digest
- outcome
- failure_code

### 8.4 Retention Rules

Retention MUST be policy-driven and deterministic:
- successful communications and failure records MUST be retained for the configured audit window
- revocation and replay records MUST be retained at least as long as dependent lineage records
- retention policies MUST be explicit and versioned

### 8.5 Privacy and Redaction Rules

Audit data MUST respect privacy mode:
- sensitive payload fields MAY be redacted in logs
- redaction MUST preserve stable digests when required by the audit contract
- redacted audit records MUST still preserve lineage, failure, and timing surfaces necessary for deterministic replay

## 9. Cross-Instance Persona Composition Communication Rules

### 9.1 Remote Persona Resolution

Remote persona resolution MUST be deterministic:
- resolve candidate remote personas using canonical registry claims only
- verify remote persona metadata before composition
- verify remote persona hash and version before inclusion

### 9.2 Remote Persona Verification

Remote persona verification MUST validate:
- identity keys
- lineage keys
- version compatibility
- canonical hash match
- signature validity for the transmitted claim envelope

### 9.3 Stitching Rules

Local and remote personas MAY be stitched into a single execution plan only when:
- the communication envelope is authenticated
- the remote persona is version-compatible
- the remote persona hash matches the canonical claim
- privacy mode permits the required metadata disclosure

### 9.4 Deterministic Failure Behavior

If remote persona verification fails:
- the composition MUST fail closed
- the failure MUST be recorded with deterministic audit metadata
- no partial persona stitching may be used unless the contract defines an explicit partial-plan mode

### 9.5 Deterministic Audit Behavior

Cross-instance persona composition audit records MUST include:
- remote instance identity
- remote claim digest
- verification outcome
- composition scope
- privacy mode
- final stitched-plan digest

## 10. Preconditions for Downstream Sutarti Tranches

This tranche defines prerequisites for the following future contracts:

- sutarti.provider.registry.contract-definition
  - requires transport-capable registry synchronization and signed registry claim exchange
- sutarti.tool-and-memory.subtrate.contract-definition
  - requires deterministic envelope, audit, and transport security surfaces for tool/memory claim propagation
- sutarti.engine.safety.semantic-enforcement
  - requires canonical communication lineage, failure envelopes, and verifiable audit digests

## 11. Verification

This tranche is design complete and requires no runtime implementation to validate the contract definition itself.

Expected downstream checks when implementation begins:
- transport capability conformance tests
- serialization canonicalization tests
- encryption/signature verification tests
- envelope hashing and ordering tests
- registry sync protocol tests
- retry/backoff determinism tests
- audit replay tests
- cross-instance persona composition communication tests
