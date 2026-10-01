# ADR-0093: Engine Boundary Architecture and Protocol (EBA-P)

**Status:** Ratified — HITL-3 / Batch M, ADR-0093 authoring directive (Authority: Calum, tech lead), 2026-10-01 — tech-lead ratification ruling 2026-10-01 (registry amendment accepted; full-ADR ratification confirmed)
**Date:** 2026-10-01
**Anchor:** M.4 Final Acceptance Assessment (reports 1–8) and the M.4.0 → M.4.4 evidence chain
**Tranche:** HITL-3 / Batch M — post-M.4-closure architecture authoring (Batch M remains open)
**Related:** [ADR-0092: Ownership Boundaries and Cognition Delegation](./ADR-0092-ownership-boundaries-and-cognition-delegation.md) (Ratified, 2026-09-29) — the cognition instance of this architecture
**Supporting evidence:** [ADR-0093 Supporting Evidence Report](./ADR-0093-supporting-evidence.md)
**Amendment history:** 2026-10-01 — surgical amendment (registry ownership) applied and ACCEPTED by tech-lead ruling 2026-10-01 (Registry = Host-owned authority; capability registry, capability discovery, capability admission, entity lookup and entity precedence are registry concerns; no fourth architecture layer created; host/boundary/engine model preserved). Review: [ADR-0093 Amendment Review — Registry Ownership](./ADR-0093-amendment-review-registry-ownership.md). Full-ADR ratification confirmed by tech-lead ruling, 2026-10-01.
**Mode:** Architecture authoring only. No production code changes, no test changes, no behavioural changes, no implementation work.

> **Path convention.** Package-relative paths as used by the governing M.4 documents
> (`chorais/runtime/persona_executor.py` denotes `chorais/chorais/runtime/persona_executor.py`;
> `cognition/...` is repo-root resident). All code anchors verified 2026-10-01.

---

## Context

ADR-0092 ratified the ownership model and the Chorais ↔ Cognition delegation boundary.
M.4 (stages S1–S8, sequencing S1→S2→S3→S6→S4→S7→S5→S8) implemented and validated that
boundary. The M.4 Final Acceptance Assessment
(`docs/design/cognition/m4-final-acceptance-assessment.md`) then produced implementation,
ownership, transport, replayability, identity, retirement, and connectivity evidence,
concluding **M.4 COMPLETE WITH RECORDED DEFERREDS** (ratified 2026-10-01).

The ratified findings that motivate this ADR:

1. **The bridge is real and demonstrable.** One delegation crossing exists —
   `CognitionEngineRuntime.execute_delegation` (`cognition/engine/runtime.py:182`), defined
   once, with exactly two production callers (workflow seam
   `chorais/runtime/persona_executor.py:723-733`; Mode B CLI shared core
   `chorais/cli/cognition_integration.py:160`). Every other reference in the tree is
   test-side capture or patching.
2. **The ownership model is realised.** Chorais owns orchestration, identity, policy,
   materialisation, persistence and audit; Cognition owns actor resolution, cognition
   execution and response production. The engine facade never imports `chorais`
   (`runtime.py:172-180`; S1 import-direction guard).
3. **The execution path is connected end to end** on two ingress modes (workflow
   delegation and Mode B CLI), which converge on the same single bridge, with the real
   response envelope returned to the caller unmodified.
4. **The authority model is coherent.** All retirements (S5 pseudo-envelope, S8
   provider-invoker authority, S7 fabricated CLI pipelines) are verified by absence.
   Provider authority, registry resolution, and delegation policy are each singular.
5. **Identity determinism is verified for the infrastructure layer.** Identical inputs
   produce identical bridge identities and identity-bearing replay artefacts regardless
   of execution time (D-8 wall-clock exclusion; Final Acceptance §3.2).

Strip the cognition vocabulary from what M.4 proved and a general architecture remains:
a **host** that owns authority, a **boundary** that owns translation, an **engine** that
owns capability — joined by one bridge crossing per engine family, NATOS boundary
representation, host-issued identity with echo carriage, loud boundary validation,
policy-gated admission, and recorded-artefact replay.

This ADR codifies that proven pattern as the normative architecture and protocol for
**all future engine integration** within Chorais: cognition, ECOS, plugin engines,
analysis engines, simulation engines, planning engines, and future runtime families.
It derives; it does not invent. Every rule below is annotated with the M.4 evidence
that demonstrates it works. The full evidence mapping, assumptions, exclusions and
deferred concerns are recorded in the supporting evidence report.

Standing rules in force for everything this ADR touches: **M-S8** (no rename without
ownership proof), **M-S9** (no silent semantic degradation), **M-S10** (extension beats
creation), **C-Q1/AF-6** (boundary contracts are not IR), the **standing retirement
principle**, and the **§16.25.2 cluster deferral**. The M.4.2 ownership review remains
authoritative: implementation friction extends the authoritative owner rather than
creating a new owner; any new ownership surface requires a fresh tech-lead ruling.
This ADR authorises no code mutation.

## Decision

Ratify the three-layer **Engine Boundary Architecture** and the **Engine Boundary
Protocol (EBA-P)** defined below. EBA-P is engine-family-neutral: an *engine* is any
capability authority reachable across a delegation boundary (cognitive, ECOS, plugin,
analysis, simulation, planning, external runtime). ADR-0092's Chorais ↔ Cognition
boundary is the first, proven instance.

### 1. The Engine Boundary Model

Three layers, three ownership domains, one crossing per engine family:

```mermaid
flowchart TD
    H["HOST — owns authority: identity, governance, orchestration, persistence, replay storage, audit, transport initiation, policy, registry"]
    B["BOUNDARY — owns translation: contracts, validation, materialisation/dematerialisation, transport, versioning, compatibility"]
    E["ENGINE — owns capability: resolution, execution, transformation, engine-specific behaviour (engine-native internals)"]
    H -->|"consults policy, issues identity, builds request"| B
    B -->|"NATOS boundary envelope (loud validation)"| E
    E -->|"NATOS response envelope (echoes identity)"| B
    B -->|"verifies echoes, dematerialises, persists, audits"| H
```

| Layer | Owns | Must never own |
|---|---|---|
| **Host** | Authority (§2) | Capability |
| **Boundary** | Translation (§3) | Execution, orchestration, governance |
| **Engine** | Capability (§4) | Authority |

**The single-crossing rule.** For each engine family there is exactly one bridge
ingress. Evidence: the M.4 census — `execute_delegation` defined once
(`cognition/engine/runtime.py:182`), exactly two production callers, all other
references test-side (Final Acceptance §1.4, §6.2). "One bridge" was an explicit M.4
acceptance criterion and is here promoted from acceptance evidence to normative rule.

### 2. Host Responsibilities — "Host owns authority"

The host owns the following authorities. Each row states the M.4 realisation and the
evidence that it works.

| Host authority | Meaning | M.4 realisation | Evidence |
|---|---|---|---|
| **Identity** | Issuance of execution-scoped, time-independent delegation identity and counters | `compute_delegation_identity` (`chorais/natos/execution_identity.py:262-272`); per-scena-execution counter (`persona_executor.py:662-689`; DR-1) | D-8 (fully ratified); S4 |
| **Governance** | Admission gating and governance posture | X.9 gate precedes delegation (`persona_executor.py:341-383`); `DelegationProfile` consult gates the crossing (`:549-563`); governance travels read-only (D-5) | R4; DR-S3 |
| **Orchestration** | Stage progression, workflow state, retries, scheduling | `PersonaExecutor` + stage executor own the flow; the engine never advances a stage | D-1; ADR-0092 §1 |
| **Persistence** | Memory persistence, execution records, stores | Values-in-context (D-4); engine `memory_outputs` are declarations the host persists (`contracts.py:55-60`) | D-4 |
| **Replay storage** | Recorded artefacts, sealing, replay validation | Replay re-validates recorded artefacts; never re-executes (D-7; S4 test with bridge monkeypatched to raise) | D-7 |
| **Audit** | Full-fidelity records of delegated exchanges | Full response dict carried for audit (`persona_executor.py:780-811`); session-log records | S3 |
| **Transport initiation** | The host materialises the boundary envelope and initiates the crossing | `_materialise_delegation_request` (`persona_executor.py:691-720`) → `_invoke_cognition_delegation` (`:723-733`) | Q-M4-1 Option C |
| **Policy** | Delegation policy ownership | `DelegationProfile` (`chorais/runtime/orchestration/identity_governance.py:597-607`, embedded in `GovernanceProfile` `:775-785`) is the sole policy owner; the bridge consults it | R4 |
| **Registry** | Entity and capability registry: reference ownership, entity lookup and discovery, precedence, version compatibility, admissibility, routing, distributed registry participation | `RuntimeRegistryHub` — one immutable, unified registry facade over category registries (providers, memory, safety, ingress, governors, personas, clusters, pipes, pipe_chains, workspace, scenas, plus an extension point; `chorais/execution/hub.py:190-245`; ADR-0001); the bridge resolves through the host-supplied hub (`persona_executor.py:723-733`; `cognition/registry/resolve.py:159-175,289-295`) | R5; ADR-0001 |

**Why these remain outside engines** — derived from M.4 evidence:

- *Identity:* engine-side derivation would couple identity to engine wall-clock and
  internal state, destroying replay determinism. D-8's wall-clock exclusion
  (`execution_identity.py:178-183,233-247` — lifecycle stamps normalised to a
  `1970-01-01T00:00:00Z` sentinel in the hash representation only) exists precisely
  because identity must be time-independent; only the host can guarantee that, because
  only the host scopes the counter lifecycle (per scena execution, DR-1).
- *Policy:* a second policy owner creates conflicting admission decisions. M.4 proved
  the inverse pattern works: policy is consulted (`_delegation_authorised`,
  DR-S3 semantics) and never duplicated (R4). Default-green is preserved — an
  unauthorised or policy-less request stays on the host's existing path
  (`persona_executor.py:511-521`: "None means no authored policy … in-process").
- *Registry:* if an engine owned lookup, discovery, precedence or admissibility, every
  engine would maintain its own answer to "what exists, where, and what is admissible" —
  the exact defect ADR-0001 was written to eliminate (two incompatible provider registry
  surfaces forced compatibility branches into every consumer). M.4 enforced the inverse:
  the bridge receives the host's hub and resolves through it (R5 — no parallel
  registry-resolution path), and S7 retired fabricated registry output.
- *Persistence:* engine ownership of persistence would split the Memory authority.
  D-4's values-in-context keeps the engine a reader and declarative suggester.
- *Replay storage:* engine-side replay recreates the fabrication class retired at S5
  (pseudo-envelope and fabricated replay paths; Final Acceptance §6.1) and violates
  D-7 (replay does not re-delegate).

**What goes wrong when engines attempt to own authority** — the M.4 retirements are the
evidence:

| Engine-claimed authority | Failure observed | M.4 disposition |
|---|---|---|
| Provider execution (`cognition/invocation/provider_invoker.py`) | Would-be second provider-routing authority inside cognition; simulated execution filled the gap | Retired S8 (R2/R3); provider authority remains `chorais/runtime/provider_runtime.py::invoke_provider` (X.9-gated, `:239`) |
| Replay/pseudo-envelope surfaces (`cognition/execution_integration.py`) | Fabricated transport and replay behaviour duplicated host authority and misled tooling | Retired S5 (D-10) |
| Runtime command surfaces (stale CLI handlers/registry output) | Engine-owned command logic fabricated runtime behaviour the host already owned | Replaced S7 (R6/R7/R8/R9); one registered Mode B surface |

### 3. Boundary Responsibilities — "Boundary owns translation"

The boundary owns translation between the host's representation and the engine's
representation. It is **not** an execution layer, **not** an orchestration layer, and
**not** a governance layer.

| Translation duty | Meaning | M.4 realisation | Evidence |
|---|---|---|---|
| **Contracts** | Explicit two-sided contract family owned at the boundary | `cognition/delegation/contracts.py` — boundary-owned contract family, physically engine-resident (D-3 caveat, `:1-8`), 100% stdlib, sole approved M.4 creation | D-3; S1 |
| **Validation** | Loud, boundary-local rejection of malformed crossings | `TypeError` for type violations, `ValueError` for structurally-valid-but-semantically-invalid values; unknown keys rejected; query stored verbatim, never mutated | S1 secondary defaults (tech-lead-approved); M-S9 |
| **Transport** | Boundary = NATOS; internals = native | NATOS begins at delegation materialisation (host) and ends at cognition boundary handling (engine facade); cognition internals remain NATOS-free | Q-M4-1 Option C; `natos_envelope.py:67-74`; `runtime.py:172-180` |
| **Materialisation / dematerialisation** | Host wraps contract → envelope at egress; host unwraps response envelope → contract at ingress, with echo verification | `_materialise_delegation_request` (`persona_executor.py:691-720`); `_dematerialise_delegation_response` (`:737-778`) | S3 |
| **Versioning** | Transport versioning on a single taxonomy | NATOS V1 carries the delegation kinds/types (`natos_envelope.py:24-34,67-74`); V2 exists for version detection/verification, not as a competing representation (R1: extend V1, never V2, no V3) | R1; S2 |
| **Compatibility** | Envelope fidelity across the host SDK surface | `EnvelopeHydrator` fidelity; real bridge envelopes round-trip through JSON | S3/S7 integration tests |

**Execution versus transport — the distinction the boundary must never blur:**

- *Transport* is the movement of meaning across the seam: wrap, validate, carry,
  unwrap, verify echoes.
- *Execution* is the production of capability: resolution, reasoning, transformation.
- The boundary validates what crosses and translates between representations; it never
  produces capability. Evidence: the cognition facade validates and translates
  (`_delegation_execution_context`, `runtime.py:278-288`) and then hands to the
  orchestrator (`runtime.py:227-228`) — the facade itself performs no cognition.

A boundary that executes is a second engine; a boundary that orchestrates is a second
host; a boundary that governs is a second policy owner. Each recreates an anti-pattern
M.4 retired (§7).

### 4. Engine Responsibilities — "Engine owns capability"

The engine owns capability: execution, resolution, transformation, and engine-specific
behaviour (reasoning, simulation, analytics, planning).

| Capability | Cognition realisation (the proven instance) | Evidence |
|---|---|---|
| Execution | Orchestrator persona execution behind the facade | `cognition/engine/orchestrator.py`; `runtime.py:227-228` |
| Resolution | Registry-hub actor resolution — the single resolution path | `cognition/registry/resolve.py::resolve_reference` (R5 activation; hub passed through, `runtime.py:214-221`) |
| Transformation | Context translation and prompt construction | `runtime.py:278-288` (query → `user_intent`, DR-S6-2); `cognition/prompt_builder/persona.py` |
| Engine-specific behaviour | Cognitive governance evaluation, trace generation | `runtime.py:92-99` (governance metadata); `cognition/trace/engine.py:74-108` (hash-chained traces) |

**Registry versus resolution.** The engine's *resolution* capability must not be
confused with *registry* ownership. The registry (host-owned, §2) answers: *what
exists? where is it? is it admissible? how is it referenced?* Resolution (engine
capability) answers: *turn an admissible reference into executable capability.* The M.4
evidence is consistent with this split: the bridge resolves actor references through
`cognition/registry/resolve.py::resolve_reference` (`:289-295`), which consults the
host-supplied runtime hub first (`_resolve_from_runtime_hub`, `:159-175`) and
materialises the entity into an engine-native model; the engine never answers what
exists or what is admissible on its own authority — it receives the host's registries
via the hub (`runtime.py:214-221`) and fails loudly when a reference is invalid or
absent (`InvalidReferenceError` / `ArtifactNotFoundError`). The boundary supports the
split by carrying actors *by reference, never by expanded definition* (D-2): reference
ownership stays with the host registry; the engine expands a reference only at
resolution time.

**What engines SHOULD NOT own** (normative):

| Forbidden ownership | Rationale | Evidence |
|---|---|---|
| Orchestration | Workflow state and stage progression are host authority | D-1; ADR-0092 §2 |
| Identity issuance | Identity must be time-independent and host-scoped; the engine echoes, never derives | D-8; echo-or-produce rule (`contracts.py:73-79`) |
| Policy ownership | Single policy owner (R4); the bridge consults, never duplicates | R4; DR-S3 |
| Persistence ownership | Memory and execution persistence are host authority; engine effects are declarations | D-4 |
| Governance widening | Engine may narrow, annotate, recommend — never widen; outcomes are advisory-to-host | D-5 (`contracts.py:61-65`) |
| Duplicate authority of any host-owned concern | Each duplicate authority recreates a retired anti-pattern | §7; M.4.2 duplicate-intent matrix |
| Registry ownership (entity/capability lookup, discovery, precedence, admissibility, admission authority) | Single registry authority (ADR-0001); the engine consumes the host's registry through resolution and never maintains its own | R5; S7; ADR-0001 |

*Scope note on capability authorities:* EBA-P states the general rule — the engine owns
its declared capability and never owns host authorities. Where a capability requires its
own authority owner within the host (e.g. provider dispatch under the Chorais runtime),
that assignment is an ADR-0092 six-authority question, not an EBA-P question. EBA-P adds
no new authorities.

### 5. The Engine Boundary Protocol

An engine family **complies with EBA-P** when every mandatory requirement holds, no
prohibited pattern exists, and optional capabilities are declared present or absent.

**Mandatory requirements**

| # | Requirement | Statement | Proven by |
|---|---|---|---|
| M1 | Single bridge ingress | One facade crossing per engine family, provable by census and capture test | One-bridge census; S5/S8 `test_response_originates_from_the_one_bridge` |
| M2 | Explicit boundary contract family | Two-sided (request/response) boundary-owned contracts; never a reuse of an unrelated envelope family (C-2 class) | S1 contract family; ADR-0092 five-family envelope scopes preserved |
| M3 | NATOS boundary representation | Boundary = NATOS, internals = native; single taxonomy; kind/type pairs allocated in V1; no second representation, no parallel taxonomy | Q-M4-1 Option C; R1; S2 |
| M4 | Host-issued identity, echo carriage | Host computes identity and counters; the engine echoes verbatim in designated fields and never re-derives; response identity fields carry stable data only | D-8; echo block (`runtime.py:230-235`); double enforcement (`persona_executor.py:737-778`) |
| M5 | Loud boundary validation | Unknown, missing, and mistyped fields fail loudly (`TypeError`/`ValueError`); no silent dropping; no defaulted identity | S1 rulings; `runtime.py:197-212`; `contracts.py:193-215`; materialisation loud-identity check (`persona_executor.py:698-701`) |
| M6 | Policy-gated, registry-informed admission | Host policy consult precedes the crossing; entity and capability admissibility are answered by the host-owned registry (§2); unauthorised requests remain on the host's existing path (default-green); the bridge never self-authorises | R4; DR-S3; R5; `persona_executor.py:341-383,511-563,723-733` |
| M7 | Recorded-artefact replay | Replay re-validates recorded artefacts; no re-delegation; no fresh engine execution | D-7; S4 `test_recording_validates_without_redelegation` |
| M8 | Ownership separation | The engine does not import host authority; the engine→host crossing set is frozen at onboarding, may shrink, and may not grow without an explicit ruling | S1 import-direction guard (tech-lead ruling: baseline = what exists); `contracts.py:10-21` |
| M9 | Governance read-only carriage | Governance metadata travels read-only; engine governance outcomes are advisory-to-host and audited host-side | D-5 |

**Optional capabilities** (declared per family; absence is compliant)

| # | Capability | Statement | Cognition status |
|---|---|---|---|
| O1 | Contract-level schema versioning | Explicit version field in the contract family; not required while transport versioning suffices; required consideration when multiple families coexist | Absent — recorded architectural debt (Final Acceptance §7) |
| O2 | SDK hydration participation | Envelopes hydrate faithfully through the host SDK | Present (`EnvelopeHydrator`, `chorais/sdk/hydration.py:47-76`) |
| O3 | Harness mode | A clean-room developer ingress executing the same engine runtime in isolation (execution-context distinction, not a second implementation) | Present (Mode A, `cognition/cli/main.py`; R6/R7/R8) |
| O4 | Determinism seed carriage | Engine-internal randomness seeded from host execution identity | Present (`determinism_seed` defaults to `execution_id`, `runtime.py:278-288`) |

**Prohibited patterns** — enumerated with evidence in §7.

### 6. Mandatory Properties (evaluated)

The authoring directive posed nine candidate properties. Each is evaluated against M.4
evidence; all nine are REQUIRED in EBA-P.

| Property | Status | Rationale (evidence) |
|---|---|---|
| Single authoritative identity owner | REQUIRED | D-8 verified: identity is time-independent only because it is host-owned; echo is double-enforced (facade assembles; host verifies `echoes(request)` + replay-echo) |
| Single policy owner | REQUIRED | R4; DR-S3 default-green proven in production seam; a second policy system is prohibited by the M.4.2 ownership review |
| Single registry owner | REQUIRED | ADR-0001 eliminated duplicated registry surfaces by unifying them in the hub; R5 ruled the bridge resolves through the host-supplied hub with no parallel registry path; the engine-side resolver is a resolution capability, not a registry owner (§4) |
| Explicit contracts | REQUIRED | Frozen-slot contracts with loud `from_dict`; the retired pseudo-envelope (S5) demonstrates implicit dicts fail quietly |
| Loud validation | REQUIRED | M-S9; S1 secondary defaults (`TypeError`/`ValueError`; unknown keys rejected; query verbatim, never mutated) |
| Deterministic identity lifecycle | REQUIRED | D-8 fully ratified; wall-clock exclusion implemented and test-pinned (`execution_identity.py:178-183,233-247`) |
| Replayability | REQUIRED | D-7; replay-without-re-delegation test-pinned (S4) |
| Transport versioning | REQUIRED (transport level) | NATOS `envelope_version` + the V1/V2 relationship (R1); contract-level versioning is optional (O1) |
| Boundary-local validation | REQUIRED | Validation at both boundary mouths (facade ingress; dematerialiser egress); nothing is validated only inside engine internals |
| Engine-native execution forms | REQUIRED | Q-M4-1 Option C: NATOS at the boundary, native internals — avoids both "NATOS everywhere" and "one custom representation per authority", the two failure modes the ruling eliminated |

### 7. Anti-Patterns

Derived from the M.4 retirements and the M.4.2 duplicate-intent matrix. Each pattern is
prohibited under EBA-P.

| # | Anti-pattern | Why prohibited | M.4 evidence |
|---|---|---|---|
| P1 | Duplicated authority | Two owners of one authority produce conflicting decisions; one of them is always wrong | S8 retired `provider_invoker.py` (would-be second provider authority); R2/R3 |
| P2 | Duplicated execution paths | Parallel paths diverge silently; fabrication fills the gaps | S7 replaced fabricated CLI pipelines; M.4.2 WS E matrix |
| P3 | Duplicated bridges | A second crossing escapes the single-ingress guarantee (M1) | One-bridge census; capture tests |
| P4 | Host importing engine internals (bypassing the facade) | The bypass escapes boundary validation and identity echo; the crossing becomes unauditable | The seam calls the facade only (`persona_executor.py:723-733`); S5/S8 tests assert the response originates from the one bridge |
| P5 | Engines importing host authority | The engine reaches back into identity/policy/persistence, inverting ownership | S1 import-direction guard; frozen crossing baseline (`contracts.py:10-21`) |
| P6 | Fabricated transport layers | Pseudo-envelopes mimic boundary forms without boundary authority | S5 retired the pseudo-envelope surface (D-10) |
| P7 | Fabricated replay paths | Engine-side replay recreates a host authority; replay must re-validate, never re-execute | S5 retirements; D-7 |
| P8 | Fabricated registry paths | Parallel resolution diverges from the authoritative registry | S7 replacement; R5 single resolution path |
| P9 | Bridge bypass | Invoking engine internals directly skips the policy gate, identity carriage, and validation | DR-S3 ordering: X.9 gate → policy consult → bridge |
| P10 | Duplicate or shadow registries — parallel lookup paths, engine-local capability ownership, engine-owned admission authority | Multiple registries answer "what exists and what is admissible" differently; admissibility conflicts; every consumer re-encodes compatibility branches | ADR-0001 (two incompatible provider registry surfaces unified into the hub); R5 ("no parallel registry-resolution path shall be introduced"); S7 (fabricated registry output retired); Final Acceptance §6.2 (one registry path) |

Standing guidance: retirement of *working* code follows the standing retirement
principle — callers/connections/purpose evidence for and against, decided by the tech
lead; dormancy alone is not sufficient grounds. Dormant duplicate-intent families
(`cognition/e2e_envelope/`, `cognition/crc/`, `cognition/replay/`, the
`cognition/engine/__init__.py` stub family, the adapter skeleton) are not violations of
this ADR; they are recorded debt awaiting disposition under that principle (Final
Acceptance §6.3).

### 8. Engine Onboarding Model

The architectural workflow for adding a new engine family under EBA-P. This is a
sequence of architectural commitments, not implementation instructions.

```
1. Engine capability identified and registered
       (declared within the ADR-0092 authority model — no new authority without a ruling;
        the capability and its references are registered with the host registry, so that
        discovery, precedence and admissibility are answered host-side)
2. Contract boundary defined
       (boundary-owned two-sided contract family; D-3 caveat documented;
        import-direction constraint established)
3. Transport integrated
       (NATOS kind/type allocated in the single taxonomy (V1);
        materialisation/dematerialisation host-side)
4. Identity carriage integrated
       (host identity computation extended; counter lifecycle scoped;
        echo discipline pinned)
5. Validation integrated
       (loud boundary-local validation at both mouths; unknown-key rejection;
        import-direction guard frozen)
6. Policy gate integrated
       (host policy consult precedes crossing; default-green preserved)
7. Registry admission and resolution admitted
       (the host registry answers discovery and admissibility for the family's
        references; the family's authoritative resolver is activated through the host's
        routing — the runtime hub — with no parallel registry path)
8. Runtime admitted
       (single facade ingress registered; census + capture tests pin the one-bridge property)
9. Replay integrated
       (recorded-artefact replay against identity-stable artefact ids; no re-execution)
```

**Is the cognition bridge a valid reference implementation? Yes**, with two recorded
caveats (Final Acceptance §7):

- *Facade translation is per-engine by design.* The boundary pattern (contracts,
  validation, transport, identity, policy, replay) is shared; the translation to
  engine-native forms is family-specific (each family brings its own facade entry).
  Acceptable under this ADR; to be tracked as the family count grows.
- *Host-layout parameterisation.* The `repo_root` / `runtime_hub` crossing parameters
  currently assume the Chorais repository layout. A multi-host or external-runtime
  future needs this parameterised — recorded as a consideration, not a proposal.

### 9. Identity and Replay Model (D-8/D-7 codified)

**Identity:**

| Question | EBA-P ruling |
|---|---|
| Who owns identity? | The host. |
| Who may derive identity? | The host only. |
| Who may echo identity? | The engine (verbatim, in designated echo fields) and the host (for verification). |
| Who may validate identity? | The host, at both boundary mouths; the engine may check presence loudly at ingress. |
| Who may never derive identity? | The engine — never from wall-clock, internal counters, or engine state. |

Evidence anchors: host computation (`execution_identity.py:262-272`), echo discipline
(`contracts.py:73-79`; `runtime.py:230-235`), double enforcement
(`persona_executor.py:737-778`), wall-clock exclusion (`:178-183,233-247`).

**Counter semantics** (DR-1 + S4 ratifications, binding):
per-scena-execution scope; per-attempt issue (ordinals are consumed when issued —
failure consumes the ordinal; retry receives a new ordinal); loud `TypeError` on
corrupt counter state; harness/CLI ingress = fresh execution (counter 1).

**Replay:**

| Question | EBA-P ruling |
|---|---|
| Who owns replay? | The host — recorded artefacts, replay storage, sealing. |
| What does replay do? | Re-validates the recorded artefact. |
| What does replay never do? | Re-delegate; perform fresh engine execution; re-derive identity. |
| What makes artefacts replay-stable? | Identity-derived envelope ids (`delegation-request-{identity}` / `delegation-response-{identity}`); echo discipline; wall-clock excluded from identity. |

**Determinism scope statement** (from Final Acceptance §3.2, carried forward as
normative): EBA-P guarantees the deterministic *infrastructure* layer — identities,
counters, envelope ids, trace hashes and echo artefacts are reproducible for identical
inputs regardless of execution time. EBA-P does **not** guarantee engine response-content
determinism: where an engine's capability is probabilistic (e.g. model-mediated
cognition once provider execution is wired, M.5), response content is probabilistic by
nature and the deterministic claim applies to infrastructure only. This distinction was
ratified with D-8 and becomes load-bearing when M.5 lands.

### 10. Protocol Name Review

Assessed against alternatives:

| Candidate | Assessment |
|---|---|
| **EBA-P** — Engine Boundary Architecture and Protocol | **Retained.** Names both normative halves of this ADR: the architecture (host/boundary/engine layers, ownership domains) and the protocol (M1–M9 compliance). Unambiguous, greppable abbreviation. |
| EBP — Engine Boundary Protocol | Weaker: drops the architecture. The layer model is normative, not incidental. |
| EIA — Engine Integration Architecture | Weaker: "integration" connotes coupling; EBA-P is about separation. |
| ABEA — Authority-Boundary-Engine Architecture | Accurate but unwieldy in registers and prose. |
| EBAP — Engine Boundary Architecture Protocol | Ambiguous: reads as though the protocol is the whole artefact. |

**Decision: retain EBA-P.** No materially stronger name was found.

### 11. Suitability for ECOS and Future Engine Families

Assessment only — no implementation proposals.

**Strengths (evidence-backed):**

- *Transport abstraction is proven extensible.* The boundary is keyed on NATOS
  kind/type pairs over plain dicts; S2 added the delegation family to V1 without schema
  upheaval; V2 remains a version-detection capability, not a competing representation.
  A future engine family adds boundary types in the same taxonomy — no second bridge.
- *Ownership separation is enforced and testable.* The engine facade never imports the
  host (S1 guard, enforced by test); the contract family is stdlib-only. An engine
  behind the boundary cannot reach back into host authority.
- *Identity lifecycle and replay model are portable properties,* not cognition-specific
  ones. D-8 (host-assigned counter, wall-clock exclusion, echo discipline) and D-7
  (recorded-artefact replay) apply to any family unchanged.
- *NATOS alignment keeps the boundary inspectable* by SDK consumers (hydration fidelity
  proven for real bridge envelopes).

**Limitations:**

- Facade translation is per-engine by design; boundary code grows with the family count.
- Crossing parameters assume the host repository layout (multi-host/external runtimes
  need parameterisation).
- The contract family carries no explicit schema-version field; versioning rides on
  NATOS `envelope_version`. Workable for one family; the principal architectural debt
  for a multi-family future (O1).
- The single-crossing property is enforced socially (rulings) and evidentially (census,
  capture tests) rather than mechanically. If engine families multiply, a static
  crossing guard extending the S1 import-direction pattern is the natural future
  hardening — noted as a future option only.

**Scaling concerns:** taxonomy governance for kind/type allocation across families
(name-collision discipline in the single V1 taxonomy); facade growth; policy-surface
multiplication (each family needs its host policy-consult pattern — the
`DelegationProfile` pattern generalises).

**Future considerations:** ECOS engine families and external runtimes should be
admitted through the §8 onboarding model; dormant duplicate-intent families must not be
revived as engine bridges without the standing retirement principle (a "quick win"
revival would recreate the duplicate-intent problem M.4.2 eliminated).

*Capability discovery scales within the Host-owned registry architecture.* Future
capability discovery — including ecosystem-scale catalogues (an ECOS-scale family is
used here strictly as a validation test; ECOS itself remains unauthorised and
undesigned) — is expressible entirely within the Host-owned registry: the registry
answers what exists / where / admissible / how referenced (§4), resolution turns an
admissible reference into capability, and **no fourth EBA-P layer is required**.
Evidence: the `RuntimeRegistryHub` already routes capability surfaces (providers,
memory, safety, personas, clusters, pipes, workspace, scenas) as category registries
under one immutable facade (ADR-0001; `hub.py:190-245`), the provider/capability
catalogue (ADR-0068) is documentation-layer metadata over the same reference
discipline, and the bridge already receives resolution through the host hub (R5).

## Out of Scope

This ADR does **not**:

- redesign cognition, NATOS, replay, governance, memory, providers, arbitration, or
  contract internals (R11 / M.5 boundaries hold);
- authorise implementation of any future engine family, including ECOS;
- change the cognition bridge, which is implemented, validated and ratified;
- decide cluster semantics (§16.25.2 deferral remains binding);
- decide DR-S7-1 (CLI governance-ingress design) or LC-M4-S6-INGRESS (canonical
  `user_intent` convergence) — each requires a future ruling;
- create IR types (C-Q1/AF-6 — boundary contracts are not IR);
- rename anything (M-S8);
- authorise any code mutation.

## Alternatives Considered

1. **Treat the M.4 bridge as cognition-specific plumbing; design future engines ad hoc.**
   Rejected: the Final Acceptance §7 assessment shows the pattern's properties (transport
   abstraction, ownership separation, identity lifecycle, replay model) are portable;
   ad hoc integration would recreate the duplicate-intent problem M.4.2 spent an entire
   workstream eliminating.
2. **Extend ADR-0092 in place instead of authoring a new ADR.** Rejected: ADR-0092 is
   ratified and scoped to ownership boundaries plus cognition delegation; reopening it
   would re-litigate settled decisions. ADR-0093 references it as the first instance and
   changes nothing it decided.
3. **Mandate NATOS internals for engines ("NATOS everywhere").** Rejected: explicitly
   ruled against (Q-M4-1 Option C) and implemented as boundary-only; forcing NATOS
   internally would violate the engine-native-forms property M.4 validated.
4. **One custom representation per authority.** Rejected: the M.4.0 evidence showed this
   becomes increasingly problematic at ECOS scale; Option C eliminated it.
5. **Alternative protocol names.** Assessed in §10; EBA-P retained.

## Consequences

**Positive**

- Future engine integration gains a proven checklist — nine mandatory requirements, an
  onboarding workflow, and an anti-pattern register — instead of rediscovering boundary
  discipline per family.
- The one-bridge, one-policy, one-identity, one-resolver properties become normative
  and reviewable, not merely historical evidence.
- The retired authorities (pseudo-envelope, provider-invoker authority, fabricated CLI
  pipelines) are codified as anti-patterns, making their revival a governed decision.
- ECOS readiness: identity, replay and transport infrastructure is reusable unchanged;
  only family-specific contracts and facade translation are new work.

**Negative**

- The protocol is proven for exactly one engine family; multi-family operation is
  designed for but not yet exercised.
- Per-engine facade translation means boundary code grows linearly with engine families
  (tracked concern, not a defect).
- Contract-level schema-versioning debt persists until a family requires O1.

**Risk**

- Implementers may read EBA-P as licence to create new ownership surfaces. The standing
  rule holds: friction extends the authoritative owner; new ownership requires a fresh
  tech-lead ruling (the M.4.2 ownership review remains authoritative).
- Reviving dormant families as engine bridges would recreate duplicate intent (Final
  Acceptance risk R-3); the standing retirement principle gates any such proposal.

## What EBA-P Guarantees

1. **One bridge per engine family** — a single, census-provable ingress crossing.
2. **Host authority singularity** — identity, policy, orchestration, persistence, replay
   storage, audit, governance and registry each have exactly one owner, outside every
   engine.
3. **Explicit, loud boundary contracts** — two-sided, boundary-owned, validated loudly at
   both boundary mouths; nothing crosses silently.
4. **Deterministic identity infrastructure** — identical inputs yield identical bridge
   identities, counters, envelope ids, trace hashes and echo artefacts regardless of
   execution time.
5. **Replay without re-execution** — recorded artefacts re-validate; engines are never
   re-invoked for replay.
6. **Ownership separation** — engines cannot import host authority; the crossing set is
   frozen at onboarding and may only shrink without a ruling.
7. **Capability ownership** — engines own their capability in engine-native internal
   forms; the boundary never executes, orchestrates, or governs.

## What EBA-P Does Not Guarantee

1. **Engine-internal quality.** Deficiencies inside an engine (e.g. the cognition
   engine's M.5-class register) are outside the protocol; the boundary guarantees
   truthful transport, not correct capability.
2. **Response-content determinism.** Where capability is probabilistic, output is
   probabilistic; only the infrastructure layer is deterministic (§9 scope statement).
3. **Multi-family operation.** The pattern is assessed portable (§11) but exercised for
   one family; the first multi-family integration requires its own governance review.
4. **Behavioural correctness of delegated work.** The policy gate guarantees authorised
   admission, not that the delegated capability produces the intended result.
5. **Prompt-projection or persona-semantic architecture.** Task-input lineage (query →
   `user_intent` → renderer) is as far as M.4 went; prompt-projection remains future
   cognition design work.

## Why M.4 Demonstrates EBA-P Is Viable

Every mandatory requirement of §5 is not merely specified by this ADR — it is
implemented, validated and evidenced on the current tree by the cognition instance:

- **M1** — one bridge, census-verified; capture tests prove the response originates from
  the one bridge (S5/S8).
- **M2** — the contract family exists as the sole approved creation, with the D-3 caveat
  documented in-code (`contracts.py:1-8`).
- **M3** — NATOS V1 carries the delegation kinds/types with the R1 ruling recorded
  in-code (`natos_envelope.py:67-74`); V2 verified untouched (zero delegation members).
- **M4** — host-issued identity with wall-clock exclusion, echo carriage, and double
  enforcement; D-8 fully ratified.
- **M5** — loud validation at both boundary mouths; unknown-key rejection; loud identity
  presence check at materialisation.
- **M6** — X.9 gate → `DelegationProfile` consult → bridge ordering in the production
  seam; default-green preserved; DR-S3 sub-rulings implemented.
- **M7** — replay-without-re-delegation test-pinned (S4).
- **M8** — import-direction guard frozen at the corrected baseline (tech-lead ruling:
  the guard asserts what exists, not what was assumed).
- **M9** — governance read-only carriage with sanctioned defaults (D-5).

Validation basis: the tranche aggregate `tests/results/HITL-3/Batch-M/testsuite-M4.json`
— **17,933 passed / 0 failed / 17 standing skips** across unit, integration, golden and
dark suites, plus the Final Acceptance Assessment's independent verification (censuses,
absence checks, direct file reads of every production surface).

The pattern survived the adversarial parts of M.4 deliberately: retirements (S5, S7, S8)
removed the fabricated authorities that would have violated it; the ownership review
(M.4.2) proved by elimination which surfaces own which intents; and the two ingress
modes (workflow and CLI) converge on the same bridge without duplicating cognition
logic (R7/R8). EBA-P is the codification of that proven shape.

## References

### Governing

- [ADR-0092: Ownership Boundaries and Cognition Delegation](./ADR-0092-ownership-boundaries-and-cognition-delegation.md) — ratified; the cognition instance of EBA-P
- `docs/design/cognition/delegation-boundary-design.md` — M.4.0 design package (rulings Q-M4-1, D-1…D-10)
- `docs/design/cognition/delegation-implementation-readiness.md` — M.4.1 readiness package
- `docs/design/cognition/implementation-surface-ownership-review.md` — M.4.2 ownership review (authoritative)
- `docs/design/cognition/m4-implementation-authorisation-package.md` — M.4.3 authorisation package
- [ADR-0001: Runtime Registry Hub Architecture](./0001-runtime-registry-hub-architecture.md) — the host registry-hub architecture (registry ownership anchor)
- [ADR-0068: Provider and Capability Catalogue](./0068-provider-capability-catalogue.md) — documentation-layer capability metadata over the registry reference discipline

### M.4 implementation and review evidence

- `docs/design/cognition/s1-implementation-report.md` … `s8-implementation-report.md` — per-stage mutation inventories, validation, rollback records
- `docs/design/cognition/m4-final-acceptance-assessment.md` — primary evidence base (reports 1–8)
- `tests/results/HITL-3/Batch-M/testsuite-M4.json` — tranche validation aggregate (17,933 passed / 0 failed / 17 skips)
- `docs/design/cognition/cognition-entrypoint-analysis.md`, `duplicate-intent-matrix.md`, `m4-vs-m5-boundary-analysis.md` — M.4.2 companion analyses

### Governance

- `conversation_history/HITL-3/Batch-M/session-log.md` — §16 (M.4 execution record), §16.29 (final acceptance, ratification, closure), §17 (this authoring record)

### Code anchors (verified 2026-10-01)

- `cognition/delegation/contracts.py:1-80` — boundary contract family; D-3 caveat; import-direction rule; ruling carriage (D-2/D-4/D-5/D-8/D-9); echo-or-produce rule
- `cognition/engine/runtime.py:172-180` — facade boundary statement (no `chorais` imports); `:182-196` — `execute_delegation` (the one bridge); `:197-212` — loud envelope validation; `:214-225` — R5 resolution; `:227-235` — orchestration handoff and echo block
- `chorais/natos/natos_envelope.py:24-34` — V1 kind taxonomy incl. `DELEGATION`; `:67-74` — `delegation.request`/`delegation.response` with R1 ruling comment
- `chorais/natos/execution_identity.py:178-183` — wall-clock hash sentinel; `:233-247` — `_stable_value` normalisation; `:262-272` — `compute_delegation_identity`
- `chorais/runtime/orchestration/identity_governance.py:597-607` — `DelegationProfile` (sole policy owner); `:775-785` — `GovernanceProfile` embeds it
- `chorais/runtime/persona_executor.py:341-383` — X.9-gated `_invoke_provider`; `:470-523` — `_execute_via_delegation`; `:511-521` — `_delegation_policy` (R4, default-green); `:549-563` — `_delegation_authorised` (DR-S3); `:662-689` — `_next_delegation_counter` (DR-1); `:691-720` — `_materialise_delegation_request` (loud identity); `:723-733` — `_invoke_cognition_delegation` (the crossing); `:737-778` — `_dematerialise_delegation_response` (loud + echo enforcement); `:780-811` — `ProviderResponse` wrap with audit fidelity
- `chorais/runtime/provider_runtime.py:239` — `invoke_provider` (sole provider authority, X.9-gated)
- `cognition/registry/resolve.py:289-295` — `resolve_reference` (single bridge resolution path, R5); `:159-175` — `_resolve_from_runtime_hub` (hub-first lookup); `:36-41` — loud resolution errors (`InvalidReferenceError` / `ArtifactNotFoundError`)
- `chorais/execution/hub.py:190-245` — `RuntimeRegistryHub` (unified, immutable host registry facade; category registries incl. providers, memory, safety, personas, clusters, pipes, workspace, scenas, plus `extra_registries` extension point)
- `cognition/trace/engine.py:74-108` — hash-chained trace canonicalisation
- `cognition/cli/main.py` — Mode A harness (preserved); `chorais/cli/main.py:822-826` + `chorais/cli/cognition_integration.py:160` — Mode B registered surface and shared core
- `chorais/sdk/hydration.py:47-76` — `EnvelopeHydrator` (O2 evidence)