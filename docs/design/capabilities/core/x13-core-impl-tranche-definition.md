# X.13.CORE-IMPL Tranche Definition — Protected Core Enforcement & Identity Implementation
version: 1.0-beta

## 1. Tranche overview

- Tranche ID: X.13.CORE-IMPL
- Name: Protected Core Enforcement & Identity Implementation
- Phase: Implementation (runtime + spec)
- Owner: Runtime Architecture / Governance Conductor
- Status: Planned (must follow X.13.CORE design freeze)

Purpose:
- implement runtime enforcement in registry, discovery, hub, and replay sealing
- generate machine-readable core artefact hash spec under spec/core/
- integrate protected_core semantics across all categories
- enforce compatibility, precedence, and governance constraints for protected_core
- deliver full test coverage for enforcement paths

## 2. Scope

### 2.1 In scope

1. Core artefact identity hashing (spec generation)
- implement deterministic hashing for all identity components defined in X.13.CORE
- generate canonical spec file:
  - chorais/spec/core/core-artefact-hashes-v1.json
- include hashes for protected core artefacts across:
  - providers
  - memory backends
  - personas
  - clusters
  - pipes

2. Registry enforcement
- reject overrides of protected_core artefacts
- reject namespace impersonation
- reject version gazumping
- reject mismatched identity (hash mismatch)
- enforce protection_contract semantics

3. Discovery enforcement
- reject workspace/plugin manifest collisions with protected_core artefacts
- enforce static/dynamic precedence with protected_core dominance
- attach protection_contract metadata during ingestion
- validate manifests against identity and protection rules

4. Hub enforcement
- reject get_entry returns for protected_core identity mismatch
- enforce precedence_contract with protected_core dominance
- enforce compatibility_contract for version mismatches
- integrate identity checks into governance/security/federation evaluation pathways

5. Replay sealing integration
- include core artefact hashes in registry hash computation
- reject execution when protected_core artefacts mismatch
- emit existing X7Rxx and X7C6x failure classes for identity drift

6. Compatibility evaluator integration
- block major/minor mismatches for protected_core artefacts
- allow compatibility overrides for non-core artefacts only
- enforce identity stability across versions

7. Test suite expansion
- add golden/dark/fastlane/integration coverage for:
  - protected_core registration rejection
  - protected_core discovery rejection
  - protected_core precedence enforcement
  - protected_core identity mismatch
  - replay sealing failures for core drift
  - compatibility evaluator behavior
  - namespace impersonation rejection
  - version gazumping rejection

### 2.2 Out of scope

- new capability packs (including Pipes Pack v1 delivery work)
- new governance matrices
- new X7R/X7C/X7B code families (reuse existing)
- scena syntax or chord grammar changes
- new persona/cluster/provider/memory definitions beyond protected_core marking of existing artefacts

## 3. Deliverables

### 3.1 Runtime code changes

Registry layer:
- protected_core overwrite prohibition
- identity validation on registration
- namespace impersonation detection
- version gazumping detection
- protection_contract attachment and validation

Discovery layer:
- protected_core collision detection
- precedence enforcement
- manifest validation against identity rules
- protection_contract propagation

Hub layer:
- identity enforcement in get_entry
- precedence enforcement
- compatibility enforcement
- governance/security/federation integration

Replay sealing:
- core artefact hash integration into registry hash
- identity mismatch detection
- X7Rxx/X7C6x emission using existing code families

Compatibility evaluator:
- strict enforcement for protected_core
- override rules for non-core

### 3.2 Spec generation

Core artefact hash spec:
- create chorais/spec/core/core-artefact-hashes-v1.json
- include canonical identity + deterministic hash per protected artefact
- include versioned schema
- machine-readable sealed format
- this spec becomes part of replay sealed identity surface

### 3.3 Test coverage

Add tests for:
- registry enforcement
- discovery enforcement
- hub enforcement
- replay sealing
- compatibility evaluator
- precedence model
- identity hashing correctness
- spec loading and validation

Required suites:
- golden tests
- dark tests
- fastlane tests
- integration tests

## 4. Dependencies & ordering

### 4.1 Upstream dependencies

- X.13.CORE design tranche freeze
- Provider Pack v1 and Memory Pack v1 stability
- X.12 replay sealing stability
- stable registry/discovery/hub baseline

### 4.2 Downstream dependants

- X.13.3 Pipes Pack v1
- Core Personas Pack v1
- Core Clusters Pack v1
- future packs requiring protected_core semantics

## 5. Acceptance criteria

X.13.CORE-IMPL is complete when:
1. enforcement logic is implemented in registry/discovery/hub/replay/compatibility paths
2. core artefact hash spec exists and validates: spec/core/core-artefact-hashes-v1.json
3. protected_core artefacts are sealed across providers/memory/personas/clusters/pipes
4. enforcement paths have golden/dark/fastlane/integration test coverage
5. replay sealing rejects identity drift with existing X7Rxx/X7C6x classes
6. precedence model is enforced with protected_core dominance
7. X.13.CORE design remains unchanged during implementation

## 6. Non-goals

- introducing new artefacts
- changing governance matrices
- changing scena syntax
- changing chord grammar
- implementing Pipes Pack v1
- implementing other capability packs

## 7. Risks & mitigations

- Risk: identity hashing instability
  - Mitigation: deterministic serialization + golden coverage
- Risk: workspace behavior regression
  - Mitigation: enforce protected_core only for designated core artefacts, retain overrideability for non-core
- Risk: replay sealing over-strictness
  - Mitigation: explicit protected_core vs overrideable separation in enforcement
- Risk: spec drift
  - Mitigation: versioned sealed spec surface; changes require new tranche
