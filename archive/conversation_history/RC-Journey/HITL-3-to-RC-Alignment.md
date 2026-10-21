# HITL‑3 → ECOS → HITL‑4 → GOV → RC Alignment Plan

**Status:** Active alignment baseline
**Prepared by:** GC (Governance Compiler)
**For:** fig (tech lead oversight)
**Date established:** 2026‑09‑24 (upon Batch K closure, §18 of the Batch K session log)
**Anchor lineage:** DECOR‑X.8.5 (Governance Provenance Model) and successor DECOR anchors as each tranche opens
**Document class:** High‑level governance roadmap — authoritative alignment marker for the remainder of the HITL‑3 program and the transition into ECOS, HITL‑4, GOV, and RC.

---

## 1. Purpose & Mandate

This document is the **single alignment marker** for the remainder of the
program from the closure of HITL‑3 Batch K through to the Release Candidate
(RC) mega‑tranche. It exists to:

1. Record the authoritative closure state of HITL‑3 Batch K as the baseline
   from which all subsequent work is measured.
2. Name and bound every remaining tranche between here and RC: the four
   remaining HITL‑3 batches (L, M, N, O), the ECOS mega‑tranches (A → I),
   HITL‑4, GOV, and the RC mega‑tranche.
3. Serve as the **drift‑rooting reference**: every subsequent design
   document, implementation session, and ADR must be traceable to a
   milestone defined here. If implementation or design drifts from this
   roadmap, it must either be brought back to a milestone, or the milestone
   set itself must be amended by an explicit, ratified addendum to this
   document.
4. Provide the progress view towards the Release Candidate.

**Level of detail policy:** this file is deliberately high‑level. Lower‑level
detail (per‑file inventories, per‑ruling acceptance criteria, test matrices)
lives in the per‑batch session logs and charters, and is added as each item
is tackled. This document is expanded, not rewritten, as the program
advances.

---

## 2. HITL‑3 Batch K Closure Summary

Batch K — *Persona Grammar Hardening & Persona Lowering* — is CLOSED
(2026‑09‑24). Full record: `conversation_history/HITL-3/Batch-K/HITL-3-BATCH-K-SESSION-LOG.md` (§18).

### 2.1 Baseline: k7 full‑suite state

| Metric | k7 value |
|---|---|
| Files discovered | 1192 |
| Tests executed | 16630 |
| Tests passed | 16579 |
| Tests failed | 51 (50 successor‑domain + 1 configuration item) |
| Tests timed out | 0 |
| Errors | 0 |
| Pass rate | 99.7% |
| **Batch‑K‑scope residuals** | **0** |

The 51 records map 1:1 onto the successor‑charter buckets (web 23,
distributed 10, runtime/replay 7, CLI/MVP 3, governance/audit/drift 3,
provider 1, out‑of‑family 3) plus the ratified fastlane contention
configuration item. This is the **k7 baseline** that all subsequent tranches
measure against.

### 2.2 Provenance model completion

The three‑class persona metadata provenance model is implemented end‑to‑end:

- **AUTHORED** — written by the persona author; always raised, enveloped,
  hydrated.
- **DERIVED** — deterministically computed (uses merge, profile/posture
  resolution, capability propagation, conflict resolution, bundle
  synthesis); raised/enveloped/hydrated when safe.
- **INJECTED** — registry/org/security‑posture/env/gating metadata; never
  raised, never enveloped, never hydrated.

Enforcement is applied at the three persona exits (`build_effective_persona`,
`raise_persona_to_chord`, `RuntimeHydrationLayer`); provenance is a
compile‑time in‑memory `ValueIR.provenance` tag (not serialized) — Batch I
shapes and equality semantics unchanged. Round‑trip determinism is defined
over AUTHORED + safe DERIVED metadata only; `_conflicts` is recorded but
never raised; `uses {}` is never reconstructed.

### 2.3 Grammar gate status: **CLOSED**

The persona grammar surface (and scena / assembly / concurrency grammar)
is frozen. Gate surfaces remain read‑only: `spec/chord.ebnf`,
`chord/grammar/Chord.g4`, parser surfaces, and the Batch K IR/hydration
surfaces (`chord/ir/types.py`, `chord/ir/builder.py`,
`chord/ir/effective_builder.py`, `chord/ir/raising.py`,
`chorais/runtime/hydration.py`). The gate reopens **only** when Batch M
(Grammar Unification) opens, under its own ratified mandate.

### 2.4 Batch K rulings table

| Phase / item | Ruling |
|---|---|
| P‑1 profile precedence | config wins when both cognition and config declare profile |
| P‑2 `_conflicts` schema | `{ key, source_ref, candidates, resolved, origin: "uses-merge" }` |
| P‑3 provenance representation | ValueIR provenance tag over namespaces |
| K.2‑R1..R4 | dedicated identity/governance/compatibility/profile fields retained; `persona_overrides` excludes `_conflicts`; `profile_refs` not mirrored; legacy inheritance path default‑empty |
| K.4‑R1..R4 | default‑profile metadata = DERIVED; canonical equality on seven persona surfaces + profile (effective path a superset); no INJECTED contingency field; canonical fixture profiles only |
| K.5‑Q1..Q3 | posture defaults = DERIVED; provenance = in‑memory annotation only (not serialized); injected‑strip at the three persona exits only |
| Test‑suite rulings (§17.9–§17.11) | 1a‑real‑hybrid; 2a minimal grammar‑version bump; 3b heavy‑file allowlist + `TEST_TIMEOUT_SEC`; 4a Batch K stays persona‑scoped; provider_policy test‑only; provenance_dark → TypedProviderError; xm7 ratified; governance_surface → archive anchor; scena_cli → Batch E stdout‑JSON contract; golden_ingestion → successor |
| Freeze rulings (§17.13/§17.14) | `fallback_plan = None` (routing schema); exhaustible `_MockResponse`; curl‑fallback monkeypatch; `FASTLANE_SLA_SEC` env knob (contention = configuration) |

### 2.5 Known successor‑facing debt recorded at closure

- §2.3 of the successor charter: **replay reference contract** decision
  (Batch D full‑envelope validation vs Batch B/E digest‑only references).
- Missing `ensemble/onboarding/examples/*` authoring assets (no git history).
- Nondeterministic digest inputs in `distributed_base` / `drift_detection`
  (actual‑side digest differs between k6 and k7).
- `docs/specs/runtime_trace_schema.json` missing (reorganised tree).

---

## 3. Remaining HITL‑3 Batches

HITL‑3 continues with four batches. Each batch opens with its own session
log, DECOR anchor, phase structure, and halt‑on‑ambiguity clause, following
the Batch K operating pattern.

### 3.1 Batch L — Domain Remediation & RC Stabilization

Already chartered (successor charter, `HITL-3-BATCH-K-SUCCESSOR-TRANCHE-CHARTER.md`, §5 phasing L.0–L.6).

- **Scope:** drive the k7 remainder to zero — web/live/mesh/security/plugins/presence (23), distributed (10), CLI/MVP/goldens (3), governance/audit/provider (4), runtime/replay consolidation (7), out‑of‑family goldens (3) and the `test_ast.py` inline‑grammar fixture; fastlane contention configuration.
- **Dependencies:** Batch K closure (complete); §2.3 replay‑contract decision; onboarding‑assets decision; no grammar changes (gate stays closed).
- **Closure criteria:** full‑suite run with zero unratified failures; every remaining record either fixed or explicitly ratified as recorded drift; k‑report green end‑to‑end.

### 3.2 Batch M — Grammar Unification & Cognition Engine Integration

- **Scope:** reconcile the EBNF spec ↔ ANTLR4 grammar drift (the known Batch‑H debt: `timeout` keyword collisions, inline‑grammar fixtures); unify execution and cognition grammar surfaces under a single grammar model; integrate the cognition engine surfaces (provider registry, cognition routing, model bindings) with the unified grammar and PersonaIR model.
- **Dependencies:** Batch L complete (clean baseline); Batch K persona grammar stable; user mandate explicitly reopening the grammar gate for Batch M surfaces only.
- **Boundary note (carried forward):** cluster‑grammar unification was ruled ECOS‑scoped during Batch K (Addendum 2 §7). Batch M must either ratify that boundary or explicitly absorb cluster grammar — an alignment item to resolve at Batch M opening.
- **Closure criteria:** single grammar source of truth (EBNF ≡ ANTLR4, regenerated parser in sync); all legacy Chord files parse or are ratified‑retired; cognition engine surfaces integrated and round‑tripable; grammar contract tests green.

### 3.3 Batch N — Production Cognition Materialisation — CLOSED 2026‑10‑08

Planned in this roadmap as *Runtime Contract Consolidation*; executed and
closed as **Production Cognition Materialisation**. The executed tranche
records are the authoritative description of actual programme activity; the
planned definition below is superseded as description while this
subsection's position in programme lineage is preserved
(`conversation_history/RC-Journey/ROADMAP_ADDENDUM_HITL-3_LINEAGE.md` §3).

- **Executed record (full Fugue record set — reconciliation, ratification, closure):** `conversation_history/HITL-3/Batch-N/closure-record.md` L1–4 (formal name, closure date); ratification RATIFIED 2026‑10‑08 (closure record L29); cross‑cited at `conversation_history/HITL-3/Batch-O/closure-record.md` §Historical Context L51.

*Planned definition (historical):*

- **Scope:** consolidate the runtime contract family into one authoritative surface: runtime loop v2, errors v2, replay envelope/reference contract (resolving the Batch D vs B/E collision recorded as charter §2.3), scena lifecycle, runtime data model, API freeze surfaces, canonicalization and replay engine determinism.
- **Dependencies:** Batch M (contracts reference unified grammar); §2.3 decision (may be taken early, at L.0, if the user prefers); drift‑detection framework alignment (x28 bucket from Batch L).
- **Closure criteria:** one replay envelope/reference contract with a ratified ADR; all runtime contract tests (`*_b12`, `*_b13`, `x141`, `x5400`, `x8133`) green; api‑freeze snapshots re‑pinned and manifest‑locked.

### 3.4 Batch O — Cluster Materialisation & Execution — CLOSED 2026‑10‑12

Planned in this roadmap as *Full‑System Determinism & SHA Pinning*; executed
and closed as **Cluster Materialisation & Execution**. The executed tranche
records are the authoritative description of actual programme activity; the
planned definition below is superseded as description while this
subsection's position in programme lineage is preserved
(`conversation_history/RC-Journey/ROADMAP_ADDENDUM_HITL-3_LINEAGE.md` §3).
Artifact‑set‑wide SHA pinning is delegated to RC (roadmap §7 items 1–2) per
the addendum's completion‑condition 3 re‑scope (addendum §5).

- **Executed record (full Fugue record set — reconciliation, ratification, closure):** `conversation_history/HITL-3/Batch-O/closure-record.md` L1–7; `conversation_history/HITL-3/Batch-O/ratification-record.md` §Ratification Status L109–111 (RATIFIED); roadmap replacement effected by the O‑R2 amendment (`conversation_history/HITL-3/Batch-O/DECOR.md` L13).

*Planned definition (historical):*

- **Scope:** end‑to‑end determinism validation across lowering, raising, hydration, replay, and canonicalization; SHA pinning of canonical artifacts (generalising the xm7 golden fingerprint and xm8 lockdown‑manifest mechanisms to the full canonical artifact set); digest‑input determinism remediation (the k6/k7 digest‑nondeterminism findings); runner determinism (timeout/knob governance).
- **Dependencies:** Batch N contracts frozen; Batch L full‑suite‑zero baseline.
- **Closure criteria:** every canonical artifact pinned and verified; byte‑stable lowering/raising/replay across repeated runs; full‑suite green under pinned determinism; determinism ADR set complete.

### 3.5 HITL‑3 batch dependency diagram

```mermaid
graph TD
    K[Batch K — Persona Grammar — CLOSED] --> L[Batch L — Domain Remediation & RC Stabilization]
    L --> M[Batch M — Grammar Unification & Cognition Engine Integration]
    M --> N[Batch N — Runtime Contract Consolidation]
    N --> O[Batch O — Full-System Determinism & SHA Pinning]
    O --> P[Batch P — Governed Cluster Capability Completion]
    P --> CLOSE[HITL-3 formal closure]
```

### 3.6 HITL‑3 formal closure point

HITL‑3 formally closes **post Batch P**, when (restated per the ratified
addendum of record,
`conversation_history/RC-Journey/ROADMAP_ADDENDUM_HITL-3_LINEAGE.md` §5):

1. Batches L, M, N, O and P are closed with full session logs and ratified rulings.
2. The grammar is unified and re‑frozen (gate re‑CLOSED after Batch M) — satisfied
   only when the post‑Batch‑M grammar state and gate posture are evidenced in the
   programme record: `conversation_history/HITL-3/Batch-M/session-log.md` §2 M‑R1
   (gate reopened exclusively for Batch M surfaces),
   `conversation_history/HITL-3/Batch-K/HITL-3-BATCH-K-SESSION-LOG.md` §18.4 (gate
   CLOSED at Batch K closure), `conversation_history/HITL-3/Batch-M/session-log.md`
   §39 (closure/certification ruling), and the M.1 grammar‑contract validation
   record (17,443/17,443 — `conversation_history/HITL-3/Batch-M/session-log.md`
   header L6; `tests/results/HITL-3/Batch-M/testsuite-M1.json`).
3. Deterministic governed cluster execution is evidenced end‑to‑end by recorded
   corpus validation, deterministic replay evidence, trace‑envelope equality checks,
   and accepted capability assessment. Artifact‑set‑wide SHA pinning is delegated
   to RC (§7 items 1–2).
4. The full suite is green (or every residual failure possesses a ratified
   disposition and a recorded owner).
5. A closure record is written to the HITL‑3 program log, and the DECOR
   lineage for ECOS is established.

---

## 4. ECOS Mega‑Tranches

ECOS is the ecosystem mega‑program that follows HITL‑3 closure. It unifies
the semantic core, then formalises and expands the plugin system. ECOS
tranches are named ECOS‑A … ECOS‑I; each opens with its own governance
envelope under the same HITL operating pattern.

**Standing note (per mandate):** protocols and interfaces **will evolve** as
providers are implemented. The plugin system is therefore formalised twice:
first pass at ECOS‑D (scaffolding and contracts), and a second pass at
ECOS‑I once real provider implementations have exercised and evolved those
protocols.

### 4.1 ECOS‑A — Stage & Action Semantics Unification

- **Scope:** unify stage/action semantics across scena, chord, and runtime execution — one authoritative model for stages, actions, tools, and their invocation semantics.
- **Dependencies:** Batch M (unified grammar), Batch N (unified runtime contracts).
- **Closure criteria:** single stage/action semantic contract ratified by ADR; lowering and runtime consume it without per‑surface special cases.

### 4.2 ECOS‑B — Lowering Pipeline Unification

- **Scope:** unify the lowering pipelines (chord → scena → IR → EffectiveIR) across all grammar surfaces, including the cluster/assembly surface boundary left open by Batch K (subject to the Batch M boundary ruling).
- **Dependencies:** ECOS‑A.
- **Closure criteria:** one lowering pipeline, deterministic, round‑tripable, with per‑surface provenance semantics preserved (Batch K model carried forward).

### 4.3 ECOS‑C — Registry Unification & Semantic Resolution

- **Scope:** unify the registry family (canonical, runtime, federation, provider, capability registries) under a single resolution model with semantic (capability‑aware) resolution.
- **Dependencies:** Batch N; ECOS‑A/B surfaces; ADR registry/provenance/version‑compatibility contract line.
- **Closure criteria:** one registry hub with deterministic semantic resolution; federation precedence and conflict arbitration consistent across surfaces.

### 4.4 ECOS‑D — Plugin System Formalisation & Architecture — First Pass

- **Scope:** formalise the plugin system and architecture on paper and in contracts: plugin manifest, lifecycle, discovery, capability advertisement, permissioning, versioning, and the provider interface taxonomy (the nine domains below). This pass produces the contracts that provider implementations will exercise.
- **Dependencies:** ECOS‑A, ECOS‑B, ECOS‑C.
- **Closure criteria:** plugin architecture specification ratified (ADR set); reference plugin skeleton validated against the contracts.

### 4.5 ECOS‑E → ECOS‑H — Plugin Provider Expansion (implementation mega‑tranches)

The plugin architecture expansion is grouped into four domain‑affinity
tranches (proposed grouping — to be ratified at ECOS open):

| Tranche | Domain group | Plugin surfaces |
|---|---|---|
| **ECOS‑E** | Cognition & Memory | LLM providers; memory stores (ephemeral, persistent, tabular, vector) |
| **ECOS‑F** | Knowledge & Content | knowledge repositories (file, RAG, Confluence, Git); Abyss providers (large‑file storage) |
| **ECOS‑G** | Data & Flow | database connectivity; interpolators; pipes |
| **ECOS‑H** | Identity & Trust | authentication & identity; service accounts / “on behalf of” |

- Each tranche implements real providers against the ECOS‑D contracts; where
  the contracts prove insufficient, **protocols/interfaces evolve as
  providers are implemented** — evolution is expected and recorded, not a
  drift event, provided each evolution is ratified back to this roadmap.
- **Dependencies:** ECOS‑D (contracts) per tranche; E–H may run in sequence
  (safest) or in parallel (only where write‑surfaces are disjoint).
- **Closure criteria (each):** provider domain implemented against the
  plugin contracts; contract‑evolution deltas ratified; integration tests
  green; capability negotiation hooks registered for HITL‑4 validation.

### 4.6 ECOS‑I — Plugin System Formalisation & Architecture — Second Pass (post implementations)

- **Scope:** the final ECOS mega‑tranche. Re‑formalise the plugin system and
  architecture **after** the ECOS‑E → H implementations have exercised the
  ECOS‑D contracts: capture every protocol/interface evolution that occurred
  during implementation, resolve accumulated deltas, and re‑pin the plugin
  architecture as the frozen RC surface.
- **Dependencies:** ECOS‑E, F, G, H all closed.
- **Closure criteria:** second‑pass plugin architecture ADR set ratified;
  protocol/interface deltas reconciled; plugin surface frozen for HITL‑4.

### 4.7 ECOS dependency diagram

```mermaid
graph TD
    A[ECOS-A Stage & Action Semantics] --> B[ECOS-B Lowering Pipeline Unification]
    A --> C[ECOS-C Registry Unification & Semantic Resolution]
    B --> D[ECOS-D Plugin Formalisation - First Pass]
    C --> D
    D --> E[ECOS-E Cognition & Memory Providers]
    D --> F[ECOS-F Knowledge & Content Providers]
    D --> G[ECOS-G Data & Flow Providers]
    D --> H[ECOS-H Identity & Trust Providers]
    E --> I[ECOS-I Plugin Formalisation - Second Pass]
    F --> I
    G --> I
    H --> I
```

---

## 5. HITL‑4

HITL‑4 is the integration‑validation tranche over the ECOS outputs. It
validates that the unified semantic core and the expanded plugin ecosystem
compose correctly, before governance hardening.

- **Integration of ECOS surfaces:** all ECOS‑A…I surfaces operate together
  under one runtime: unified grammar → unified lowering → unified registry →
  plugin providers → runtime.
- **Multi‑node correctness:** distributed execution correctness across
  nodes (sutarti runtime), including scheduling, consistency, and
  determinism across node boundaries.
- **Mesh governance:** mesh endpoints, mesh live/websocket surfaces, and
  mesh chaos domains (the x31/x33/x35 family) governed and validated as a
  first‑class surface.
- **Provider ecosystem validation:** every ECOS provider domain validated
  end‑to‑end (LLM providers, memory, knowledge, database, Abyss,
  interpolators, pipes).
- **Capability negotiation validation:** capability advertisement and
  negotiation between plugins, registry, and runtime validated against the
  ECOS capability model.
- **Dependencies:** ECOS‑I closure.
- **Closure criteria:** integrated end‑to‑end validation suite green;
  multi‑node determinism demonstrated; no unresolved integration drift.

## 6. GOV

GOV is the governance mega‑tranche that hardens and enforces the governance
model over the integrated HITL‑4 platform.

- **Governance posture:** authoritative posture model applied across
  runtime, mesh, and plugin surfaces (profiles, retention, security posture
  resolution).
- **Governance enforcement:** enforcement points defined and active at
  ingress, lowering, envelope, hydration, and runtime exits — generalising
  the Batch K persona‑exit enforcement pattern to all surfaces.
- **Governance drift detection:** drift categories and detection framework
  operational across grammar, IR, registry, runtime, and plugin surfaces
  (absorbing the drift‑detection framework work from Batch L/N).
- **Governance metadata propagation:** provenance‑tagged metadata propagates
  deterministically through every layer; INJECTED metadata excluded at every
  exit (Batch K provenance model generalised system‑wide).
- **Governance compliance validation:** compliance suite proving the
  platform meets its own declared governance contracts.
- **Dependencies:** HITL‑4 closure.
- **Closure criteria:** enforcement + drift + compliance suites green;
  governance ADR set complete.

## 7. RC

The Release Candidate mega‑tranche. RC is the freeze‑and‑prove phase.

1. **RC freeze:** surface freeze across grammar, IR, runtime, registry,
   plugins, and governance; manifest‑locked (SHA‑pinned) artifact set.
2. **Determinism validation:** full‑suite determinism proof under pinned
   artifacts — repeated‑run equivalence, replay equivalence, canonical
   digest stability.
3. **Compliance validation:** governance compliance suite from GOV executed
   as release gates.
4. **Performance validation:** performance envelopes established and
   verified (including the fastlane‑style SLA class, scaled to RC scope).
5. **Rollout plan:** release sequencing, rollback posture, and
   post‑release governance.

- **Dependencies:** GOV closure.
- **Closure criteria:** RC candidate build passes all four validation
  classes; rollout plan ratified; RC released.

---

## 8. Final Unified Roadmap

### 8.1 Canonical chain

**HITL‑3 (K → L → M → N → O → P) → ECOS (A → B → C → D → E → F → G → H → I) →
HITL‑4 → GOV → RC**

### 8.2 Roadmap diagram

```mermaid
graph TD
    subgraph HITL3["HITL-3 Program"]
        K["Batch K<br/>Persona Grammar Hardening<br/>CLOSED 2026-09-24"] --> L["Batch L<br/>Domain Remediation &<br/>RC Stabilization"]
        L --> M["Batch M<br/>Grammar Unification &<br/>Cognition Engine Integration"]
        M --> N["Batch N<br/>Runtime Contract Consolidation"]
        N --> O["Batch O<br/>Full-System Determinism<br/>& SHA Pinning"]
    end
    O --> P["Batch P<br/>Governed Cluster Capability Completion"]
    P --> CLOSE{{"HITL-3 formal closure"}}
    CLOSE --> ECOS_A
    subgraph ECOS["ECOS Mega-Program"]
        ECOS_A["ECOS-A<br/>Stage & Action Semantics"] --> ECOS_B["ECOS-B<br/>Lowering Pipeline Unification"]
        ECOS_A --> ECOS_C["ECOS-C<br/>Registry Unification &<br/>Semantic Resolution"]
        ECOS_B --> ECOS_D["ECOS-D<br/>Plugin Formalisation - First Pass"]
        ECOS_C --> ECOS_D
        ECOS_D --> ECOS_EH["ECOS-E → H<br/>Plugin Provider Expansion<br/>cognition/memory · knowledge/content<br/>data/flow · identity/trust"]
        ECOS_EH --> ECOS_I["ECOS-I<br/>Plugin Formalisation - Second Pass"]
    end
    ECOS_I --> H4["HITL-4<br/>ECOS Integration · Multi-Node<br/>Mesh Governance · Provider &<br/>Capability Negotiation Validation"]
    H4 --> GOV["GOV<br/>Posture · Enforcement · Drift Detection<br/>Metadata Propagation · Compliance"]
    GOV --> RC["RC<br/>Freeze · Determinism · Compliance<br/>Performance · Rollout"]
```

---

## 9. Alignment Summary

### 9.1 Milestone progress table

| # | Milestone | State | Alignment marker |
|---|---|---|---|
| 1 | HITL‑3 Batch K — persona grammar, PersonaIR, provenance | **CLOSED** (k7 baseline, zero persona‑scope residuals) | Batch K session log §18 |
| 2 | Batch L — Domain Remediation & RC Stabilization | **CLOSED** 2026‑09‑24 | Closure via Batch M session log §1 L23 (no standalone Batch L closure record — pre‑Fugue shape) |
| 3 | Batch M — Grammar Unification & Cognition Engine Integration | **CLOSED** 2026‑10‑06 | Batch M session log §39 L8532–8566 (tech‑lead closure/certification ruling) |
| 4 | Batch N — Production Cognition Materialisation (planned as Runtime Contract Consolidation) | **CLOSED** 2026‑10‑08 | Batch N closure record L1–4; ratification RATIFIED 2026‑10‑08 (L29) |
| 5 | Batch O — Cluster Materialisation & Execution (planned as Full‑System Determinism & SHA Pinning) | **CLOSED** 2026‑10‑12 | Batch O closure record L1–7; ratification §Ratification Status L109–111 |
| 6 | Batch P — Governed Cluster Capability Completion | **PLANNED** | `ROADMAP_ADDENDUM_HITL-3_LINEAGE.md` §4 |
| 7 | HITL‑3 formal closure | Pending (post P) | Closure record |
| 8 | ECOS‑A → D — semantic core + first‑pass plugin formalisation | Pending | ECOS session logs + ADR sets |
| 9 | ECOS‑E → H — plugin provider expansion | Pending | Per‑domain session logs |
| 10 | ECOS‑I — plugin formalisation second pass | Pending | Reconciled plugin ADR set |
| 11 | HITL‑4 — integration validation | Pending | Integration validation record |
| 12 | GOV — governance hardening | Pending | Governance ADR/compliance suite |
| 13 | RC — freeze, validation, rollout | Pending | RC freeze manifest + release record |

### 9.2 Drift‑rooting rule

Every subsequent design document, session log, and implementation session
MUST cite the milestone(s) in this document that it advances. If work
produces a result that no milestone covers, the discrepancy is surfaced and
this document is amended by ratified addendum — milestones are extended,
never silently bypassed.

### 9.3 Open alignment items (require tech‑lead ratification)

| # | Item | Where |
|---|---|---|
| 1 | ECOS‑E…I tranche lettering and the four‑way provider grouping (cognition/memory, knowledge/content, data/flow, identity/trust) — proposed herein | §4.5–§4.6 |
| 2 | Replay reference contract (full‑envelope references vs mode‑scoped pipeline validation) — may be taken at L.0 | Charter §2.3 |
| 3 | Onboarding assets (`ensemble/onboarding/examples/*`) — author vs retire | Batch L |
| 4 | Fastlane contention configuration for full‑suite runs | Batch L |
| 5 | Cluster‑grammar boundary: Batch M vs ECOS‑B | Batch M opening |
| 6 | `docs/specs/runtime_trace_schema.json` relocation baseline | Batch L/N |

### 9.4 Alignment summary

The program proceeds from the Batch K closure baseline (99.7% pass, zero
persona‑scope residuals, grammar gate closed) through the executed HITL‑3
batches — L (Domain Remediation & RC Stabilization), M (Grammar Unification
& Cognition Engine Integration), N (executed as Production Cognition
Materialisation), and O (executed as Cluster Materialisation & Execution) —
and onward to the planned final HITL‑3 tranche, Batch P (Governed Cluster
Capability Completion), which retires the remaining HITL‑owned capability
and governance debt; then through nine ECOS mega‑tranches that unify
semantics and formalise‑then‑expand the plugin ecosystem; through HITL‑4
integration validation, GOV governance hardening, and finally the RC freeze.
Each stage boundary above is a governance gate: nothing passes forward with
unratified drift, and every tranche traces its authority to this document.

---

**Prepared By:** GC (Governance Compiler)
**For:** fig (tech lead oversight)
**Scope:** HITL‑3 remainder → ECOS → HITL‑4 → GOV → RC alignment
