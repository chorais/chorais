# Protected Core Model — Design Specification (X.13.CORE)
version: 1.0-beta

## 0. Tranche Contract
- Tranche ID: X.13.CORE
- Phase: Design only
- Status: Planned-to-freeze before X.13.CORE-IMPL and X.13.3
- Owner: Governance / Runtime Architecture
- Implementation guardrails:
  - no runtime code changes in this tranche
  - no core artefact hash spec generation in this tranche
  - no new evaluator or diagnostics code-family additions in this tranche

## 1. Purpose
- Define protected core artefacts.
- Prevent override, impersonation, and version gazumping.
- Provide stable identity for governance, security, replay sealing.

## 2. Protection Contract
- protection_contract: protected_core | stdlib | overrideable | experimental
- How it is attached (discovery + registry):
  - Discovery/classification emits a protection_contract value into metadata_extensions at ingest/materialization time.
  - Category registries persist protection_contract as part of canonical entry metadata.
  - protection_contract is treated as first-class metadata for precedence/governance/security evaluation.
- How it is enforced (registry + hub + replay):
  - Registry: reject registration attempts that violate protected_core overwrite, impersonation, and version rules.
  - Hub: reject retrieval/admission when entry identity/protection invariants are violated.
  - Replay: reject sealing/equivalence when protected identity surfaces diverge.

## 3. Canonical Artefact Identity Model
- Canonical ID: category:name@version
- Namespace rules (stdlib/plugins/workspace/scena).
- Why no “core” namespace is introduced:
  - Namespace already encodes source-domain and layering semantics.
  - Introducing a new core namespace would overload source semantics with protection semantics.
  - Protection is orthogonal and should be explicit in protection_contract.
- How protection_contract replaces namespace-based protection:
  - Namespace remains location/source classification.
  - protection_contract becomes the authoritative protection policy signal.

## 4. Immutable Artefact Identity (Design Only)
- Define what fields contribute to identity:
  - metadata
  - adapter identity
  - capability contract
  - governance/security/federation metadata
  - version
  - namespace
  - protection_contract
- Identity invariants:
  - Identity fields are deterministic and JSON-serializable.
  - Identity must exclude runtime-context and other ephemeral values.
  - Identity is stable across discovery, registry materialization, and hub retrieval.
- DO NOT generate hashes here (implementation tranche).

### 4.1 Category Identity Field Profiles (Frozen Design-Level Components)
- Providers:
  - category, name, version, namespace, protection_contract
  - provider metadata contract
  - adapter identity descriptor
  - capability contract
  - governance/security/federation metadata
- Memory:
  - category, name, version, namespace, protection_contract
  - memory backend metadata contract
  - adapter identity descriptor
  - capability contract
  - governance/security/federation metadata
- Personas:
  - category, name, version, namespace, protection_contract
  - persona payload metadata contract
  - routing/mapping metadata
  - capability contract
  - governance/security/federation metadata
- Clusters:
  - category, name, version, namespace, protection_contract
  - cluster payload metadata contract
  - persona membership/routing metadata
  - capability contract
  - governance/security/federation metadata
- Pipes:
  - category, name, version, namespace, protection_contract
  - pipe metadata contract
  - adapter identity descriptor
  - capability contract
  - governance/security/federation metadata

## 5. Registry Enforcement Rules
- No overwrite of protected_core entries.
- No impersonation of protected_core entries.
- No version gazumping.
- No namespace impersonation.
- How registry rejects invalid registrations:
  - reject same canonical ID replacement when incumbent protection_contract is protected_core.
  - reject same category:name with synthetic/rebased version intended to shadow protected_core lineage.
  - reject source/namespace misrepresentation against canonical provenance + namespace rules.
  - emit deterministic diagnostics with enforcement code families and fail-closed behavior.

## 6. Discovery Enforcement Rules
- Static vs dynamic precedence.
- Workspace/plugin manifests cannot override protected_core.
- Manifest schema enforcement.
- Precedence layering with protected_core at the top.
- Discovery constraints:
  - Discovery may still ingest candidate entries for diagnostics, but admission to effective runtime sets must reject protected_core conflicts.
  - dynamic precedence does not authorize protected_core replacement.

## 7. Hub Enforcement Rules
- get_entry must reject mismatched protected_core entries.
- Enforcement of governance/security/federation contracts.
- Enforcement of precedence contracts.
- Enforcement of compatibility contracts.
- Hub invariants:
  - protected_core identity mismatch is a hard block.
  - non-authoritative precedence remains blocked even outside protected_core surfaces.

## 8. Replay Sealing Integration
- How protected_core identity integrates with:
  - registry hash
  - scena hash
  - envelope hash
- Replay rules:
  - protected_core identity contributes to stable registry-bound artefact surfaces.
  - divergence between sealed identity surfaces and replay-time identity surfaces is a block condition.
- How mismatches produce X7Rxx or X7C6x failures:
  - replay sealing mismatch classes map to X7Rxx failures.
  - expected registry envelope divergence maps to X7C6x/X7C67-style failures.

## 9. Compatibility Contract Integration
- Major/minor version rules.
- Explicit override requirements.
- Why protected_core cannot be overridden even with compatibility override:
  - Compatibility override is for admissibility across version relations, not ownership/protection replacement.
  - protected_core overwrite prohibition supersedes compatibility override permissions.

## 10. Category-Specific Application
- Providers: which backends become protected_core.
  - Intended Beta protected_core set: openai (governance canonical provider baseline).
  - Additional providers remain stdlib or overrideable unless explicitly promoted by governed review.
- Memory: which backends become protected_core.
  - Intended Beta protected_core set: in_memory, sqlite, faiss_vector (frozen Beta memory baseline from Memory Pack v1 design).
- Personas: which personas become protected_core.
  - Intended Beta protected_core set: PersonaReplay@1.0, analyst@1.0, governor.
- Clusters: which clusters become protected_core.
  - Intended Beta protected_core set: ClusterReplay@1.0.
- Pipes: which core pipes become protected_core.
  - Intended Beta protected_core set: sanitize.
- Selection rule (design-level):
  - Mark artefacts as protected_core when they are required for Beta deterministic execution, governance, and replay baselines.

## 12. Dependencies and Ordering
- Upstream dependencies:
  - X.12 replay sealing + registry hash stability
  - existing registry/discovery/hub enforcement behavior baseline
  - Provider Pack v1 and Memory Pack v1 design baselines
- Downstream dependants:
  - X.13.CORE-IMPL (enforcement + core hash spec generation)
  - X.13.3 Pipes Pack v1 and subsequent core-capability packs

## 13. Acceptance Criteria (Design Freeze)
- design artefacts exist and are internally consistent
- protection classes and semantics are unambiguous
- identity model and field contributions are frozen at design level
- precedence layering and static/dynamic interaction are frozen at design level
- category-specific intended Beta protected_core mappings are explicit
- no runtime implementation changes have occurred in this tranche

## 14. Non-Goals
- introducing a new core namespace
- changing existing runtime diagnostic code families
- implementing enforcement path changes in this tranche
- generating the core artefact hash spec in this tranche

## 15. Risks and Mitigations
- Risk: design drift during implementation
  - Mitigation: freeze X.13.CORE before X.13.CORE-IMPL and require governed change tranche for post-freeze modifications.
- Risk: over-constraining future capability packs
  - Mitigation: preserve additive-friendly model with explicit overrideable coexistence.
- Risk: replay/model misalignment
  - Mitigation: keep explicit mapping from protected identity surfaces to existing replay sealing and envelope divergence checks.

## 16. Governance Notes
- No runtime/governance/lifecycle/DAG changes required.
- This design is additive and prepares for implementation in X.13.CORE-IMPL.
- The implementation tranche will define concrete identity hashing, contract schema wiring, and enforcement diagnostics without changing frozen runtime invariants.
