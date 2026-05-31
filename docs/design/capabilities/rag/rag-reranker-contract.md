# RAG Reranker Contract — RAG Pack v1.1
version: 1.1-beta
status: Design Only
tranche: X.13.x

## 1. Purpose
RAG Reranker Contract defines canonical reranking envelopes and ranking metadata declarations for RAG Pack v1.1 workflows.

This contract exists to:
- standardize reranker input and output envelopes
- define deterministic ranking metadata requirements
- constrain reranker declarations to governed contract surfaces
- preserve auditable ordering semantics in reranked results

## 2. Scope
This contract applies to reranker stage declarations layered on top of existing tool/provider contracts.

Scope boundaries:
- Design-only reranker contract
- No runtime reranking implementation semantics
- No scena or replay contract changes
- No protected-core interactions

## 3. Reranker Model Overview
Reranker model surfaces:
- reranker input envelope
- reranker output envelope
- ranking metadata envelope
- deterministic ordering rules

Model rules:
- input candidates must be explicitly declared
- ranking criteria declarations must be explicit
- output ordering must be deterministic for equivalent envelopes
- reranker metadata must remain schema-conformant and auditable

## 4. Reranker Metadata Schema
Required fields:
- reranker_name
- reranker_version
- reranker_input_envelope
- reranker_output_envelope
- ranking_metadata

Optional fields:
- ranking_profile_ref
- score_normalization_ref
- tie_break_rule_ref
- warning_list

Schema rules:
- input envelope must include candidate set and query context references
- output envelope must include ranked candidates and rank positions
- ranking metadata must include ordering rationale category declarations
- optional fields follow omit-when-absent semantics

## 5. Deterministic Serialization Rules
Reranker serialization rules are normative:
- envelope must be JSON-serializable
- field names are fixed and case-sensitive
- object/map keys serialize in deterministic lexical order
- list ordering preserves declared ranking order
- optional fields are omitted when absent
- equivalent reranker declarations produce equivalent envelope shape

## 6. Governance Boundaries
Reranker governance boundaries are normative.

Reranker contracts must not:
- mutate candidate identity fields during reranking declaration
- inject undeclared ranking metadata keys
- bypass pipeline governance declarations
- redefine tool/provider execution semantics
- introduce new governance families

Reranker contracts must:
- maintain deterministic ordering rule declarations
- emit schema-conformant input/output envelopes
- remain auditable in ranking metadata surfaces

## 7. Out of Scope for v1.1
The following are explicitly out of scope:
- adaptive ranking-model optimization
- cost/latency-aware dynamic reranking
- autonomous relevance objective tuning
- cross-pipeline reranker arbitration
- new scena/replay semantics

## 8. Integration Points
Reranker contract integrates with:
- rag pipeline contract
- tools pack v1 contracts
- provider registry contracts
- scena_executor
- tool_invoker
- replay sealing (existing contract consumption only)

Integration constraints:
- integration is declarative and contract-bound
- no runtime semantic extension is introduced
- no scena or replay contract mutation

## 9. Beta Value
RAG Reranker Contract enables:
- explicit reranker envelope governance
- deterministic ranking-order declarations
- auditable ranking metadata surfaces
- stable reranker layering over existing tool/provider contracts

In RAG Pack v1.1, this contract provides the canonical reranking declaration baseline for governed retrieval augmentation pipelines.