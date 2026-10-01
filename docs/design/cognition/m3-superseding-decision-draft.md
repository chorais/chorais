# Batch M / M.3.1a — Superseding Decision Draft (Evidence Base for ADR-M3)

| Field | Value |
|-------|-------|
| Tranche | HITL-3 / Batch M |
| Phase | M.3.1a — Cognition Lineage Resolution & Architectural Ratification (evidence) |
| Executor | Zed (GC) |
| Authority | Calum (figurativelycthulhu, tech lead) |
| Status | ADJUDICATION EVIDENCE COMPLETE — READ-ONLY — **M-S7 PAUSE — ADR-M3 REQUESTED** |
| Mutations performed | **None** |
| Date | 2026-09-29 |
| Companion deliverables | `m3-lineage-resolution.md`, `m3-arbitration-lineage.md`, `m3-cognition-cli-reassessment.md`, `m3-experimental-substrate-classification.md` |

**Purpose.** This document is the synthesis of the four M.3.1a evidence tracks. It is an **evidence base for ADR-M3**, not a recommendation. It does **not** propose mutations and does **not** select a lineage. It presents (i) the question to adjudicate, (ii) the four-option decision space with consequences, (iii) the consolidated evidence ledger, (iv) the questions ADR-M3 must answer, (v) an ADR-M3 skeleton, and (vi) decision criteria derivable from standing rules.

---

## 1. The Adjudication Question

M.3.1 surfaced a fundamental contradiction, recorded in session-log §15.2:

- **Recorded Blueprint:** Chord → **Cognition Engine (executes)** → Execution — "CCE is the runtime execution layer" (`docs/design/chorais/persona-cognition-engine.md:8`); Stage 2 = Persona Execution inside the engine (`:406-418`); provider invocation inside the engine (`:415`, `:431`); "Sutarti invokes CCE as reasoning runtime component" (`cognition-engine-integration.md:11-12`).
- **De Facto Architecture:** Chord → **Cognition Materialisation** → **Chorais Runtime (executes)** → Execution — persona execution live since 2026-03-29 (Branch-0 task-10), provider chain hub-gated since 2026-03-29→05-30, ratified as runtime contract by CIET-2.10.3 (2026-08-25).

**No recorded decision ever chose between "engine executes" and "chorais executes."** The two doc sets never cross-reference (session-log §15.2, mutual-invisibility finding). The original M.3 reframe ("Chord defines. Cognition materialises. Chorais executes.") is one candidate answer but was identified as a potential **retroactive ratification of an unrecorded de facto architecture** — which is why the tech lead directed M.3.1a: adjudicate from evidence, not assumption.

**The question for ADR-M3:** which lineage is canonical — blueprint, runtime, hybrid, or a newly authored superseding lineage — and what corollary rulings follow for arbitration, substrate, CLI, and NATOS boundaries?

---

## 2. Decision Space (four options)

### 2.1 Option BL — Blueprint Lineage Ratified

*Statement:* the recorded blueprint wins. The Cognition Engine is the runtime execution layer; personas and clusters execute inside the engine; provider invocation belongs inside cognition.

| Dimension | Consequence |
|-----------|-------------|
| What it ratifies | PCE `:8`, `:406-418`, `:425-434`; INT `:11-12`; API `:117-161` |
| Superseded | CIET-2.10.3 runtime ratification (`CIET-2.10.3-technical-blueprint.md:43-52`); the live `PersonaExecutor`/`ClusterExecutor`/`ScenaExecutor` chains as canonical; X-series runtime lineage records |
| Migration surface | **Largest.** The engine must be made real: real LLM in the engine loop (today it fabricates, `orchestrator.py:200-204`, `:230-237`), ECE chain wired (test-only today, `ece_runtime_integration.py:122-131`; non-deterministic `ece_id` seed, `ece_builder.py:16`), ELEC gates made real (status DESIGN, `execution-layer-enforcement-contract.md:6`), runtime demoted to transport |
| Risks | Discards ~6 months of live, full-suite-verified runtime execution; contradicts ratified CIET-2.10.x records (violates R-2's "do not rewrite history" unless recorded as supersession); M-S9 risk during re-platforming |
| Evidence tension | The blueprint's own docs are internally inconsistent (MAP `:3-5` "CCE is not yet implemented" while claiming authority; API exposes no provider-adapter class, API `:291-302`) |

### 2.2 Option RL — Runtime Lineage Ratified

*Statement:* the de facto runtime wins. Chorais executes; cognition is demoted to a materialisation library (PersonaIR/ClusterIR → PersonaModel/ClusterModel → prompts); engine stages 2–6 substrate is quarantined or retired.

| Dimension | Consequence |
|-----------|-------------|
| What it ratifies | The live chains (`persona_executor.py:108`, `scena_executor.py:142-158`, `cluster_executor.py:38-49`) and CIET-2.10.3 |
| Superseded | PCE `:8` ("CCE is the runtime execution layer"), Stage 2/4/5 execution assignments, INT `:11-12` |
| Migration surface | **Smallest** for execution (nothing moves), but requires explicit substrate disposition: consensus/weights/epistemic/memory/arbiter would need quarantine boundaries under M-S8, or retirement justifications under M-S9 (removing them changes no accepted semantics — they never executed in production — but `evaluate_final_output` and the CLI loop are live logic that would be orphaned) |
| Risks | **Leaves congregational/ensemble cognition homeless**: persona-output consensus, authored-weight consumption, veto/arbiter semantics have no runtime equivalent (`m3-experimental-substrate-classification.md` §2) — retiring them closes capabilities the blueprint (and the authored arbiter asset) intend; discards live machinery |
| Evidence tension | The runtime never implemented consensus (explicitly deferred at creation, task-10 `:276-278`) — RL would need to record consensus as permanently out of scope or defer it, which is itself an architectural decision |

### 2.3 Option HL — Hybrid Lineage

*Statement:* the tech lead's five-clause articulation — **"Chord defines. Cognition materialises. Chorais executes. Arbiters adjudicate. Experimental cognition substrates remain available."**

Per-clause evidence map (each clause must independently survive the evidence):

| Clause | Evidence FOR | Evidence AGAINST / gap | Gap that ADR-M3 must close |
|--------|--------------|------------------------|---------------------------|
| **Chord defines** | Grammar → IR → effective layers are the canonical authored surface (AF-1: `chord/ir/types.py`; M.2 round-trip work) | — | None; already de facto and de jure |
| **Cognition materialises** | Materialisation is real: `resolve.py:277-286` → `chord_adapter.py:40-76` (Path A) / `:115-128` (Path B) → `PersonaModel`/`ClusterModel`; stdlib loader → `ClusterIR` (`chord/stdlib/loader.py:307-311`); CLI closes the authored loop (`cli/main.py:100-171`) | Materialisation **terminates at prompts**; the two paths are divergent (Path A fixes minimal config + hardcodes hooks/weights; Path B passes config through; weights always hardcoded — `chord_adapter.py:49`, `:89`, `:125`, `:142`, D-M3-03); production hydrate seam drops authored persona cognition (MP-6, `hydration.py:929-941`) | Unify materialisation paths; decide whether authored cognition fields cross the hydrate seam (currently dropped) |
| **Chorais executes** | Live since 2026-03-29 (task-10 `:182-188`); full execution stack verified by 17,443-test suite; ratified CIET-2.10.3 (`:43-52`) | The blueprint says otherwise (`persona-cognition-engine.md:8`); no recorded decision adopted the runtime lineage | Pure ratification of the de facto record — requires supersession language for blueprint docs (R-2-compliant: preserve history, standardise prospectively) |
| **Arbiters adjudicate** | All three arbitration surfaces exist and are implemented somewhere (`m3-arbitration-lineage.md` §2-§4): runtime first-success is live; arbiter class is implemented; authored arbiter authors full adjudication semantics declaratively | **No executing owner for adjudication-as-governance in production**; four competing ranking conventions (D-M3-09); authored arbiter inert (weights discarded, D-M3-03; zero `dynamic_rules` consumers); runtime "arbitration" is first-non-empty selection, not adjudication | ADR-M3 must name the canonical arbitration lineage (or explicitly multi-home it with boundaries); authored-weights consumption path must be decided |
| **Experimental cognition substrates remain available** | All six named substrates are implemented and partially live (`m3-experimental-substrate-classification.md` §2); nothing is dead in the mechanical sense; simulation/verification/UI tooling exercises them | No ownership/quarantine boundary exists (M-S8 would flag every substrate as ownerless); "available" has no recorded meaning — available to what, invoked by whom, under which contract | Define the substrate's classification (e.g. experimental/exercise-surface, non-production), ownership, and M-S8-compliant contract boundary — without creating CognitionIR (C-Q1) |

| Dimension | Consequence |
|-----------|-------------|
| Migration surface | Moderate: ratifies runtime execution (near-zero change) + elevates materialisation to the engine's canonical role + requires explicit substrate boundary and arbitration ruling. No new IR types required (C-Q1 satisfied — structures that exist own cognition) |
| Risks | Ambiguity if clauses are adopted without their corollaries: e.g. "arbiters adjudicate" without naming an owner recreates the current drift; "substrates remain available" without a boundary recreates ownerless surfaces |
| Evidence fit | Strongest single-line fit to observed reality; each clause maps to existing implemented machinery rather than requiring new architecture |

### 2.4 Option SL — Superseding Lineage

*Statement:* none of the above; ADR-M3 authors a new lineage. The reframe vocabulary ("Chord defines / Cognition materialises / Chorais executes") is itself new — `m3-materialisation-analysis.md` introduced it; zero prior repository usage.

| Dimension | Consequence |
|-----------|-------------|
| What it means | ADR-M3 records a lineage deliberately different from both the blueprint and the de facto record, e.g. by dropping or rewording clauses of HL |
| Migration surface | Same as whatever the new lineage structurally resembles (most likely a variant of HL or RL) |
| Risks | Forfeits the "record what already exists" economy: a superseding lineage that matches HL in substance but differs in wording adds documentation drift of exactly the kind Batch M exists to eliminate; vocabulary like "Congregational AI" has zero repo grounding (`m3-experimental-substrate-classification.md` §4) |
| When appropriate | Only if the tech lead judges that HL's five clauses materially misstate the intended architecture |

---

## 3. Evidence Ledger (consolidated)

Full detail: `m3-lineage-resolution.md` §2-§4. Condensed chronology:

| Date | Event | Anchor | Class |
|------|-------|--------|-------|
| 2026-03-27 | Earliest `conversation_history`; earliest "cognition" mention = IR-field sense | `2026-03-27-ebnf-to-ir-audit.md:55-66` | baseline |
| 2026-03-29 | **Runtime persona execution live** (Branch-0 task-10) | `2026-03-29-branch-0-task-10-...md:182-188`, `:233-234` | de facto origin |
| 2026-04-10 | Runtime governance enforcement (X.5.8) | `2026-04-10-...x5-8-runtime-governance-session-log.md:1-6` | baseline |
| 2026-05-31 | Git "Initial Chorais Beta" — runtime + docs, **no `cognition/`**; stdlib arbiter.chord committed | `01e6b23` | baseline |
| 2026-06-04 | **Earliest dated cognition implementation evidence** (provider registry work, cognition CLI, tooling tranches) | `docs/audit/2026-06-04-chorais-registry-stdlib-deep-audit.md:96-109` | parallel window opens |
| 2026-07-14 | **Fork point: earliest dated doc assigning persona & cluster execution to the engine** — an audit doc, not a design doc | `docs/audit/github-copilot-delivery-progress.md:4`, `:322-330` | parallel |
| 2026-08-20 | CIET-2.9: 181 tests incl. "correct cognition engine binding" | `CIET-2.9.1-...md:1-5` | experimental |
| 2026-08-25 | CIET-2.10 locks; reconciliation lists PersonaExecutor + ECE as locked components | `CIET-2.10.3-session-log.md:4` | parallel |
| 2026-09-16 | `cognition/` bulk-added to git, orchestrator already live; **first contradictory ownership declaration** (blueprint set: "not yet implemented" + "is the runtime execution layer", same day) | `3db5c36`; `persona-cognition-engine.md:3-8`, `:406-407` | unfinished |
| 2026-09-17 | rc-reconciliation: "entirely stubbed… frozen but deferred" — contradicted by same-week git + CIET-2.9 | `docs/audits/rc-reconciliation/ARCHITECTURAL_TRUTHS.md:159-177` | unfinished |
| 2026-09-29 | Zero attachment confirmed: runtime imports nothing from `cognition/` | `persona_executor.py:729`; `scena_executor.py:736-745` (`cognition={}` synthesis) | record |

Four answers (from `m3-lineage-resolution.md` §4): fork point **2026-07-14**; first duplication evidentially **2026-07-14**, git-visible twins **2026-09-16**; first parallel implementation window **by 2026-06-04**; first contradictory ownership declaration **2026-09-16** (second 2026-09-17).

Master-audit recognition (later-written reconstruction, not corroboration): *"Two parallel lineages emerged: CEIT series — cognition engine architecture; X-series — runtime platform implementation"* (`docs/audit/chorais -v1-master-audit.md:337-340`; caveat `m3-lineage-resolution.md` §1).

Substrate, CLI, NATOS findings: §2 classifications and `m3-cognition-cli-reassessment.md` §2-§5; NATOS: declared-but-unfilled slots (`chorais/chorais/natos/natos_envelope.py:48` `LANGUAGE_EFFECTIVE_IR_DUMP`, `:52` `REGISTRY_PERSONA`; converters with zero callers, `envelope_converters.py:188-236`), cognition never imports natos, and `CognitionSemanticPipeline.envelope` builds a **plain dict** with `"cognition_version": "8b9"` (`cognition/execution_integration.py:247-275`, `:266`) — structurally consistent with a NATOS-as-transport intent, but no authoritative design doc states it (UNKNOWN).

---

## 4. Questions ADR-M3 Must Answer

| # | Question | Where evidence lives |
|---|----------|---------------------|
| 1 | **Canonical execution lineage** — BL, RL, HL, or SL? (§2) | This document; `m3-lineage-resolution.md` |
| 2 | **Canonical arbitration** — runtime first-success / `GovernanceAuthorityArbiter` / authored Arbiter cluster / multi-homed with boundaries? | `m3-arbitration-lineage.md` §6-§7 |
| 3 | **Substrate disposition** — for consensus, memory, MESC, weights, epistemic ops, cluster assembly (and aux hooks/signals/trace/metadata): canonical-in-cognition, experimental-exercise-surface, parallel substrate with boundary, or retirement? | `m3-experimental-substrate-classification.md` §2 |
| 4 | **CLI role** — production surface, development/validation harness, rehearsal space, or retirement candidate? | `m3-cognition-cli-reassessment.md` §2-§5 |
| 5 | **NATOS / payload boundary** — is NATOS the intended transport for cognition artefacts ("NATOS = transport, Cognition = payload")? If yes, record as intent-to-be-realised (not Batch M work per R-4); if unknown, record as UNKNOWN with the declared-slot evidence | `m3-lineage-resolution.md` §5; §3 above |
| 6 | **Documentation truthing corrections** — the stale status markers ("not yet implemented", "entirely stubbed", "No logic is implemented", 12-vs-13 stages, PCE `:8`) batch-listed for M.2-style truthing in a later documentation tranche | `m3-lineage-resolution.md` §6 errata; all four companion docs |

---

## 5. ADR-M3 Skeleton (for the tech lead to complete)

```
ADR-M3 — Cognition Architectural Ratification
Status:        Proposed → (decision)
Date:          <issued>
Authority:     Calum (figurativelycthulhu, tech lead)

Decision:
    <one of BL / RL / HL / SL, stated as the canonical lineage>

Scope:
    <surfaces this ADR governs: execution lineage; arbitration lineage;
     substrate classification; CLI role; NATOS boundary position>

Superseded artefacts / records:
    <e.g. under HL/RL: the execution-assignment passages of
     persona-cognition-engine.md §Stage 2/4/5 and
     cognition-engine-integration.md §11-12 — recorded as superseded,
     NOT rewritten (R-2: preserve history, standardise prospectively)>

Corollaries:
    (i)   Canonical arbitration lineage + disposition of the other surfaces
    (ii)  Substrate ownership/quarantine boundary (M-S8-compliant contracts)
    (iii) CLI disposition (incl. packaging defect MP-5 and dead host modules MP-4)
    (iv)  Materialisation path unification (Path A/B divergence; D-M3-03; MP-6)
    (v)   NATOS boundary position (intent recorded or explicitly deferred)
    (vi)  Documentation-truthing work order (errata E-M3.1a-1..4 + status markers)

Guards:
    <which reconcile-lint / pin / contract-test guards will prevent regression,
     per Batch M practice>

Evidence base:
    m3-lineage-resolution.md, m3-arbitration-lineage.md,
    m3-cognition-cli-reassessment.md, m3-experimental-substrate-classification.md,
    this document; session-log §15.2-§15.3
```

---

## 6. Decision Criteria Derivable from Standing Rules

These criteria are derived from rules already in force; they constrain whichever option is chosen, but do not select it.

| Rule | Derived criterion |
|------|-------------------|
| **M-S8** (no rename/merge/remove without ownership proof) | Whichever lineage is chosen, every substrate/CLI/arbitration surface it *retains* must receive a stated owner or an explicit quarantine classification; surfaces it *retires* must have zero live-consumer proof recorded first |
| **M-S9** (no silent semantic degradation) | A lineage choice that removes `evaluate_final_output` enforcement, CLI-observable diagnostics, or the trace-hash surface must record that removal explicitly (these are live semantics on the cognition side even though production never invokes them) |
| **C-Q1 / AF-6** (map-and-extend; no CognitionIR/ProvenanceIR/ProviderIR/RuntimeIR) | HL's "substrates remain available" and any arbitration elevation must be implemented by extending existing structures — **no new IR types** — or be deferred |
| **R-2** (CEIT/CIET: preserve history, standardise prospectively) | Superseded blueprint passages are recorded as superseded, never rewritten; ADR-M3 carries the supersession list |
| **R-4** (no envelope grammar in Batch M) | Any NATOS-transport corollary is a recorded *intent*, not a Batch M implementation item |
| **Survivability heuristic** (smallest migration for largest recorded truth) | Favours options that ratify recorded truths (runtime execution, CIET-2.10.3, authored assets) over options that require re-platforming (BL) or abandoning live machinery (hard RL) — application of this heuristic is the tech lead's call, not a recommendation |

---

## 7. Ratification Checklist (what ADR-M3 issuance should include)

- [ ] Lineage decision stated (BL / RL / HL / SL)
- [ ] Superseded-artefact list enumerated (R-2 form)
- [ ] Arbitration corollary ruling (canonical lineage + disposition of the non-canonical surfaces)
- [ ] Substrate classification table accepted or amended (incl. M-S8 ownership/quarantine statements)
- [ ] CLI disposition + MP-4/MP-5/MP-6 priority ruling
- [ ] NATOS boundary position (recorded intent vs explicitly deferred)
- [ ] Documentation-truthing work order (errata E-M3.1a-1..4 + stale status markers)
- [ ] Guards plan (which Batch M-style guards will hold the chosen lineage)
- [ ] Re-baselining order for MP-1…MP-10 under the chosen lineage

---

## 8. Errata Adopted (E-M3.1a-1..4)

| # | Erratum |
|---|---------|
| E-M3.1a-1 | The engine pipeline is **12 stages**, not 13 (`cognition/engine/orchestrator.py:39-50`); "13-stage" origin UNKNOWN |
| E-M3.1a-2 | NATOS lives in the **runtime package** (`chorais/chorais/natos/`), not `cognition/` |
| E-M3.1a-3 | Cognition docstrings are unreliable (≥14 modules claim "skeleton/NotImplementedError" over live bodies, incl. `orchestrator.py:52-55` and `governance/arbiter.py:22-24`) — implementation state must be read from code |
| E-M3.1a-4 | `cognition/signals/` is **not empty**: `Signal` + validating-only `SignalDispatcher` (`signals/__init__.py:14-46`) |

---

## 9. M-S7 PAUSE — ADR-M3 Requested

All seven workstreams of M.3.1a are complete; the five deliverables are written. **M-S7 PAUSE is invoked.** No mutations were performed; the mutation gate remains CLOSED.

**The executor requests that the tech lead issue ADR-M3** — deciding between blueprint lineage (BL), runtime lineage (RL), hybrid lineage (HL), or a superseding lineage (SL) — using the decision space (§2), evidence ledger (§3), question set (§4), skeleton (§5), and criteria (§6) above. Upon ratification, M.3 proceeds to attachment/integration work under the ratified lineage, with MP-1…MP-10 re-baselined accordingly.

**Prepared as evidence only. No recommendation is made, and no mutation is proposed.**