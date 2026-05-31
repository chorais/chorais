# RAG Pipeline Contract — RAG Pack v1.1
version: 1.1-beta
status: Design Only
tranche: X.13.x

## 1. Purpose
RAG Pipeline Contract defines the canonical contract for composing RAG stages into deterministic, governance-auditable pipeline envelopes.

This contract exists to:
- standardize stage declarations and ordering
- constrain pipeline composition to declared stage types
- preserve deterministic pipeline envelope structure
- ensure compatibility with existing tool/provider governance layers

## 2. Scope
This contract applies to RAG pipeline declarations layered on top of existing tool/provider contracts.

Scope boundaries:
- Design-only pipeline contract
- No runtime orchestration semantics
- No scena or replay contract changes
- No protected-core interactions

## 3. Pipeline Model Overview
Pipeline model principles:
- pipelines are declarative and stage-ordered
- stage transitions are metadata-defined
- pipeline outputs are envelope-governed
- pipeline governance is layered above tool/provider contracts

Model invariant:
- equivalent pipeline declarations must yield equivalent stage topology and envelope shape.

## 4. Pipeline Stage Types
Canonical stage types:
- embed stage
- retrieve stage
- hybrid search stage
- rerank stage
- chunk stage
- aggregation stage

Stage-type constraints:
- stage type vocabulary is fixed for v1.1
- undeclared stage types are invalid
- stage ordering must be explicit and deterministic

## 5. Pipeline Envelope Schema
Required fields:
- pipeline_name
- pipeline_version
- stage_sequence
- stage_envelopes
- pipeline_input
- pipeline_output
- pipeline_metadata

Optional fields:
- policy_refs
- stage_constraints
- diagnostics_metadata
- warning_list

Schema rules:
- stage_sequence must reference only declared stage envelopes
- stage_envelopes must conform to stage type declarations
- optional fields follow omit-when-absent semantics
- undeclared schema fields are invalid

## 6. Deterministic Serialization Rules
Pipeline serialization rules are normative:
- envelope must be JSON-serializable
- field names are fixed and case-sensitive
- object/map keys serialize in deterministic lexical order
- list ordering preserves stage and semantic order
- optional fields are omitted when absent
- equivalent declarations produce equivalent envelope shape

## 7. Governance Boundaries
Pipeline governance boundaries are normative.

Pipelines must not:
- bypass tool execution contracts
- bypass provider governance contracts
- inject undeclared stage types
- mutate declared stage order at invocation boundary
- introduce new governance families

Pipelines must:
- emit schema-conformant envelopes
- maintain deterministic stage ordering
- remain auditable in stage transitions and metadata

## 8. Out of Scope for v1.1
The following are explicitly out of scope:
- adaptive stage graph rewriting
- autonomous stage insertion/removal
- latency/cost-based dynamic stage reordering
- cross-pipeline auto-merge behavior
- new scena/replay semantics

## 9. Integration Points
Pipeline contract integrates with:
- tools pack v1 contracts
- provider registry contracts
- scena_executor
- tool_invoker
- replay sealing (existing contract consumption only)
- chord configuration

Integration constraints:
- integration is declarative and contract-bound
- no new runtime semantics introduced
- no scena or replay contract mutation

## 10. Beta Value
RAG Pipeline Contract enables:
- deterministic multi-stage retrieval augmentation design
- stable stage-type governance boundaries
- auditable pipeline topology and metadata surfaces
- safe layering over existing tool/provider contracts

In RAG Pack v1.1, this contract provides the canonical pipeline declaration baseline for governed retrieval workflows without core contract drift.