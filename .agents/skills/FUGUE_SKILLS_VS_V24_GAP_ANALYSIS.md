# FUGUE_SKILLS_VS_V24_GAP_ANALYSIS

**Date:** 2026-10-09
**Status:** Complete — recommendations pending authority review
**Prepared under:** Fugue Governance Core v1.0 evidence discipline (every claim cited as `<path> <locator>`; KNOWN vs INFERRED marked where inference occurs)
**Placement:** alongside its precedent `FUGUE_COVERAGE_ANALYSIS.md` (2026-10-06, pre-Batch-N — treated here as prior art, not current state)

---

## 0. Purpose, Scope, Method

**Objective.** Determine which Fugue v2.4 concepts delivered genuine governance or cognitive value, which were primarily bureaucracy, which lifecycle gaps are now empirically exposed by the skills lifecycle, and the minimum additions required to close them. The objective is **not** to recreate v2.4.

**Decision rule.** Recommend only components that demonstrated real value through Batch N and Batch O. No v2.4 concept is recommended for preservation solely because it existed in v2.4.

**Evidence base reviewed:**

| Corpus | Location | Notes |
|---|---|---|
| Fugue v2.4 methodology + contracts | `fugue/` (frozen) | Personas, conversation orchestration, DECOR specification, lifecycle contracts |
| Current skills suite | `chorais/.agents/skills/` (project-scoped only) | fugue-governance v1.0, fugue-initialise v1.1, fugue-startup v1.1, fugue-tranche-open v1.3, fugue-reconcile v1.0, fugue-tranche-closure v1.0 |
| Batch N lifecycle record | `chorais/history root/HITL-3/Batch-N/` | Execution (7 units), methodology review, reconciliation, ratification, capability assessment, closure, baseline |
| Batch O opening record | `chorais/history root/HITL-3/Batch-O/` | Successor opening under fugue-tranche-open v1.3 |

**Method.** Each v2.4 concept is tested against recorded Batch N/O behaviour: did the concept's *function* get exercised, by what mechanism, and did any failure occur that the concept would have prevented? Gaps are counted only where a concrete recorded failure or risk exists.

---

## 1. The Two Systems

| | Fugue v2.4 | Current skills suite |
|---|---|---|
| Governance carrier | 9 personas in separate conversations (4 conceptual: Curator, Conductor, Architect, Methodologist; 5 practical: Initiator, Orchestrator, Implementer, Auditor, Verifier) — `fugue/docs/why-this-works.md` L38–44 | 6 skills + shared governance core; zero persona text in any skill; one agent with behavioural authority limits |
| Coordination | Operator-mediated copy-paste dispatch; one Implementer conversation per ticket (`fugue/contracts/conversation-orchestration.md` §2 L39–40) | Deterministic artefacts in the repository; skills consume/produce records directly |
| Sequence | Fixed persona-per-phase assignment (`fugue/personas/README.md` L167–177) | Skill-phase choreography; five-state preconditions; verbatim authority grants |
| Enforcement | Persona boundaries + evaluator + schemas (`fugue/docs/why-this-works.md` L60–72, L146–164) | Hard prohibitions in skill text (reconcile never produces capability conclusions — `fugue-reconcile/SKILL.md` L533–543; closure never self-authorises — `fugue-tranche-closure/SKILL.md` L436–437) + governance-core anti-hallucination rules |
| Anchor | DECOR as Declarative Contract of Record (`fugue/docs/why-this-works.md` L124–142) | Same: tranche DECOR.md promoted at opening, anchor-routed items (DECOR-X.9.1) bounding every unit |

The suite is intentionally lighter. The question is what the lighter model dropped that Batch N/O needed.

---

## 2. Required Question A — Persona-by-Persona Analysis

### A.1 Curator (conceptual)

- **v2.4 role:** Governance authority; defines intent, posture, boundaries, acceptance criteria (`fugue/personas/README.md` L41–47); sets direction, approves transitions, prevents AI "running away" (`fugue/docs/why-this-works.md` L168–176).
- **Retained value:** All of it. Curator was the human all along; the skills formalise the human's *speech acts* instead of simulating a human persona.
- **Lost value:** None observed.
- **Current replacement:** Recorded human authority — verbatim A1/A2/A3 opening grants (Batch O: `history root/HITL-3/Batch-O/session-log.md` §5), standing rules O-S1–O-S8 (`Batch-O/DECOR.md` L25–32), verbatim ratification (`Batch-N/ratification-record.md`), verbatim closure (`Batch-N/closure-authority-record.md` §Closure Decision).
- **Recommendation:** **Keep As-Is.** Do not resurrect the persona; the recorded-grant model is stronger than a simulated role because it is auditable.

### A.2 Architect (conceptual)

- **v2.4 role:** The **only** persona allowed to derive and update DECOR (`fugue/contracts/decor-specification.md` §8.1 L318–329); selects Method A/B grounding in Phase 2 (`fugue/docs/why-this-works.md` L182–195); updates DECOR when reality contradicts it (`fugue/docs/why-this-works.md` L142).
- **Retained value:** DECOR itself — fully retained and load-bearing. Anchor routing (DECOR-X.9.1) motivated and bounded every Batch N unit (`Batch-N/FUGUE_BASELINE.md` §6 L166) and is the opening anchor of Batch O (`Batch-O/DECOR.md` L5).
- **Lost value:** The dedicated formalisation phase and Architect-only mutation authority. KNOWN gap in the suite since before Batch N: Phase 2 Interpretation "Not yet represented" (`FUGUE_COVERAGE_ANALYSIS.md` §2 L54–64). But Batch N/O produced **no** DECOR-formalisation failure: "DECOR mutation during execution (never needed)" (`Batch-N/SUCCESSOR_INPUTS.md` §5 L134); DECOR evolution flowed through reconciliation routing instead.
- **Current replacement:** Tranche DECOR authored at opening under verbatim authority (`fugue-tranche-open/SKILL.md` Phase 4–6); DECOR evolution via five-state reconciliation dispositions (`fugue-reconcile/SKILL.md`).
- **Recommendation:** **Keep As-Is.** The persona is retired; the DECOR function thrives. No Method A/B mechanism is missing (see §4, cleared items).

### A.3 Methodologist (conceptual)

- **v2.4 role:** Drafts methodology artefacts, templates, lifecycle rules; the meta-layer that evolves the methodology (`fugue/personas/README.md` L41–47; `fugue/docs/persona-creation-rules.md` L69–71).
- **Retained value:** The *need* is real and empirically demonstrated: 28 FM methodology findings accumulated during Batch N (`Batch-N/FUGUE_BASELINE.md` §7 L174–203), with a recorded promotion gate: "FM items are promoted into the four baseline models only after tranche reconciliation and baseline review — never during Batch N execution" (§7 L172).
- **Lost value:** **The owner.** The promotion gate's second condition has no performer: "the baseline review itself remains unperformed, and closure does not perform it (fugue-tranche-closure v1.0 promotes no methodology findings)" (`Batch-N/SUCCESSOR_INPUTS.md` §5 L124). Ratification promoted no FM item (`ratification-record.md` L121–136, via SUCCESSOR_INPUTS §2 row 12 L47). Batch O explicitly did not inherit the queue (O-R8, `Batch-O/DECOR.md` L19). Four lifecycle events (reconcile → ratify → close → open) passed the queue by.
- **Current replacement:** Inputs exist (FM queue, strength groups `BATCH_N_METHODOLOGY_REVIEW.md` §9 L312–357; nine unresolved questions §12 L420–442 — via SUCCESSOR_INPUTS §5 L126–134); the deciding step does not.
- **Recommendation:** **Add** a baseline-review procedure (§6, R1). Do not resurrect the persona — the need is one recorded session per tranche, not a standing role.

### A.4 Conductor (conceptual)

- **v2.4 role:** Orchestrates lifecycle, routing, metadata, dispatch (`fugue/contracts/README.md` L120–128); coordinates the Methodologist and Architect (`fugue/personas/conceptual/conductor-persona-instructions.md` L21–22).
- **Retained value:** Lifecycle sequencing — now carried by the skill suite itself; routing — carried by reconciliation's routing table, executed with zero UNKNOWN destinations (`reconciliation-report.md` §Confidence Assessment L300, via SUCCESSOR_INPUTS §2 L32).
- **Lost value:** Dispatch (copy-paste between conversations) — obsoleted, value ≈ 0.
- **Current replacement:** Skill phases + startup state reconstruction.
- **Recommendation:** **Keep As-Is.**

### A.5 Sponsor (contract-only; absent from persona index)

- **v2.4 role:** Defines preamble, intent, boundaries (`fugue/contracts/README.md` L120–128); Intake triggers "when the Sponsor provides the tranche preamble" (`fugue/contracts/conductor-contract.md` L313–314). Naming variance across persona documents was a recorded inconsistency (`FUGUE_COVERAGE_ANALYSIS.md` Appendix A8 L196–206).
- **Retained value:** Human intent authority — retained as the tech-lead authority model.
- **Lost value:** None.
- **Recommendation:** **Keep As-Is** (no action; the inconsistency died with the persona apparatus).

### A.6 Initiator (practical)

- **v2.4 role:** Produces the tranche preamble — mission, scope, boundaries, acceptance criteria (`fugue/contracts/conversation-orchestration.md` §2.1 L39–40); tranche bootstrap consumes the preamble plus Theme DECOR inheritance (`fugue/contracts/decor-specification.md` §9.4 L413–414).
- **Retained value:** The *function* — charter formation — is a genuine, still-live need. It is the deepest gap the skills lifecycle exposed (§4, C1).
- **Lost value:** The producer. The suite consumes charters at three tiers (`fugue-tranche-open/SKILL.md` L226–253) but **no skill produces a TIER-1 charter**: closure produces successor *inputs* and explicitly "does not … create successor tranches" (`fugue-tranche-closure/SKILL.md` L31–39; Phase 9 produces SUCCESSOR_INPUTS, L354). Batch N closed without one; Batch O opened on TIER-2 substitutes (`Batch-O/DECOR.md` L6) with the absence recorded as a negative confidence signal, −10, net 40 LOW (`Batch-O/session-log.md` §1 L23–29; §5 L257–270). The skill itself names the failure class: "If Tier 3 was used, the Phase 8 briefing must note the lifecycle gap: the predecessor closed without leaving a charter" (`fugue-tranche-open/SKILL.md` L252–253).
- **Current replacement:** TIER-2 documentary substitutes — functional but confidence-downgraded, and it forced an opening-time roadmap amendment (O-R2, `Batch-O/DECOR.md` L13) because the successor's identity had no charter to live in.
- **Recommendation:** **Add** a successor-charter formation procedure (§6, R2). The persona stays retired; the artefact is what's missing. (INFERRED from corpus structure: v2.4 itself had no named successor-charter artefact — the tranche artefact list is preamble, DECOR, Ticket Map, implementation, reconciliation, verification, closure (`fugue/README.md` L113–114) — so this gap predates the skills; the skills' tier system exposed it by creating demand nothing supplies.)

### A.7 Orchestrator (practical)

- **v2.4 role:** Implementation-phase orchestration and dispatch (`fugue/personas/README.md` L167–177).
- **Retained value:** Sequencing of implementation — retained in the work-unit model.
- **Lost value:** Dispatch; one-conversation-per-ticket instantiation.
- **Current replacement:** Work units with five-link traceability and a no-skip state machine; seven completions in Batch N (`Batch-N/FUGUE_BASELINE.md` §6 L167).
- **Recommendation:** **Keep As-Is.**

### A.8 Implementer (practical)

- **v2.4 role:** Executes tickets, produces evidence, preserves metadata (`fugue/contracts/README.md` L120–128).
- **Retained value:** All; strengthened. The Execution Model was exercised across five configurations including documentary (N7) and certified-surface (N6) forms (`Batch-N/FUGUE_BASELINE.md` §6 L168), with measured-fidelity validation throughout (§5 L142, L150, L152, L158).
- **Lost value:** None material.
- **Recommendation:** **Keep As-Is.**

### A.9 Auditor (practical)

- **v2.4 role:** Validates correctness, classifies drift, produces Reconciled DECOR (`fugue/contracts/README.md` L120–128) — authorship internally inconsistent with the Architect (Appendix A3, `FUGUE_COVERAGE_ANALYSIS.md` L196–206).
- **Retained value:** Verification and correction duties — retained by fugue-reconcile (dispositions, routing) plus execution-layer self-auditing: the N7 grounding matrix caught two verifier defects and a matching defect before any false verification was recorded (`Batch-N/FUGUE_BASELINE.md` §5 L154).
- **Lost value:** The drift taxonomy — never built in v2.4 either (four internally divergent counts: 7/8/10/11 — Appendix A4) and undemanded in Batch N/O.
- **Current replacement:** Reconciliation five-state dispositions; preserved-datapoint discipline (drift recorded, not silently fixed — §5 L156).
- **Recommendation:** **Keep As-Is**; drift taxonomy **No Action**.

### A.10 Verifier (practical)

- **v2.4 role:** Final verification phase (`fugue/personas/README.md` L167–177).
- **Retained value:** Validation-as-evidence — retained and transformed: oracle replay (4704/4704 field checks, `Batch-N/FUGUE_BASELINE.md` §5 L158), corpus-as-oracle fidelity (§5 L142), grounding matrices (§5 L154). Verification became per-unit declared gates instead of a separate lifecycle pass.
- **Lost value:** The separate pass — no loss observed; per-unit gates caught more, earlier.
- **Recommendation:** **Keep As-Is.**

### A.11 Interviewer role (commission focus; not a v2.4 persona)

- **Origin:** "interview" does not occur in the v2.4 corpus (grep-verified). The **skills invented** the interviewer: fugue-initialise's discovery interview, fugue-tranche-open's Phase 3 mandatory-questions interview (`fugue-tranche-open/SKILL.md` L332–340), fugue-reconcile's verbatim disposition-grant interview.
- **Retained value:** Interviews convert authority into verbatim records — proven: eleven verbatim disposition grants captured at Batch N reconciliation (`Batch-N/session-log.md` §7 L706–708) and 13 routing rows with 0 UNKNOWN (Verdict, `Batch-N/reconciliation-report.md` L355–365); verbatim A1/A2/A3 at Batch O opening.
- **Observed weakness:** Interview *defaults* can enter records as not-verbatim-confirmed residue — O-R6: "Recorded default, amendable while the tranche is open — not verbatim-confirmed" (`Batch-O/DECOR.md` L17).
- **Recommendation:** **Keep As-Is.** The default-residue class is closed by the charter-evaluation procedure (§6, R3), not by a new role.

### A.12 Governance compiler role (commission focus; not a v2.4 persona)

- **Origin:** "compiler" does not occur in the v2.4 corpus (grep-verified). The nearest v2.4 analogue is distributed: Conductor metadata/dispatch + evaluator enforcement + schema validation (`fugue/docs/why-this-works.md` L76–97, L146–164).
- **Retained value:** The function — compiling authority and evidence into deterministic records — is retained and **improved**: the suite compiles authority *verbatim* (grants, dispositions, rulings) rather than into schema-validated summaries.
- **Recommendation:** **Keep As-Is.**

### A.13 Which v2.4 apparatus was primarily bureaucracy

The commission's objective question (2), answered with evidence:

- **Operator-mediated copy-paste dispatch** (four-conversation model, `fugue/contracts/conversation-orchestration.md` §2) — existed to move reasoning between context windows. Its governance content (artefact-mediated handoff) survives; the mechanics are bureaucracy. Evidence: a single agent executed all seven Batch N units at equal or better governance fidelity (§5 L136–159).
- **One Implementer conversation per ticket** — same root cause; replaced by work units.
- **Persona index, persona contracts, persona-creation rules** (including worked examples of rejected personas, `fugue/docs/persona-creation-rules.md` §6 L274–305) — apparatus for maintaining personas as first-class entities. The v2.4 corpus's own inconsistencies (persona conflicts at bootstrap A2, Reconciled-DECOR authorship A3, Sponsor naming A8 — `FUGUE_COVERAGE_ANALYSIS.md` Appendix A L196–206) are symptoms of that weight. The suite replaced it with two behavioural mechanisms — recorded authority grants and hard skill prohibitions — at a fraction of the artefact surface.
- **Fixed persona-per-phase sequence** — replaced by skill phases; the record shows no phase was skipped, fabricated, or mixed (state machine with no skips, seven completions — §6 L167).

---

## 3. Required Question B — Context-Window Dependence

**v2.4's own rationale** (`fugue/docs/why-this-works.md`):

> Models are "not stable when asked to … mix architectural reasoning with implementation … maintain long, unbounded context … perform multiple reasoning modes simultaneously" (L10–17).
> "**AI performs best when it is given one type of reasoning at a time.**" (L36)
> Persona isolation is "the single biggest reason Fugue works" (Pillar 1, L60–72).

v2.4 fused two claims:

1. **The concern (still substantially true):** unbounded mixed-reasoning context degrades behaviour — drift, hallucination, invariant loss.
2. **The mechanism (obsolescent):** therefore isolate reasoning into separate conversations, dispatched by an operator, one per ticket.

**Does the value survive modern context capacity?** The concern survives — context is large but not infinite. Batch N hit the limit *three times*: compaction-handoff resumptions N.8, N.9, N.10, during which handoff-provided locators required re-verification and one **false handoff claim was falsified by direct read** (`Batch-N/FUGUE_BASELINE.md` §3 L108; §5 L157; FM-6/FM-25 §7 L181, L200). But the modern answer is not persona-per-conversation; it is **artefact-mediated handoff with resumption discipline inside one context** — exactly what the governance core already prescribes.

**Empirical verdict from Batch N:** one agent, one context, seven units, five execution configurations, two simultaneous open decision forks (N7) — and the failure modes persona isolation guarded against were caught by record discipline instead:

- drift → locator verification at point of use, three drifts caught and disclosed (§5 L145);
- hallucination → handoff-claim falsification (§5 L157) and evidence-artefact anti-transcription (§5 L152; FM-16 L191);
- invariant loss → five-link audits intact, append-not-replace near-miss corrected before further writes (§5 L134);
- governance/execution mixing → separation principle held: "RECONCILED was never self-declared" (§6 L168); reconcile never produces capability conclusions (`fugue-reconcile/SKILL.md` L533–543); closure never self-authorises (`fugue-tranche-closure/SKILL.md` L436–437).

Governance load scaled with certified-surface interaction, not with session length or unit size (§5 L141) — i.e., the quantity persona isolation tried to bound is bounded in the suite by *authority surface*, not context partitioning.

**Conclusion (Question B).** Persona-as-separate-conversation was a context-window technology. Its value has been absorbed and improved by: governance-core discipline (evidence ladder, mutation discipline, conflict surfacing), skill-scoped phases with hard prohibitions, verbatim capture of authority, and artefact-mediated resumption. No persona value was lost that modern context capacity and the discipline layer do not cover. The one surviving lesson — that compaction creates a handoff trust boundary — is already encoded as FM-6/FM-25 and flows through the baseline review (§6, R1).

---

## 4. Required Question C — Empirically Exposed Lifecycle Gaps

Five gaps have concrete Batch N/O evidence. Each is stated with the failure that exposes it.

### C1 — Successor-charter formation (TIER-1 producer)

- Batch N closed without leaving a successor charter; the absence was recorded as a negative confidence signal (`Batch-O/session-log.md` §1 L23–29): "No TIER-1 successor charter exists (Batch N closed without leaving one); recorded as a negative confidence signal."
- Opening scored −10 for the missing charter and netted **40 (LOW)** (`Batch-O/session-log.md` §5 L257–270); charter provenance fell to TIER-2 (`Batch-O/DECOR.md` L6).
- The substitute path forced governance work at opening that a charter would have front-loaded: roadmap amendment with separate recorded authority required for the replaced scope (O-R2, `Batch-O/DECOR.md` L13); successor identity recorded as "TBD by tech lead at closure" with no artefact to carry it (`Batch-N/SUCCESSOR_INPUTS.md` §8 L162).
- The producer/consumer asymmetry is structural: tranche-open consumes Tier 1 (+15 — `fugue-tranche-open/SKILL.md` L230–233, L683–684); nothing produces it (closure's Phase 9 produces successor *inputs*, `fugue-tranche-closure/SKILL.md` L354; closure "does not … create successor tranches", L38).

### C2 — Charter evaluation at the first work session

- Closure criteria entered Batch O as a recorded default: O-R6 "TBD at the first work session (charter evaluation) … Recorded default, amendable while the tranche is open — not verbatim-confirmed" (`Batch-O/DECOR.md` L17).
- O1–O8 work-unit recommendations are explicitly non-binding pending charter evaluation (L62–64); deferred routing rows 1–2 were routed to "charter evaluation" as a destination with no procedure behind it (L93–94); the interaction between the A1 execution authorisation and the coverage-before-activation constraint awaits the same session (L78).
- Batch O conducted the session organically (O-R6/O-R8 discipline held), but nothing owns it: tranche-open's Phase 8 briefing can *note* the obligation; no skill or procedure defines the session's inputs, outputs, or verbatim-confirmation standard.

### C3 — Post-reconciliation baseline review (methodology promotion)

- The FM queue (28 items) and nine unresolved methodology questions have a recorded destination — "post-reconciliation baseline review (routing row 12)" (`Batch-N/SUCCESSOR_INPUTS.md` §2 L47; §5 L124–134) — and no owner: "the baseline review itself remains unperformed, and closure does not perform it" (§5 L124); "Baseline review now due" (§8 note 5, L166); Batch O explicitly does not carry the queue (O-R8, `Batch-O/DECOR.md` L19).
- Seven findings sit in the strong group with three-plus cross-unit frequency (FM-1, FM-4, FM-5, FM-6+FM-25, FM-7, FM-14, FM-8 — §5 L128) and remain unpromoted while Batch O re-exposes the same patterns.
- The Methodologist persona held this function in v2.4; the suite distributed the inputs and dropped the decider (§2, A.3).

### C4 — Status authority point (FM-1)

- Unit status was asserted at three locations (header, §1, §12) requiring manual multi-point synchronisation — observed at every transition across all seven units, assessed "manual and drift-prone" (`Batch-N/FUGUE_BASELINE.md` §3 L101; §4 L125).
- FM-1 proposes designating one status authority point with other mentions as projections (§7 L176); it is in the strong group (SUCCESSOR_INPUTS §5 L128) and unpromoted.

### C5 — Evidence-session bundle (FM-7)

- Locator verification, surface mapping, transcript capture, §7/§10 updates, §12 mutation entries — executed twice per unit across all seven units (`Batch-N/FUGUE_BASELINE.md` §3 L102; FM-7 §7 L182 "future skill candidate").
- The bundle is what *caught* the failures: handoff-provided locator drift found three times and one falsified handoff claim (§4 L129); derived-locators wrong 4/4 until direct read (§4 L130); 21/52 grounding claims initially failing on path resolution (§4 L131).
- The bundle's informality produced its own failure: FM-24 — the v1.5 baseline update skipped a §0 row and an FM-7 evidence cell until caught (§7 L199).

### Checked and cleared — commission focus areas that are NOT gaps

| Focus area | Evidence | Verdict |
|---|---|---|
| **Charter formulation (Method A/B / DECOR grounding)** | v2.4's mechanism (Architect selects grounding strategy — `fugue/docs/why-this-works.md` L182–195) is unimplemented (`FUGUE_COVERAGE_ANALYSIS.md` §2 L54–64), yet DECOR grounding occurred throughout Batch N/O via anchor routing with zero interpretation-phase failures and "DECOR mutation during execution (never needed)" (`Batch-N/SUCCESSOR_INPUTS.md` §5 L134) | **No action** — gap not exposed |
| **Authority formation / discovery** | Five-state preconditions + verbatim grants at opening; verbatim disposition-grant interview at reconciliation; 13 routing rows, 0 UNKNOWN (`Batch-N/SUCCESSOR_INPUTS.md` §2 L32); Batch O A1/A2/A3 verbatim. Residual: destinations pointing at "charter evaluation" (rows 1–2, `Batch-O/DECOR.md` L93–94) | **Covered by C2's procedure** |
| **Capability planning / assessment production** | Reconcile deliberately recommends-but-never-produces (`fugue-reconcile/SKILL.md` L533–543); the assessment was authored in the HITL process; closure consumed it as a Tier 7 mandatory input (`fugue-governance/tranche-closure-input-contract.md` L186–187); Batch O consumed its findings as the opening basis (`Batch-O/session-log.md` §1 Basis row) | **No action** — the recommend → produce → consume chain held; a production skill would erode the authority separation the suite enforces |
| **Ratification record production** | Ran cleanly outside the skills (verbatim; declined inappropriate promotions — `Batch-N/ratification-record.md` L104–119, L121–136); closure consumed it as Tier 6 | **No action** |
| **Ticket loop** (O3) | Execution model + work units absorbed it across five configurations incl. a documentary unit; no lifecycle change was needed (`Batch-N/FUGUE_BASELINE.md` §6 L168) | **No action** |
| **Schema/envelope lint** (O1 remainder, O7) | No observed failures attributable to missing lint; locator drift was caught by grounding discipline (§4 L129–131) | **No action** — revisit only on Batch O evidence |
| **Drift taxonomy** (O6) | Blocked in v2.4 by internal divergence (Appendix A4); zero demand observed | **No action** |
| **Project/branch/theme bootstrap** (O8), **migration** (O9) | Low cadence; v2.4 frozen (`fugue/README.md`) | **No action** |

---

## 5. Required Question D — Gap Classification

| # | Gap | Classification | Rationale |
|---|---|---|---|
| C1 | Successor-charter formation | **Procedure + contract change** (closure output-contract annex) | One producer step appended to closure Phase 9; authority approval stays with the human (closure "may not self-authorise" — `fugue-tranche-closure/SKILL.md` L436–437; closure does not create successor tranches, L38). Tranche-open needs no change — it already consumes TIER-1 (`fugue-tranche-open/SKILL.md` L230–233). Not a new skill: one artefact, once per tranche. |
| C2 | Charter evaluation | **Procedure** | A first-work-session obligation on the execution side; produces verbatim-confirmed closure criteria, a confirmed work-unit list, and dispositions for deferred rows. No skill boundary is crossed. |
| C3 | Baseline review | **Procedure** | A once-per-tranche review session with defined inputs (FM queue, strength groups, unresolved questions) and outputs (promotion decisions into the four baseline models, or explicit deferral). Not a skill: single-cadence, authority-adjacent, and the review decides *methodology*, which the suite deliberately never self-authorises. |
| C4 | Status authority point (FM-1) | **Contract change** (work model) — adopted **via the baseline review** | FM-1 is a work-model amendment. The recorded promotion gate says FM decisions occur at the baseline review, never in closure artefacts or ad hoc (`Batch-N/SUCCESSOR_INPUTS.md` §5 L124); this analysis respects that gate and recommends the adoption, not a bypass. |
| C5 | Evidence-session bundle (FM-7) | **Procedure** (work model §9) — adopted via the baseline review; **fugue-verify skill deferred** | The bundle is currently manual, effective, and informally specified. Recording it as procedure captures the value at near-zero cost. A fugue-verify skill is the only *defensible* new skill candidate (FM-7 names it; `FUGUE_COVERAGE_ANALYSIS.md` O1 rated it P1), but its decision should await Batch O frequency evidence — adding it now would be premature surface area. |

Nothing observed in Batch N/O classifies as a **methodology change** or a **new lifecycle stage**: the models absorbed every novel unit shape (documentary, dual-fork, certified-surface) without lifecycle modification (`Batch-N/FUGUE_BASELINE.md` §6 L168; post-tranche observation noted at N7 that the stage list does not contemplate documentary units — §5 L156 — a labelling note for the baseline review, not a stage gap).

---

## 6. Required Question E — Minimum Additions

**Three procedures + one contract annex + two gated promotions. Zero new skills. Zero new personas. Zero lifecycle stages.**

| # | Addition | Form | Where it lives |
|---|---|---|---|
| R1 | **Baseline-review procedure** | Procedure (one page) | `fugue-governance/procedures/baseline-review.md` — precedent: `fugue-governance/tranche-closure-input-contract.md` already lives as a governance-side contract file |
| R2 | **Successor-charter formation procedure** | Procedure + closure output-contract annex | Closure Phase 9 extension producing `<BRANCH>-<TRANCHE>-SUCCESSOR-TRANCHE-CHARTER.md` as a **draft for authority approval**; annex added to the closure output contract; tranche-open unchanged |
| R3 | **Charter-evaluation procedure** | Procedure (one page) | `fugue-governance/procedures/charter-evaluation.md`; tranche-open's Phase 8 briefing gains a pointer when charter evaluation is an open obligation |
| R4 | Status authority point (FM-1) | Contract change | Work model amendment — **promoted at the first baseline review (R1), not by this document** |
| R5 | Evidence-session bundle (FM-7) | Procedure | Work model §9 — **promoted at the first baseline review (R1)**; fugue-verify skill decision deferred to Batch O reconciliation |

Ordering and dependency: R1 unblocks R4 and R5 (the recorded promotion gate, `Batch-N/SUCCESSOR_INPUTS.md` §5 L124). R2 and R3 are independent of R1 and can be adopted immediately — both close gaps that Batch O is *currently exposed to* (O-R6 defaults; the next closure).

**Deliberately not added** (skill-explosion / persona-proliferation avoidance, per commission): personas of any kind; fugue-verify now; fugue-decor-derive (O2); fugue-ticket-loop (O3); schema/envelope lint (O1 remainder, O7); drift classifier (O6); project bootstrap (O8); migration tooling (O9); a ratification skill; a capability-assessment production skill; any new lifecycle stage.

---

## 7. Required Question F — Failure or Risk Prevented by Each Recommendation

**R1 — Baseline-review procedure.** Prevents recurrence of the observed failure in which the 28-item FM queue and nine unresolved questions passed through four lifecycle events (reconciliation, ratification, closure, Batch O opening) with no owner and no performance (`Batch-N/SUCCESSOR_INPUTS.md` §5 L124; §8 note 5 L166; `Batch-O/DECOR.md` O-R8 L19). Secondary: prevents FM-24-class omission failures recurring in the baseline record itself (`Batch-N/FUGUE_BASELINE.md` §7 L199); prevents strong findings (three-plus cross-unit frequency — §5 L128) from accumulating into Batch O while it re-exposes the same patterns.

**R2 — Successor-charter formation.** Prevents: the −10 charter confidence signal and 40-LOW opening observed at Batch O (`Batch-O/session-log.md` §5 L257–270); the recorded absence "No TIER-1 successor charter exists (Batch N closed without leaving one)" (§1 L23–29); the opening-time roadmap amendment class — governance work forced onto the opening because the successor's mandate had no purpose-formed artefact (O-R2, `Batch-O/DECOR.md` L13); successor identity left "TBD by tech lead at closure" with nothing to carry it (`Batch-N/SUCCESSOR_INPUTS.md` §8 L162). Risk class if unaddressed: every closure→opening transition inherits a −10 starting position and re-derives the mandate from substitutes.

**R3 — Charter-evaluation procedure.** Prevents: closure criteria entering the tranche as "TBD … not verbatim-confirmed" and being settled mid-execution (O-R6, `Batch-O/DECOR.md` L17); work-unit recommendations remaining non-binding with ordering unresolved through execution (L62–64); deferred routing rows landing in a destination with no defined procedure (L93–94); ad-hoc disposition of the A1-lift × coverage-before-activation interaction (L78). Risk class: unverifiable exit criteria discovered at reconciliation — the exact failure the O-R6 default defers.

**R4 — Status authority point (FM-1).** Prevents recurrence of three-point manual status synchronisation at every transition — 7/7 units, assessed "manual and drift-prone" (`Batch-N/FUGUE_BASELINE.md` §3 L101; §4 L125). Risk class: status divergence between header/§1/§12 becoming a false record at audit time.

**R5 — Evidence-session bundle (FM-7).** Prevents recurrence of: handoff-provided locator drift (found three times) and one falsified handoff claim (`Batch-N/FUGUE_BASELINE.md` §4 L129); derived-locator failures 4/4 before correction (§4 L130); evidence-cell omissions in record updates (FM-24, §7 L199); per-unit reinvention variance of the bundle (§3 L102). Risk class: an informal-but-critical procedure degrading silently as unit shapes diversify.

---

## 8. Recommended Additions

### R1 — Baseline-review procedure

- **Benefit:** Closes the only genuinely unowned stage the skills lifecycle exposed; converts the FM queue from accumulating risk into disposed decisions; unblocks the FM-1 and FM-7 promotions through the recorded gate.
- **Complexity cost:** Low. One procedure page; one review session per tranche; no skill code.
- **Alternative considered:** A `fugue-methodologist` micro-skill — rejected (persona proliferation for a single-cadence event). Promoting FM items directly in this document — rejected (bypasses the recorded promotion gate, `Batch-N/SUCCESSOR_INPUTS.md` §5 L124). Extending fugue-tranche-closure to perform the review — rejected (closure explicitly does not promote findings, `fugue-tranche-closure/SKILL.md` L37; overloading closure would blur its historical-interpretation mandate).
- **Recommendation:** **Add.**

### R2 — Successor-charter formation procedure

- **Benefit:** Raises every successor opening from TIER-2/+5 to TIER-1/+15 (`fugue-tranche-open/SKILL.md` L683–684); the mandate is formed once, at closure, with full tranche context — instead of being reconstructed from substitutes at opening under lower confidence; eliminates the O-R2-class opening amendments.
- **Complexity cost:** Low–medium. Charter-draft template as a closure Phase 9 annex; one explicit authority approval step between closure and opening (consistent with the recorded authority model — closure never self-authorises, `fugue-tranche-closure/SKILL.md` L436–437). Tranche-open requires no change.
- **Alternative considered:** A new `fugue-charter` skill — rejected (one artefact, once per tranche: skill explosion). Leaving it to TIER-3 user-supplied mandate — rejected (that is the low-confidence path just observed; TIER-3 also forces the Phase 8 "lifecycle gap" disclosure, `fugue-tranche-open/SKILL.md` L252–253). A standalone tranche-open-side authoring step — rejected (mandate formation belongs with the tranche's own closure evidence, not with the successor's opening machinery).
- **Recommendation:** **Add.**

### R3 — Charter-evaluation procedure

- **Benefit:** Converts O-R6-style recorded defaults into verbatim-confirmed criteria before execution; binds recommendations; dispositions deferred rows at a defined moment with a defined output.
- **Complexity cost:** Low. One procedure page. Batch O already performed the session organically — the procedure formalises what the tranche had to improvise.
- **Alternative considered:** A new lifecycle stage between opening and execution — rejected (heaviest instrument for a one-session need; Batch N absorbed novel shapes without lifecycle change, `Batch-N/FUGUE_BASELINE.md` §6 L168). Folding it into tranche-open Phase 8 — insufficient (the briefing can list the obligation but cannot own the session, which belongs to execution under the charter's own authority).
- **Recommendation:** **Add.**

### R4 — Status authority point (FM-1 promotion)

- **Benefit:** Removes the highest-frequency execution friction observed in Batch N (7/7 units).
- **Complexity cost:** Trivial — one rule in the work model; other status mentions become projections.
- **Alternative considered:** Automation/scripting the sync — rejected (mutation discipline and the no-commit posture; mechanical record-mutation tooling is the git-as-governance class the coverage analysis already excluded from skills).
- **Recommendation:** **Add — via the baseline review.**

### R5 — Evidence-session bundle (FM-7 promotion)

- **Benefit:** Stabilises the strongest cross-unit execution pattern; reduces locator-drift, claim-falsification, and omission recurrence; makes the bundle auditable instead of customary.
- **Complexity cost:** Low — record the bundle steps as a work-model §9 procedure.
- **Alternative considered:** Building `fugue-verify` now — deferred, not rejected: FM-7 names it and O1 rated it P1 (`FUGUE_COVERAGE_ANALYSIS.md` L164–174), but Batch N evidence shows the manual bundle succeeding; the skill decision should wait for Batch O frequency evidence. A dedicated lint tool — rejected (same reasoning as R4's alternative).
- **Recommendation:** **Add as procedure — via the baseline review; fugue-verify decision deferred to Batch O reconciliation.**

---

## 9. Verdicts — Keep As-Is / Add / Remove

Verdict scale: **Keep As-Is** = no change to the suite (concept stays retired/unimplemented, or the current mechanism stands). **Add** = implement per §6/§8. **Remove** = strip from the suite.

| Concept | Origin | Verdict | Basis |
|---|---|---|---|
| Curator persona | v2.4 | **Keep As-Is** (retired) | Authority moved to recorded human acts — auditable and stricter (§2 A.1) |
| Architect persona | v2.4 | **Keep As-Is** (retired) | DECOR survives; mutation flows through grants + reconciliation routing (§2 A.2) |
| Methodologist persona | v2.4 | **Keep As-Is** (retired) | The *need* is addressed by the R1 Add, not by a role (§2 A.3) |
| Conductor persona | v2.4 | **Keep As-Is** (retired) | Sequencing → skill phases; routing → reconciliation table (§2 A.4) |
| Sponsor | v2.4 contracts | **Keep As-Is** | = tech-lead authority; naming inconsistency died with the persona system (§2 A.5) |
| Initiator persona | v2.4 | **Keep As-Is** (retired) | Its *function* is the R2 Add (§2 A.6) |
| Orchestrator persona | v2.4 | **Keep As-Is** (retired) | Absorbed by work units (§2 A.7) |
| Implementer persona | v2.4 | **Keep As-Is** (retired) | Absorbed and strengthened (§2 A.8) |
| Auditor persona | v2.4 | **Keep As-Is** (retired) | Retained by reconcile + self-auditing evidence tooling (§2 A.9) |
| Verifier persona | v2.4 | **Keep As-Is** (retired) | Per-unit declared gates outperformed the separate pass (§2 A.10) |
| Persona separation (per-conversation mechanism) | v2.4 | **Keep As-Is** (retired) | Context-window technology; discipline layer covers the concern (§3) |
| Interviewer function | Skills-era invention | **Keep As-Is** | Proven verbatim capture; default-residue class closed by R3 (§2 A.11) |
| Governance-compiler function | v2.4 analogue → skills phases | **Keep As-Is** | Improved to verbatim compilation (§2 A.12) |
| **Charter formation** | v2.4 function, missing producer | **ADD (R2)** | C1 evidence: −10 / 40-LOW Batch O opening |
| **Successor planning (SUCCESSOR_INPUTS)** | Skills | **Keep As-Is** | Worked; R2 adds the missing charter half (§2 A.6) |
| **Charter evaluation** | Skills-era obligation, unowned | **ADD (R3)** | C2 evidence: O-R6 "not verbatim-confirmed" |
| **Baseline review / methodology promotion** | Recorded gate, no owner | **ADD (R1)** | C3 evidence: ownerless 28-item queue across four lifecycle events |
| Status authority point (FM-1) | Batch N finding | **ADD (R4, via review)** | C4 evidence: 7/7 units three-point sync |
| Evidence-session bundle (FM-7) | Batch N finding | **ADD (R5, via review, as procedure)** | C5 evidence: drift ×3, false claim ×1, omissions |
| fugue-verify skill | FM-7 / O1 candidate | **Keep As-Is** (deferred) | Manual bundle succeeding; decide on Batch O frequency (§8 R5) |
| DECOR grounding (Method A/B) | v2.4 | **Keep As-Is** (unimplemented) | Gap not exposed: zero interpretation-phase failures (§4 cleared) |
| DECOR as semantic anchor | Both | **Keep As-Is** | Load-bearing in every unit (§2 A.2) |
| Authority formation (verbatim grants, five-state preconditions) | Skills | **Keep As-Is** | Proven; residual absorbed by R3 (§4 cleared) |
| Tranche opening (fugue-tranche-open) | Skills | **Keep As-Is** | Proven (Batch O verbatim A1/A2/A3); gains a TIER-1 producer via R2 |
| Reconciliation (fugue-reconcile) | Skills | **Keep As-Is** | First run clean: 33-row inventory (L95–131), 13 routing rows, 0 UNKNOWN (Verdict L355–365) — `Batch-N/reconciliation-report.md` |
| Closure (fugue-tranche-closure) | Skills | **Keep As-Is** | 14 phases held; never-self-authorise held; gains R2 annex |
| Capability assessment production | HITL + recommend-never-produce | **Keep As-Is** | Chain held end-to-end (§4 cleared) |
| Ratification record production | HITL process | **Keep As-Is** | Ran verbatim; declined inappropriate promotions (§4 cleared) |
| Ticket loop | v2.4 | **Keep As-Is** (unimplemented) | Absorbed by execution model (§4 cleared) |
| Schema/envelope lint | v2.4 / O1, O7 | **Keep As-Is** | No attributable failures (§4 cleared) |
| Drift taxonomy | v2.4 | **Keep As-Is** (unimplemented) | Internally divergent in v2.4; zero demand (§4 cleared) |
| Project/branch/theme bootstrap | v2.4 | **Keep As-Is** (unimplemented) | Low cadence (§4 cleared) |
| Migration tooling | v2.4 | **Keep As-Is** (unimplemented) | v2.4 frozen (§4 cleared) |

**Remove verdicts: none.** The decision rule's inverse applies: removal requires demonstrated harm in Batch N/O, and none was observed. Every suite component that ran, ran cleanly; the only defects recorded were execution-layer findings already captured in the FM queue.

---

## 10. Decision-Rule Compliance

- Every **Add** traces to a concrete recorded failure or risk from Batch N/O (§7): R1 ← ownerless FM queue (`SUCCESSOR_INPUTS.md` §5 L124); R2 ← −10/40-LOW opening (`Batch-O/session-log.md` §5 L257–270); R3 ← O-R6 not-verbatim-confirmed (`Batch-O/DECOR.md` L17); R4 ← 7/7-unit sync friction (`FUGUE_BASELINE.md` §3 L101); R5 ← locator drift ×3 + falsified claim (`FUGUE_BASELINE.md` §4 L129).
- No v2.4 concept was preserved for heritage reasons: the nine personas are all retired; Method A/B, the ticket loop, the drift taxonomy, bootstrap, migration, and the persona apparatus are all explicitly left unimplemented (§9).
- No persona is resurrected; no new skill is added; no lifecycle stage is created. The total addition is three one-page procedures, one contract annex, and two promotions routed through the suite's own recorded gate.
- The checked-and-cleared list (§4) records where v2.4 concepts were deliberately *not* missed, so this analysis is falsifiable against Batch O evidence rather than merely affirmative.
