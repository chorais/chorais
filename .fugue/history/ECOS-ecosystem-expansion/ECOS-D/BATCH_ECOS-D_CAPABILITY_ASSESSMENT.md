# BATCH_ECOS-D_CAPABILITY_ASSESSMENT — CONDUCTED (2026-10-22)

```text
Tranche:     ECOS-D — Plugin Formalisation & Architecture — 1st Pass (DECOR-ECOS.4, ACTIVE)
Branch:      ECOS (programme: ECOS-ecosystem-expansion)
Date:        2026-10-22
Generated:   fugue-reconcile Phase 7 (capability-assessment determination)
Conducted:   2026-10-22 (§6) — under AD-ECOS-D-CLOSURE-REVIEW-01 ("The capability
             assessment shall proceed"; "No capability promotion is authorised in advance")
Status:      CONDUCTED — §1–§5 preserved verbatim as the Phase-7 recommendation provenance;
             the six authority-required determinations are recorded in §6 only
Authority:   figurativelycthulhu (Tech Lead) — conduct authorised by AD-ECOS-D-CLOSURE-REVIEW-01;
             capability promotion remains a separate authority act, not performed here
Basis:       ECOS-D/reconciliation-report.md §Capability Assessment Determination;
             §6 conduct is evidence-based on recorded artefacts (no new test runs)
```

---

## 1. Why This Recommendation Exists

`fugue-reconcile` Phase 7 makes capability assessment **mandatory** when tranche
objectives involve operational capability, runtime behaviour, production
readiness, distributed execution, or capability creation rather than artefact
creation. ECOS-D met the trigger through **ECOS-D:5** (§A1 execution): the
tranche realised **runtime behaviour** — a shared delegated-provider substrate
(`chorais/runtime/delegated_provider.py`), a handler-layer CLI Mode B transport
boundary (`chorais/cli/provider_transport.py`), and operator-facing
installed-CLI provider invocation wired through `run_cognition_delegation`
under AD-ECOS-D-5-CS-01 — validated real-wired (10-test provider-path suite;
zero provider-path mocks; `ECOS-D-5-provider-transport-real-wired.{log,xml}`)
and **accepted by authority** (2026-10-22, `session-log.md` §7).

Reconciliation draws **no capability conclusions and infers no capability
outcomes** (Phase 7 prohibition). This document records only the areas,
objectives, and unresolved questions a future capability assessment would need
to evaluate.

## 2. Capability Areas Requiring Evaluation

| # | Area | Evidence pointer (as recorded, not concluded) | Questions the assessment would answer |
|---|---|---|---|
| A-1 | **CLI Mode B transport & operator-facing installed-provider invocation** | `ECOS-D-5-…WIRING.md` §5 (P-1/P-2 architecture), §12.1 (artefacts), §12.4 (real-wired evidence); `ECOS-D-5-provider-transport-real-wired.{log,xml}` | Does the realised handler→bridge→backend path hold the operator-facing production posture claimed for it? Are the loud resolution gates (`--provider`/`--model`/registry availability) complete for operational use beyond the tested gate set? |
| A-2 | **Delegated-provider substrate semantics** | `ECOS-D-5-…WIRING.md` §12.1 (verbatim mechanism extraction; CR-08 parameterised via `require_governance_carriage` — host path pins True, CLI passes False; X.9 gate remains the single provider execution authority) | Is the parameterised CR-08 posture (ungoverned-default executes under explicit operator `--provider` authorisation) the intended operational semantic for future provider-expansion consumers (ECOS-E…H)? Do the routing-drift / replay-echo gates hold under non-CLI hosts? |
| A-3 | **Plugin discovery / registration substrate** | `ECOS-D-1-…FORMALISATION.md` §4.7, §7 (real-wired: entry-point discovery from a genuinely installed distribution; hub integration; protocol guards); `ECOS-D-1-4-real-wired-plugin-substrate-testrun.{log,xml}` | What is the installed plugin-category population beyond this workspace (U-C1-2 ecosystem scope — recorded UNKNOWN)? Does the discovery/registration surface behave as the contract model (§5) predicts under real multi-distribution installs? |
| A-4 | **Deterministic-path preservation** | `ECOS-D-5-…WIRING.md` §12.4 (byte-identity verification: unset-`--provider` branch passes exactly the prior core kwargs; P3/P4/S7 suites green; regression chain 118P/2S) | Confirmation area: verify the deterministic path remains byte-identical under representative operator workloads (verification evidence is recorded; the assessment confirms it holds in the assessed posture). |
| A-5 | **Plugin-injected registry intake & fallback posture** | `ECOS-D-4-…CENSUS.md` §4.3–§4.4, §7 (fallback-only population; `list_entries` structural emptiness; dropped fallback provenance — FB-2/FB-4, real-wired) | How do fallback-only plugin categories behave in a populated ecosystem? Which ECOS-D:4 §5 P-4 intake posture ((a) require `get_entry`-capable registries vs (b) first-class fallback with carried provenance) does the ratified architecture adopt? |
| A-6 | **Capability-advertisement estate** | `ECOS-D-3-…CENSUS.md` §4.1–§4.6 (two production consumers; zero production producers; four-shape divergence; enforcement semantics real) | What is the production population of `ProviderCapabilityEnvelope` and the live provider-path admissibility wiring site (CA-2's two recorded UNKNOWNs)? Can the advertisement model support capability-aware plugin contracts as formalised (§5)? |
| A-7 | **Provenance-boundary posture** | `ECOS-D-7-…ARCHITECTURE.md` §4.3, §5 P-1–P-4, §7 (real-wired characterisation: injected values survive assembly/cluster/scena exits, stripped at persona exits) | What is the operational effect of the un-unified exit policy on future plugin-injected compositions, and does the P-4 unification (specified, deferred by authority) close the characterised asymmetry without golden-corpus regression? |

## 3. Strategic Objectives Requiring Assessment

| Objective | Recorded posture to assess | Pointer |
|---|---|---|
| **O4** — one ratified plugin architecture (first pass): manifest, lifecycle, discovery, capability advertisement, permissioning, versioning, provider interface taxonomy | The formalisation estate is recorded and ASSESSED (not ratified): plugin contract (:1), dependency semantics (:2), capability advertisement (:3), intake/fallback (:4), provenance boundary (:7). ADR promotion remains an authority act (interview Q11) | `programme-completion-model.md` §2 row O4; `DECOR.md` §Programme Alignment; unit records §5 (all ASSESSED) |
| **O7** — entry debt consumed; §A1 dispositioned and executed | §A1 dispositioned at opening (D-R3) and executed as ECOS-D:5 under AD-ECOS-D-5-CS-01; **accepted** by authority 2026-10-22 | `programme-completion-model.md` §2 row O7; `session-log.md` §5 (D-R3), §7 (acceptance); `ECOS-D-5-…WIRING.md` §12 |

## 4. Unresolved Capability Questions (carried into the assessment)

1. U-C1-2 **ecosystem scope** — installed plugin-category population outside this workspace (recorded UNKNOWN; `ECOS-D-1-…FORMALISATION.md` §4.7, §8).
2. CA-2's two recorded UNKNOWNs — `ProviderCapabilityEnvelope` population; provider-path admissibility wiring site (`ECOS-D-3-…CENSUS.md` §4.4, §8).
3. ECOS-D:4 §5 P-4 intake decision — (a) close the fallback for plugins vs (b) first-class fallback with carried provenance/metadata (`ECOS-D-4-…CENSUS.md` §5 P-4).
4. P-4 unification timing — authority decision recorded 2026-10-22 (`session-log.md` §7); regression bar recorded at `ECOS-D-7-…ARCHITECTURE.md` §5 P-4.
5. Plugin dependency-declaration format — none exists today (DE-2/DE-3; `ECOS-D-2-…SEMANTICS.md` §5 P-4, §6); what the ratified ADR adopts is open.
6. Plugin lifecycle/loading/categorisation/trust infrastructure — authorised implementation classes (AD-ECOS-D-EXECUTION-AUTHORITY-PACK-01 §Foundational Substrate Authority) not yet exercised beyond discovery/registration/intake validation; production posture open.

## 5. Boundaries of This Recommendation

- **No capability conclusions.** No truth-scale promotion (Planned / Implemented / Demonstrated / Operational / Production-Proven) is recorded or implied here; that determination belongs to the capability-assessment activity and recorded authority.
- **Not a closure artefact.** This recommendation is reconciliation evidence; closure/ratification remain separate tech-lead authority decisions.
- **Successor-relevant findings route** through `reconciliation-report.md` §Routing Table; observational findings create no scope (Phase 3B).

---

*§1–§5 generated 2026-10-22 by fugue-reconcile Phase 7 for ECOS-D (DECOR-ECOS.4) — recommendation provenance, preserved verbatim. §6 conducted 2026-10-22 under AD-ECOS-D-CLOSURE-REVIEW-01.*

---

## 6. Conducted Assessment (2026-10-22)

Conducted under **AD-ECOS-D-CLOSURE-REVIEW-01** (figurativelycthulhu, Tech Lead,
2026-10-22) — verbatim: "The capability assessment shall proceed. The assessment
shall determine: capability creation, capability maturity, capability boundaries,
truth-scale posture, demonstrated evidence, unresolved capability questions. No
capability promotion is authorised in advance." Filed:
`.fugue/history/governance/AD-ECOS-D-CLOSURE-REVIEW-01_ECOS-D_CLOSURE_REVIEW_DIRECTION_DISPOSITION.md`;
receipt: `session-log.md` §9.

### 6.1 Basis & Method

- **Evidence-based on recorded artefacts; no new test runs were executed and none were required.** All seven units are terminal COMPLETE with validation evidence present under `tests/results/ECOS/ECOS-D/` (13 evidence pairs; reconciliation readiness PASS — `reconciliation-report.md` §1, §6.1), and the disposition directs no additional implementation work ("No additional implementation work is currently directed" — AD §Tranche Posture). Executing new suites now would be validation work, not assessment.
- **Evaluation frame:** capability areas A-1…A-7 (§2), strategic objectives O4/O7 (§3), and the unresolved questions (§4) — the Phase-7 recommendation, consumed as this assessment's scope.
- **Claim discipline:** DP-7 applies to every determination below (D-R6); no unknown is closed and no claim is promoted beyond recorded evidence (AC7; `DECOR.md` §Exit Expectations).
- **Performed by** the Fugue Executor under the disposition; capability promotion, ratification, and unit acceptance remain separate authority acts (AD §Unit Acceptance Posture; §6.7).

### 6.2 Capability Creation

| Capability | Created? | Determination & evidence |
|---|---|---|
| Delegated-provider plugin-execution substrate (A-1/A-2) | **YES — one new executable capability class** | Realised as three coordinated pieces under AD-ECOS-D-5-CS-01 (`ECOS-D-5-…WIRING.md` §12.1): the shared delegated-provider execution mechanism `chorais/runtime/delegated_provider.py`; the handler-layer CLI Mode B transport boundary `chorais/cli/provider_transport.py`; and operator-facing installed-CLI provider invocation wired through `run_cognition_delegation` (delegation_request integration). Governance semantic: CR-08 parameterised via `require_governance_carriage` — host path True-pinned; CLI passes False under explicit operator `--provider` authorisation; the X.9 gate remains the single provider execution authority (:5 §12.1). Validated real-wired (§6.5) and **accepted by authority** 2026-10-22 (`session-log.md` §7). |
| Plugin contract / registration surfaces (:1) | No — existing mechanisms formalised | "formalisation does **not** create a new first-class registry system" (:1 §9); model ASSESSED (:1 footer) |
| Dependency-expression semantics (:2) | No — existing grammar/AST/IR channels formalised | AC7 posture — channels recorded distinctly, no collapse (:2 §9); ASSESSED (:2 footer) |
| Capability advertisement (:3) | No — census of existing consumers/producers | "no new capability mechanism created" (:3 §9); ASSESSED (:3 footer) |
| Registry intake & fallback (:4) | No — existing composition surface formalised | "no new intake mechanism created" (:4 §9); ASSESSED (:4 footer) |
| XM8 S7 stale-pin handling (:6) | No — maintenance capability (amendment) | WU-3E §4.8 option (a); handling only, no refreeze (:6 footer) |
| Provenance-boundary architecture (:7) | No — existing machinery formalised | "no new system created; existing machinery (tag layer, strip helper, exit builders) formalised" (:7 §9); ASSESSED (:7 footer) |

**Determination: capability creation = exactly one new executable capability class** —
the delegated-provider substrate. AC4 held across the other six units: no new
first-class system was created outside :5's authorised substrate scope.

### 6.3 Capability Maturity & Truth-Scale Posture

| Capability area | Recorded maturity | Bound on the claim |
|---|---|---|
| Delegated-provider substrate (A-1/A-2) | **Implemented; demonstrated real-wired** | 10-test provider-path suite with zero provider-path mocks, exercising real hub → real registered production `MockProviderAdapter` → real `invoke_provider` X.9 pipeline (:5 §12.4; `ECOS-D-5-provider-transport-real-wired.{log,xml}`). **Truth-scale ceiling: Demonstrated** — not Operational, not Production-Proven: no production operator usage is evidenced, and external real-provider execution (DP-7-bounded to remote Ollama `gemma4:12b`) is **not exercised** — the validated provider path used the production `MockProviderAdapter` (:5 §12.3/§12.4). |
| Plugin discovery / registration (A-3) | **Implemented; demonstrated at workspace scope** | Real-wired 4P — first execution of the registration surface against a genuinely installed distribution (:1 §7); installed population in this workspace ZERO; ecosystem population UNKNOWN (U-C1-2, :1 §4.7/§8) |
| Deterministic-path preservation (A-4) | **Verified for the tested gate set** | Byte-identity verified — the unset-`--provider` branch passes exactly the prior core kwargs (:5 §12.4); P3/P4/S7 suites green; regression chain 118P/2S. Confirmation under representative operator workloads remains an §2 A-4 assessment question — no claim beyond the tested set. |
| Registry intake & fallback (A-5) | **Formalised; characterised real-wired** | Workspace-scope census complete; the §5 P-4 intake decision (a)/(b) is named for the plugin-architecture ADR and remains open (:4 §5, §8) |
| Capability advertisement (A-6) | **Census complete; model ASSESSED** | Consumer/producer/shape enumeration complete (9P); CA-2's two recorded UNKNOWNs (`ProviderCapabilityEnvelope` population; provider-path admissibility wiring site) bound the model's evidenced coverage (:3 §4.4, §8) |
| Provenance boundary (A-7) | **Characterised real-wired** | Injected values survive assembly/cluster/scena exits and are stripped at persona exits (27P incl. K.5 25P — :7 §7); the P-4 unification is specified and **deferred by authority** (:7 §5 P-4/§8; AD §P-4) — the asymmetry remains live and bounded |
| Formalisation estate (O4) | **ASSESSED — not ratified** | All five models ASSESSED (unit footers); ADR promotion remains an authority act (interview Q11, `session-log.md` §5); consuming them as ratified architecture before the ADR would exceed the recorded posture (`reconciliation-report.md` §11 risk 7) |

**Truth-scale posture (AC7, honest boundaries):** the created substrate capability sits
at **Demonstrated**; no capability claim is promoted between Planned / Implemented /
Demonstrated / Operational / Production-Proven beyond recorded evidence; the
formalisation estate sits at **ASSESSED** (a ratification posture, distinct from the
runtime truth scale). "No capability promotion is authorised in advance" (AD verbatim):
this table determines current recorded maturity; it performs no promotion.

### 6.4 Capability Boundaries

1. **DP-7 claim boundary** (D-R6) — every determination bounded by recorded evidence; no unknown closed unilaterally.
2. **Provider-feature / cloud exclusion** (D-R2, D-R4; AD-ECOS-D-5-CS-01 §Boundaries) — AWS / RabbitMQ / Qdrant / RAG / PDF / cloud-provider functionality remains outside the created capability; the substrate is transport + invocation infrastructure, not provider features.
3. **1st-Pass boundary** — ECOS-I owns the 2nd Pass (charter §13; `reconciliation-report.md` §11 risk 7).
4. **Workspace census scope** — :1/:4 censuses observe this workspace only; the ecosystem population is UNKNOWN (U-C1-2).
5. **CA-2 UNKNOWN bounds** — the advertisement model's coverage is bounded by its two recorded unknowns (:3 §4.4).
6. **XM8 +1 drift** — lockdown census 78F = 77 Expected-Freeze-Event + 1 (`persona_executor.py` P7, the authorised :5 consequence; :5 §12.5); RECORDED by authority, programme-close freeze event (AD §XM8) — no local refreeze.
7. **P-4 unification** — specified, deferred by authority (timing open: late ECOS-D / ECOS-I / successor ADR; AD §P-4); the provenance-boundary asymmetry (:7 §7) remains live until it executes.

### 6.5 Demonstrated Evidence (the 13 pairs, mapped)

Thirteen evidence pairs under `tests/results/ECOS/ECOS-D/` (directory listing,
2026-10-22), each `{log,xml}`:

| Pair | Unit | Capability area demonstrated |
|---|---|---|
| `ECOS-D-1-4-real-wired-plugin-substrate-testrun` | :1/:4 (shared) | A-3 discovery/registration (real-wired 4P — first genuinely-installed-distribution execution, :1 §7) + A-5 intake/fallback (:4 §7) |
| `ECOS-D-2-dependency-semantics-validation` | :2 | Dependency-expression semantics (82P — :2 §7); the dependency channel of the advertisement conversation |
| `ECOS-D-3-capability-advertisement-validation` | :3 | A-6 consumer/producer/shape enumeration (9P — :3 §7) |
| `ECOS-D-5-deterministic-path-baseline` | :5 | A-4 deterministic-path baseline (:5 §12.4) |
| `ECOS-D-5-provider-transport-real-wired` | :5 | A-1/A-2 real-wired provider path (10P, zero provider-path mocks — :5 §12.4) |
| `ECOS-D-5-regression-chain` | :5 | A-4 regression chain (118P/2S — :5 §12.4) |
| `ECOS-D-5-unitsuite-after` | :5 | Unit suite after :5 (9585P/1S/0F — :5 §12.4) |
| `ECOS-D-6-s7-before` | :6 | S7 before-state (1F/24P — :6 §4) |
| `ECOS-D-6-s7-after` | :6 | S7 after-state (25P/0F — :6 §4) |
| `ECOS-D-6-xm8-after` | :6 | XM8 after-state (:6 §4) |
| `ECOS-D-6-xm8-s7-after` | :6 | Combined after-state (77F/28P — :6 §4) |
| `ECOS-D-7-provenance-boundary-characterisation` | :7 | A-7 exit-boundary characterisation (27P incl. K.5 25P — :7 §7) |
| `ECOS-D-unitsuite-after` | tranche | Tranche-level unit-suite posture (`session-log.md` §6/§8) |

### 6.6 Unresolved Capability Questions

Carried from §4; each remains open and routed — none is closed by this assessment:

1. **U-C1-2 ecosystem scope** — workspace answered (executed-in-tests-only / installed ZERO, :1 §4.7); ecosystem UNKNOWN. **Closure-review input** (AD §U-C1-2): adopt / defer / route / reject.
2. **CA-2's two recorded UNKNOWNs** — `ProviderCapabilityEnvelope` population; provider-path admissibility wiring site (:3 §4.4, §8) → plugin-architecture ADR bounds.
3. **ECOS-D:4 §5 P-4 intake decision** — (a) require `get_entry`-capable registries vs (b) first-class fallback with carried provenance (:4 §5) → ADR.
4. **P-4 unification timing** — DEFERRED by authority (AD §P-4); design + regression bar recorded (:7 §5 P-4).
5. **Plugin dependency-declaration format** — none exists today (DE-2/DE-3, :2 §5 P-4/§6); what the ratified ADR adopts is open.
6. **Plugin lifecycle / loading / categorisation / trust infrastructure** — authorised implementation classes (AD-ECOS-D-EXECUTION-AUTHORITY-PACK-01 §Foundational Substrate Authority) not yet exercised beyond discovery/registration/intake validation; production posture open.

### 6.7 Determination

- **No material new finding.** Every determination above organises facts already recorded in the tranche's authoritative records (cited per claim); the assessment discovers no unrecorded behaviour, no unrecorded risk, and no capability claim requiring promotion or withdrawal.
- **No closure-blocking finding.** The approved-sequence step-5 condition — "Initiate: fugue-tranche-closure for ECOS-D if no new closure-blocking findings emerge" (AD §Closure Authority) — is **met**.
- **No capability promotion performed** (AD verbatim: "No capability promotion is authorised in advance"). §6.3 records current maturity; promotion remains an authority act.
- **Assessment confidence** is bounded by the recorded evidence base: all seven units COMPLETE, 13 evidence pairs present, reconciliation Confidence 100 HIGH (`reconciliation-report.md` §14).

*Conducted 2026-10-22 by the Fugue Executor under AD-ECOS-D-CLOSURE-REVIEW-01. Unit acceptance, U-C dispositions, P-4 posture, charter determination, ratification, and any capability promotion remain separate authority acts (closure-review package: `ECOS-D-CLOSURE-REVIEW-PACKAGE.md`).*