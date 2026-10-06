# M.5.4.F Batch-M DECOR Reconciliation Matrix (F-5)

| Field | Value |
| --- | --- |
| Authority | fig (figurativelycthulhu, tech lead) |
| Executor | Zed (GC) |
| Date | 2026-10-06 |
| Tranche | HITL-3 / Batch M — M.5.4.F (close-out), workstream F-5 |
| Status | COMPLETE — ACCEPTED — CLOSED (tech-lead close-out review 2026-10-06; Batch M closed; Single-Persona Cognition Runtime CERTIFIED — WITH DEFERRED ITEMS) |
| Sources | `docs/design/cognition/m5-decor-analysis.md` (D1–D8, E1–E5, 14 constraints, O1–O7, R1–R9); `m5-conflict-register.md` (CR-01..CR-17); session logs §1–§37; accepted tranche evidence M.1–M.5.4.E |
| Dispositions | Resolved / Superseded / Deferred / Rejected / Still Open |

> **DECOR expansion note (normative).** Batch M uses the tech lead's intake
> expansion: **D**esign, **E**xtensions, **C**onstraints, **O**pportunities,
> **R**isks. Historical variants on record: fugue X.6 rendered C as
> "Considerations"; M.4 session-log §16.1 used "Decisions, Evidence,
> Consequences, Options, Risks"; Batch H.2 used the current expansion. The
> user's expansion (Constraints) is normative for Batch M and governs this
> reconciliation.

---

## 1. What Batch M intended vs what Batch M solved

**Intended (M.5 DECOR, D-theme summary):** supply the absent cores —
provider execution, response interpretation, governance activation, and
behaviour activation — on top of the scaffolded materialisation/context/
projection/rendering spine.

**Actually solved (evidence-backed):**

- **Execution:** real provider execution in the delegated path, corpus-proven
  (672 certified crossings across two models, plus ladder/streaming probes
  and replay in E; 672 natural-completion crossings in F). Fabricated
  scoring/prompt-echo defect retired at the root (CR-04).
- **Materialisation:** accepted single-source materialisation (M.5.4.A/D-1)
  with byte-equality integrity gates; production hydration fidelity fixed
  (CR-16).
- **Behaviour activation:** dynamic rules engine-composed (D-2), deterministic
  derived context `intent_class`/`risk_score` (D-4), context-derived trigger
  activation validated config-gated and observational (D-6). Modes
  always-active; actions record-only.
- **Interpretation:** transport-shape interpretation loud (M-S9); structured
  consumption of declared fields remains future (F-2 characterisation).
- **Governance:** carriage flows on the delegated evidence path; loud
  enforcement proven (dark tests); activation of arbitration/consensus
  deferred by scope.
- **Certification-grade operational characterisation:** completion-budget
  ownership (E) and remediation (F-1), natural completion analysis (F-4),
  handoff contract validated (F-3).

**Not solved (explicit remainder):** production transport wiring, production
governance-ingress writer, structured-consumption adoption, hooks/signals/
events reactive architecture (ADR-RX stream), cluster/arbiter/consensus
activation, stub consolidation, renderer retirement. Each appears below with
its disposition and its Batch-N/home-stream destination.

---

## 2. D — Design Themes (D1–D8)

| ID | Theme (opening state) | Disposition | Evidence |
| --- | --- | --- | --- |
| D1 | Persona materialisation — SCAFFOLDED | **Resolved** | M.5.4.A accepted materialisation; D-6 renders are the accepted integrity reference (byte-equality 672/672 in F); hydration kwarg now passed (`chorais/cli/runtime_cli.py:258,374`) |
| D2 | Cognition context — EXISTS (partial) | **Resolved** (delegated path); production-ingress remainder **Deferred** | Delegated context built from contract with governance carriage (dark evidence); `user_intent` verbatim finding accepted (D-3); derived context additive (D-4). Production context `governanceMetadata` writer remains absent → Batch N ingress precondition |
| D3 | Prompt projection — EXISTS (preliminary) | **Resolved (in scope)** | Existing builder exercised load-bearing under real execution; no redesign performed (constraint held; architecture reserved to future cognition design work) |
| D4 | Provider rendering — EXISTS | **Resolved** | Render path load-bearing in all real executions; orphaned renderer pair unchanged → CR-12 Still Open |
| D5 | Provider execution — ABSENT | **Resolved (evidence path); production wiring Deferred** | Real HTTP executions via `invoke_provider` through corpus bridges (672 certified); M.5.3 O-1 documented: production transport wiring not performed |
| D6 | Response interpretation — ABSENT | **Resolved (defect retired); structured interpretation Deferred** | Prompt echo + fabricated scoring eliminated; engine interprets `{output, provider}` loudly; structured consumption future (F-2) |
| D7 | Cognitive governance — SCAFFOLDED | **Deferred** (activation) / **Resolved** (carriage + loud enforcement evidence) | X.9 enforcement proven loud under governance metadata (dark 4/4); persona arbitration & consensus uninvoked — out of Batch M scope |
| D8 | Behaviour activation — ABSENT | **Resolved (D-series surfaces); reactive architecture Deferred** | Dynamic rules engine-composed (D-2 ACCEPTED); derived context (D-4 ACCEPTED); config-gated trigger validation (D-6 ACCEPTED). Hooks remain name-collections → ADR-RX stream (R-D5-4) |

## 3. E — Extensions (E1–E5)

| ID | Extension | Disposition | Evidence |
| --- | --- | --- | --- |
| E1 | ADR-0092 — no boundary changes | **Resolved** | Provider authority remained `invoke_provider` throughout; WS-G #20 honoured (bridge consumes existing runtime environment) |
| E2 | ADR-0093 / EBA-P conformance | **Resolved** | EBA-P reviews performed (D-3 WS-D3-5, D-5, D-6); ownership separations held; ownership matrices updated (D-2/D-4 deliverables) |
| E3 | Contract evolution, not new contracts | **Resolved; reserved-field remainder Deferred** | Response contract carries model-mediated output + replay metadata; `adjudication_outcomes` populated for governance evaluation; `memory_outputs` remains `()` (consumption → CR-17/DP-3) |
| E4 | Grammar unchanged | **Resolved** | Chord grammar pin held through all of M.5 (RG-5 / AC-D2-6 evidence); routing contract-owned; no `ProviderIR`/`ProvenanceIR` introduced |
| E5 | Execution-context annotation only | **Resolved (delegated path); production ingress Deferred** | Governance annotation flows on evidence contexts; production writer remains absent (same remainder as D2) |

## 4. C — Constraints (14)

All fourteen constraints were **upheld** — zero violations observed across
M.1–M.5.4.F (dark tests, governance gates, byte-equality gates, V1 pin,
grammar pin, ownership reviews).

| Constraint | Disposition | Evidence |
| --- | --- | --- |
| No registry ownership changes | **Resolved (upheld)** | Registry amendment path per ratified ADR-0093; no capability-registry ownership moved |
| No memory ownership changes | **Resolved (upheld)** | Cognition never touched the memory store; `memory_outputs` remain declarations (CR-17) |
| No tool ownership changes | **Resolved (upheld)** | Tool-use stayed post-boundary |
| No replay ownership changes | **Resolved (upheld)** | Replay metadata echoed, never re-derived (envelope evidence 672/672; E replay) |
| No identity ownership changes | **Resolved (upheld)** | Actor echo + delegation identity verified per crossing |
| No cluster activation | **Resolved (upheld for Batch M)** | No cluster work performed; cluster cognition explicitly deferred → Batch N |
| No distributed execution | **Resolved (upheld)** | Deferred by scope throughout |
| No prompt-projection architecture redesign | **Resolved (upheld)** | Builder exercised as-is; no persona templates / projection engines introduced |
| No second delegation representation | **Resolved (upheld)** | DelegationProfile sole delegation-policy owner |
| No parallel provider authority | **Resolved (upheld)** | Single `invoke_provider`; dark tests prove no bypass |
| No silent validation | **Resolved (upheld)** | M-S9 loud throughout — incl. F-1 invalid budgets (census: backend_calls=0) and dark tests 4/4 |
| NATOS V1 only | **Resolved (upheld)** | Envelope vocabulary V1-pinned; no contract breaks (R4) |
| Mutation over extension over creation | **Resolved (upheld)** | F-1 added one named constant + one helper under explicit ruling; nothing speculative |
| Determinism re-affirmation | **Resolved (performed)** | E + F replay evidence: prompt bytes deterministic/replayable; output bytes sampling-non-deterministic at temp 0.0 (documented, accepted) |

## 5. O — Opportunities (O1–O7)

| # | Opportunity | Disposition | Evidence |
| --- | --- | --- | --- |
| O1 | Standard-library persona execution | **Resolved (realised)** | 16 personas × 22 scenarios × 2 models executed and certified (D-6, E, F) |
| O2 | Provider-backed execution (retires R11 #1/#2) | **Resolved (realised)** | First real model-mediated cognition responses in the delegated path; defect classes retired at the root |
| O3 | Prompt projection exercise | **Resolved (realised)** | Builder/render chain load-bearing with byte-equality gates |
| O4 | Provider abstraction | **Deferred (partially realised)** | Backend-interface abstraction proven on the evidence path; production transport wiring remains (M.5.3 O-1) |
| O5 | Provider comparison | **Resolved (realised)** | Dual-model characterisation (E: 512-budget A/B; F: natural-completion A/B) |
| O6 | Persona validation | **Resolved (realised)** | Weights/triggers/derived context validated against real execution (D-2/D-4/D-6 acceptances) |
| O7 | Governance-aware reasoning | **Deferred (partial)** | Loud enforcement proven; consensus/arbitration real-meaning remains future |

## 6. R — Risks (R1–R9)

| # | Risk | Disposition | Evidence |
| --- | --- | --- | --- |
| R1 | Prompt architecture drift | **Resolved (avoided)** | No prompt-semantics redesign performed |
| R2 | Persona/prompt coupling | **Resolved (avoided)** | Personas remain cognition specifications; realised-state echo is materialisation (D-4/D-6 review notes) |
| R3 | Provider-specific leakage | **Resolved (managed)** | Routing contract-owned; provider selection/parameters host-side (F-1 strengthens: budget host-owned, contract-clean); MINOR-persona singular-key tolerance moot (no grammar change) |
| R4 | Contract incompatibility | **Resolved (avoided)** | V1 pin held; replay metadata intact across 672 crossings |
| R5 | Governance ambiguity (ungoverned-default) | **Still Open (production ingress)** | Evidence path governed + loud; production context writer still absent → Batch N ingress precondition |
| R6 | Materialisation ambiguity (hydration loss) | **Resolved** | Production caller passes `persona_effective_ir` (`chorais/cli/runtime_cli.py:374`); materialisations accepted |
| R7 | Duplicate authority creation | **Resolved (avoided)** | No engine-adjacent execution; WS-G #20 honoured (dark evidence) |
| R8 | Engine inflation (stub duplication) | **Still Open** | `cognition/engine/__init__.py` stub persists (duplicate `CognitionEngineRuntime` at :455; 516-line module) — consolidation/retirement reserved to tech lead (CR-13) |
| R9 | Boundary violations during execution wiring | **Resolved (none observed)** | Echo confinement 672/672; envelope identity present; dark tests loud; V1 held |

## 7. Conflict Register (CR-01..CR-17)

| ID | Title | Disposition | Basis |
| --- | --- | --- | --- |
| CR-01 | Directive status vs recorded ratification | **Resolved** | ADR-0092 Ratified 2026-09-29 (M.3.3 directive); ADR-0093 Ratified 2026-10-01 (tech-lead ratification ruling; registry amendment accepted) |
| CR-02 | Persona ≠ Prompt | **Resolved** | Materialisation renders realised state; persona remains cognition specification; prompt built engine-side (M.5.4.A / D-4 / D-6 acceptances) |
| CR-03 | Query lineage vs ingress lineage | **Resolved** | D-4 RG-2: `query → user_intent` path byte-identical; derived surfaces additive (D-4 ACCEPTED) |
| CR-04 | Fabricated execution vs real execution | **Resolved** | Real provider execution wired and corpus-proven; fabricated-scoring path retired (672 certified crossings) |
| CR-05 | ARBITER resolution vs §16.25.2 | **Deferred** | No cluster/arbiter work performed; remains governed by §16.25.2 → Batch N cluster stream |
| CR-06 | One provider authority vs two client families | **Resolved (authority) / Still Open (family consolidation)** | `invoke_provider` sole authority (proven); legacy Mode-A client deliberately unchanged (F-1 report §2.3); consolidation is a retirement decision (reserved) |
| CR-07 | Real responses vs injection-only transport | **Deferred** | Real responses achieved via evidence-script bridges; production transport wiring not performed (M.5.3 O-1) → Batch N entry precondition |
| CR-08 | Governance carriage vs governance execution | **Resolved (carriage) / Deferred (production ingress)** | Carriage flows + loud enforcement on the delegated path; production `governanceMetadata` writer absent (R5 remainder) |
| CR-09 | Provider neutrality vs provider optimisation | **Resolved** | Held default: routing contract-owned; grammar unchanged; no persona-authored routing attempted — the "explicit ruling" trigger never fired |
| CR-10 | Engine capability vs host authority (memory) | **Resolved (boundary held)** | Cognition never touches the memory store; `memory_outputs` declarations unconsumed (→ CR-17) |
| CR-11 | Consensus/arbitration activation order | **Deferred** | Neither activated; gate-ordering question remains for a future governance tranche |
| CR-12 | Orphaned renderers: retire vs repair | **Still Open** | Renderer pair unchanged; no retirement (reserved to tech lead) |
| CR-13 | Stub consolidation vs one-runtime rule | **Still Open** | Stub persists (duplicate `CognitionEngineRuntime`, `cognition/engine/__init__.py:455`); no consolidation performed |
| CR-14 | Determinism re-affirmation vs real outputs | **Resolved** | Re-affirmed with evidence (E + F replay): prompt bytes deterministic; output bytes sampling-non-deterministic at temp 0.0 — documented, accepted |
| CR-15 | Explicit CLI delegation vs policy consultation | **Deferred** | Out of Batch M scope; unchanged |
| CR-16 | Hydration fidelity vs execution correctness | **Resolved** | `persona_effective_ir` now passed by the production caller (`chorais/cli/runtime_cli.py:258,374`) |
| CR-17 | `memory_outputs` declared vs no consumption | **Deferred** | Subsumed by DP-3; declarations remain unpopulated/unconsumed |

## 8. Disposition summary

| Disposition | Count |
| --- | --- |
| Resolved | 37 (D×6, E×5, C×13, O×4, R×6, CR×8 — counting split dispositions by their primary outcome) |
| Deferred | 12 (D2/D5/D6/D7/D8 remainders, E3 remainder, E5 remainder, O4/O7, CR-05/07/08/11/15/17) |
| Still Open | 4 (R5 production ingress, R8/CR-13 stub, CR-12 renderers, CR-06 consolidation) |
| Superseded | 0 |
| Rejected | 0 |

*Split dispositions (e.g. CR-06, CR-08, D7) are counted once by primary
outcome; each split names both its resolved component and its open
component explicitly in the tables above.*

## 9. Where the remainders go

| Remainder | Destination |
| --- | --- |
| Production transport wiring (CR-07/D5) | Batch N entry precondition |
| Production governance-ingress writer (R5/CR-08/D2/E5) | Batch N entry precondition |
| Structured consumption adoption (D6/F-2) | Batch N (Chorais-side packaging; handoff contract validated) |
| Handoff-contract implementation (F-3) | Batch N (explicitly paused, session log §37) |
| Hooks/Signals/Events/Triggers reactive architecture (D8) | ADR-RX stream (R-D5-4) — must not block Batch N |
| Cluster / arbitration / consensus (CR-05/CR-11/O7) | Batch N cluster cognition stream |
| Stub consolidation (R8/CR-13), renderer retirement (CR-12), client-family consolidation (CR-06) | Tech-lead retirement/consolidation rulings |
| `memory_outputs` consumption (CR-17/DP-3) | Future memory-integration work |

---

**Prepared By:** Zed (GC)
**For:** fig (figurativelycthulhu, tech lead)
**Scope:** HITL-3 Batch M — Grammar Unification & Cognition Engine Integration