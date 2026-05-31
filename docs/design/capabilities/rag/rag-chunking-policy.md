# RAG Chunking Policy — RAG Pack v1.1
version: 1.1-beta
status: Design Only
tranche: X.13.x

## 1. Purpose
RAG Chunking Policy defines canonical chunking declarations for retrieval augmentation workflows under RAG Pack v1.1.

This policy exists to:
- standardize chunk size and overlap declarations
- define semantic versus fixed chunking governance boundaries
- preserve deterministic chunk metadata envelopes
- ensure chunking declarations remain auditable and policy-controlled

## 2. Scope
This policy applies to chunking declarations used by RAG pipeline contracts.

Scope boundaries:
- Design-only chunking policy contract
- No runtime chunking engine behavior
- No scena or replay contract changes
- No protected-core interactions

## 3. Chunking Policy Model
Chunking model surfaces:
- chunk size rules
- overlap rules
- semantic chunking declarations
- fixed chunking declarations

Model rules:
- chunking mode must be explicitly declared
- chunk size constraints must be explicit and bounded
- overlap constraints must be explicit and deterministic
- mode switching must be policy-declared, not inferred

## 4. Chunking Metadata Schema
Required fields:
- chunking_policy_name
- chunking_policy_version
- chunking_mode
- chunk_size_rule
- overlap_rule
- chunk_metadata

Optional fields:
- boundary_rule
- semantic_hint_profile
- normalization_profile_ref
- warning_list

Schema rules:
- chunking_mode must be one of semantic or fixed
- chunk_size_rule must be deterministic in declared units
- overlap_rule must be deterministic in declared units
- optional fields follow omit-when-absent semantics

## 5. Deterministic Serialization Rules
Chunking policy serialization rules are normative:
- metadata must be JSON-serializable
- field names are fixed and case-sensitive
- object/map keys serialize in deterministic lexical order
- list ordering preserves semantic ordering
- optional fields are omitted when absent
- equivalent chunking declarations produce equivalent envelope shape

## 6. Governance Boundaries
Chunking governance boundaries are normative.

Chunking policies must not:
- introduce undeclared chunking modes
- inject undeclared metadata fields
- bypass pipeline contract governance
- redefine tool/provider semantics
- introduce new governance families

Chunking policies must:
- remain deterministic in envelope structure
- emit schema-conformant metadata
- remain auditable at policy declaration boundaries

## 7. Out of Scope for v1.1
The following are explicitly out of scope:
- adaptive chunk-size optimization
- model-conditioned chunking heuristics
- online chunk boundary learning
- cross-document autonomous chunk fusion
- new scena/replay semantics

## 8. Integration Points
Chunking policy integrates with:
- rag pipeline contract
- tools pack v1 contracts
- provider registry contracts
- scena_executor
- tool_invoker
- replay sealing (existing contract consumption only)

Integration constraints:
- integration remains declarative and policy-driven
- no runtime semantic extensions are introduced
- no scena or replay contract mutation

## 9. Beta Value
RAG Chunking Policy enables:
- explicit and bounded chunk declarations
- deterministic chunk metadata envelopes
- auditable semantic versus fixed chunking governance
- stable policy layering for retrieval workflows

In RAG Pack v1.1, this policy provides the canonical chunking governance baseline needed for consistent retrieval augmentation composition.