# Chorais Project Roadmap

**Artefact:** `.fugue/project-roadmap.md` — first generation
**Generated:** 2026-10-15
**Mode:** Historical analysis, discovery, and project positioning
**Standing:** Analysis artefact. Not a governance action. It opens no programme, closes no programme, creates no authority, ratifies no future work, and creates no obligations.
**Evidence basis:** History Root (`.fugue/history/`), programme closure records, `docs/` design and ADR records, `fugue/` methodology repository, repository state — see Appendix A.
**Dating caveat (FM-10):** the dating-authority question remains open in governance (`BASELINE_REVIEW.md` §Methodology Questions Q8; `PROMOTION_APPLICATION_RECORD.md` §10). All dates below are as recorded in the cited artefacts.
**Amendments:** `ROADMAP_ADDENDUM_CR1_RESOLUTION.md` applied 2026-10-15 — planning divergence CR-1 (§7.2) resolved by recorded authority (AD-1, ECOS Readiness Determination authority decisions); §7.2, §7.3, §8, §11 A4, §12 U1/U2 updated.

---

# Project Vision

Chorais is intended to become:

A deterministic, governance-first cognitive operating environment supporting distributed cognition,
reusable ecosystem capabilities, human and agent participation, and auditable execution.

## 1. Purpose of this Document

This document records, at project level:

- how Chorais evolved to its current position (from evidence, not assumption);
- why the next anticipated programmes exist;
- how the anticipated future programmes relate to one another;
- where their boundaries currently lie.

Its purpose is strategic direction and shared understanding — not execution. It is generated between programmes: HITL-3 has formally closed; ECOS has not opened.

## 2. Nature of this Document

**This roadmap is intentionally mutable.**

The roadmap records the project's current strategic understanding.

- It is **not a governance authority**.
- It is **not a contract**.
- It **does not create obligations**.
- It **does not approve future work**.
- It records **current expectations only**.

Future programme execution may recommend:

- additions
- removals
- mergers
- splits
- reordering

of future programmes.

Project-roadmap reconciliation should occur during **programme-close** (see §13).

Where this document and any Fugue programme record disagree, the programme record is authoritative. Where this document and a ratified roadmap instrument (e.g. `HITL-3-to-RC-Alignment.md` as amended) disagree, the ratified instrument is authoritative and the disagreement is a surfaced contradiction (§13, §14). Programme identities, boundaries, and sequencing recorded here are *positioning*, to be confirmed or amended at each programme's readiness-determination and charter-approval stages.

## 3. Project Evolution

Chorais evolved through three broad arcs, reconstructed entirely from records:

```mermaid
graph TD
    A["Arc 1 — Foundation<br/>Branch 0: language + runtime<br/>2026-03-27 → 2026-06-02<br/>X-series + XM MVP lockdown"] -->
    B["Arc 2 — Cognition Engine<br/>CEIT implementation → CIET verification<br/>2026-07 → 2026-08-25<br/>Determinism Charter → alpha cooldown"] -->
    C["Arc 3 — Human-in-the-Loop<br/>HITL-1 → HITL-2 → HITL-3<br/>2026-08-26 → 2026-10-14<br/>hardening → governed cognition runtime<br/>Fugue governance incubated"] -->
    D["Now — Inter-tranche<br/>HITL-3 CLOSED 2026-10-14<br/>ECOS authorised as successor destination"]
```

**Arc 1 — Foundation (Branch 0, X-series, XM).** A deterministic language-and-runtime platform (Chord language, IR stack, runtime, orchestration, registries) was built ticket-by-ticket under an emergent governance discipline (DECOR, regression gates), then frozen by the XM meta-phases into a formally validated MVP with a SHA-256 lockdown manifest that still governs provenance today.

**Arc 2 — Cognition Engine (CEIT → CIET).** Cognitive infrastructure was implemented under an explicit Determinism Charter (CEIT), then verified, orchestrated, stress-tested, and performance-certified (CIET/CEIT-2.5–2.8), carried to a pre-freeze validation flight (CIET-2.9), and cooled down to alpha foundations (CIET-2.10). At CIET-2.9.25 the project deliberately reframed its endgame — the "RC Journey" — into the programme sequence (HITL → ECOS → GOV → RC) that still structures the roadmap.

**Arc 3 — Human-in-the-Loop (HITL-1 → HITL-3).** Real-world use (HITL-1) exposed runtime-fidelity issues; HITL-2 began fixing them; HITL-3 — opened 2026-09-07 as an eight-ticket hardening campaign — escalated over five weeks into the programme that made Chorais a governed, deterministic, LLM-executing cognition runtime (single grammar, lowering pipeline, execution envelope, single-persona cognition runtime, governed cluster cognition, installed-CLI reachability), and, unplanned, incubated the Fugue governance methodology (born 2026-10-06; first Fugue-governed tranche = Batch N).

HITL-3 closed 2026-10-14 as **AUTHORISED_COMPLETE_WITH_ROUTED_DEBT**, with ECOS recognised as the authorised successor destination.

## 4. Historical Phases

Periods below are evidence-derived; no period is asserted without records. Confidence per the Governance Core framework.

### Phase 1 — Branch 0: Core Language & Runtime (2026-03-27 → 2026-06-02)

- **Purpose:** build the Chord language, IR stack, runtime, orchestration, and registry architecture as a deterministic platform.
- **Key objectives:** X.1–X.5.4 (EBNF→IR audit; IR builder/validator/effective-IR; runtime execution platform); X5.5 orchestration layer; X5.6–X5.9 (AI-identity alignment, governance integration, deterministic replay); X6 registry architecture & contracts consolidation (first pre-implementation DECOR use); X7 contract integration in shadow mode; X8 authoritative enforcement (shadow→authoritative, canonicalisation, federated enforcement); X13 tool-execution sequence (T1–T7).
- **Important discoveries:** the determinism-first operating model; DECOR as a pre-implementation governance instrument; registry precedence/provenance/canonicalisation architecture (the ADR 0001–0059 substrate); regression gating ("no X.2+ ticket complete unless X.1 tests remain green" — `REGRESSION_concerns/ci-forward-concerns/ci_regression_forward_concerns.md`, created 2026-03-30).
- **Notable outcomes:** a runable language+runtime platform; an MVP frozen under XM meta-phases (XM1–XM8, all 2026-05-29): XM7 Full-System MVP Validation completed, XM8 Final MVP Readiness Verdict & Lockdown completed and **locked** — origin of the `xm8` lockdown manifest (`tests/fixtures/mvp/lockdown_manifest.json`, enforced by `tests/mvp/test_xm8_lockdown.py`; verdict: `docs/spec/chord/chord-mvp-readiness-verdict-xm8.md`). An ecosystem-expansion lane (X10, opened 2026-05-29 under the XM freezes: provider registry, persona bundles, scena library, CLI extensions, LSP server, docs site, example gallery, onboarding) and the X11 "real execution lane". A legacy post-X planning sketch anticipated Branch 1 DX, Branch 2 stdlib, Branch 3 orchestration, Branch 4 deployment, Branch 5 governance (`RELEASE-V1.0_path/remaining-post-x/remaining-post-X-branch-todo.md`).
- **Reason the project evolved beyond it:** the MVP verdict itself directed the next step — expansion beyond the frozen core ("The Chorais MVP is formally ready for the X.10 expansion tranche") and, ultimately, cognition work.
- **Evidence:** `BRANCH-0_core-runtime/**` (208 records; filename date range 2026-03-27 → 2026-06-02); `XM` logs under `BRANCH-0_core-runtime/X11-X13_misc/2026-05-29-*xm7/xm8-*`; `docs/spec/chord/chord-mvp-readiness-verdict-xm8.md`.
- **Confidence:** 85 (HIGH). Layout note: several X-series records live in `X11-X13_misc/` rather than the subfolders the INDEX claims (see §12, contradiction C2).

### Phase 2 — CEIT: Cognition Engine Implementation (consolidated 2026-07-13; lineage CEIT-1.1 → CEIT-2.4)

- **Purpose:** implement deterministic cognitive infrastructure — renderers, schema validators, provider routing, adapters, replay, envelope logic — under an explicit **Determinism Charter**.
- **Key objectives:** tranches CEIT-1.1 → CEIT-2.4; CEIT-2.1 defined the semantic invariants.
- **Important discoveries:** determinism is achievable as a charter with per-tranche verification; contracts precede implementation.
- **Notable outcomes:** tranches 1.1–1.8 and 1.10 recorded as passing their test suites and determinism verification; records consolidated 2026-07-13.
- **Reason the project evolved beyond it:** implementation needed a verification layer — CIET-2.5.0 explicitly implemented the "CEIT-1.14 Contract Compliance Test Suite".
- **Evidence:** `CIET-2.5/2026-07-13-CIET1.x-2.4-session-log.md` L3–54 (identifier expansion "Cognition Engine Implementation Tranches", outcomes).
- **Confidence:** 80 (HIGH) for identity and outcomes; underlying per-tranche detail not re-read.

### Phase 3 — CIET/CEIT 2.5–2.8: Verification, Orchestration, Stress & Performance (2026-07-13 → 2026-07-16)

- **Purpose:** prove the cognition engine deterministically, orchestrate it, and stress/performance-certify it.
- **Key objectives:** CIET-2.5 contract compliance & verification (2.5.0–2.5.14; 34 test classes, 210+ methods, 9 contracts + CEDC 1.0, 40+ fault scenarios; FVC 1.0 — 14×14/256-cell matrix, 2,000 replay cycles); CIET-2.6 Runtime Orchestration Layer (deterministic 14-node graph, 5-stage pipeline, 7 failure gates); CEIT-2.7.0 distributed substrate (envelope propagation, registry consistency, gossip sync, conflict resolution); CEIT-2.8.x mesh stress/chaos (2.8.5.4) and runtime performance certification (2.8.10, LEVEL_0→LEVEL_5); CEIT-TEST-0.1 whole-repo test audit.
- **Important discoveries:** chaos and performance behaviours are certifiable classes; a whole-repo test inventory is feasible (1,522 test files, 21,008 test cases, 11 failures at 2026-07-16).
- **Notable outcomes:** CIET-2.6 recorded 170/170 (100%); CEIT-2.8.10 recorded 46/46 (100%); CEIT-TEST-0.1 produced the first full chronological test-drift report.
- **Reason the project evolved beyond it:** component-level proof had to become system-level pre-freeze validation (CIET-2.9's own framing).
- **Evidence:** `CIET-2.5/2026-07-13-CEIT-2.5.0-session-log.md` L10–27; `CIET-2.5/2026-07-14-CEIT-2.5.14-session-log.md` L6–44; `CIET-2.6/2026-07-14-CEIT-2.6.0-session-log.md` L5–71; `docs/implementation-summary-ceit-2.7.0.md` L5–17; `docs/CEIT-2.8.10-IMPLEMENTATION-REPORT.md` L1–76; `docs/CEIT_TEST_0_1_FULL_REPORT.md` L1–12.
- **Confidence:** 80 (HIGH). Dating anomaly on CEIT-2.8.5.4 (see §12, contradiction C3).

### Phase 4 — CIET-2.9: Pre-Freeze Validation & the RC-Journey Reframe (→ 2026-08-20/21)

- **Purpose:** validate the entire runtime system end-to-end before any freeze; then deliberately reposition the endgame as a phased journey rather than a single tranche.
- **Key objectives:** 21 sub-tranches (2.9.1–2.9.21) covering persona cognition pipeline through freeze-violation detection; extension reports 2.9.22–2.9.25; 2.9.25 "Cooldown Finalisation (Core System Foundation Lock)".
- **Important discoveries:** the original "release candidate" scope (formerly slated as tranche CIET-2.9.10) was too large for one tranche; the correct posture was **cooldown, not freeze** (`RC-Journey/Reframing-rc`).
- **Notable outcomes:** CIET-2.9 recorded 22/22 items, 181/181 tests, 100% pass, "production-ready for RC Freeze" verdict (`CIET-2.9-Final-Report.md` L21, L85–99); **2.9.25 gated the RC Journey Plan phases — HITL-1.0.0, ECOS-1.0.0, GOV-1.0.0, RC-1.0.0** (`CIET-2.9.25-cooldown-finalisation.md` L13–14; `CIET-2.9.25-DEEP-DIVE-AUDIT.md` L441–488; `CIET-2.9.25-log.md` L617–622). The `Reframing-rc` note defines those tranches' original purposes — the recorded origin of today's ECOS/GOV/RC programme identities.
- **Reason the project evolved beyond it:** the reframe itself: independent tranches replace the single RC tranche; HITL validation comes first.
- **Evidence:** `CIET-2.9_cognition-engine-integration-tests/**` (55 files); `RC-Journey/Reframing-rc` (undated; contextually late August 2026 — Inferred, MEDIUM).
- **Confidence:** 85 (HIGH). Identifier origin for ECOS/GOV/RC is explicitly recorded (spot-verified).

### Phase 5 — CIET-2.10: Alpha Foundations Cooldown (2026-08-21 → 2026-08-25)

- **Purpose:** lock core engines and wrap Chorais in a single Sutarti instance; multi-instance, distributed registry, presence UI — the minimum running system.
- **Key objectives:** 2.10.0 "Alpha Foundations Cooldown" ticket map; lock canonical hashes; prepare for HITL-1.0.0.
- **Important discoveries:** the ALIGN audit practice (DECOR-to-implementation alignment across 2.10.3–2.10.7) with a formal deferral: **"Runtime Fidelity Deferred to HITL"** with zero determinism drift.
- **Notable outcomes:** reconciliation 27/27 core tests, 22 canonical hashes locked; deferral of auth/RBAC and error-recovery depth to HITL.
- **Reason the project evolved beyond it:** by design — the cooldown's purpose was to hand a stable, runnable, deterministic foundation to human-in-the-loop validation.
- **Evidence:** `CIET-2.10/CIET-2.10.0-session-log.md` L5–14; `CIET-2.10-reconciliation-suggestions.md` L11–20; `CIET-2.10.ALIGN-session-log.md` L4–18; `ciet-2.10.align-final-audit-report.md` L136–153.
- **Confidence:** 85 (HIGH).

### Phase 6 — HITL-1: Runtime Fidelity Validation (2026-08-26)

- **Purpose:** validate **runtime fidelity, real-world behaviour, and human experience** — the complement to CIET's architectural determinism.
- **Key objectives:** human-driven observational loop (fig runs the system, logs issues; a converter agent turns issues into fix prompts; an implementer fixes; HITL validates).
- **Important discoveries:** real usage exposes a class of issues architecture testing cannot (CLI behaviour, web behaviour, persona/cluster execution, auth/session, UX inconsistencies); the human-observes → agent-implements → human-validates loop was established as the HITL operating pattern.
- **Notable outcomes:** the intake record itself (`HITL-1.0-session-log.md`) and the operating pattern that HITL-2 and HITL-3 inherited.
- **Reason the project evolved beyond it:** the observed issues required an implementation programme.
- **Evidence:** `HITL/HITL-1.0-session-log.md` L1–47.
- **Confidence:** 80 (HIGH).

### Phase 7 — HITL-2: Initial Integration (2026-08-27 → ~2026-09-06)

- **Purpose:** convert HITL-1 observations into fixes; begin integration repair.
- **Key objectives:** Batch A — IR generation, query propagation & LLM invocation (a CRITICAL issue: CLI `--query` not propagating through the IR stack, blocking LLM invocation); framework of 23 issues across 7 implementation batches.
- **Important discoveries:** cross-subsystem consistency (Chord → Chorais → Sutarti → Cognition) is where fidelity bugs live; output determinism is a tiered property (JSON/YAML deterministic; text may vary; LLM output not deterministic).
- **Notable outcomes:** Batch A completed with 15 regression tests (100%); Presence SPA (SvelteKit, 12 routes) and FastAPI web server landed; the architectural clarification separating `chorais web` / `chorais-web` / Sutarti web wrapper.
- **Reason the project evolved beyond it:** further real-world use during Batch G (Web Unification) surfaced the eight critical issues that became HITL-3's intake list.
- **Evidence:** `HITL/HITL-2.0-session-log.md` L1–55; `HITL/HITL-2.0-architectural-clarification.md` L1–45; `CHANGELOG.md` "Unreleased" (HITL-2.0 entries).
- **Confidence:** 75 (HIGH for identity; MEDIUM for end date — no explicit closure record located).

### Phase 8 — HITL-3: Critical Resolution & Hardening → Governed Cognition Runtime (2026-09-07 → 2026-10-14)

- **Purpose:** opened as "identification, prioritization, and resolution of critical production issues" from an eight-item intake (HITL-3-001…008), with goals "100% determinism, zero regressions" and "Prepare for GA". It never stayed that small.
- **Key objectives (as executed, A → P):** hardening (A–E); NatosEnvelope communication format & grammar semantics (F–G); pure lowering architecture & runtime hydration (H–I); governance audit (414 invariants) & concurrency IR (J); persona grammar & remediation to 100% (K–L); grammar unification & cognition engine integration — "CERTIFIED — WITH DEFERRED ITEMS" (M); production materialisation (N — first Fugue tranche); cluster materialisation & execution (O); governed cluster capability completion (P — closed 2026-10-13, P-R15/P-R14).
- **Important discoveries:** the x8133 determinism bug class (wall-clock metadata leaking through hashing); "drift originates in specs, not code"; the governance law "governance load scales with certified-surface interaction, not work-unit size"; corpus-as-oracle evidence engineering; verbatim authority capture as the cure for the waiver-culture era; honest non-promotion (boundaries recorded, never upgraded) as the trustworthiness mechanism.
- **Notable outcomes:** a single canonical grammar (EBNF ≡ ANTLR4, guards G1–G7); a certified single-persona cognition runtime executing real LLM work (`gemma4:12b` live crossings); governed cluster cognition end-to-end with deterministic double-run equality and a 252-cell corpus; per-run trace evidence retrievable by trace-hash; installed-CLI reachability; a HITL-3 Chord Reference Corpus; provenance freeze P7 (digest `72586f2b…8c6`); **Fugue** — Governance Core v1.0 (2026-10-06) and the skills suite, born inside the programme; full suite grown to 18,929 collected (100% green reached twice, at L and M.1/M.2).
- **Reason the project evolved beyond it:** completion authority 2026-10-14 — **AUTHORISED_COMPLETE_WITH_ROUTED_DEBT** — with all routed debt destined outside HITL-3 and ECOS recognised as the successor destination.
- **Evidence (primary):** `HITL_3_PROGRAMME_COMPLETION_DETERMINATION.md` (Parts 1–9; lineage L46–69); `.fugue/history/HITL-3/**` (batches H–P, programme-state, programme-history); `.fugue/history/HITL/HITL-3.0-session-log.md`, `BATCH-F/`, `BATCH-G/`; `.fugue/history/governance/**`.
- **Confidence:** 95 (HIGH) — closed with a complete determination → authority → close record chain.

### Phase 9 — Inter-Tranche: Programme-Governance Consolidation (2026-10-13 → present)

- **Purpose:** retire HITL-3 state, canonicalise the History Root, and stand up the programme governance layer for the successor stage.
- **Key objectives:** History Root migration (671 files from `conversation_history/` to `.fugue/history/`, originals preserved at `archive/conversation_history/`); FM-29 validation of the programme governance layer against HITL-3; programme determination, completion authority, readiness rehearsal, programme close.
- **Important discoveries:** the **Legacy Programme Rule** works (a programme predating its own governance tooling can be closed honestly via recorded substitution); rehearsal before authority pays; programme close is cheap when tranche boundaries were closed properly; the programme governance layer (programme-open / programme-determine / readiness-determine / programme-close) was **distilled from HITL-3**, not the reverse.
- **Notable outcomes:** `programme-closure-record.md` — PROGRAMME CLOSED 2026-10-14, SUCCESSOR AUTHORISED: ECOS (destination); readiness rehearsal **CONDITIONALLY_READY** (confidence 65, decision support); no active programme state remains (`.fugue/state/` verified retired).
- **Reason the project is in this phase:** the recorded P-R15 post-closure sequence deliberately inserts authority stages (HITL-3 Completion Determination — exercised; **ECOS Readiness Determination — next**) before any successor opening.
- **Evidence:** `.fugue/history/HITL-3/programme-history/**`; `.fugue/history/HITL-3/programme-state/**`; `.fugue/HISTORY_MIGRATION_REPORT.md`; `.fugue/state/ecos/prior-tranche.md` (relocated 2026-11-04, ADR-GOV-CLARIFICATION-01); `.fugue/history/governance/FM-29_PROGRAMME_GOVERNANCE_LAYER.md` (PROPOSED / PENDING VALIDATION).
- **Confidence:** 90 (HIGH).

## 5. Current Project Position

**HITL-3 — Status: COMPLETE.**

| Field | Recorded value |
|---|---|
| Determination | COMPLETE WITH ROUTED DEBT |
| Completion authority | AUTHORISED_COMPLETE_WITH_ROUTED_DEBT (2026-10-14) |
| Programme close | PROGRAMME CLOSED (2026-10-14) |
| Successor | ECOS — authorised as destination (nothing more) |
| Active programme | None (inter-tranche) |

**Principal outcomes (programme level):** Chorais is a governed, deterministic, LLM-executing cognition runtime: one canonical grammar; a four-layer lowering pipeline; runtime hydration with a seven-hash determinism envelope and replay; a certified single-persona cognition runtime behind a productised transport; governed cluster cognition (consensus, governance carriage, ceilings-before-fan-out) with per-run retrievable evidence; installed-CLI deterministic reachability; a provenance-frozen, lockdown-manifested repository state.

**Governance maturity achieved:** verbatim authority capture (A1/A2/A3); ratified tranche records with reconciliation and closure; standing pauses with provenance; routing tables with zero UNKNOWN destinations; the user-run full-suite protocol; late-stage provenance freeze as the default pattern; and the Fugue methodology itself — Governance Core v1.0 plus the skills suite — validated on its first field test, with the programme governance layer (programme-open/determine/close, readiness-determine) built from HITL-3's experience and first exercised at its close.

**Foundations inherited by future work:**

- `Batch-P/SUCCESSOR_INPUTS.md` — 12 routing rows (0 UNKNOWN destinations), 1 deferred item (CLI Mode B → ECOS entry-debt register), 14 capability boundaries, standing pauses;
- `SUCCESSOR_TRANCHE_CHARTER.md` — DRAFT / NOT APPROVED, successor identity TBD BY AUTHORITY (raw material only);
- FM-29 validation workspace at `.fugue/state/fm-29-validation/` (readiness determination, gap register, blockers) — live decision support for the successor stage;
- constraints in force: ADR-RX-01 pause; post-closure cluster execution/activation/unfencing require separate recorded authority; O-R10 consensus-before-arbitration binding;
- an 18,929-test suite not green at exit (R2/R3 ratified drift with recorded owners) and the xm8 lockdown apparatus (green: 3 passed + 409 subtests).

**Sequencing now:** the next lifecycle acts are authority stages — the **ECOS Readiness Determination**, then charter approval, then tranche-open — not a roadmap action and not an action of this document.

## 6. Current Strategic Understanding

1. **The product thesis is proven in the small.** A deterministic, governance-first cognition runtime executing real LLM work is demonstrated and recorded. What remains is breadth (ecosystem), integration validation, platform governance hardening, developer adoption, and release qualification.
2. **Determinism is the load-bearing invariant.** Every era that protected it (XM lockdown, CIET verification, HITL-3's replay and provenance discipline) produced trustworthy records; every era that approximated it produced drift. Release-grade work continues to orbit the seven-hash envelope, replay equality, and the xm8 manifest.
3. **Governance is a product capability, not overhead.** The Chorais governance surface (contracts, enforcement, provenance) and the Fugue methodology are now distinct assets; GOV (programme) is about the *product's* governance posture — Fugue's own evolution is a separate stream (§14).
4. **Debt is catalogued, not silent.** "Minimal debt is catalogued debt" is the project's standing principle; the ECOS entry-debt register consumption is the successor stage's first class of work.
5. **The federated-platform shape holds.** Six peer implementation roots (`chorais/`, `chord/`, `cognition/`, `sutarti/`, `ensemble/`, `presence/`; `.fugue/fugue-config.yaml` L20–35) — future programmes work across the platform, not within one directory.
6. **Sequencing intuition:** capability first (ECOS), governance hardening once capability exists (GOV), adoption surfacing alongside/after governance (DX), and release qualification last (RC), with RC consuming every predecessor's validation suites. This ordering is *current understanding*, not authority (see §7's divergence record).

## 7. Anticipated Programme Sequence

### 7.1 The recorded lineage (as applied)

The ratified, applied roadmap instrument records:

> **HITL-3 (K → L → M → N → O → P) → ECOS (A → B → C → D → E → F → G → H → I) → HITL-4 → GOV → RC**
> — `RC-Journey/HITL-3-to-RC-Alignment.md` §8.1 (as amended by `ROADMAP_ADDENDUM_HITL-3_LINEAGE.md`, applied 2026-10-12 per `ROADMAP_ADDENDUM_APPLICATION_RECORD.md`, APPLIED AND VERIFIED).

The ECOS mega-programme is recorded as tranches ECOS-A … ECOS-I (semantics unification → lowering unification → registry unification → plugin formalisation first pass → provider expansion E–H across four domain groups → second-pass formalisation). HITL-4 is recorded as integration validation over ECOS outputs (multi-node correctness, mesh governance, provider and capability-negotiation validation). GOV hardens governance posture/enforcement/drift/compliance. RC is the freeze-and-prove phase.

**Note:** that instrument's canonical chain frames HITL-3 as "K → … → P"; the executed lineage was A–P (the determination reconciles this: the addendum framing "omits the programme's first ten executed batches" — `HITL_3_PROGRAMME_COMPLETION_DETERMINATION.md` L65). Historical lineage here means A–P.

### 7.2 The current working model

Four anticipated programmes are positioned (none opened, no charters, no state):

```mermaid
graph TD
    A["ECOS<br/>ecosystem expansion"] --> G["GOV<br/>governance integration"]
    A --> D["DX<br/>developer experience"]
    G --> R["RC<br/>release candidate"]
    D --> R
    H4["HITL-4 (recorded chain)<br/>integration validation — retained by authority (AD-1)"] -.-> G
```

**Divergence record.**

```text
Conflict Detected (planning divergence, not an evidence conflict)

Confidence Impact: n/a (positioning-level)

Source A: .fugue/history/RC-Journey/HITL-3-to-RC-Alignment.md §8.1 (recorded chain: ECOS → HITL-4 → GOV → RC)
Source B: Current working model (four programmes: ECOS → GOV → DX → RC)

Reason For Conflict: The working model adds DX-developer-experience (absent from the
recorded chain) and omits HITL-4 (present in the recorded chain). DX has historical
substrate (legacy Branch 1 plan; X10 LSP/docs-site/onboarding items; ADR-0062/0063;
the editors/ implementation root; the DX placeholder in the History Root) but no
recorded programme definition. HITL-4 has a recorded definition but no placeholder
directory in the History Root.

Resolution Status: RESOLVED by recorded authority (AD-1, ECOS Readiness
Determination authority decisions, 2026-10-15 — see
`.fugue/state/ecos-readiness/ECOS_READINESS_AUTHORITY_DECISION_RECORD.md`;
amendment applied via `ROADMAP_ADDENDUM_CR1_RESOLUTION.md` per §13).

The recorded lineage ECOS → HITL-4 → GOV → RC is retained as the currently
authoritative programme sequence. The working model ECOS → GOV → DX → RC is
accepted as a positioning hypothesis, not a programme-sequence ruling.
DX-developer-experience is recognised as a legitimate future programme
candidate; whether DX executes before RC, after GOV, inside GOV, alongside GOV,
or not at all remains future programme-discovery work. HITL-4 remains retained;
whether HITL-4 needs to be a programme at all depends on post-DX testing. No
re-homing of HITL-4 scope is required at this time.
```

### 7.3 Sequence ordering (as resolved by recorded authority, still explicitly mutable)

ECOS is fixed as next by recorded authority (successor destination). Beyond ECOS, the recorded lineage **ECOS → HITL-4 → GOV → RC** is retained as the currently authoritative programme sequence (AD-1, 2026-10-15); the four-programme working model (§7.2) stands as a positioning hypothesis, not a sequence ruling. DX-developer-experience is a recognised future programme candidate whose placement — before RC, after GOV, inside GOV, alongside GOV, or not at all — remains future programme-discovery work; HITL-4's continuation as a programme is contingent on post-DX testing. Each transition remains subject to its own readiness and charter stages.

## 8. Programme Identities

| Identifier | Name (working) | Origin of identity (evidence) | Status |
|---|---|---|---|
| `ECOS-ecosystem-expansion` | Ecosystem Expansion | `Reframing-rc` ("ECOS-1.0.0 — Ecosystem integration and advanced features"); `CIET-2.9.25-cooldown-finalisation.md` L13; `HITL-3-to-RC-Alignment.md` §4 (ECOS-A…I); placeholder `.fugue/history/ECOS-ecosystem-expansion/` (empty, .gitkeep) | Anticipated — unopened; authorised as successor *destination* only |
| `GOV-governance-integration` | Governance Integration | `Reframing-rc` ("GOV-1.0.0 — Governance and compliance"); `CIET-2.9.25` gate; `HITL-3-to-RC-Alignment.md` §6; placeholder `.fugue/history/GOV-governance-integration/` (empty) | Anticipated — unopened |
| `DX-developer-experience` | Developer Experience | Legacy Branch 1 plan (`remaining-post-X-branch-todo.md` §Branch 1); X10 DX-character items (LSP, docs site, examples, onboarding); ADR-0062/0063; placeholder `.fugue/history/DX-developer-experience/` (empty). No recorded programme-level definition exists | Anticipated — unopened; identity inferred from substrate; **recognised as a legitimate future programme candidate (AD-1, 2026-10-15)**; placement unresolved — future programme-discovery work |
| `RC-release-candidate` | Release Candidate | `Reframing-rc` ("RC-1.0.0"); `CIET-2.9.25` gate; `HITL-3-to-RC-Alignment.md` §7 (freeze-and-prove); SHA-pinning delegation (`ROADMAP_ADDENDUM_HITL-3_LINEAGE.md` §5 condition 3, §8 row 2); placeholder `.fugue/history/RC-release-candidate/` (empty). Identifier note: the temporary "RC (Batch P)" designation was retired by the addendum §6 | Anticipated — unopened |
| *(recorded, not in working list)* | HITL-4 | `HITL-3-to-RC-Alignment.md` §5; §8.1 chain | **Retained by recorded authority (AD-1, 2026-10-15)** in the authoritative lineage; whether it remains a programme at all is contingent on post-DX testing; no scope re-homing required at this time (§7.2) |

None of these identities carries programme state: no charter, no acceptance criteria, no open tranches. The empty placeholder directories are organisational scaffolding from the September 2026 record-reorganisation era; their creation date is not recorded in any located artefact (Unknown).

## 9. Programme Boundaries

Positioning only — each boundary is expected to be tested and amended by the programme's own charter stage.

### ECOS-ecosystem-expansion

**Why it exists.** HITL-3 proved the runtime in the small against one provider, one transport class, and in-process cluster consensus. The platform thesis — a plugin/expansion ecosystem over a deterministic core — is unproven. The recorded definition is explicit: "unifies the semantic core, then formalises and expands the plugin system" (`HITL-3-to-RC-Alignment.md` §4).

**Expected outcomes if successful.** One stage/action semantic model; one lowering pipeline; one registry hub with deterministic semantic resolution; a ratified plugin architecture exercised by real provider implementations across the four recorded domain groups (cognition & memory; knowledge & content; data & flow; identity & trust); second-pass re-formalisation with a frozen plugin surface; entry-debt register consumed (CLI Mode B wiring + operator-facing installed-CLI provider invocation as the recorded first candidate).

**Owns (refined working model):** ecosystem capability expansion — registries (unification + semantic resolution), blueprints/templates (published contract surfaces, cf. ADR-0064/0065/0069), integrations, memory systems, databases, providers (LLM and non-LLM), cloud integrations, ecosystem operational model, capability distribution substrate; the ECOS-A…I tranche structure as the recorded starting frame.

**Explicitly does not own:** governance completion (GOV's posture/enforcement/compliance mandate), developer tooling and adoption UX (DX), release qualification and freezing (RC), multi-node networked execution validation (recorded HITL-4 scope unless re-homed), Fugue methodology evolution.

**Inputs (inherits):** Batch-M unified grammar and IR; Batch-N runtime contracts; Batch-O cluster execution machinery; Batch-P capability state and provenance freeze; `SUCCESSOR_INPUTS.md` routing; FM-29 validation workspace; the DRAFT successor charter as raw material; suite-green work owed by R2/R3 owners (recommended as an early ECOS concern per determination §B.4).

**Outputs (later programmes inherit):** the frozen plugin surface and provider domains; capability-negotiation hooks; ratified contract-evolution deltas; the consolidated entry-debt register disposition; an ecosystem whose behaviours are validated by whatever integration-validation programme follows.

### GOV-governance-integration

**Why it exists.** Governance exists in layers today — contracts (414-invariant inventory, Batch J), provenance tagging (Batch K), enforcement at the persona exit (Batch K pattern), operating constraints in `governance/`, and a large governance-semantics ADR family — but enforcement, drift detection, and compliance are not yet systematic across all surfaces. The recorded definition: "hardens and enforces the governance model over the integrated platform" (`HITL-3-to-RC-Alignment.md` §6).

**Expected outcomes if successful.** Authoritative posture model across runtime/mesh/plugin surfaces; enforcement points active at ingress, lowering, envelope, hydration, and runtime exits; operational drift detection across grammar/IR/registry/runtime/plugin surfaces; deterministic provenance-tagged metadata propagation with INJECTED excluded at every exit; a compliance suite proving the platform meets its own declared contracts; a complete governance ADR set.

**Owns (refined working model):** governance maturation and operationalisation — ecosystem governance, lifecycle governance (scena lifecycle, cf. ADR-0058/0059), compatibility governance and deprecation governance (the ADR-0006/0014/0016/0017 substrate), security governance (ADR-0018–0022), precedence/override governance (ADR-0023–0031), federation governance (ADR-0046–0052), architecture drift governance (ADR-0057).

**Explicitly does not own:** ecosystem capability expansion; developer experience; release qualification; Fugue methodology governance (a separate stream); lifting standing pauses (authority-gated, never a tranche side-effect).

**Inputs (inherits):** the ECOS plugin surface; the Batch-J compliance matrix and drift-ledger practice; the Batch-K provenance/enforcement pattern; the deferred V-3 and grammar-gate governance-maintenance items routed from HITL-3.

**Outputs (later programmes inherit):** enforcement + drift + compliance suites executable as release gates; the governance ADR set; governance posture as a distribution property of the ecosystem.

### DX-developer-experience

**Why it exists.** The language and runtime are deterministic and governed, but the developer surface is uneven: IDE support exists as ADRs and scaffolding (ADR-0062 VSCode, ADR-0063 Zed; `editors/`), diagnostics and tooling exist piecemeal (`chord-sanity`/`chord-test-all` from Batch G; Batch-I diagnostics; ADR-0073 CLI diagnostics entrypoints), documentation is broad but audited as inconsistent (`docs/DOCUMENTATION_AUDIT_*.md`), and onboarding artefacts exist as X10 items without a unified experience. No recorded programme definition exists — this identity is inferred from substrate.

**Expected outcomes if successful.** A coherent developer experience: IDE integrations with syntax highlighting and language tooling (LSP); diagnostics and discoverability UX; documentation experience and onboarding; workflow ergonomics; adoption optimisation measurable against real users (the HITL loop repurposed for adoption).

**Owns (refined working model):** IDE integrations, syntax highlighting, language tooling, documentation experience, onboarding, workflow ergonomics, diagnostics UX, discoverability UX, adoption optimisation.

**Explicitly does not own:** ecosystem substrate (registries/plugins/providers — ECOS), governance maturation (GOV), release qualification (RC), runtime behaviour changes beyond diagnostics surfaces (language/runtime changes belong to whichever programme's charter owns them).

**Inputs (inherits):** the frozen grammar and reconcile guards (language tooling can be correct); the stabilised CLI surface; `presence/` operator-experience patterns; documentation audit findings; editor ADRs and scaffolding.

**Outputs (later programmes inherit):** a documented, onboarded, toolable developer surface — which RC's rollout plan and UAT necessarily consume; feedback telemetry for post-release governance.

### RC-release-candidate

**Why it exists.** Everything before RC produces capability, governance, and adoption; RC produces *proof of releasability*. The recorded definition is the freeze-and-prove phase (`HITL-3-to-RC-Alignment.md` §7), and HITL-3 routed artifact-set-wide SHA pinning to RC by name (addendum §5 condition 3, §8 row 2).

**Expected outcomes if successful.** Surface freeze across grammar, IR, runtime, registry, plugins, and governance; manifest-locked (SHA-pinned) artifact set; full-suite determinism proof under pinned artifacts; GOV compliance suites executed as release gates; performance envelopes established and verified; a ratified rollout plan with rollback posture and post-release governance.

**Owns (refined working model):** packaging, release qualification, compatibility validation, readiness assessment, release-candidate generation, the artifact-set-wide SHA pinning (routed debt), rollout/rollback planning.

**Explicitly does not own:** new capability, governance redesign, developer-tooling construction (it consumes them), reopening any surface that ECOS/GOV froze.

**Inputs (inherits):** GOV compliance suites; ECOS frozen plugin surface; DX documentation/onboarding; the P7 late-stage-provenance-freeze pattern (nominated by Batch P closure as the successor default); the xm8 lockdown apparatus; routed RC SHA-pinning debt.

**Outputs:** the release candidate itself; post-release governance posture; the historical record of what "1.0" meant.

## 10. Programme Handoffs

| Handoff | Consumed by successor | Key instruments |
|---|---|---|
| **HITL-3 → ECOS** | entry-debt register consumption (CLI Mode B first candidate); R2/R3 suite-green owners; FM-29 outputs; standing pauses; DRAFT charter as raw material | `Batch-P/SUCCESSOR_INPUTS.md`; `SUCCESSOR_TRANCHE_CHARTER.md` (DRAFT); `.fugue/state/fm-29-validation/`; `prior-tranche.md`; `programme-closure-record.md` §7 |
| **ECOS → GOV** (and/or → HITL-4 → GOV) | frozen plugin surface; provider domain implementations; capability-negotiation hooks; ratified contract-evolution deltas; consolidated entry-debt register disposition | ECOS-A…I closure records; second-pass plugin ADR set (recorded closure criteria, `HITL-3-to-RC-Alignment.md` §4.6) |
| **GOV → RC** | enforcement + drift + compliance suites executable as release gates; complete governance ADR set | GOV closure criteria (recorded, `HITL-3-to-RC-Alignment.md` §6) |
| **DX → RC** (cross-cutting) | documentation, onboarding, tooling, diagnostics — release-readiness inputs; UAT channel | DX outputs (not yet defined — positioning) |
| **Debt register flow (continuous)** | every deferred item carries a terminal destination and owner at first deferral — the Batch-P pattern that ended deferral churn | `SUCCESSOR_INPUTS.md` §2–§6; determination §A.3 |

Every handoff above is *expected*, not authorised. The actual handoff artefacts are produced by each programme's own closure, and consumed through `fugue-tranche-open` / programme-open mechanics.

## 11. Strategic Assumptions

Recorded because the roadmap depends on them; each is amendable by evidence.

1. **ECOS opens next.** Basis: completion authority §10 and closure record §7 (successor destination, multiply attested). Not an opening authorisation.
2. **The recorded ECOS-A…I tranche structure is a valid starting frame.** Basis: `HITL-3-to-RC-Alignment.md` §4 (ratified, applied). It may be amended at ECOS charter stage — the alignment plan's own drift-rooting rule permits ratified amendment.
3. **Plugin protocols will evolve during implementation and that is expected.** Basis: §4 standing note ("protocols and interfaces **will evolve** as providers are implemented"; two-pass formalisation at ECOS-D and ECOS-I).
4. **HITL-4 is retained; no re-homing of its scope is required at this time.** Basis: AD-1 resolution of the §7.2 divergence (2026-10-15) — the recorded lineage is the authoritative sequence; whether HITL-4 remains a programme at all is contingent on post-DX testing.
5. **Suite-green is an early successor concern.** Basis: determination §B.4 — 18,929 collected tests, not green at exit, R2/R3 ratified with owners; the taxonomy-back-to-zero ritual (K→L pattern) should be available early.
6. **GOV enforcement generalises the Batch-K persona-exit pattern.** Basis: recorded GOV definition; the K provenance/enforcement model survived to completion (determination Part 3).
7. **RC owns artifact-set-wide SHA pinning.** Basis: addendum §5/§8 (explicit delegation); P7 established the one-loud-freeze pattern RC should scale.
8. **Fugue governs future programmes.** Basis: the programme governance layer's provenance (closure record §10); programme-open/determine/close + readiness-determine now exist as skills and were first exercised on HITL-3.
9. **The four-programme working model is a hypothesis.** The sequence, membership, and boundaries are current understanding; amendments, mergers, splits, removals, and reordering are expected outcomes of execution.

## 12. Known Uncertainties

| # | Uncertainty | Class | Basis |
|---|---|---|---|
| U1 | Whether HITL-4 is retained as a programme, and where its recorded validation scope lands otherwise — **RESOLVED by AD-1 (2026-10-15): retained; programme-status contingent on post-DX testing; no re-homing required at this time** | Resolved | §7.2 divergence record; `ECOS_READINESS_AUTHORITY_DECISION_RECORD.md` AD-1 |
| U2 | DX's position and definition — no recorded programme-level definition exists — **PARTIALLY RESOLVED by AD-1 (2026-10-15): recognised as a legitimate future programme candidate; placement deferred to future programme-discovery work; definition still absent** | Partially resolved | §8 identity table; legacy substrate only; AD-1 authority decision |
| U3 | What ECOS/GOV/DX/RC expansions mean for CEIT/CIET-era identifiers, if any naming conventions carry forward | Unknown | identifier families evolved ad hoc (CEIT vs CIET split undocumented) |
| U4 | CEIT vs CIET expansion and the reason for the identifier shift | Unknown | `HITL-3/Batch-M/m0-drafts/A-cognition-inventory.md` L91 records the divergence and marks exact expansions undocumented |
| U5 | Dating authority (FM-10) remains open — all dates carry this caveat | Known gap | `BASELINE_REVIEW.md` §Methodology Questions Q8; `PROMOTION_APPLICATION_RECORD.md` §10 |
| U6 | Post-Batch-M grammar-gate re-closure declaration never cited (roadmap completion condition 2 UNSATISFIED-BY-EVIDENCE) | Known gap | Addendum §5 condition 2; determination Part 6 claims section; routed to governance maintenance |
| U7 | Identity of the xm8 lockdown manifest owning authority never recorded | Known gap | Addendum §10 determinations table ("UNKNOWN — recorded as the owning authority") |
| U8 | Whether Batch X12 executed under BRANCH-0 | Unknown | no X12 log located (BRANCH-0 reconstruction) |
| U9 | CEIT-2.8.5.4 report timestamp (2026-03-27) vs sibling CEIT records (2026-07-1x) | Contradiction, unresolved | `docs/CEIT-2.8.5.4-IMPLEMENTATION-REPORT.md` L5; reported as-is |
| U10 | Record coverage June 2026 (Branch-0 datestamps end 2026-06-02; CEIT records begin 2026-07-13) | Unknown | no located records explain the gap |
| U11 | Placeholder branch directories (SUTARTI, PERSONA, VERIFICATION, COMPILER, B3, ECOS, GOV, DX, RC) post-date their substantive records, which live in `BRANCH-0_core-runtime/X11-X13_misc/` (sutarti 2026-05-31→06-02; persona, compiler, B3 M1–M5 2026-05-31) | Known, unresolved placement | sub-series records located in X11-X13_misc; placeholder dirs contain only `.gitkeep` |
| U12 | Stale navigation in `INDEX.md` (claims X6/X10/XM subfolders that do not exist on disk) | Contradiction, dissolved by this analysis | records verified in `X11-X13_misc/`; mirrors the A–G UNKNOWN pattern (determination Part 5 §2) |
| U13 | x499 stochastic replay flake observed ≥5 times, never diagnosed | Known gap | determination Part 2 dead-ends; material to RC determinism proofs |
| U14 | Multi-node networked distributed execution unproven (Sutarti implementation roots exist; proven "cluster" is in-process consensus) | Known boundary | determination Part 6 boundary 6 |
| U15 | ECOS readiness status is CONDITIONALLY_READY (65) rehearsal output, not a determination | Known | `.fugue/state/fm-29-validation/readiness-determination.md`; closure record §5 |

## 13. Roadmap Reconciliation Model

**Governance rules of this artefact:**

> This roadmap is intentionally mutable.
>
> The roadmap records the project's current strategic understanding.
>
> It is not a governance authority.
>
> It is not a contract.
>
> It does not create obligations.
>
> It does not approve future work.
>
> It records current expectations only.
>
> Future programme execution may recommend:
>
> - additions
> - removals
> - mergers
> - splits
> - reordering
>
> of future programmes.
>
> Project-roadmap reconciliation should occur during programme-close.

**Reconciliation mechanics (learned from HITL-3's roadmap history):**

1. **Amend by ratified addendum, never silently.** The alignment plan's drift-rooting rule — "amended by ratified addendum — milestones are extended, never silently bypassed" (`HITL-3-to-RC-Alignment.md` §9.2) — is the pattern this roadmap adopts.
2. **Manifest-and-verify application.** Roadmap edits are queued as an edit manifest, applied under authority, and verified by post-application re-read of every locator (`ROADMAP_ADDENDUM_HITL-3_LINEAGE.md` §7; `ROADMAP_ADDENDUM_APPLICATION_RECORD.md`).
3. **Corrections in new records.** Where the roadmap diverges from executed reality, the divergence is recorded (as §7.2 does); historical records are never rewritten.
4. **Reconciliation owner and timing.** Programme-close performs a roadmap-reconciliation pass — comparing the programme's recorded outputs against this document's positioning — as part of its close evidence. Roadmap updates outside programme-close occur only through the addendum mechanism of (1)–(3).
5. **Contradictions are first-class.** Any conflict between this roadmap and programme records is surfaced in the contradiction format (§7.2), never silently resolved.

## 14. Fugue Evolution Findings

Observations and recommendations only. **No skills were modified, no governance proposals were created, and no FM records were created by this exercise.**

### Finding 1 — `fugue-initialise` should generate `.fugue/project-roadmap.md` for new projects

**Recommendation:** evaluate extending `fugue-initialise` to emit a first-generation project roadmap (mutable, non-authoritative, per §2/§13 rules).

**Evidence basis:** the roadmap artefact proved load-bearing in HITL-3 — the alignment plan served as the drift-rooting reference for every subsequent design and ADR (`HITL-3-to-RC-Alignment.md` §1 items 3–4), and the absence of a maintained project-level roadmap is precisely what required the 2026-10-12 lineage-correction addendum and its separate application record. A project that starts with a roadmap positions itself; a project that reconstructs one archaeologically (as this document does) pays for the reconstruction at every governance pass. Chorais could not have had this artefact at initialise because `fugue-initialise` v1.1 predates the concept — the same Legacy-Programme logic the close applied.

### Finding 2 — `fugue-initialise` should attempt legacy programme discovery into `.fugue/history/pre-fugue/` (fallback `LEGACY/`)

**Recommendation:** evaluate extending `fugue-initialise` discovery to (a) mine git history, ADRs, project documentation, and release records for pre-Fugue work; (b) record identified historical phases under `.fugue/history/pre-fugue/`; (c) fall back to `.fugue/history/pre-fugue/LEGACY/` where reliable decomposition cannot be determined.

**Evidence basis (three independent incidents):**
- **The A–G UNKNOWN.** Fugue startup (2026-10-06) recorded "Batches A–G: UNKNOWN — no tranche directories found" while the records existed in `conversation_history/HITL/` all along; the unknown propagated into the gap analysis and the roadmap lineage (determination Part 3 §"What appears ceremonial", Part 5 §2; Part 8 lesson 6). Legacy discovery at initialise would have dissolved it at birth.
- **The stale INDEX.** `INDEX.md` navigation claims subfolders that do not exist on disk (§12 U12) — the same class of structural unreliability that legacy curation would eliminate.
- **This reconstruction itself.** Phases 1–7 (Branch 0, CEIT, CIET, HITL-1/2) were reconstructed from git-era-adjacent artefacts (docs, session logs, file datestamps) using exactly the evidence classes the recommendation names. Confidence was achievable (§4), and where it was not (U4, U8–U11), explicit Unknowns were recorded — demonstrating the LEGACY fallback's purpose.

**Chorais-specific caveat:** Chorais's pre-Fugue corpus was already migrated into `.fugue/history/` at programme close (671 files; `HISTORY_MIGRATION_REPORT.md`), so applying the recommendation here would be a re-classification decision, not a discovery gap. The recommendation targets *new* Fugue projects with unstructured pre-Fugue history.

### Finding 3 — `programme-close` should include mandatory project-roadmap reconciliation

**Recommendation:** evaluate adding a roadmap-reconciliation stage to `programme-close` (compare recorded programme outputs against the project roadmap; queue an edit manifest; route unresolved divergences as records).

**Evidence basis:**
- Roadmap supersessions were corrected only late: Batches N and O executed under names/scopes different from every prior roadmap, formally corrected by the 2026-10-12 addendum (determination Part 2 "Notable pivots" item 4). A close-time reconciliation would have surfaced each divergence at the tranche boundary where it occurred.
- Completion condition 2 "forces the citation at Batch P closure" — and no record ever cited it, because the forcing mechanism had no owner (determination Part 8, Programme Determine section; Part 9 §A.8). A mandatory close-time roadmap pass gives the forcing ritual an owner.
- The manifest-and-verify application pattern (§13 item 2) already exists and is reusable; programme-close is the natural authority point for it (the user-suggested reconciliation timing).
- The close record itself demonstrates the value of stage-sequenced evidence consumption (closure record §10 item 2: "Rehearsal before authority pays"); roadmap reconciliation slots into that pattern.

### Finding 4 — roadmap artefacts should carry the evidence disciplines by default

**Observation:** this roadmap's usefulness derived directly from governance-core habits — citation discipline, confidence scoring, contradiction records, and the Known/Inferred/Unknown triad applied to *planning* artefacts (not just determinations). If Findings 1–3 are adopted, the generated roadmap should inherit those disciplines from `fugue-governance` rather than reinvent them.

## Appendix A — Evidence and Method

**Corpus read for this document:**

| Layer | Artefacts |
|---|---|
| Programme closure records | `.fugue/history/HITL-3/programme-history/**` (determination, completion authority, readiness determination, closure record); root determination copy |
| Programme state | `.fugue/history/HITL-3/programme-state/**`; `.fugue/state/ecos/prior-tranche.md`; `.fugue/state/ecos/tranche-map.md` (both relocated 2026-11-04, ADR-GOV-CLARIFICATION-01); `.fugue/state/fm-29-validation/` |
| Governance records | `.fugue/history/governance/**` (baseline review, FM-29 layer, P pre-opening decisions, V-2 resolution, promotion application) |
| Roadmap instruments | `.fugue/history/RC-Journey/**` (alignment plan, addendum, application record, `Reframing-rc`, HITL-3-to-RC alignment) |
| Pre-HITL-3 lineage | `.fugue/history/CIET-2.5/`, `CIET-2.6/`, `CIET-2.9_cognition-engine-integration-tests/`, `CIET-2.10/`; `BRANCH-0_core-runtime/**` (structural survey + representative records); `RELEASE-V1.0_path/`; `REGRESSION_concerns/`; `general-misc/`; `baseline ticket log` |
| HITL era | `.fugue/history/HITL/**` (HITL-1.0, HITL-2.0 logs + clarification; HITL-3.0 origin; BATCH-F/G) |
| Design & architecture | `docs/adr/` (index + ADR-0057–0071, ADR-0090–0093 surface); `docs/` CEIT/CIET implementation reports; `docs/spec/chord/chord-mvp-readiness-verdict-xm8.md`; `docs/FILE_ORGANIZATION_2026-09-22.md` |
| Methodology | `fugue/methodology-readme.md` (v2.4, frozen); `fugue/README.md` |
| Repository state | `.fugue/fugue-config.yaml`; `.fugue/repository-map.md`; `CHANGELOG.md`; history-root directory survey; placeholder-directory verification |

**Method:** evidence-first reconstruction per the Governance Core (facts over inferences over assumptions; unknowns recorded; contradiction format for conflicts; confidence scoring per major conclusion). Two read-only sub-analyses (CIET/CEIT lineage; BRANCH-0 X-series and placeholder branches) contributed citations; the most load-bearing citations were spot-verified directly (CIET-2.9.25 phase gates; XM8 verdict artefact; placeholder emptiness; alignment chain; addendum application status; authority/closure records). No historical artefact was modified; no governance state was created; the only write performed by this exercise is this document.

**Overall confidence:** 90 (HIGH) for §3–§5 (explicit, multi-source, closed-record evidence); 55–70 (MEDIUM) for §7–§10 by nature — positioning of unopened programmes rests on recorded definitions plus current working assumptions, with divergences surfaced rather than resolved (§7.2, §11, §12).

---

*End of project roadmap (first generation). This document performs no authority act; the ECOS Readiness Determination, ECOS charter approval, and any tranche-open remain separate recorded-authority stages.*
