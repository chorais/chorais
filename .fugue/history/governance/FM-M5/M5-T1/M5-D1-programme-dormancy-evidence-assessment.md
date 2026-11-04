# M5-D1 — Programme Dormancy Evidence Assessment

## FM-M5 / M5-T1 — Lifecycle Extension Evaluation

---

# Document Metadata

| Field | Value |
|---------|---------|
| Programme | FM-M5 |
| Tranche | M5-T1 |
| Deliverable | M5-D1 — Programme Dormancy Evidence Assessment (mandatory) |
| Status | COMPLETE — evidence assessment; renders no authority outcome |
| Authority Basis | FM-M5-T1 Opening Commission; DECOR-FM-M5.T1; FM-M5 Authority Guidance AG-M5-1…AG-M5-7 (issued by programme authority, 2026-11-03) |
| Primary Evidence Source | ADR-GOV — consumed as evidence only (R1) |
| Assessment Date | 2026-11-03 |
| Confidence | 88 (HIGH — arithmetic §11) |

---

# 1. Assessment Summary

The corpus demonstrates a genuine lifecycle gap (EA-01: YES). Four programme/tranche states are observed — OPEN·ACTIVE-TRANCHE, OPEN·INTER-TRANCHE, TRANCHE CLOSED, PROGRAMME CLOSED/RETIRED — and none represents a programme that is valid, restartable, evidence-preserving and queryable yet has no authorised work and no planned tranche. ADR-GOV currently occupies exactly this condition inside the INTER-TRANCHE state, whose observed corpus semantics are "between tranches, successor pending" — semantics ADR-GOV's condition does not match.

Existing Fugue artefacts already carry most of the required information (AG-M5-3 honoured): closure carry-forward records, programme records, working-state markers and the ECOS `prior-tranche.md` inter-tranche reference each answer parts of the queryability requirement. None of them, alone or in combination, provides (a) the parked-state semantics, (b) explicit restart conditions, or (c) a single machine-readable queryability surface — which is why this session's own programme-open discovery required multi-record corpus reconstruction.

The evidence supports a minimal extension (EA-07 / AG-M5-1): **one new state (DORMANT), two transitions (enter/exit), two record types (PROGRAMME-DORMANCY-01, PROGRAMME-RESTART-01)**, with:

- **REACTIVATED is not a state** — observed revival behaviour (recommendation→consumption loop, n≥2) is a transition implemented by an authority act and evidenced by a record (AG-M5-5 honoured).
- **RETIRED is distinct from DORMANT and requires no new mechanism** — retirement is already implemented by the programme-close path (HITL-3 precedent: completion authority + determination + archive + retirement declaration) (AG-M5-4 honoured).
- **Queryability is the design driver** — the dormancy record must standalone answer "what were we doing / why did this stop / can it restart / what remains unresolved / what governance applies / what was the last decision" in one read, consuming all detail by reference (AG-M5-2 honoured).
- **The model is general** — entry criteria are objective, state-marker-based conditions, not ADR-GOV-specific facts (AG-M5-6 honoured).

Determination candidate for M5-D3: **PARTIALLY ADOPT (AO-02)** — a limited extension; reactivation and retirement resolve to non-state constructs and the existing programme-close path respectively. A REJECT conclusion was tested and does not hold on current evidence (AG-M5-7 honoured; §6.4). The determination is M5-D3's to render; this assessment renders evidence only.

---

# 2. Method and Evidence Population

Fresh verification from source was performed this session for every load-bearing claim; no citation was accepted solely because it appeared in a programme artefact.

| # | Evidence | Locator | Verified |
|---|----------|---------|----------|
| E1 | ADR-GOV post-T4 condition: marker CLOSED, prose records OPEN/INTER-TRANCHE, next decision reserved to authority, "no successor tranche is opened or authorised by this record" | `.fugue/state/adr-gov/active-tranche.md` L9–23 | Yes (read) |
| E2 | T4 closure act: "The open-question population is 39 ACTIVE. The next constitutional decision … is reserved to the programme authority. This act opens nothing." | `.fugue/history/governance/ADR-GOV/ADR-GOV-T4/ADR-GOV-T4-CLOSURE-01.md` §7 (L155–156) | Yes (grep) |
| E3 | T4 closure programme-state transition block: ADR-GOV STATUS = OPEN, STATE = INTER-TRANCHE | ADR-GOV-T4-CLOSURE-01.md §8 (L171–177) | Yes (grep) |
| E4 | Programme-state model inventory: INTER-TRANCHE observed 3×, ACTIVE 4×, no new state type; state model {OPEN·ACTIVE-TRANCHE, OPEN·INTER-TRANCHE} | `.fugue/history/governance/ADR-GOV/ADR-GOV-T4/ADR-GOV-T4-Programme-Governance-Evidence-Assessment.md` §2 X-5 | Yes (grep) |
| E5 | Recommendation→opening consumption loop observed at second instance (T3-D4/DG-02 consumption; T4 opening commission consumption) | T4-Programme-Governance-Evidence-Assessment.md §2 X-2 | Yes (grep) |
| E6 | Retirement precedent: HITL-3 retired 2026-10-14 — completion authority AUTHORISED_COMPLETE_WITH_ROUTED_DEBT, determination COMPLETE, eligibility checks PC-1…PC-4, archive, retirement declaration "retired from active programme status to historical programme status" | `.fugue/state/programme-close-report.md` §Programme Retirement Declaration, §Closure Eligibility Checks | Yes (read) |
| E7 | Inter-tranche single-surface precedent: ECOS `prior-tranche.md` — "Authoritative inter-tranche reference, created at fugue-tranche-closure v1.1 Phase 13 (state retirement)" | `.fugue/state/prior-tranche.md` L1–3 | Yes (read) |
| E8 | ADR-GOV state domain contains no inter-tranche/dormancy reference artefact — only active-tranche.md (CLOSED), programme-inputs.md, programme-open-report.md, tranche-decor.md, tranche-map.md, tranche-open-report.md | `.fugue/state/adr-gov/` listing (this session) | Yes (listed) |
| E9 | Five-state taxonomy (MET/PENDING-DECISION/PAUSED/UNMET/UNKNOWN) is a tranche-entry precondition construct, not a programme lifecycle state | `.fugue/FUGUE_ARCHITECTURE_V1.md` §7 (L152–154) | Yes (read) |
| E10 | No programme-lifecycle DORMANT state exists anywhere in `.fugue/` — every DORMANT/parked occurrence refers to code estates, runtime object states, or dormant-skill posture (fresh grep this session; corroborates inputs-report scan) | Corpus grep "DORMANT\|parked programme\|dormant programme" over `.fugue/**/*.md` (this session); `.fugue/state/fm-m5/programme-inputs.md` §7 | Yes (grep) |
| E11 | Reconstruction cost is observed, not hypothetical: FM-M5 programme-open required exhaustive multi-corpus discovery (governance corpus, state root, FM-M4 closure records) to establish ADR-GOV's condition and the absence of routing | `.fugue/state/fm-m5/programme-inputs.md` §1–§8; `.fugue/state/fm-m5/programme-open-report.md` §3–§4 | Yes (read) |
| E12 | T4 closure carry-forward record CF-A…CF-F: classed carry-forward form with per-class ownership and destination (39 questions, IC-A…IC-E, 0106 territory, residual risks, irregularities, lesson lineage) | ADR-GOV-T4-CLOSURE-01.md §4 (per closure commission Carry-Forward Record CF-A…CF-F structure); commission text this session | Yes (grep §1) |
| E13 | Working-state markers are Priority-1 machine-consumed evidence for Fugue skills; reconcile requires an ACTIVE marker, tranche-open STOPs on an ACTIVE marker | `.agents/skills/fugue-reconcile/SKILL.md` Fundamental Rules L81–82; `.agents/skills/fugue-tranche-open/SKILL.md` Fundamental Rules L108–109 | Yes (grep) |
| E14 | ADR-GOV successor recommendation is recorded and non-binding: ADR-GOV-0106 REQUIRE ADDITIONAL EVIDENCE (DG-04) | ADR-GOV-T4-CLOSURE-01.md §5; `.fugue/state/adr-gov/active-tranche.md` L31–34 (DG-04 rendered) | Yes (read) |

Consumed by reference (not re-verified, governance dependencies): ADR-GOV-0101…0105 lifecycle chains; FM-M4-CLOSURE-01 §5/§7/§9; fugue-governance core v1.5.

---

# 3. Observed Lifecycle Population

## 3.1 Observed states

| State | Observed instances | Evidence |
|-------|--------------------|----------|
| OPEN · ACTIVE-TRANCHE | 8 (ECOS-A…D; ADR-GOV-T1…T4; HITL-3 batches; FM-M4; M5-T1 now) | E4; FM-M5 opening records |
| OPEN · INTER-TRANCHE | ≥4 (ECOS post-D; ADR-GOV post-T1, T2, T3, T4) | E3; E4 |
| TRANCHE CLOSED | All closed tranches (T1–T4, ECOS-A…D, Batch P, FM-M4) | E4; closure records |
| PROGRAMME CLOSED/RETIRED | 1 (HITL-3, 2026-10-14) | E6 |

## 3.2 Observed transitions (all authority acts)

```text
(inter-tranche)  →  ACTIVE-TRANCHE      tranche-open under authorised commission  (many)
ACTIVE-TRANCHE   →  (inter-tranche)     closure act                               (many)
(inter-tranche)  →  PROGRAMME CLOSED    programme-close path                      (1: HITL-3)
```

Every observed state change is an authority act recorded in programme records. No self-executing transition exists in the corpus (E1–E3, E6).

## 3.3 Observed queryability artefacts

| Artefact | Answers (of DQ-04's seven questions) | Limitation |
|----------|--------------------------------------|------------|
| `active-tranche.md` working-state marker | current-tranche status | Closed markers carry only prose notes; no parked-state semantics |
| `prior-tranche.md` (ECOS) | what were we doing · why stopped · what remains (by reference) | Exists only where closure's state retirement created it (E8: ADR-GOV has none); written from the closing tranche's perspective; no restart conditions; no state semantics |
| Closure carry-forward records (CF-A…CF-F) | what remains unresolved · destinations | Split across successive closure acts (T3's and T4's both carry CF records); not a current-state surface |
| Programme record / programme map / completion model | what governance applies · planned topology | Durable history, not current state; requires replay to reconcile against reality |
| Closure successor recommendations (e.g. DG-04) | can it restart (implicitly) | Conditions implicit and scattered; non-binding by design |

No observed artefact records the fact "this programme is parked: no authorised work, no planned tranche, restart conditions X" as a first-class, machine-readable state (E8, E10).

---

# 4. Dormancy Assessment (EA-01, TO-01)

## 4.1 The gap, demonstrated on the ADR-GOV test case

```text
Fact:     ADR-GOV is OPEN / INTER-TRANCHE with no authorised work and no planned
          tranche; the next constitutional decision is reserved to the authority
          (E1, E2, E3).
Fact:     INTER-TRANCHE's observed corpus semantics are "between tranches,
          successor pending" — every prior instance was a waypoint between an
          executed tranche and an identified next step (E4, E5, E7).
Fact:     ADR-GOV's inter-tranche condition is recorded only as prose notes inside
          a CLOSED tranche marker and closure acts (E1, E2, E8).
Inference: ADR-GOV occupies INTER-TRANCHE outside its observed semantics — an
          indefinite park, not a waypoint.
Reasoning: The state vocabulary has no term for the condition; the condition is
          therefore invisible to any consumer that resolves state from markers
          (E13) without replaying programme records (E11).
```

The five-state precondition taxonomy does not fill the gap: it classifies tranche-entry preconditions transiently, not programme state (E9). A tranche-level PAUSED precondition presupposes a tranche trying to open; dormancy is a programme-level condition with no tranche pending.

## 4.2 Dormancy evidence verdict (TO-01, EA-01)

**The corpus contains evidence supporting a first-class DORMANT programme state.** The condition it would name is observed (ADR-GOV), recurring in kind (evidence-acquisition tranches terminate with REQUIRE-ADDITIONAL-EVIDENCE recommendations — T3 and T4 both did — so any programme can end a cycle with no authorised next step), and objectively checkable: the entry conditions are state-marker facts (no active tranche; no planned tranche in the map; restart conditions recorded), not judgements.

Attention items:

- **ADR-GOV** — primary evidence instance (this §4.1). Consumed as evidence only (R1); the model is not optimised for it (§9.4).
- **Programme Close** — retirement is the terminal path and remains distinct (§7).
- **Inter-Tranche** — DORMANT is entered only from INTER-TRANCHE; INTER-TRANCHE with a planned successor (ECOS: successor charter drafted, prior-tranche reference present — E7) is NOT dormant. The distinction criterion is objective: no authorised work AND no planned tranche.
- **State Preservation** — dormancy preserves the governance corpus, question population, concern population and deferred territory untouched; nothing in the observed evidence requires state mutation to declare dormancy. This is critical: dormancy is a **recording act, not a mutation act** — ADR-GOV's populations are already correctly recorded in its closure carry-forward records (E12) and remain owned by ADR-GOV's authority.

---

# 5. Existing-Artefact Sufficiency and Necessity Proof (AG-M5-3, EA-04)

AG-M5-3 requires proving necessity before proposing PROGRAMME-DORMANCY-01 / PROGRAMME-RESTART-01. The assessment maps DQ-04's seven questions against existing artefacts, for a parked programme (ADR-GOV as test case):

| DQ-04 question | Answerable today? | Via | Deficit |
|---|---|---|---|
| What were we doing? | Partially — replay required | active-tranche.md prose (E1) + T4-CLOSURE-01 §1–§7 | Scattered across ≥2 records; marker says only CLOSED |
| Why did this stop? | Yes — replay required | T4-CLOSURE-01 §5/§7 (DG-04: 0106 requires additional evidence) + reconciliation report | Multi-record reconstruction; no consolidated statement |
| Can it restart? | Implicitly | §5 successor recommendation (REQUIRE ADDITIONAL EVIDENCE, E14) | Restart conditions implicit, non-consolidated; no restart pathway recorded |
| What remains unresolved? | Yes — by reference | CF-A…CF-F carry-forward records (E12) | Split across T3 and T4 closure acts; requires knowing both |
| What governance applies? | Yes — replay required | Programme record + corpus 0101–0105 | Durable history, not a state surface |
| What was the last decision? | Yes — replay required | T4-CLOSURE-01 | Single record, but must be located first |
| *(composite)* Is this programme parked, and where is its state? | **No** | — | **No artefact records parked-state semantics or location (E8, E10)** |

**Necessity verdict.** The information exists in the corpus (answering AG-M5-3's first duty: existing artefacts satisfy much of the *content* requirement), but three requirements are unsatisfied by any existing mechanism:

1. **State semantics** — no marker or record distinguishes "parked" from "inter-tranche awaiting successor" (E10).
2. **Single-surface queryability** — answering the seven questions requires replaying ≥3 records across 2+ domains (E11 demonstrates the real cost).
3. **Explicit restart conditions** — restart criteria are implicit in a non-binding recommendation; no artefact records "what would justify restart" as a checkable condition.

Therefore a **minimal consolidating artefact is necessary and justified** — provided it consumes existing records by reference rather than duplicating them. PROGRAMME-DORMANCY-01's role is consolidation and state semantics, not re-recording: its question/concern/governance fields point at the CF-A…CF-F records and programme record (R5: smallest sufficient extension).

---

# 6. Reactivation Assessment (TO-02, AG-M5-5)

## 6.1 Observed revival behaviour

```text
Fact:     Revival-shaped behaviour is observed as a loop: a closure/authority
          record makes a recommendation or directive; a later authority act
          (opening commission) consumes it; tranche-open executes the transition
          (E5: loop observed at second instance; FM-M4-CLOSURE-01 §9 directed
          "ADR-GOV Programme Opening" and the ADR-GOV opening commission
          consumed that direction).
Fact:     No corpus instance records a persistent "reactivated" state — after
          every revival, the programme is in OPEN · ACTIVE-TRANCHE (E4).
Inference: REACTIVATED is best represented as a TRANSITION, implemented by an
          AUTHORITY ACT (the restart commission), and evidenced by a LIFECYCLE
          RECORD (PROGRAMME-RESTART-01 candidate) — not as a state.
Reasoning: States in this corpus persist between acts; reactivation has no
          observable dwell time. Adding it as a state would create a state no
          programme is ever observed to occupy.
```

## 6.2 Verdict

REACTIVATED = **transition + authority act + record**. AG-M5-5 honoured: the evidence, not assumption, decides. Consequence for the transition model (§9.2): a restart act returns the programme to INTER-TRANCHE — the state from which the existing, unchanged tranche-open machinery operates — rather than inventing a direct DORMANT→ACTIVE-TRANCHE edge that would bypass the observed opening sequence.

## 6.3 Restart criteria, from evidence

The observed restart trigger is an evidence/authority change that alters a recorded recommendation: T3's "0104 requires evidence" recommendation was consumed when DG-02 evidence arrived; T3's "0106 requires additional evidence" recommendation was consumed by T4's evidence-acquisition commission. A dormant programme's restart conditions should therefore be recorded as **checkable conditions on recorded state** (e.g. "restart when the deferred-territory evidence position changes" — for the general model, whatever conditions the dormancy act records), not as scheduled or ambition-based triggers. This keeps restart authority-separated (EA-05: restartability is modelled as act + record, with no governance framework attached).

## 6.4 Rejection test (AG-M5-7)

Tested and rejected on evidence: (a) "No lifecycle gap exists" — false; §4 demonstrates the gap. (b) "Current Fugue mechanisms are sufficient" — false for requirements 1–3 of §5's necessity proof. (c) "Gap exists but extension not justified" — not supported: the gap imposes real reconstruction cost (E11), the extension is minimal (§9), and EA-02 holds (a state marker + records resolve the gap with no programme governance — the extension adds no authority model, no ownership structure, no funding/priority machinery). A REJECT outcome remains available to M5-D3 but the evidence does not currently support it.

---

# 7. Retirement Assessment (TO-03, AG-M5-4)

## 7.1 Evidence for distinctness

```text
Fact:     Retirement is observed once, fully specified: HITL-3 programme-close
          required a programme determination (COMPLETE WITH ROUTED DEBT), a
          completion authority act (AUTHORISED_COMPLETE_WITH_ROUTED_DEBT),
          eligibility checks PC-1…PC-4 (including "successor state known"),
          byte-verified archiving, and a retirement declaration to "historical
          programme status" (E6).
Fact:     A dormant programme by definition lacks a completion determination —
          it has unfinished territory, unresolved questions and recorded restart
          conditions (ADR-GOV: 39 ACTIVE questions, 0106 deferred territory,
          DG-04 recommendation).
Inference: DORMANT ≠ RETIRED. Retirement is the terminal, completed-programme
          path; dormancy is the valid-but-parked path. The distinguishing
          evidence is the completion-authority precondition, which retirement
          requires and dormancy forbids.
```

## 7.2 Verdict

RETIRED **is distinct** from DORMANT (AG-M5-4 honoured — the distinction is demonstrated, not assumed). **No new retirement mechanism is required**: the programme-close path already implements retirement (E6), including its evidence requirements. The lifecycle extension therefore adopts dormancy only, and records retirement as an existing distinct path. This is a material instance of the smallest-solution preference (AG-M5-1): the commission's DQ-03 adoption candidate resolves to "already supported — record, don't build".

---

# 8. Queryability Assessment (TO-04, TO-07, EA-03, EA-06, AG-M5-2)

## 8.1 Minimum information set

Per AG-M5-2, queryability is the primary problem; elegance is secondary. The minimum record content that answers all seven questions standalone (each field consuming detail by reference where a source record exists):

| Field | Answers | Source consumed by reference |
|-------|---------|------------------------------|
| Programme + current state (DORMANT) | "what were we doing" (with last-tranche summary) | last tranche closure act |
| Reason for dormancy | "why did this stop" | dormancy commission |
| Last tranche + closure reference | "what was the last decision" | closure act |
| Governance position (corpus in force, by reference) | "what governance applies" | programme record |
| Active questions (count + register references) | "what remains unresolved" | carry-forward records (CF-A) |
| Active concerns (status) | "what remains unresolved" | carry-forward records (CF-B) |
| Deferred territory + status | "what remains unresolved" | carry-forward records (CF-C) |
| Restart conditions (checkable) | "can it restart / what would justify restart" | recorded at dormancy act |
| Date + authority | provenance | dormancy act |

## 8.2 Agent query support (TO-07, EA-06)

Fugue skills already resolve operational state from working-state markers as Priority-1 evidence (E13). Agent support therefore requires the dormancy record to live in the programme's state domain (machine-readable, single file), with a promoted copy in programme records — exactly the promotion pattern used by every other state artefact. No replay, no skill-level special-casing beyond reading the record. EA-03 verdict: yes — the DORMANT state plus its record reduces reconstruction from multi-corpus replay (E11) to one file read; this is demonstrated by contrast with this programme's own discovery cost, not assumed.

---

# 9. Minimal Extension Shape (TO-05, TO-06, EA-05, EA-07, AG-M5-1)

## 9.1 One new state

```text
DORMANT

Entered only from:  OPEN · INTER-TRANCHE
Entry conditions (all objectively checkable):
  C1  no active tranche (working-state marker)
  C2  no planned or authorised successor work (tranche map / programme map)
  C3  programme remains valid and restartable (restart conditions recorded)
  C4  governance, questions, concerns, deferred territory preserved
      (consumed by reference — no mutation)
```

Counter-example check (generality, AG-M5-6): ECOS is inter-tranche **with** a drafted successor charter and prior-tranche reference (E7) — it fails C2 and is not dormant. The criterion is state-based, not programme-specific.

## 9.2 Two transitions

```text
INTER-TRANCHE → DORMANT     dormancy act (authority act + PROGRAMME-DORMANCY-01
                            + state marker)
DORMANT → INTER-TRANCHE     restart act (authority act consuming the dormancy
                            record; PROGRAMME-RESTART-01; existing tranche-open
                            machinery then operates unchanged)
```

No other edges are proposed. No direct DORMANT→ACTIVE edge (§6.2); no dormancy from ACTIVE-TRANCHE (tranche-level pausing is the existing precondition taxonomy's territory, E9 — explicitly out of scope).

## 9.3 Two record types (minimal content)

- **PROGRAMME-DORMANCY-01** — the consolidating record (§8.1 field set); lives in the programme's state domain with a promoted copy in programme records; consumes carry-forward and closure records by reference; creates no duplicate populations.
- **PROGRAMME-RESTART-01** — the restart record: dormancy record consumed, what changed, why restart, authorising basis, destination state. Record of the restart act — not a state (§6.2).

## 9.4 What is explicitly NOT created

- No governance framework, portfolio model, prioritisation or ownership structure (IC-3)
- No new authority model — dormancy and restart are ordinary authority acts like every observed transition (§3.2)
- No mutation of any programme's existing state, questions, concerns or governance at dormancy (C4; §4.2)
- No ADR-GOV-specific fields — the model is general (§9.1 counter-example check)

---

# 10. Authority Guidance Application

| # | Guidance | Application in this assessment |
|---|----------|-------------------------------|
| AG-M5-1 | Optimise for the smallest solution | §9: one state, two transitions, two records; retirement resolves to existing path; reactivation resolves to non-state construct. Smaller-than-anticipated solution explicitly preferred and found |
| AG-M5-2 | Queryability is the primary problem | §8 drives the record design; the seven-question standalone test is the acceptance shape; elegance explicitly subordinated |
| AG-M5-3 | Evaluate existing records first | §5 necessity proof: content exists in corpus; three specific deficits identified; new artefact justified only as consolidating consume-by-reference surface |
| AG-M5-4 | Distinguish dormant from retired | §7: distinction demonstrated from the retirement path's completion-authority precondition; no new retirement mechanism |
| AG-M5-5 | Distinguish state from transition | §6: reactivation = transition + authority act + record, decided by observed behaviour (no dwell time anywhere in corpus) |
| AG-M5-6 | ADR-GOV is a test case, not a target | §4.1 uses ADR-GOV as evidence instance only; §9.1 criteria are state-based and ECOS-counter-example-checked; nothing in §9 names ADR-GOV |
| AG-M5-7 | Explicit rejection remains valid | §6.4: rejection tested against three grounds; not supported on current evidence; outcome remains available to M5-D3 |

---

# 11. Evidence Classification Register

| # | Claim | Class |
|---|-------|-------|
| K-1 | Four lifecycle states observed; none represents the parked condition | OBSERVED |
| K-2 | ADR-GOV occupies OPEN·INTER-TRANCHE with no authorised work, no planned tranche | OBSERVED |
| K-3 | INTER-TRANCHE's observed semantics are waypoint ("successor pending") | OBSERVED |
| K-4 | ADR-GOV's use of INTER-TRANCHE departs from those semantics (indefinite park) | INFERRED (from K-2 + K-3; strong) |
| K-5 | No programme-lifecycle DORMANT state exists in the corpus | OBSERVED-ABSENT (fresh scan E10) |
| K-6 | Revival behaviour = recommendation → authority act → transition; no reactivated state ever occupied | OBSERVED |
| K-7 | REACTIVATED should be modelled as transition + act + record | INFERRED (from K-6) |
| K-8 | DORMANT ≠ RETIRED; retirement requires completion authority, dormancy forbids it | INFERRED (from observed retirement requirements E6 + dormancy definition; strong) |
| K-9 | Retirement already implemented — no new mechanism needed | OBSERVED (HITL-3 path E6) |
| K-10 | Existing artefacts carry the content but lack state semantics, single-surface queryability, explicit restart conditions | OBSERVED (deficit inventory §5) |
| K-11 | One-file dormancy record reduces reconstruction to a single read | ANALYTICAL (against observed replay cost E11) |
| K-12 | Entry criteria C1–C4 are objectively checkable from state markers | ANALYTICAL (marker semantics E13) |
| K-13 | A direct DORMANT→ACTIVE-TRANCHE edge | NOT OBSERVED (no corpus instance; rejected from the model) |
| K-14 | Dormancy from ACTIVE-TRANCHE (mid-tranche parking) | NOT OBSERVED (out of scope; precondition taxonomy territory E9) |
| K-15 | Portfolio/funding/priority dimensions of parking | NOT OBSERVED (out of scope, IC-3) |

---

# 12. Open Question Impacts and Boundary Compliance

- **ADR-GOV question population:** untouched — 39 ACTIVE questions remain owned by ADR-GOV; no question resolved, transferred, renumbered or altered by this assessment (R1; consumed by reference only as evidence of dormancy-suitable populations).
- **IC-A…IC-E:** statuses unchanged; IC-D cited only as a dormancy-record field example.
- **ADR-GOV-0106:** position unchanged (REQUIRE ADDITIONAL EVIDENCE, DG-04); cited as deferred-territory evidence; no evaluation performed.
- **No governance created:** this assessment proposes record types and transitions — it adopts nothing; adoption is M5-D3's authority act (IC-3, IC-5, R2, R4).
- **IC-1/IC-4:** evidence read from other domains read-only; no protected area touched.
- **New design inputs for M5-D2 (not open questions on any register):** exact marker naming for the dormancy state; dormancy-record template wording; whether fugue-tranche-closure should offer dormancy-record generation as an optional post-closure step (ECOS's prior-tranche.md shows the closure-time creation point); skill-level consumption rules for DORMANT markers (startup/reconcile behaviour).

---

# 13. Finding and Determination Candidate (for M5-D3)

**Finding (evidence):** a genuine, currently-inhabited lifecycle gap exists (K-1…K-5); the smallest sufficient extension is one new state (DORMANT) with two transitions and two minimal consume-by-reference record types; reactivation is not a state (K-7); retirement requires no new mechanism (K-9); the extension creates no governance and mutates no programme state (§9.4).

**Determination candidate:** **PARTIALLY ADOPT (AO-02)** — a limited lifecycle extension comprising exactly the §9 shape. Parts of the commission's original candidate scope (REACTIVATED-as-state; RETIRED-as-new-mechanism) resolve to non-state constructs and the existing programme-close path, which is why PARTIALLY ADOPT rather than full ADOPT is the honest candidate. REJECT grounds were tested and do not hold (§6.4).

This assessment renders the finding and candidate only. The determination — ADOPT, PARTIALLY ADOPT, or REJECT — is rendered exclusively by M5-D3 under R4.

---

# 14. Conclusion

M5-D1 is complete. Every load-bearing claim was fresh-verified from source this session; the assessment consumed ADR-GOV strictly as evidence; no governance was created; no question was resolved; no boundary was crossed. The evidence supports proceeding to M5-D2 (Lifecycle Extension Draft) on the §9 shape, conditional on M5-D3's determination.

```text
Confidence Score: 88
Confidence Level: HIGH
```

Basis: all primary claims trace to fresh-verified documentary evidence with locators (E1–E14); no contradictions were detected across the evidence population; the two inference-class determinations (K-4, K-7, K-8) each rest on multiple independent observed facts; the absence claims (K-5, K-13, K-14) are fresh-scanned. Residual uncertainty: the transition-model choice (DORMANT→INTER-TRANCHE vs direct-to-ACTIVE) is an inference from observed opening sequences — surfaced explicitly at §6.2 for M5-D2/M5-D3 rather than silently decided.

---

End of M5-D1 — Programme Dormancy Evidence Assessment