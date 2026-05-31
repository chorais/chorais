# Release v1.0 sutarti.engine.implementation.registry

Category: Sutarti Lane Macro-Tranche Design
Branch: sutarti
Tranche: sutarti.engine.implementation.registry
Theme: implementation
Semantic Name: engine.implementation.registry
Status: Authoritative Draft (Implementation Complete)
Date: 2026-05-31
Authority Order:
- Release v1.0 Governance Charter
- Sutarti Engine Distributed Contract
- Sutarti Communication Contract
- Sutarti Engine Registry Contract Suite
- Sutarti Engine Registry Verification Contract
- Sutarti Engine Registry Safety Enforcement Contract
- Sutarti Tool & Memory Substrate Contract
- Sutarti Tool & Memory Substrate Verification Contract
- Sutarti Tool & Memory Substrate Safety Enforcement Contract
- Sutarti Execution Contract
- Sutarti Execution Verification Contract
- Sutarti Engine Safety Enforcement Contract
- Sutarti Engine Golden/Dark/Fastlane Verification Suite
- Sutarti Engine Implementation Bootstrap
- Persona Layer Architecture Diagram
- Chorais Engine Architecture Overview
- Path-persona Overview

## 1. Scope and Non-Goals

This tranche implements deterministic, contract-aligned Sutarti registry runtime behavior using the bootstrap runtime structure.

This tranche implements:
- deterministic loading for all registry families
- deterministic resolution and precedence
- sync adapter integration for push/pull/gossip/event-driven modes
- safety and verification hook integration
- cross-instance resolution checks
- canonical hashing and signature validation
- privacy and export enforcement

This tranche does not implement:
- provider behavior
- persona, scena, or IR semantics
- execution semantics

## 2. Registry Loading Implementation

Implemented in:
- sutarti/engine/registry/loader.py
- sutarti/engine/registry/contracts.py

Loading behavior:
- canonicalizes family names across all required families
- canonicalizes identity and metadata
- validates version shape and compatibility surfaces
- validates required metadata keys
- applies privacy and export constraints at load time
- computes canonical claim hash from deterministic envelope projection
- verifies signatures when required by scope
- emits deterministic failure envelopes through contract errors

Supported registry families:
- personas
- scenas
- pipes
- pipe_chains
- workspace
- providers
- memory_providers
- ingress_providers
- governor_providers
- clusters
- safety

## 3. Registry Resolution Implementation

Implemented in:
- sutarti/engine/registry/resolver.py

Resolution behavior:
- validates identity matching
- enforces version compatibility
- validates metadata compatibility requirements
- validates capability compatibility requirements
- enforces privacy and export visibility
- validates optional cross-instance reference envelopes
- fails closed on mismatch with deterministic error codes

## 4. Sync Adapter Integration

Implemented in:
- sutarti/engine/registry/sync_adapter.py

Sync behavior:
- supports push, pull, gossip, and event-driven modes
- validates sync message mode and type
- validates canonical message hash/signature when provided
- applies deterministic snapshot replacement
- applies deterministic delta merge
- applies deterministic revocation tombstoning
- resolves conflicts with deterministic precedence
- integrates communication canonical serializer and verifier

## 5. Safety Enforcement Integration

Implemented in:
- sutarti/engine/registry/hub.py
- sutarti/engine/registry/errors.py

Safety behavior:
- provides pre and post safety hook phases
- executes hooks as fail-closed gates
- converts hook failures into deterministic safety envelopes
- centralizes safety hook execution for lookup and sync flows

## 6. Verification Hook Integration

Implemented in:
- sutarti/engine/registry/hub.py
- sutarti/engine/registry/errors.py

Verification behavior:
- provides pre and post verification hook phases
- executes hooks for lookup and sync flows
- supports envelope, metadata, and cross-instance checks via hook context
- converts hook failures into deterministic verification envelopes

## 7. Precedence and Conflict Resolution Implementation

Implemented in:
- sutarti/engine/registry/contracts.py
- sutarti/engine/registry/sync_adapter.py

Precedence behavior:
1. explicit revocation
2. authoritative local claim
3. latest valid signed claim
4. canonical tie-break by registry_id then claim_hash

Conflict behavior:
- conflict messages collapse to a deterministic winner using precedence rules
- revocation causes fail-closed resolution

## 8. Cross-Instance Resolution Implementation

Implemented in:
- sutarti/engine/registry/contracts.py
- sutarti/engine/registry/resolver.py

Cross-instance behavior:
- validates identity, version, hash, signature, and export mode fields
- enforces metadata and capability compatibility checks
- emits deterministic failure envelopes for mismatches

## 9. Hashing and Signature Implementation

Implemented in:
- sutarti/engine/registry/contracts.py
- sutarti/engine/communication/signer.py
- sutarti/engine/communication/verifier.py

Integrity behavior:
- canonical projection excludes non-contract noise
- hash is SHA-256 over canonical serialized payload
- signature validation is deterministic and hash-aligned
- required signature scope is enforced
- hash/signature mismatch and missing signature fail closed

## 10. Privacy and Export Implementation

Implemented in:
- sutarti/engine/registry/contracts.py
- sutarti/engine/registry/resolver.py

Privacy behavior:
- private mode is default
- public mode is explicitly recognized
- explicit_export mode requires exported metadata
- unauthorized remote visibility of private entries is rejected
- missing export metadata is rejected
- unknown visibility modes fail closed

## 11. Runtime Wiring

Implemented in:
- sutarti/engine/registry/hub.py

Hub wiring behavior:
- bootstraps loader, resolver, and sync adapter with shared local_instance_id
- keeps resolver view synchronized with loaded and synced families
- runs safety and verification hooks around lookup and sync flows

## 12. Next Implementation Tranches

This tranche defines prerequisites for:
- sutarti.engine.implementation.communication
- sutarti.engine.implementation.sync
- sutarti.engine.implementation.substrate
- sutarti.engine.implementation.execution
- sutarti.engine.implementation.safety
- sutarti.engine.implementation.verification-runtime

## 13. Verification

Validation performed for this tranche:
- static error check across implemented registry modules
- static error check for tranche document and session log

Result:
- no errors found
