# D11 — Risk, Dependency and Authority Register

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-DATA-FLOW-AND-BINDING-REALISATION-01
**Deliverable:** D11 (§13) — commission §11 risk table dispositioned against the design package, plus the obligation register
**Executor:** Zed · **Date:** 2026-12-14 · **Status:** Design input — decisions remain reserved to the Authority.

## 1. Commission §11 risks, dispositioned by the design package

| Risk | Concern | Design disposition (where handled) | Residual exposure |
|---|---|---|---|
| **R-1 Competing binding models** | Chord, Scena and runtime already have distinct value-resolution paths | One contract: D2 R1/R2 + D3 Option C phase 1; existing resolver (`stage_executor.py:1081-1114`) is the only consumer; SP-X4 explicitly rejected for duplicating join machinery in a plugin (D8 §3) | Phase-2 declared bindings must map to exactly one qualified source or R-1 re-opens (D3 §4.2) |
| **R-2 Silent literal carriage** | C-8a permits unresolved references to reach tools | D4 §2.3 loudness table; marker-bearing-strings-are-references rule; both serialisation surfaces (`chorais/scena/ast.py:57-97`, `chorais/runtime/hydration.py:97-120`) must receive the same disposition or the second becomes a silent bypass (D4 §2.5.3) | The literal-escape form is undecided — until authorised, literal marker text is unauthorable with a diagnostic interim (D4 §6.3) |
| **R-3 Result ambiguity** | Multiple participants may produce identical field names | D5 §5 collision rule; participant-qualified access; unqualified ambiguity inexpressible (C8B-11) | None identified in scope |
| **R-4 Late-result leakage** | Excluded participants could influence downstream work | D5 §2: value boundary = evidence boundary; drop-at-merge verified; SP-B4 proves it | None identified in scope |
| **R-5 Governance leakage** | Values may cross restricted actor/stage boundaries | R8 boundary governance; GOV-1 below; C8A-08/C8B-10 acceptance | Binding-level admission is a design obligation, not yet a realised mechanism |
| **R-6 Parser expansion** | New reference syntax may require broad grammar changes | Whole design is class A (D1 §5): markers already parse as arbitrary dotted paths (`builder.py:2970`); D9 re-verified every structural form against `Chord.g4` and corrected one order error (timeout precedes strategy) | Phase-2 declared bindings is a class B additive rule — separately gated (D3 §4) |
| **R-7 Replay instability** | Dynamic values may alter deterministic execution evidence | D4 §4 + D5 §6 provenance; D8 §6.4 latency exclusion; C8A-06/C8B-12/INT-08/MEM-08 | None identified beyond the excluded non-deterministic fields |
| **R-8 Memory conflation** | Runtime state, persistent memory, Lattice confused | D7 §1 five notions; §8 namespace verdict (PF-MEM-002); §7 sole durable crossing; SP-X3 positioned as probe fixture, not a memory family (D8 §3) | SP-X3, if authorised, must stay a conformance fixture — noted in its §9 case |
| **R-9 Aggregate-body execution** | Tool rows in aggregate stages have an existing limitation | D5 §4: Alternative 2 adopted (aggregate → result → downstream `: tool`); bodies stay goto-only; matches WS3-TRANSITION §7.2 preference | Ratification reserved (D5 §8.3); Level-S participant work remains a separate open concern |
| **R-10 Scope expansion** | Interpolators, persistence and language design could overwhelm WS-3 | D13 staged sequence with per-stage gates; WS3-C implementation gate-gated; WS3-D targeted | Phase-2 syntax and SP extensions are the main temptation surfaces — both Authority-reserved |
| **R-11 Fixture false confidence** | Parser sanity passes while runtime values stay unresolved | D10 principles 1–3: canonical pathway + real subprocess evidence; no component-only R4/R5 claims | Enforced by the D10 §6 gate checklist |
| **R-12 Preservation drift** | XM8 re-freeze deferred | D12: ledger designated, 9 rows verified drift-free, forward cost table with pinned/unpinned classification; §6 boundary rules restated | Pinned-surface edits (stage_executor, scena/ast, runtime_classes trace vocabulary) will extend ledger rows — must be recorded per stage gate |

## 2. Obligation register (new items surfaced by the design package)

| ID | Item | Disposition in this package | Authority decision needed |
|---|---|---|---|
| GOV-1 | No binding-level value-flow governance; `accumulated_outputs` binding can read internal policy state | Recorded (D1 §3); R8 pattern inherited at tool/memory boundaries; binding-level admission is a WS-3 implementation obligation | Whether binding-level admission (vs boundary-only governance) is mandated in the implementation commission |
| B-G-1 / `_policy_state` leakage | Reserved keys share the dict the `accumulated_outputs` source reads (`stage_executor.py:1743-1775` vs `:1098-1099`) | **Must be fixed regardless of any Authority decision** — exposing reserved keys through an author surface is a silent-loss class defect (EBC-1); an admission check distinguishing reserved keys is a precondition of the `stages.` root going live | None — flagged as a standing integrity obligation; surface choice is implementation detail |
| B-G-2 | `args_schema` dead carriage (captured, consumed nowhere — `context_builder.py:213-218`) | Recorded; not consumed by the binding design | Disposition: leave recorded, remove, or wire — separate determination; not blocking WS-3 |
| GAP-A7 | Predicates cannot reference runtime state from Chord (class C — new lexemes) | Out of binding-model scope; evaluator exists (`predicate_evaluator.py:125-234`), carriage is the gap (string-only, `executable_plan.py:130-146`) | Whether expressive predicates are commissioned at all; separate from WS-3 or deferred (D3 §4.4) |
| GAP-A8 | `with` blocks parsed, IR-carried, loudly refused at materialisation (`chorais/scena/ast.py:461-479`); persona-scoping intent; the "data access" claim has no code counterpart | D3 §4.3 recommends **no repurposing** (one token, two unreconciled meanings); loud refusal preserved | Confirm the no-repurposing disposition; persona scoping belongs to WS-5 |
| GAP-A10 / `query` kwarg | Composition inputs: dropped `query` kwarg (`run_chord.py:618-625`); `initial_payload` source unreachable | D4/D2: `inputs.` root lowers to `initial_payload`; the hosted-input channel (dropped `query` → hosted input) is part of WS3-A scope | Hosted-input carriage form for the `query` pathway in the implementation commission |
| SP-X2 / SP-X3 | Probe extensions proposed (D8 §3), eight-point §9 case established | Recommendations only; probe surface verified **not XM8-pinned** (D8 §4) | Authorise, defer, or reject each extension |
| WS-5 dependency | Personas must consume the one binding model | D2/D3 designed WS-5-compatible (one contract; no independent interpolation mechanism — WS3-TRANSITION §6) | None now; recorded as a WS-5 commissioning constraint |

## 3. Dependency map (commission inputs consumed)

- **C-8a** → D4 (WS3-A gate). **C-8b** → D5 (WS3-B gate). Both are mandatory WS-3 concerns per WS3-TRANSITION §7.1; the WS3-C8A-01..06 / WS3-C8B-01..10 inherited populations are subsumed by the D10 tables (extended, never weakened).
- **WS-1 ratified behaviours** preserved as-is (D1 §4.5); the only re-disposition is D4 §2.5.3 (serialisation loudness), which supersedes the AB-09 pin's silent carriage and requires Authority confirmation (D4 §6.2).
- **WS-4 join machinery** consumed, not modified: `join_evidence`, merge ordering, coordinator semantics untouched (D5 §1–§2; `parallel_coordinator.py` verified unpinned but semantically frozen by WS-4 closure).
- **Memory families** consumed, not extended (D7 §2).
- **XM8** interim controls per D12; consolidated re-freeze post-WS-3 per WS3-TRANSITION §5.

## 4. Boundary

No risk above is closed by this document; each is either mitigated by design (subject to Authority ratification) or explicitly routed to a named Authority decision. Nothing here grants implementation authority.
