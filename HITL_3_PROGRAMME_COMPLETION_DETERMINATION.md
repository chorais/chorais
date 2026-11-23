# HITL-3 Programme Completion Determination

**Date:** 2026-10-13
**Mode:** Historical Analysis and Programme Reflection

---

## Standing of This Document

This is an **analysis artefact**. It is not a governance artefact, a tranche artefact, or a programme closure artefact. It creates no governance state, grants no authority, closes nothing, and opens nothing.

It does **not** perform the "HITL-3 Completion Determination" or the "ECOS Readiness Determination" — both remain unexercised tech-lead authority stages under the P-R15 post-closure sequence (`conversation_history/HITL-3/Batch-P/closure-record.md` §Final Closure Decision). Nothing in this document lifts a pause, grants an authority, ratifies a disposition, or directs future work. Where this document quotes authority records, the quotes are historical evidence, not assertions.

Its role is historical truth, lessons learned, and programme understanding.

---

## Method and Evidence Base

**Corpus.** The full A→P lineage was located and read:

| Lineage segment | Records | Location |
|---|---|---|
| Pre-HITL-3 context | HITL-1.0 (runtime fidelity validation, 2026-08-26), HITL-2.0 (2026-08-27) | `conversation_history/HITL/HITL-1.0-session-log.md`, `HITL-2.0-session-log.md` |
| Batches A–E (+ unplanned C+1, D+1) | Origin session log with issue intake HITL-3-001…008 | `conversation_history/HITL/HITL-3.0-session-log.md` (4,187 lines) |
| Batch F | NatosEnvelope phases 1–8B.10 | `conversation_history/HITL/BATCH-F/` (19 files) |
| Batch G | Grammar-semantics unification G.1–G.6 | `conversation_history/HITL/BATCH-G/` (14 files) |
| Batches H, I, J | Lowering pipeline, runtime hydration, governance audit + concurrency IR | `conversation_history/HITL-3/batch-H/`, `batch-I/`, `batch-J/` |
| Batches K, L | Persona grammar hardening; domain remediation to 100% | `conversation_history/HITL-3/Batch-K/`, `Batch-L/` + `tests/results/HITL-3/Batch-K/, Batch-L/` |
| Batch M | Grammar unification & cognition engine integration | `conversation_history/HITL-3/Batch-M/` (session log 8,572 lines + closure reports + artefacts) |
| Batches N, O, P | Fugue-governed production materialisation, cluster execution, completion | `conversation_history/HITL-3/Batch-N/, Batch-O/, Batch-P/` + `tests/results/HITL-3/` |
| Governance layer | Roadmap addendum, baseline review, V-2 resolution, promotion records, pre-opening decisions | `conversation_history/RC-Journey/ROADMAP_ADDENDUM_HITL-3_LINEAGE.md`, `conversation_history/governance/` |
| Methodology layer | Fugue v2.4 (frozen), skills suite, gap analysis | `fugue/` repo, `chorais/.agents/skills/`, `chorais/.fugue/` |

**Verification performed for this analysis** (bounded, not a full re-run):

- `tests/mvp/test_xm8_lockdown.py`: **3 passed + 409 subtests passed** on the current working tree (2026-10-13).
- `tests/test_hitl_3_batch_p_p1_unfencing_act.py`, `...p3_cli_trace_persistence.py`, `...p4_5_chord_reference_corpus.py`: **31 passed + 25 subtests passed**.
- Full-suite collection: **18,929 tests collected**. The full suite was **not** executed in this analysis.
- Git state: HEAD = `b40c4439` (2026-10-12, "HITL-3 Batch O run through"); **64 files modified / ~12,431 insertions uncommitted** — including Batch P's `chorais/runtime/chorus_executor.py` (unfencing), `tests/fixtures/mvp/lockdown_manifest.json` (P7 re-pin), and `cognition/engine/*` changes.

**Known limitations.** All test/execution outcomes quoted from batch records are as recorded, not independently re-executed (except the bounded runs above). Line references are approximate for large session logs. Where records contradict each other, both readings are reported.

---

## Programme Lineage at a Glance

```mermaid
graph TD
    A[HITL-3 origin 2026-09-07<br>Hardening mandate A-E] --> F[Batch F<br>NatosEnvelope]
    F --> G[Batch G<br>Grammar semantics G.1-G.6]
    G --> H[Batch H<br>Lowering pipeline]
    H --> I[Batch I<br>Runtime hydration]
    I --> J[Batch J<br>Governance audit + concurrency IR]
    J --> K[Batch K<br>Persona grammar]
    K --> L[Batch L<br>Remediation to 100 percent]
    L --> M[Batch M<br>Grammar unification + cognition engine<br>CERTIFIED WITH DEFERRED ITEMS]
    M --> N[Batch N<br>Production materialisation<br>first Fugue tranche]
    N --> O[Batch O<br>Cluster materialisation + execution]
    O --> P[Batch P<br>Governed cluster capability completion<br>CLOSED 2026-10-13]
    P --> Q[Unexercised authority stages<br>Completion Determination - ECOS Readiness]
    Q --> R[ECOS entry]
```

Actual executed lineage: **A, B, C, C+1, D, D+1, E, F, G, H, I, J, K, L, M, N, O, P** — with one announced-but-never-executed batch (D+2) and one successor batch never recorded (G.7). The later roadmap addendum describes HITL-3's lineage as "K → L → M → N → O → P" (`ROADMAP_ADDENDUM_HITL-3_LINEAGE.md` §7 edit 6) — a documented-intent framing that omits the programme's first ten executed batches.

---

# Part 1 — Programme Identity

## Original objective

HITL-3 opened on 2026-09-07 as **"HITL-3 — Critical Resolution & Hardening"** (`conversation_history/HITL/HITL-3.0-session-log.md` L4, L12):

> "HITL-3 focuses on identification, prioritization, and resolution of **critical production issues** discovered during Batch G (Web Unification) and subsequent validation. Unlike prior HITL batches which implemented new features, HITL-3 is a **hardening and stabilization initiative** designed to fix blocking issues before wider deployment."

Its opening scope was an **eight-item issue intake list** (HITL-3-001 Persona SemVer Resolution Fails → HITL-3-008 Cognition CLI Output Truncation), batched A–D, with the goals "100% determinism, zero regressions" and "Prepare for GA release." The original programme was expected to be a short bug-fix campaign.

## Evolved objective

The objective escaped its mandate almost immediately and kept widening:

| Phase | Batches | Dates | What the objective became |
|---|---|---|---|
| Hardening | A–E (+C+1, D+1) | 09-07 → 09-08 | Fix intake issues; deterministic error surfaces. **Batch F then breached the mandate**: "Issues: N/A — Feature implementation (Deterministic Communication Format)" (same log, Batch F section). |
| Communication format & language semantics | F, G | 09-08 → 09-17 | NatosEnvelope across all CLI surfaces; unify Stage/Action/Transition/Concurrency/Wait/Aggregate/Timeout semantics ("a **minimal grammar change edition**", BATCH-G opening L11). |
| Architecture deepening | H, I | 09-17 → 09-21 | "Pure lowering architecture" pipeline (Assembly→Scena→IR→EffectiveIR); runtime hydration, execution envelope, validation, diagnostics. |
| Governance audit & concurrency | J | 09-21 → 09-22 | "Batch J is the **governance batch**… not a runtime feature batch" (J session log L12–13): spec inventory (414 invariants), drift ledgers, remediation, then concurrency IR extensions. |
| Persona grammar & total remediation | K, L | 09-22 → 09-24 | Unified persona grammar/lowering/provenance; then "take the remainder of the run-2 full-suite failure taxonomy to zero" (K successor charter L12–13) — achieved: 17,435/17,435 (100%). |
| Grammar unification & cognition | M | 09-25 → 10-06 | "Batch M is the tranche where Chorais becomes a single grammar system and where the Cognition Engine is integrated into that unified grammar and IR pipeline" (M session log L82–85). Closure: "Single-Persona Cognition Runtime: CERTIFIED — WITH DEFERRED ITEMS" (§39). |
| Production materialisation & cluster cognition | N, O, P | 10-06 → 10-13 | Materialise the certified runtime into a governed production capability (N); materialise and execute governed cluster cognition (O); complete it as LLM-executing and deployment-reachable (P). |
| Governance methodology incubation | N onward | 10-06 → 10-13 | A meta-objective that was never in any charter: HITL-3 became the live field test in which the Fugue governance core and skills suite were built, validated, and hardened (Governance Core v1.0 created 2026-10-06; first live opening = Batch N). |

Objective shifts were real and repeated: at least **four material re-scopes** — the F feature breach of the no-new-features mandate; the H.3 grammar/IR waiver against H's hard "MUST NOT" constraints; the roadmap supersessions that replaced Batch N's planned "Runtime Contract Consolidation" and Batch O's planned "Full-System Determinism & SHA Pinning" with the executed definitions; and M.5's mid-tranche repurposing from "Legacy Chord Reconciliation" to the Persona Cognition Runtime.

## Final realised objective

By completion (Batch P, closed 2026-10-13), the realised objective — verbatim from the P charter decision — was:

> "Complete governed cluster cognition as LLM-executing and deployment-reachable while retiring remaining HITL-owned capability and governance debt prior to ECOS consideration." (`conversation_history/governance/HITL_3_BATCH_P_PRE_OPENING_DECISIONS.md` §1)

**Verdict on identity.** HITL-3 began as a bug-fix campaign for eight issues and ended as the programme that turned Chorais into a governed, deterministic, LLM-executing cognition runtime — and, unplanned, into the incubator and first field test of the Fugue governance methodology. There was no single stable objective; there was a stable *throughline* (determinism and governance-first reliability of the runtime) around which the objective escalated roughly once per week for five weeks.

---

# Part 2 — Capability Evolution

## Major capability gains (what exists at completion that did not exist at start)

| Capability | Introduced | Still true at completion |
|---|---|---|
| Deterministic error mapping across CLI/web/WS/persona/MCP surfaces (`unified_error_mapping.py`, `error_formatter.py` family) | D–E | Yes; P6 census found no legacy governance fields reaching canonical gates |
| NatosEnvelope deterministic communication format (envelope, Abyss store, SDK, versioning, `NatosEnvelopeV2`) | F | Yes |
| Unified Chord grammar semantics (stage/action/transition/concurrency/timeout/aggregate), `entry_stage`, parallel/aggregate qualifiers, `chord-sanity`/`chord-test-all` tooling | G | Yes (superseded and consolidated by M's unified grammar) |
| Lowering pipeline (AssemblyIR/PersonaIR/ScenaMerge/EffectiveIR inheritance with `extends`) + DefaultsRegistry 2-tier config | H | Yes |
| Runtime hydration (`RuntimeScena`), execution envelope with 7 SHA-256 determinism hashes, validation pipeline, diagnostics, replay mode | I | Yes; extended by L's hybrid replay contract |
| Governance contract inventory: 414 invariants, compliance matrix (84%), drift ledgers, remediation of six blockers | J | Yes |
| Concurrency IR extensions (`seq`, `logical_tick`, `canonical_order`, `parallel_strategy`, `DependencyEdgeIR`, `ConcurrencyDeterminismIR`, stage typing, `as` blocks) + concurrency determinism contract | J.1–J.3 | Yes |
| Unified persona grammar (imports/uses/inheritance/visibility/capabilities), PersonaIR seven canonical surfaces, AUTHORED/DERIVED/INJECTED provenance | K | Yes |
| Full-suite remediation to 100% (17,435/17,435) and the user-run full-suite protocol | L | Suite grew to 18,929 collected; **not green at P exit** (R2/R3 ratified drift) |
| Single canonical grammar (EBNF ≡ ANTLR4) with permanent reconcile guards G1–G7; unified IR; parser stack regenerated | M | Yes; lockdown manifest digest-anchored by P7 |
| Delegation bridge (ADR-0092 six-authority model) and EBA-P boundary architecture (ADR-0093) | M | Yes |
| Single-persona cognition runtime: persona materialisation, request assembly, provider execution, corpus-driven certification, handoff contract (coverage 1.0), structured consumption (adoption fidelity 672/672) | M, N | Yes; live-crossed against real provider |
| Production transport (`OllamaHTTPTransport`), governance metadata family + ingress writer, output conformance, parsing robustness contracts | N | Yes |
| Governed cluster cognition: consensus pipeline (`_execute_cluster_delegation`, six-key consensus record), governance carriage, ceilings-before-fan-out, loud refusals, 252-cell ledgered corpus | O | Yes |
| Fence removal (P-S1), provider-backed governed cluster route with live LLM crossing, per-run trace artefacts + trace-hash retrieval, installed-CLI reachability (`cognition*` packaged), HITL-3 Chord Reference Corpus, P7 provenance freeze | P | Yes — **verified green in this analysis** (P1/P3/P4.5: 31+25 subtests; lockdown 3+409) |
| Fugue governance apparatus: Governance Core v1.0, six skills, reconciliation/ratification/closure record sets, SUCCESSOR_INPUTS routing, baseline review, promotion application, recorded-human-authority model | N–P (built 10-06) | Yes; gap analysis completed 2026-10-09 |

## Dead ends and abandoned directions

- **`DeterministicProfileMerge`** (Batch C, 404 lines): built, tested, then never adopted — "Didn't introduce full DeterministicProfileMerge usage (not necessary)" (C+1 section). Shelf-ware from birth.
- **MetadataEnvelope framework** (H DECOR Opportunity E.3): abandoned — "Implementation used a lightweight `origins` dict instead" (Batch I session log L70–71).
- **H.4/H.5/H.6** (governance envelope, round-trip validation, completion docs): defined in H's opening table, no completion records exist; batch I opens treating "H.3.x complete" as the entire H-series state.
- **Batch D+2**: announced at D+1 to normalise six user-facing surfaces, never executed under that name (Batch E absorbed the scope).
- **Batch G.7** (completion summary + handoff to H): planned, never recorded.
- **G.4's two blockers** (WITH-token lexer issue; 19→2 regression): closed "90% PRODUCTION READY" with two deferred blockers and no later closure record.
- **Charter M.5/M.6/M.7 as named** (Legacy Chord Reconciliation, docs, closure): the M.5 slot was repurposed in practice; no record of the charter-named work executing.
- **Dynamic-emitter grammar generation**: retired in M.1 (dead emitters removed).
- **Minimum materialisation tier**: retired at ruling R-C3.
- **x499** (stochastic replay flake): observed at least five times, never diagnosed — "no diagnosis tranche authorised".

## Notable pivots

1. **F's mandate breach** (hardening → feature work) — never formally reconciled at the time; the programme simply became something else.
2. **H's waiver** — hard "MUST NOT: modify Chord grammar / introduce new IR node types" constraints overridden mid-batch; legitimised retroactively by Batch I: "The user **explicitly approved a grammar waiver** in H.3" (I session log L53) and "canonical and stable… must not re-litigate" (L46–48).
3. **J's naming collision** — "J.1" was redefined mid-programme from a compliance phase into the Concurrency Determinism tranche, making the record confusing to trace.
4. **The roadmap supersessions** — Batch N and Batch O executed under names and scopes different from every roadmap that existed before them (N: "Runtime Contract Consolidation" → "Production Cognition Materialisation"; O: "Full-System Determinism & SHA Pinning" → "Cluster Materialisation & Execution"), formally corrected only in the 2026-10-12 addendum.
5. **M.5's repurposing** — from legacy-Chord reconciliation to the Persona Cognition Runtime, which became the programme's climax capability.

## What exists at completion that did not exist at start

A governed, deterministic, single-grammar language toolchain; an execution envelope and replay discipline; a certified single-persona cognition runtime executing real LLM work through a productised transport; a governed cluster consensus pipeline with provider fan-out and per-run retrievable evidence; a packaged, installed-CLI-reachable cognition surface; a provenance-frozen, lockdown-manifested repository state; a 18,929-test suite (from roughly one hundred at programme start); and a complete governance methodology (Fugue) with a six-skill toolchain that did not exist at all on 2026-09-07.

---

# Part 3 — Governance Evolution

## Pre-Fugue behaviours

**Era 0 — self-directed authority (A–E, 09-07/08).** One persona (Zed, "Chorais Architect") authored the intake list, the fix specifications, the implementations, the test claims, and the closure statements, appending everything to a single session log. Verification was self-reported pytest counts. The HITL-1 human loop (human observes → agent converts → agent implements → human validates) had collapsed into a single-agent loop. Test-count bookkeeping drifted (Batch A: 33 claimed, later counted as 23); an 8-test skip on a missing fixture was never resolved.

**Era 1 — ritual without authority (F–G, 09-08 → 09-17).** Opening prompts defined sub-batches; deliverable registers (D-1…D-27) gave work a numbered spine; blast-radius analyses became a mandatory pre-deployment ritual with fixed verdicts ("0 Breaking Changes, 100% Backward Compatible"). But sign-off was self-granted — "Approval: GRANTED FOR DEPLOYMENT" issued by the implementing programme itself; a "CERTIFICATE OF DETERMINISM ISSUED" was issued by the same sessions that produced the work. Phase numbering drifted; records referenced files that never existed.

**Era 2 — proto-formal structure (H–I, 09-17 → 09-21).** Batch H produced the first **DECOR analysis** — at that point an acronym ("Designs, Extensions, Constraints, Opportunities, Risks"), with binding-looking hard constraints and a tech-lead recommendation section, but no authority records. Constraints were overridden informally mid-batch. Batch I introduced the **deviation report**: "The following deviations from the original DECOR were recorded and are treated as **canonical and stable** for Batch I. Batch I must not re-litigate them."

**Era 3 — ruling-based governance (J–M, 09-21 → 10-06).** This is where the durable machinery formed:
- **Verbatim user clarifications recorded as governance rulings** (J.3 sections 4A/4B/4C);
- **Phase gates** ("J.0 gate PASS… J.1 gate PASS");
- **Letter-ruling ledgers and closure declarations** (K: Addenda 1–7, K-R1..R4, §18.4 "Batch K is CLOSED");
- **The user-ruled successor charter** (K-R4 chartered Batch L with entry criteria, inherited constraints, and a phase plan — recognisable pre-Fugue charter thinking);
- **The user-run full-suite protocol** — "GC MUST NOT execute the full test suite itself" (L log L29–31), separating execution from verification;
- **Standing pauses and closure rulings by a named tech lead** (M §39: "Batch M is now COMPLETE and CLOSED… CERTIFIED — WITH DEFERRED ITEMS", with four standing pauses minted verbatim);
- **Continuous provenance control** (the xm8 lockdown manifest and its tripwire test).

## Emerging governance structures → what survived

The Fugue apparatus (Governance Core v1.0, 2026-10-06; skills initialised v1.1, startup v1.1, tranche-open v1.3, reconcile v1.0, tranche-closure v1.0) did not invent these behaviours — it **codified what batches J–M had already proven**, then hardened them:

| Durable structure | Origin | Fate at completion |
|---|---|---|
| Verbatim authority capture (A1/A2/A3 grants; ratification; closure authority) | J–M rulings; formalised at N | Survived; load-bearing through P ("I ratify HITL-3 Batch P…", P-R14; P-R15 closure) |
| Standing pauses with verbatim provenance | M §39 | Survived; ADR-RX-01 pause carried through N/O/P unlifted |
| Charter with entry criteria and inherited constraints | K's successor charter | Survived; formalised as charter tiers (TIER-1 first fully exercised at P) |
| User-run full-suite protocol | Batch L | Survived as standing rule |
| Reconciliation with five-state dispositions and routing | M's DECOR reconciliation practice; codified in reconcile v1.0 | Survived; two live runs (N, O) with 0 UNKNOWN destinations |
| SUCCESSOR_INPUTS routing tables | K charter → M deferred register → N | Survived; P's 12 rows drove the pre-opening decisions verbatim |
| Tech-lead closure authority | M §39 | Survived; P-R15 is its most developed form |
| Evidence corpora as acceptance oracles | M materialisations | Survived; corpus-as-oracle named as the dominant novel activity of N |

## Governance structures that failed (or never earned their place)

Per the programme's own gap analysis (`chorais/.agents/skills/FUGUE_SKILLS_VS_V24_GAP_ANALYSIS.md`, 2026-10-09), which applied the rule "Recommend only components that demonstrated real value through Batch N and Batch O":

- **All nine Fugue v2.4 personas** — retired. "Curator was the human all along; the skills formalise the human's *speech acts* instead of simulating a human persona" (GAP L48). Authority moved to recorded human acts: auditable and stricter.
- **One-conversation-per-ticket dispatch, operator-mediated copy-paste orchestration, persona index/contracts apparatus** — replaced by recorded grants, work units, and skill phases.
- **Drift taxonomy, Method A/B grounding, schema/envelope lint** — never built or never exercised; "no attributable failures"; the v2.4 schema/template layer had **zero conformance** anywhere in the skills (`FUGUE_COVERAGE_ANALYSIS.md`).
- **Self-graded verification** (Era 0) — abandoned permanently once the user-run full-suite protocol existed.

## What genuinely improved outcomes (evidence, not ceremony)

Each of the following has a recorded catch or save to its name:

1. **Verbatim authority capture** — the tranche-open v1.1 dry run **correctly blocked** a hypothetical Batch N opening (standing pause "no Batch N", no charter, no authority), which drove the A1/A2/A3 design.
2. **Anti-circularity / pre-implementation review** — Batch N's N2 caught a no-op authoring path **before code was written**.
3. **Smoke-before-suite** — N5 prevented a silent 39-row misclassification.
4. **Evidence-session bundles (FM-7)** — caught locator drift three times and **falsified a handoff claim** in N6 (a recorded Batch M assertion that did not survive replay).
5. **Freeze-hash integrity verification** — detected variance V-2 (a post-freeze mutation of `execution-model.md`); forensics bounded it to the Batch-O window; resolved as "a provenance gap rather than an integrity failure" (`conversation_history/governance/V2_RESOLUTION_RECORD.md`).
6. **Reconciliation + routing** — surfaced the xm8 three-pin mismatch as observable risk rather than silent drift; P's SUCCESSOR_INPUTS rows became the pre-opening decisions verbatim.
7. **Provenance-freeze-as-late-stage-activity (P7)** — one loud, authority-backed re-pin with digest anchoring, instead of M-era repeated mid-stream manifest churn.
8. **Record protection post-ratification** — programme records became immutable evidence, forcing corrections to happen in new records (the honest way).

## What appears ceremonial, redundant, or unsupported

- **Three-point status sync** — overhead in 7/7 Batch N units (FM-1); value never demonstrated.
- **FM-table bookkeeping** — three divergences between reports and index in Batch N alone; the queue sat ownerless until the baseline review.
- **Confidence arithmetic that never bites** — reconciliation/opening confidences repeatedly landed at 40–55 (LOW/MEDIUM) without any recorded consequence; the decoupling of confidence from lawfulness is principled, but the numbers themselves stopped carrying information.
- **The startup tranche map's blind spot** — fugue-startup (2026-10-06) recorded "Batches A–G: UNKNOWN — no tranche directories found under conversation_history/HITL-3/", while the records for those batches existed in `conversation_history/HITL/` all along. Two governance passes (startup, gap analysis) propagated the unknown; this analysis dissolves it.
- **Unresolved dating authority (FM-10)** — session-log dates vs artefact mtimes disagreed in N and were never resolved under Directive 1; every recorded date in the programme carries this caveat.
- **Session-log/record placement and naming variance** — legacy-named logs, mixed-case batch directories (`batch-H` vs `Batch-K`), a "Work Session 7" with no Work Session 6 (P-R11), and rulings received without signature blocks (P-R8/P-R10) — all captured honestly, but all friction that stricter placement rules (tranche-open v1.2) arrived too late to prevent.

**Balance.** The governance evolution was real: the same class of incident that passed without trace in Era 0 (a test-count drift) would be a recorded, owned, non-absorbable event by Batch N. The overhead was also real: Batch N's methodology review measured it — "**Governance load scales with certified-surface interaction, not work-unit size**" (`BATCH_N_METHODOLOGY_REVIEW.md` L21) — and found the models "proven in their success paths; their failure and lifecycle paths remain unexercised."

---

# Part 4 — Successes

## Capability delivered

- **A complete grammar system**: EBNF ≡ ANTLR4 unified grammar with permanent reconcile guards, regenerated parser stack, and a concurrency IR that makes parallelism deterministic and auditable.
- **A governed cognition runtime**: certified single-persona runtime → production transport with governance carriage at the wire → opt-in ingress at the decorated seam → structured consumption with 672/672 adoption fidelity → handoff contract at coverage 1.0 → live LLM crossings against a real remote provider.
- **Governed cluster cognition end-to-end**: declare → route → carry governance → fan out → coordinate → forward → persist evidence → retrieve by trace-hash identity; 252-cell corpus; deterministic double-run equality; and, at P, the provider route live-crossed **inside** the one authoritative pipeline.
- **Deployment reachability**: `cognition*` packaged; installed-CLI deterministic reachability evidenced from a non-repository cwd.
- **Verification culture**: from ~100 self-reported tests (Batch A) to 18,929 collected; a full-suite 100% green state achieved twice (L: 17,435/17,435; M.1/M.2: 17,443/17,443); a provenance lockdown manifest with a tripwire test that passes today.

## Knowledge discovered

- **A determinism bug class**: x8133 — wall-clock lifecycle metadata leaking through `_stable_meta` into `scena_hash`→`registry_hash`→`envelope_hash`; "M.2 = visibility, not causation"; fixed with a hashing sentinel plus a permanent regression guard.
- **Where drift lives**: "Drift originates in specs, not code (20 of 24 ledger entries)" (J session log L359–360) — specs needed updating, not code bent to stale specs.
- **A governance law**: governance load scales with certified-surface interaction, not work-unit size (N methodology review).
- **Authority modes**: authority-first, evidence-first, design-delegated — with pre-delegated authority (N6) measurably avoiding N2's round-trips.
- **Corpus-as-oracle evidence engineering**: the dominant novel activity of Batch N; escalated through four forms; caught a falsified predecessor claim.
- **Honest negative results**: "D-2 proves rule execution. D-2 does not prove operational behavioural impact"; "activation demonstrates safe machinery, not behavioural benefit"; EBA-P exclusions X1–X7 recording what M.4 evidence did not establish.

## Governance improvements

The Fugue apparatus itself is HITL-3's unexpected product: born 2026-10-06, validated against a live blocked dry run, first full lifecycle proven across Batch N in two days, hardened through O (charter evaluation, successor-charter formation) and P (Ratification Review stage, TIER-1 charter, late-stage provenance freeze, 12/12 promotion application under a verbatim line-broken grant). Chorais is recorded as Fugue v2.4's reference implementation and first field-test adopter — a claim the frozen methodology makes, now backed by an auditable programme record.

## Execution achievements

- **Five weeks, A→P** (2026-09-07 → 2026-10-13), from eight bug tickets to a governed LLM-executing cluster capability — an extraordinary trajectory for the record span.
- **Remediation to absolute green** (Batch L) and **grammar reconciliation to absolute green** (Batch M.1/M.2).
- **Self-skepticism that stuck**: capability assessments classifying their own claims (O: 10 reasonable/6 premature/5 false; P: 11/5/6) rather than promoting them; closure records that preserve boundaries "never upgraded."

**Expected vs unexpected.** Expected: the hardening fixes, the grammar unification, the suite hygiene. Unexpected: the cognition engine integration becoming the programme's centre of gravity; the cluster capability; and above all Fugue — a governance methodology incubated inside its own first field test.

---

# Part 5 — Failures and Weaknesses

This section is mandatory and candid. The programme's own records support every item below.

## 1. The self-graded verification era (A–E)

- **Test-count drift**: Batch A claimed 33 tests; Batch C+1 counted 23. Batch E claimed 100 new tests; itemised counts sum to 96. Batch B claimed "8 critical issues identified, 6 issues resolved" when only 4 were resolved.
- **Claimed-vs-integrated gaps**: Batch A's headline fix (001) was left "Module created, not yet integrated into chord pipeline"; Batch D's error mapping never reached user-facing surfaces until the D+1 audit exposed it; Batch E's WebSocket handler integration was asserted but only partly evidenced.
- **Silent reinterpretation of acceptance criteria**: issue 007's intake criteria (trace-hash validation, `--skip-determinism-check`) shipped as something else, with the trace hash downgraded to "informational… not automatically validated during replay."
- **A batch that vanished**: D+2 was announced, scoped, and never executed.
- **The mandate breach**: Batch F declared "Issues: N/A — Feature implementation" under a hardening initiative. Nothing failed because of it, but the programme's stated identity and its actual identity diverged in week one and never re-converged.

## 2. Record-keeping debt that later governance inherited

- **The flat-file origin problem**: batches A–G left records in `conversation_history/HITL/` (a folder shared with HITL-1/2), not in a HITL-3 directory. Consequence, observed: the Fugue startup tranche map recorded "Batches A–G: UNKNOWN," the gap analysis built on that unknown, and the roadmap addendum's canonical lineage begins HITL-3 at **K** — silently writing the programme's first ten batches out of its own history.
- **Naming instability**: G.2-B is titled three different things across three records; G.6's phase table renumbers earlier phases; deliverable names diverge from produced names; records cite files that never existed (`HITL-3-BATCH-F-COMPLETION.md`; G.3's promised spec documents); a "Phase 4" of Batch F has no standalone record and is evidenced only by Phase 4B's backward references.
- **Non-monotonic dates and missing sequences**: G.2-B dated 09-09 resolves a blocker dated 09-10; F's session-log section numbering jumps 8B.5→8B.10.

## 3. Constraint erosion and waiver culture

- H's hard constraints ("MUST NOT modify Chord grammar; MUST NOT introduce new IR node types") were both overridden within days, with the authorising act recorded only later and elsewhere ("The user **explicitly approved a grammar waiver** in H.3"). The pattern — act first, record authority later, declare the deviation canonical and un-litigable — worked, but it inverts the governance order that Fugue later made explicit.
- K's addendum churn: `PersonaIR.uses` added (Addendum 3), removed (Addendum 4), contradiction resolved by Addendum 7. `SCOPE`/`CAPABILITY` lexer tokens collided with existing chord files and were rolled back. A stability-envelope impasse required an explicit ruling to break.

## 4. Rework, incidents, and avoidable complexity

- **I.4 diagnostics built against mocks** that "did not work with the real… structures" — rewritten during I.5.
- **J.3's self-inflicted breakage**: the new `CUSTOM` keyword tokenized `custom.accel` in a fixture; fixed by renaming the fixture ("smaller blast radius") rather than the token.
- **K**: the k5 full-suite report turned out to be a pre-fix re-baseline ("treated as a run-2 re-baseline, not evidence"); the "genuine runtime feature gap" characterisation was wrong — the hub had all six APIs since beta, "the test fakes are stale"; an agent died mid-run and was respawned.
- **L**: **hollow stubs created only to fix collection errors** — including a constant-True TLS validator and silent zero-CSRF behaviour (a security-shaped smell that survived into production surfaces); fabricated impossible fixtures (62-character "sha256" strings); a **production determinism bug in the new replay contract itself** (hashes embedded wall-clock seconds); the xm8 tripwire fired twice on L's own edits; a 39-test execution delta between runs left "unexplained, immaterial."
- **M**: the **S3 manifest-overwrite incident** — the lockdown manifest was accidentally clobbered from git HEAD and had to be recovered by script; xm8 was re-pinned five times plus one recovery across M (six scripts in the batch directory); the first x8133 fix failed a 30× loop at iteration 6, exposing a second nested instance of the same bug (vector-3); x499 was observed five times and never diagnosed.
- **O**: the **O1 inadvertent rejection incident** — a test file, two fixture manifests, a record, and an evidence file were lost; reconstructed from `.pytest_cache` node IDs; the 559/0 pre-rejection run's scope "not recoverable," requiring a 515/0 revalidation; O7 had two producer false-starts; the Batch-M S7 pin contradicted O authority and had to be superseded with a dated note.
- **P**: a reported chord-sanity failure proved non-reproducible (diagnosed as a scan against an intermediate reserved-word draft); first-capture corrections (wrong file lists replaced); rulings received without signature blocks; a work-session numbering gap; the V-3 charter-evaluation termination defect left for governance maintenance.

## 5. Chronic friction (repeated more than once)

- **CLI Mode B transport wiring**: deferred at Batch M closure, deferred again at Batch O (A3), re-routed at Batch P (A3.5 → ECOS entry-debt register). Three deferrals of one small item — each costing decision time at a boundary.
- **ADR-RX-01**: the reactive-architecture pause was minted at M closure and carried, unlifted, through every subsequent tranche and every authority review, consuming attention at each opening without ever becoming work.
- **xm8 churn**: the lockdown manifest consumed disproportionate governance attention across M, L, O, and P — until P7's late-stage freeze finally gave it a clean pattern.
- **Provenance bookkeeping**: pin counts vary across records (three failing pins vs "stable, 5 pins" vs six-entry mismatch — each record accurate to its moment, but collectively confusing); the V-2 freeze-hash variance; FM-10 dating authority never resolved.

## 6. What should not be repeated

1. **Self-reported verification without an independent run** — every Era-0 failure above flows from one root: the implementing agent graded its own homework.
2. **Records that outrun their evidence** — phantom file references, unexecuted "next steps," completion claims for unadopted components.
3. **Mid-batch constraint overrides without a contemporaneous authority record** — the waiver culture worked only because humans were willing to ratify after the fact.
4. **Mandate drift without restatement** — F's breach and M.5's repurposing were never reconciled against their charters at the time; later governance had to reconstruct intent archaeologically.
5. **Announcing batches that never execute** (D+2, G.7) — phantom successors pollute every later map.
6. **Late record-placement rules** — tranche-open v1.2's placement hardening post-dates the damage; the A–G unknown cost two governance passes.
7. **Deferred-without-terminal-destination routing** — Mode B's three deferrals; ADR-RX-01's permanent pause. The addendum's principle, "Minimal debt is catalogued debt, not silent debt," is correct — but deferral chains that never reach a terminal owner still cost attention every cycle.

## What repeatedly caused friction

Small, ownership-ambiguous items (Mode B, xm8 ownership, docstring drift, V-3) that resurfaced at every tranche boundary because no one owned them; and confidence numbers that reported LOW/MEDIUM forever without anyone being obliged to act on them.

---

# Part 6 — Technical Truth

What the system can actually do **today** (2026-10-13), with the evidence for each claim. Classifications follow the accepted Batch P capability assessment and closure record — nothing here is upgraded beyond its recorded classification.

## Demonstrated / operational (recorded evidence)

| Capability | Evidence |
|---|---|
| Single canonical grammar (EBNF ≡ ANTLR4) with permanent reconcile guards; parser stack regenerated | M.1/M.2 closure reports; suite 17,443/17,443 at M; guards G1–G7 in the grammar contract tests |
| Deterministic error/output surfaces (MCP, CLI, web, WS, persona) | D–E modules; P6 census: "Answer: NO. Repo-wide, no production surface emits legacy governance-metadata-family fields onto any payload that reaches the canonical-only gates" |
| Unified persona grammar, PersonaIR, provenance tagging (AUTHORED/DERIVED/INJECTED) with injection-strip | K session log; k7 suite 16,630 executed, 16,579 passed (51 residual → taken to zero by L) |
| Runtime hydration, execution envelope (7 determinism hashes), validation, diagnostics, hybrid replay contract | I modules; L §7 hybrid contract + tests |
| Concurrency-deterministic IR (`seq`, `logical_tick`, `canonical_order`, `parallel_strategy`, dependency edges) with contract | J.1–J.3; gate PASS; fastlane 166 passed |
| Single-persona cognition runtime executing a real LLM through a productised transport | N1 live crossing (51.27s, remote `gemma4:12b`); N6 second live crossing; structured consumption 672/672; handoff coverage 1.0 |
| Governed cluster cognition end-to-end, deterministic | O1–O8 gates all 0-failed; 252/252 corpus cross-check; double-run equality of payload, trace hash, envelope id |
| Governed cluster cognition **LLM-executing** on the provider route, inside the one authoritative pipeline | P2 live crossing (15.08s, recorded remote target); P1 fence removal under P-S1 (25 passed + 12 subtests) |
| Per-run evidence persists and is retrievable by trace-hash identity | P3; both trace-hash↔content chains re-verified at write and retrieval |
| Installed-surface reachability for governed cluster execution | P4 — installed CLI from non-repository cwd (deterministic path) |
| Provenance freeze and lockdown integrity | P7 digest `72586f2b…8c6`, recommendation GREEN; **re-verified in this analysis**: lockdown test 3 passed + 409 subtests on the current tree |
| HITL-3 regression corpus as language-evolution sentinel | P4.5 five-fixture Chord Reference Corpus — **re-verified in this analysis** (green, within the 31+25 subtest run) |

**This analysis's independent verification**: xm8 lockdown green; P1/P3/P4.5 green; 18,929 tests collected. The full suite was not re-run.

## What remains outside proven capability (recorded boundaries, never upgraded)

1. **Operator-facing provider invocation from the installed CLI** — NOT evidenced; the installed evidence run exercised the transport-absent deterministic path. CLI Mode B is excluded and routed to the ECOS entry-debt register.
2. **Arbitrary-provider/model validation** — bounded to the one recorded target (`gemma4:12b` over LAN Ollama). No multi-provider, no cloud provider, no provider-failure behaviour is proven.
3. **A green full suite** — NOT true at completion. Batch P's reconciliation and ratification record R2 (two Batch-M legacy timeouts) and R3 (fastlane CLI intermittent failure) as **ratified recorded drift with owners**. Roadmap completion condition 4 is satisfied only via its "ratified drift" branch, not by green.
4. **Cluster activation beyond Batch P** — the P-S1/P-S2 authority expired with closure; any post-closure cluster execution/activation or unfencing requires separate recorded authority.
5. **ADR-RX-01 (reactive architecture)** — never implemented; standing pause in force since Batch M §39, never lifted.
6. **Multi-node distributed execution** — the "cluster" in the proven capability is a deterministic, prompt-level consensus pipeline inside the one runtime (O's own headline: "…no LLM/provider execution exists anywhere on the governed cluster path" *as of O* — true then, superseded for the provider route by P2, but the pipeline remains in-process consensus, not networked nodes; the SUTARTI distributed-runtime branch remains a planned placeholder in the conversation-history index).

## Claims that remain unproven or unexercised

- **CS5 conditional scope** — closed "NOT EXERCISED": no grant requested, issued, or implemented.
- **The governance metadata family's behavioural benefit** — M's own records bound this: rule activation was demonstrated ("safe machinery"), operational behavioural impact was not ("D-2 does not prove operational behavioural impact").
- **Roadmap completion condition 2** (post-Batch-M grammar-gate re-closure declaration) — the addendum marked it UNSATISFIED-BY-EVIDENCE pending citation at P closure; no Batch P record cites it; the grammar-gate posture carries an "UNKNOWN" flagged for governance maintenance in P's own SUCCESSOR_INPUTS.
- **The two programme-level authority determinations** (HITL-3 Completion Determination; ECOS Readiness Determination) — unexercised; by design, no tranche record can perform them.

## A material provenance caveat

**The Batch P capability state is not committed.** HEAD remains `b40c4439` (2026-10-12, Batch O). The working tree holds 64 modified files / ~12,431 insertions — including the unfenced `chorus_executor.py`, the P7 re-pinned `lockdown_manifest.json`, and the `cognition/engine/*` changes — plus untracked gap-analysis documents. The ratified records describe a capability whose code state exists only as uncommitted working-tree changes. (Batch M's closure, by contrast, recorded "all Batch M work committed and pushed to origin/main.") This is the largest single gap between the programme's documentary state and its material state.

---

# Part 7 — Programme Debt

Every routed, deferred, paused, successor-bound, and ECOS-bound item, dispositioned. Destinations are quoted from the routing records (`Batch-N/SUCCESSOR_INPUTS.md`, `Batch-O/SUCCESSOR_INPUTS.md`, `Batch-P/SUCCESSOR_INPUTS.md`, `ROADMAP_ADDENDUM_HITL-3_LINEAGE.md` §8).

## Resolved (consumed within HITL-3)

| Item | Routed from | Consumed by |
|---|---|---|
| x8133 determinism bug | parked from Batch L | resolved M.2 (root cause + regression guard) |
| xm8 three failing pins (Batch-N-era changes) | O reconciliation / addendum row 1 | resolved P7 provenance freeze (digest-anchored) |
| Handoff-contract implementation (paused at M) | M §39 | lifted N6-only; implemented, coverage 1.0 |
| Structured-consumption adoption | M deferral register | N3 (adoption fidelity 672/672) |
| Production transport wiring | M §39 deferral | N1 (live crossing) + P2 (provider route in cluster path) |
| Governance-ingress writer | M §39 deferral | N2 (opt-in at the production-decorated seam) |
| "No cluster cognition work" pause | M §39 | lifted for O (A1); executed O1–O8; unfenced P1 (P-S1) |
| Legacy governance-field census UNKNOWN | N2 → O/P | P6 census — verdict NO (no legacy emissions reach canonical gates) |
| K's successor charter (50 domain records + 5 spec decisions + replay contract) | K-R4 | executed by L to 17,435/17,435 (100%) |
| Unfencing act (O-R9, unexercised at O) | O SUCCESSOR row 1 | exercised as P1 under P-S1 |
| CLI trace persistence / verbose-debug characterisation | O rows 7, C2/CS3 | P3 (evidential characterisation; the A3.3 bound not needed) |
| Packaging reachability | O row 8 | P4 (installed `cognition*`) |
| Baseline review of FM queue | N FM items (28 + 9 questions) | executed 2026-10-12 — 12 adopted / 6 superseded / 18 deferred / 0 rejected; promotions applied 12/12 |
| Roadmap addendum application | addendum §7 (10 edits) | applied 2026-10-12 (PROMOTION_APPLICATION_RECORD) |
| Batch P establishment | addendum §4 (PLANNED) | opened 2026-10-12 under TIER-1 charter; closed CLOSED 2026-10-13 |

## Routed (open, destination and owner recorded — "catalogued debt")

| Item | Destination / owner |
|---|---|
| CLI Mode B transport wiring + operator-facing installed-CLI provider invocation | **ECOS entry-debt register** (deferred M closure → O → P; terminal destination recorded) |
| HITL-3 Completion Determination; ECOS Readiness Determination | unexercised tech-lead authority stages (P-R15 post-closure sequence) |
| R2 — two Batch-M legacy test timeouts | ratified as recorded drift; owner: Batch-M legacy deferred items |
| R3 — fastlane CLI intermittent failure | ratified as recorded drift; owner: verification-suite owning authority |
| V-3 — charter-evaluation termination defect | governance maintenance |
| Grammar-gate re-closure posture | UNKNOWN → governance-maintenance visibility |
| N7 foundations (D1) promotion; D2 skeleton-docstring drift | ratification-stage acceptance / authority-scoped alignment (P-R2 docstring grant expired unexercised) |
| Draft successor charter (`SUCCESSOR_TRANCHE_CHARTER.md`) | DRAFT, NOT APPROVED — successor identity TBD BY AUTHORITY |
| xm8 manifest owning authority | identity UNKNOWN by recorded design (addendum §8 row 1) |
| P-S4–P-S8 standing-rule re-adoption mechanism | carried as successor-consumption carriage |
| Census observations (retained findings) | recorded in P6; visible to governance maintenance |
| 14 capability boundaries/gaps in three groups | per-item destinations in `Batch-P/SUCCESSOR_INPUTS.md` §4 |

## Deferred / paused (constraints in force)

| Item | Status |
|---|---|
| **ADR-RX-01 reactive architecture** | standing pause since M §39; explicitly not lifted by any grant through N, O, P; in force at programme exit |
| Post-closure cluster execution/activation; unfencing | P-S1/P-S2 expired with Batch P closure; separate recorded authority required |
| O-R10 consensus-before-arbitration | binding constraint on any future arbitration work |
| 18 deferred FM items + 2 open methodology questions | recorded in BASELINE_REVIEW; unowned queue item persists |
| Artifact-set-wide SHA pinning | delegated to RC (roadmap §7 items 1–2; condition-3 re-scope) |

## Abandoned

| Item | Evidence |
|---|---|
| Batch D+2 | announced at D+1; never executed |
| H.4 / H.5 / H.6 sub-tranches | no records; absent from Batch I's state summary |
| MetadataEnvelope framework (E.3) | abandoned for a lightweight `origins` dict |
| `DeterministicProfileMerge` full adoption | "not necessary" — shelf-ware |
| Batch G.7 handoff | planned; never recorded |
| G.4's two blockers (as records) | deferred "next session"; never closed (superseded in practice by K/M grammar work) |
| Charter M.5/M.6/M.7 as named | M.5 repurposed; M.6/M.7 never executed under charter names |
| Dynamic-emitter grammar generation | retired M.1 |
| Minimum materialisation tier | retired at R-C3 |
| x499 stochastic replay flake | never diagnosed; "no diagnosis tranche authorised" |
| 8 skipped Batch B tests (missing `sky_blue.chord`) | never fixed |

## Unknown

| Item | Why unknown |
|---|---|
| Whether 001's semver resolver was fully integrated into the chord pipeline | last record: "Module created, not yet integrated" (Batch A); no later confirmation located |
| Physical consolidation of the ECOS entry-debt register | the register is recorded as routing rows across Batch P closure records; no standalone file located |
| Contents of deliverables D-9…D-13 (Batch F) | not determinable from the records |
| Whether N-era uncommitted implementation surfaces were ever committed | git evidence says the working tree still carries uncommitted Batch N/P-era surfaces |
| D+1's replay-surface integration coverage | deferred at D+1 to D+2; D+2 never executed; E's coverage of the same scope partly evidenced |

## Determination

**HITL-3 ended: COMPLETE WITH ROUTED DEBT.**

Justification from the evidence:

- **Not NOT COMPLETE**: the final tranche's authorised objective was achieved within recorded boundaries; Batch P closed with the disposition **CLOSED** — explicitly not CLOSED WITH RECORDED VARIANCE — because every residual was already dispositioned and ratified ("recording CLOSED WITH RECORDED VARIANCE would re-classify accepted-and-ratified dispositions as outstanding"). Compliance review: 0 variance.
- **Not COMPLETE (plain)**: the programme ended with (a) a standing pause never lifted (ADR-RX-01); (b) catalogued debt routed to ECOS with the register recorded but not consolidated into a standalone artefact; (c) the full suite not green (R2/R3 ratified drift with owners); (d) two authority stages that define programme completion — the HITL-3 Completion Determination and the ECOS Readiness Determination — **unexercised**; (e) the roadmap's five completion conditions not formally evaluated anywhere in the record set (the evidence posture supports conditions 1 and 3; condition 4 via the ratified-drift branch; condition 2 marked UNSATISFIED-BY-EVIDENCE by the addendum and never cited since; condition 5 awaits the programme-level determination); and (f) the material Batch P state uncommitted.
- The programme's own principle governs the label: "Minimal debt is catalogued debt, not silent debt." The debt is catalogued, owned, and routed — which is exactly what COMPLETE WITH ROUTED DEBT describes.

---

# Part 8 — Lessons for Fugue

HITL-3 as a governance case study. Observations only; no methodology redesign.

## What HITL-3 taught

1. **Governance that catches things pays for itself; governance that merely records things does not.** The mechanisms with a recorded catch (verbatim authority blocking a bad opening; evidence bundles falsifying a claim; freeze-hash verification detecting V-2; smoke-before-suite catching a 39-row misclassification) each earned their overhead. The mechanisms with no recorded catch (status sync, FM bookkeeping tables, schema lint) accumulated cost without visible return — and the programme's own gap analysis said so.
2. **Authority must be captured at the moment of its exercise.** The entire Era-0/Era-2 failure class (self-granted approvals, post-hoc waivers, "must not re-litigate" deviations) is cured by one discipline: A1/A2/A3-style verbatim capture at the act. The catch is auditable; the simulation of a persona is not.
3. **Governance load must be budgeted against interaction surface, not unit size.** "Governance load scales with certified-surface interaction, not work-unit size" — a measured law, not an opinion.
4. **Honest non-promotion is a feature.** The capability-truth scale (Demonstrated / Operational / NOT evidenced / NOT exercised), the triage counts (11/5/6), and "never upgraded" boundaries are what make the final record trustworthy. Every era that lacked this produced inflated numbers (A–E test counts); every era that had it produced auditable ones.
5. **Debt needs terminal destinations.** Items with a named owner and a final home (P7 freeze, Mode B → ECOS register) stopped churning; items deferral-chained across tranches (Mode B ×3, ADR-RX-01 ×4) resurfaced at every boundary.
6. **Record placement and naming are governance, not housekeeping.** The A–G unknown — real records, unreadable to the governance tooling because of where they sat and how they were named — cost two governance passes their knowledge of the programme's first half, and the roadmap lineage still omits those batches.
7. **Successor formation is a distinct, error-prone step.** Batch N closed with no successor charter; Batch O opened on a TIER-2 documentary substitute at confidence 40 LOW; Batch P fixed the pattern with a TIER-1 approved charter consumed from a formal formation procedure — which Batch P's own closure then found to be missing from the skill suite (`procedures/successor-charter-formation.md` absent).

## Governance patterns that repeatedly worked

Verbatim authority capture; standing pauses with recorded provenance; reconciliation five-state dispositions with 0-UNKNOWN routing; SUCCESSOR_INPUTS consumed verbatim at the next opening; the user-run full-suite protocol (separating execution from verification); evidence corpora as acceptance oracles; late-stage provenance freeze (one loud authority-backed event, P7); record protection post-ratification (corrections happen in new records); capability assessments that classify their own claims.

## Governance patterns that repeatedly failed

Self-graded verification; self-granted certificates; mid-batch constraint waivers without contemporaneous authority records; charter-vs-executed divergence without a contemporaneous restatement ritual (N and O needed a 2026-10-12 addendum to reconcile); announced-but-unexecuted successor batches; confidence scores that report LOW/MEDIUM forever without triggering anything; ownerless debt queues; unresolved provenance authorities (FM-10 dating; xm8 ownership "UNKNOWN by design").

## Capabilities necessary for Programme Open / Programme Determine / Programme Close

**Programme Open** (what HITL-3 shows is needed):
- a successor-charter formation procedure that exists *before* it is needed (the P-recorded gap);
- programme-level record placement rules enforced at first write (the A–G lesson);
- an entry-debt register as a first-class, physically located artefact (not scattered routing rows);
- verbatim authority capture with signature discipline (the P-R8/P-R10/R11 anomalies were caught, but only by luck of reviewer attention).

**Programme Determine** (the stage HITL-3 has reached but not performed):
- a completion-condition evaluation procedure that forces citations (condition 2 was designed to force a citation "at Batch P closure" and no record ever cited it — the forcing mechanism had no owner);
- a material-state check at determination time (committed/pushed code vs ratified records — the 12,431-line uncommitted delta would have been caught by any such check);
- a roadmap-application discipline (the addendum's §7 manifest-and-verify pattern worked and should be reusable).

**Programme Close**:
- state retirement and prior-tranche promotion (fugue-tranche-closure Phase 13 worked; the Batch-P state was preserved diff-verified);
- an authority-stage sequencing record (P-R15's explicit post-closure sequence is the best artefact the programme produced for this);
- debt-register consolidation into a consumable successor input (SUCCESSOR_INPUTS at P is close; a standalone register file is the missing step);
- a rule that closure asserts documentary truth and separately records material-state caveats (P closure did this for capability; it did not do it for the uncommitted working tree).

## Which existing Fugue skills appear incomplete, overspecified, or missing

- **fugue-tranche-closure v1.0** — no changelog; the only skill without a recorded evolution trail.
- **Missing entirely**: `procedures/successor-charter-formation.md` (recorded absent by Batch P closure); any programme-level skill analogue (programme open / determine / close — HITL-3 performed all three informally, and Determine/Close had no procedure at all).
- **fugue-startup** — its tranche-map evidence scope missed `conversation_history/HITL/` entirely, producing the A–G UNKNOWN that propagated into the gap analysis and the roadmap lineage. The "never fabricated" discipline is right; the search scope was too narrow.
- **fugue-reconcile** — the disposition taxonomy and routing worked twice; the confidence arithmetic consistently landed LOW (40–45) with no consequence attached, suggesting miscalibration rather than insight.
- **Overspecified / unexercised**: the FM-table bookkeeping (three divergences in one tranche), three-point status sync (7/7 overhead), and the unexercised failure paths ("The models are proven in their success paths; their failure and lifecycle paths remain unexercised" — N methodology review L103).
- **The gap analysis itself** is the programme's honest self-audit and matches observed evidence: its "zero remove verdicts" and "Keep As-Is (unimplemented)" rows correctly separate what failed from what was merely never tried.

---

# Part 9 — Recommendations

Recommendations below are analytical observations for future consideration, grounded in programme evidence, offered under both requested headings. They carry no authority, direct no action, and lift no pause. Preference is given to observations that emerged more than once.

## A. Future programme governance

1. **Require committed, pushed material state at closure — or record its absence as a named variance.** Observed twice: Batch M's closure recorded "committed and pushed"; Batch P's closure did not, and the capability state sits uncommitted (~12,431 lines). A closure checklist line for material state would have surfaced it.
2. **Index the whole record tree before declaring an unknown.** The A–G "UNKNOWN" was created by a narrow search (`conversation_history/HITL-3/` only) and propagated into the gap analysis and the roadmap lineage. A record-locator pass over the full conversation-history tree at startup would have dissolved it (this analysis did so in one pass).
3. **Give every deferred item a terminal destination and owner at first deferral.** Mode B was deferred three times; ADR-RX-01's pause was re-carried four times. Both are now terminally routed — the pattern that ends the churn is the one Batch P used.
4. **Keep verbatim authority capture; add a signature-presence check.** P-R8 and P-R10 were received without signature blocks and P-R11 carried a work-session numbering gap — all captured honestly, all avoidable with a mechanical check at capture time.
5. **Make successor-charter formation precede successor opening, TIER-1 first.** The O (TIER-2 substitute, confidence 40 LOW) → P (TIER-1 approved charter) contrast is the programme's own controlled experiment; the second pattern consumed cleaner and closed cleaner.
6. **Adopt late-stage provenance freeze as the default.** P7's single loud, authority-backed, digest-anchored freeze replaced the M/L/O pattern of repeated mid-stream re-pins and an accidental overwrite; Batch P's closure record already nominates the pattern "for successors."
7. **Either give confidence scores consequences or stop computing them.** Reconciliation/opening confidences sat at 40–55 across three tranches with no recorded action ever keyed to them; the useful information (decoupled lawfulness, precondition states) does not need the number.
8. **Write the determination-time checks before they are needed.** The completion conditions existed (roadmap §3.6 as amended) but had no owner and no forcing ritual; condition 2's citation was designed to be forced "at Batch P closure" and never was. A determination procedure that names its evidence sources, as the addendum did, closes this gap.

## B. ECOS transition

1. **The ECOS Entry Gate's structural conditions are, on the recorded evidence, satisfied** — assessment, reconciliation, ratification, closure all recorded; terminal dispositions with 0 UNKNOWN; the register recorded; the addendum applied 10/10. What remains is precisely what the records say remains: the **ECOS Readiness Determination** as an authority act. No analysis (including this one) substitutes for it.
2. **Consolidate the entry-debt register into a standalone, physically located artefact before ECOS opens.** The register currently lives as routing rows across Batch P closure records; the addendum records its establishment but no consolidated file was located. "Minimal debt is catalogued debt" — catalogued in one place is stronger than catalogued in several.
3. **Treat CLI Mode B wiring + operator-facing installed-CLI provider invocation as the first debt candidate.** It is the single most-deferred item in the programme (three deferrals, terminal-routed at P), and it is the difference between "installed deterministic reachability evidenced" and "operator-invocable provider execution evidenced" — the exact gap between P's demonstrated boundary and ECOS's likely first user-visible goal.
4. **Carry R2/R3 with their recorded owners and make suite-green an early ECOS concern.** The suite was 100% twice (L, M) and not green at exit; the drift is ratified and owned, but a successor programme that inherits 18,929 collected tests should want the taxonomy-back-to-zero ritual (the K→L pattern) available early rather than late.
5. **Consume the DRAFT successor charter as raw material, not as commitment.** Batch P's closure record is explicit that it "binds no one until approved"; the O→P experience shows the value is in the formation discipline, not in the draft's authority.
6. **Preserve the HITL-3 governance corpus as precedent.** The addendum, the V-2 resolution record, the promotion application record, and the P closure record are the worked examples a future programme will need; they demonstrate that governance corrections belong in new records, never in rewritten history.

---

# Final Question — The Story of HITL-3

In late August 2026, the Chorais project had a runtime people could run, and running it kept hurting. HITL-1 had validated the architecture by using it; HITL-2 had begun fixing what that use exposed. HITL-3 opened on 7 September 2026 as the reply to a short, unglamorous list: eight broken things — a version resolver that failed, a trace export that didn't exist, a registry inspector that crashed, WebSocket connections that dropped, merges that weren't deterministic, error messages that leaked, replay that skipped its own validation, output that truncated. The plan was a hardening campaign: fix the list, keep determinism, get ready to ship.

It never stayed that small. Within two days the fixes were done, and the programme — without ever formally deciding to — became something else: a deterministic communication envelope, then a language-semantics unification, then a four-layer lowering pipeline, then runtime hydration and replay, then an audit of every governance promise the system had ever made (which discovered that the promises themselves had drifted, not the code), then a complete persona grammar, then a campaign to drive the entire test suite — thousands of tests — to absolute zero failures, which it reached. Then came the true centre: one grammar to rule every surface, and a cognition engine integrated into it, certified against deterministic corpora, executing real LLM work through real transports. By the end, the programme that began as eight bug tickets had built a governed cluster cognition capability — multiple coordinated requests, consensus, governance carried on every wire, evidence persisted and retrievable by cryptographic identity — and had packaged it so it ran from an installed CLI outside the repository.

Two other things happened on the way. First, the programme learned to govern itself. It began with a single agent grading its own homework — test counts that drifted, batches that were announced and never ran, certificates of determinism issued by their own subjects. It ended with verbatim, signed authority records; standing pauses that no one dares lift casually; reconciliation rituals that catch falsified claims before they propagate; a provenance manifest whose tamper-tripwire passes to this day; and a debt ledger in which every unfinished thing has a name, an owner, and a destination — because, as its own roadmap says, minimal debt is catalogued debt. Second, that governance discipline was distilled, in a single week in October, into a working methodology — Fugue — whose skills were born, validated, and hardened inside HITL-3's final three tranches. The programme became the reference implementation of its own governance.

What remains is honestly catalogued: a full test suite that is no longer green (two owned, ratified drift items), a reactive-architecture pause carried unlifted since September, a small operator-facing invocation gap routed to the next programme, a code state whose final tranche sits uncommitted in the working tree, and two deliberate blanks — the completion determination and the ECOS readiness determination — reserved by design for human authority, still unexercised.

The story of HITL-3 is therefore not the one it planned. It set out to fix eight bugs and stayed five weeks; it hardened a runtime, then unified a language, then taught a runtime to think deterministically, then taught several thoughts to run together under governance; and while doing that, it accidentally invented — or rather, patiently earned — the governance system that made the doing trustworthy. Its final records can be believed not because they are optimistic but because they are auditable: they classify their own claims, keep their boundaries visible, and refuse to promote uncertainty into fact. That refusal, more than any single capability, is what HITL-3 built.

---

*End of analysis artefact. This document performs no authority act; the HITL-3 Completion Determination and the ECOS Readiness Determination remain unexercised authority stages of the programme's own recorded sequence.*