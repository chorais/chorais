# CIET-2.10.0 — Alpha Foundations Cooldown (Opening Tranche)

## Tranche Goals

This tranche establishes the foundation lock for the CIET-2.10.x branch and prepares Chorais + Sutarti for HITL-1.0.0.

Goals:
- Lock the validated core engines (Persona, Scena, Runtime, Provider)
- Enable minimal runnable Chorais execution
- Wrap Chorais in a single Sutarti instance
- Enable multi-instance Sutarti execution
- Activate distributed registry
- Activate presence + observability UI
- Produce all tranche-wide documentation and logs

## Acceptance Criteria (Tranche-Wide)

CIET-2.10.x is accepted when:
- Chorais runs locally deterministically
- Sutarti wraps Chorais and exposes callable endpoints
- Multi-instance Sutarti works on separate ports
- Distributed registry shows all active instances
- Presence UI exposes human-readable system state
- Errors and logs are visible and actionable
- All CIET-2.10.x tickets complete
- DECOR reconciliation performed at CIET-2.10.x close

## CIET-2.10.x Ticket Map

### CIET-2.10.1 — Core Engine Lock
- Lock Persona Engine
- Lock Scena Engine
- Lock Runtime Pipeline
- Lock Provider Layer

### CIET-2.10.2 — Local Chorais Execution
- Minimal scena → runtime → provider pipeline
- Deterministic chord execution test ("Why is the sky blue?")

### CIET-2.10.3 — Sutarti Single-Instance Wrapper
- FastAPI app factory integration
- Runtime endpoints callable
- Persona/provider loaders integrated

### CIET-2.10.4 — Multi-Instance Sutarti
- Instance A (port 8001)
- Instance B (port 8002)
- Both wrap Chorais
- Both accept execution requests

### CIET-2.10.5 — Distributed Registry Activation
- RuntimeRegistryHubBuilder
- Peer discovery
- Registry consistency checks

### CIET-2.10.6 — Presence & Observability Surface
- Error reporting
- Logging
- Diagnostics
- Presence UI

## Initial DECOR Analysis (Day 0)

### D — Design
- CIET-2.10.x establishes the runnable baseline of Chorais + Sutarti.
- Architecture must remain modular: Persona, Scena, Runtime, Provider, Web, Registry.
- Deterministic loading order enforced across all engines.
- Sutarti acts as the execution surface for Chorais.
- Multi-instance architecture validated via distributed registry.
- Observability integrated across all layers.

### E — Extensions
- Future provider ecosystem (OpenAI, Anthropic, Gemini, Local inference).
- Memory systems (ephemeral, long-term, vector, KV).
- Storage systems (SQLite, Postgres, blob).
- Plugin architecture for scena, providers, governance.
- Advanced scena features (pipes, chains, transformations).
- Governance enforcement plugins.

### C — Constraints
- Determinism charter must be upheld.
- No advanced scena features in CIET-2.10.x.
- No governance enforcement yet (GOV-1.0.0).
- No authentication/authorization yet (HITL-1.0.0).
- No distributed inference yet (ECOS-1.0.0).
- All logs must be human-readable.

### O — Opportunities
- Establish a clean, runnable baseline for HITL testing.
- Validate multi-instance architecture early.
- Provide human-visible observability for debugging.
- Create a stable foundation for ecosystem expansion.
- Improve developer experience via clear logs and diagnostics.

### R — Risks
- Hidden nondeterminism in runtime pipeline.
- Registry inconsistencies across instances.
- Poor error visibility could hinder HITL.
- Over-expansion of scope could delay HITL.
- Early multi-instance bugs could cascade into ECOS-1.0.0.
