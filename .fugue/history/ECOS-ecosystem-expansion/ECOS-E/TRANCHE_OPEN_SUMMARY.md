# ECOS-E — Provider Expansion: Cognition & Memory

> Informational and non-authoritative (FM-M1). The authoritative records of this
> tranche are the session log (`session-log.md`), DECOR (`DECOR.md`), ADRs, and
> authority records. Where this summary differs from an authoritative record,
> the record governs.

## Purpose

ECOS-E creates the first operational AI Provider Ecosystem and Memory Provider
Ecosystem on the accepted ECOS platform baseline (ADR-0093, ADR-0101…ADR-0106).
It is the first substantial consumer tranche of the platform: a discovery,
implementation and validation tranche — not an architecture tranche. The burden
of proof is "why can this not be achieved using the accepted platform?", not
"how should the platform change?".

## Success Criteria

- AI Provider Model validated; AI Provider Engine implemented; at least one
  standard-library AI Provider operational (earned on the truth scale); provider
  discovery, admission, selection and invocation validated.
- Memory Provider Model validated; Memory Provider Engine implemented; at least
  one standard-library Memory Provider operational; provider discovery,
  admission, selection and execution validated.
- Capability negotiation findings recorded; O9 hooks produced; HITL-4 inputs
  recorded.
- Identity, provenance, admission and resolution preserved; governance findings
  recorded.
- ECOS-HELLO continues to pass; ADR-0101…0106 intact; no unapproved architecture
  replacement.
- Contract Evolution Delta Ledger complete; ECOS-I escalations identified; all
  routed items dispositioned.

## In Scope

Six workstreams: Stream A (AI Provider discovery & delivery — Ollama,
llama.cpp, vLLM, OpenAI-Compatible, Exo, Unsloth as evidence sources); Stream B
(Memory Provider discovery & delivery — Ephemeral, Filesystem,
Restart-Persistent as candidate implementations; Redis, SQLite, S3, Azure Blob,
GCP Object Storage, vector-backed storage as investigation candidates); Stream C
(Engine Specialisation, aligned to EBA-P); Stream D (Substrate Consumption &
Provider Lifecycle — CR-08, X.9, admission lifecycle, governance flow; owns
posture assessment and promotion evidence); Stream E (Capability Negotiation);
Stream F (Versioning & Evolution Assessment, including the P-6 disposition).
Standard-library ownership: `standard_library/ai`, `standard_library/memory`.
A mandatory Contract Evolution Delta Ledger feeds ECOS-I.

## Out of Scope

Redefinition of platform, provider-governance, trust, or identity architecture;
the Plugin Architecture ADR; Blueprint Domain resolution; P-4 Provenance Exit
Unification; Identity Correlation/Retirement; NATOS concerns; governance
redefinition; XM8 re-freeze; cognition-engine behaviour replacement, Persona
Cognition redefinition, Materialisation replacement, or Cognition re-architecture
without explicit authority; HITL-4 execution; plugin dependency-declaration
format decisions. Findings may be recorded; decisions remain reserved.

## Expected Deliverables

AI Provider Capability/Trait/Resource Models and reference providers; Memory
Capability/Trait/Scope/Replay Models; AI Provider Engine and Memory Provider
Engine with an EBA-P compliance assessment; substrate consumption report and
consumer validation evidence; capability negotiation findings and O9 hooks with
HITL-4 inputs; P-6 disposition record; Contract Evolution Delta Ledger; risk
analyses R1–R6 (protocol fragmentation, embedding boundary, replay boundary,
origin & governance, runtime registry alignment, provider versioning); ECOS-I
escalations.

## Potential Follow-On Work

Successor tranches already recorded on the topology: ECOS-F (Knowledge &
Content), ECOS-G (Data & Flow), ECOS-H (Identity & Trust) — consumers of ECOS-E's
findings; ECOS-I (Plugin Formalisation & Architecture — 2nd Pass) — the recorded
vehicle for contract-evolution deltas, architectural escalations, and the
PG/DE/CA/FB gap registers. Routed deferred items: S-6 (hub.py docstring linkage
review), S-7 (DX gaps), S-9 (lexical verb guard referral) remain with their
recorded destinations.

## Executive Summary

ECOS-CORE proved the platform exists; ECOS-HELLO proved a consumer can use it.
ECOS-E proves that real provider ecosystems can be built on top of it — without
abandoning the accepted platform baseline. The tranche discovers, implements and
validates AI and Memory provider families through six streams, consuming the
accepted ADR baseline and the recorded shared-understanding models rather than
redesigning architecture. Provider object models drive engine specialisation;
memory is treated as behaviour, not storage technology; a smaller number of
deeply understood providers is preferred over many superficially integrated
ones. All posture claims are earned on the recorded truth scale — the delegated
provider substrate enters at Demonstrated, not Operational. Architectural
pressure is captured, validated and routed to ECOS-I rather than resolved
locally. Success is measured by whether Chorais can discover, admit, select,
govern and execute real AI Providers and real Memory Providers through the
accepted platform, and by whether the findings are captured to inform
ECOS-F, ECOS-G, ECOS-H and ECOS-I.