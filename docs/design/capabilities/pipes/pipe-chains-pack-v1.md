# Pipe Chains Pack v1 - Design Specification (X.13.4)
version: 1.0-beta
status: Design Only
tranche: X.13.4

## 1. Purpose
Pipe Chains Pack v1 defines the canonical design contract for deterministic multi-hop pipe composition on top of Pipes Pack v1. This tranche is design-only and does not introduce runtime implementation changes.

## 2. Definition: Pipe Chain
A pipe chain is an ordered composition of pipe steps where output from one hop is the input to the next hop under a deterministic execution contract.

Design boundary:
- Chain definition is declarative and metadata-driven.
- Chain identity is derived from deterministic chain metadata and ordered hop declarations.
- Chain governance is evaluated as chain-level policy plus hop-level policy from Pipes Pack v1.

## 3. Canonical Chain Types
### 3.1 linear_chain
- Description: strict ordered hop execution from index 0 to N-1.
- Status: in-scope for v1 design.

### 3.2 conditional_chain
- Description: ordered chain where each hop may be declared with static eligibility predicates.
- Status: in-scope for v1 design, deterministic predicate evaluation only.

### 3.3 branching_chain
- Description: explicit branch topology with declared branch transitions.
- Status: design only in X.13.4; runtime implementation deferred.

## 4. Chain-Level Identity Fields
A chain identity surface must include:
- chain_name
- chain_version
- chain_type
- ordered_pipe_list
- chain_namespace
- protection_contract
- compatibility_contract
- governance_contract
- security_contract
- federation_contract
- provenance_contract
- chain_metadata

Identity invariants:
- Identity payload must be JSON-serializable.
- Identity payload must exclude runtime-context and ephemeral fields.
- Identity serialization and hashing must be deterministic.

## 5. Contract References
- Chain metadata schema reference:
  - contracts/pipe-chain-metadata-schema.md
- Chain execution contract reference:
  - contracts/pipe-chain-execution-contract.md
- Chain governance contract reference:
  - contracts/pipe-chain-governance-contract.md

## 6. Integration with Pipes Pack v1
- Hop declarations in ordered_pipe_list must reference canonical pipe identities from Pipes Pack v1 where applicable.
- Hop-level contracts remain authoritative for per-pipe metadata, compatibility, and governance constraints.
- Chain-level contract does not override protected-core invariants of underlying pipes.

## 7. Integration with Protected-Core Identity Model
- Chain identity follows the same deterministic identity principles defined for protected-core surfaces.
- Chain protection signal uses protection_contract as authoritative policy field.
- In v1, chains are not protected_core, but chain identity must remain replay-stable and governance-grade.

## 8. Integration with compatibility_contract
- Chain compatibility_contract defines chain-level admissibility and version relations.
- Chain compatibility must be jointly satisfied with each hop compatibility contract.
- compatibility override cannot bypass hop-level protected-core prohibitions.

## 9. Integration with Replay Sealing Metadata
- Chain execution contributes deterministic chain-level identity and envelope surfaces to replay sealing.
- Replay sealing metadata must include chain identity hash and ordered hop identity trace.
- Divergence between sealed and replay-time chain identity surfaces is a block condition under existing replay enforcement families.

## 10. Determinism and Governance-Grade Constraints
- Fixed field names and canonical envelope shape.
- Additive-only evolution after Beta freeze.
- No silent field deletion or rename in identity-relevant surfaces.
- Any post-freeze mutation requires governed tranche authorization.

## 11. Non-Goals
- No runtime chain engine implementation.
- No dynamic grammar or syntax extension.
- No evaluator code-family expansion in this design tranche.
