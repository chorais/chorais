# FM-M4 Evidence Review — ADR-0101 Trail
## Governance Methodology Discovery and Formalisation

---

# Document Metadata

| Field | Value |
|---------|---------|
| Programme | Fugue Methodology (FM) |
| Tranche | FM-M4 |
| Document Type | Evidence Review (per-trail) |
| Subject | ADR-0101 Governance Evidence Trail — chronological reconstruction |
| Status | COMPLETE |
| Record Class | Working State (`.fugue/state/fm-m4/`) |
| Stage | Governance Evidence Review |
| Classification | Constitutional |
| Discipline | Behaviours identified only — no standards, no models, no governance ADRs |

---

# 1. Method

- **Chronological reconstruction.** The ADR-0101 evidence trail was read in execution order, from pre-ADR shared understanding through post-ratification operational effects.
- **Behaviour identification only.** Each governance behaviour is recorded as an observation with `path + locator` citation. Behaviours are catalogued (GB-IDs), not evaluated for necessity, and are not generalised into patterns, standards, or models in this document.
- **Hypothesis handling.** The catalogue hypotheses (EH-01…EH-07) are used only as an encounter register: where a behaviour is observed that bears on a hypothesis, the encounter is recorded. **No hypothesis is asserted as proven.** Population is n=1 trail; generalisation is a later-stage activity.
- **Read-only.** No evidence artefact was modified. All FM-M4 outputs live in this document.
- **Non-goals honoured.** No governance standard, governance model, review taxonomy, authority model, or governance ADR is defined here.

---

# 2. Chronological Trail Reconstruction

All dates as recorded in the artefacts themselves.

## Phase 0 — Authority Discussion (pre-ADR)

```text
Artefact: .fugue/history/ECOS-ecosystem-expansion/
          PLUGIN-ARCHITECTURE-AUTHORITY-DISCUSSION/
          PLUGIN-IDENTITY-SHARED-UNDERSTANDING-01.md
Date:     undated in file; prior to evidence preparation (2026-10-22)
```

Observed sequence of content: scope declaration (L8–27) → core determination (L29–46) → distribution model (L48–112) → manifest role (L114–156) → admissibility (L158–188) → metadata hydration (L190–221) → identity (L223–251) → versioning (L253–336) → namespace model and authority (L338–435) → provenance (L437–459) → aliases (L461–474) → rejected positions R1–R5 (L476–530) → open questions OQ-1…OQ-3 (L532–555) → outcome (L557–590).

Key recorded facts:

- The artefact self-declares its class: "Pre-ADR / Non-ratified / Authority-discussion output" (L14–16) and "It is not ADR text. It is not a ratification act." (L26–27). **Behaviour: artefact-role declaration.**
- Rejected positions are recorded explicitly (R1–R5, L476–530). **Behaviour: rejection recording.**
- Open questions are recorded as "intentionally unresolved" (L532, L486) with routing: OQ-1 → ADR structure decision; OQ-2 → "future GOV work" (L368, L520); OQ-3 → "Topic 4 is expected to revisit this" (L526). **Behaviour: managed uncertainty with deferral routing.**
- Status ends "COMPLETE / Ready for: Topic 2" (L559–560) — the discussion series was sequenced as a programme of topics. **Behaviour: discussion sequencing.**

## Phase 1 — Evidence Preparation Review (2026-10-22)

```text
Artefact: .fugue/history/ECOS-ecosystem-expansion/
          PLUGIN-ARCHITECTURE-EVIDENCE-PREPARATION/D1-PLUGIN-IDENTITY-REVIEW.md
          (one of twelve; D1 examined as representative of the phase)
Commission: AUTHORITY-COMMISSION_PLUGIN-ARCHITECTURE-EVIDENCE-PREPARATION-REVIEW
```

Key recorded facts:

- Boundary stated before work: "Evidence only. No design, no ADR authoring, no optimisation, no invention. DP-7: evidence ≠ acceptance; no capability promoted." (D1 L10). **Behaviour: evidence/acceptance separation declared at commissioning.**
- Four-class evidence classification declared: "Present (observed, locator given) · Implied (inference labelled + basis cited) · Missing (absence established by recorded search) · Unknown" (L11). **Behaviour: evidence-class labelling; negative evidence by recorded search.**
- Locator discipline throughout (e.g. L23–31, L52–57, L75–78). **Behaviour: locator discipline.**
- Unknown is used freely and precisely (L59: "exactly the PG-1 namespace question — Unknown"; §6 lists five numbered unknowns). **Behaviour: unknown-tolerance.**
- Conflicts recorded as first-class findings (§5: three plugin systems, identity-attribute fabrication, precedence blind spot). **Behaviour: conflict surfacing.**

Phase outcome (cited from the ratification record): D12 assessed the evidence foundation "READY FOR ADR DRAFTING" (Ratification Record L40). **Behaviour: evidence-readiness gate before drafting.**

## Phase 2 — Programme Structuring (pre-drafting)

```text
Artefact: .fugue/history/ECOS-ecosystem-expansion/
          PLUGIN-ARCHITECTURE-AUTHORITY-DISCUSSION/
          PLUGIN-ARCHITECTURE-ADR-PROGRAMME-RECORD-01.md
```

Key recorded facts (locators from the earlier FM-M4 inventory read):

- The record states "No ADRs have yet been commissioned. This record establishes the intended ADR programme prior to ADR drafting." (L52). **Behaviour: programme structuring before drafting.**
- Topic→ADR mapping, ADR boundaries (BR-1…BR-5), and authoring order with rationale (§4–§6). **Behaviour: sequencing governance with recorded rationale.**
- Explicit no-preselection posture: "No outcome is pre-selected by this record." (§8, L655). **Behaviour: outcome-neutrality commitment.**
- Constraint on the parallel tranche: ECOS-E "should avoid introducing" alternative systems while ADRs develop (§9). **Behaviour: cross-tranche constraint recording.**

## Phase 3 — Draft Review Commissioning (2026-10-26)

```text
Artefact: .fugue/history/ECOS-ecosystem-expansion/ADR-0101-DRAFT-REVIEW/
          00-COMMISSION-RECORD.md
```

Key recorded facts:

- Commission structure recorded: commissioned by authority, chat channel, date, executor, tranche context (L3–15). **Behaviour: commission recording.**
- Disposition-ID gap recorded, not invented: "No AD- disposition ID was minted for this commission… Per established handling, the gap is recorded here… No ID has been invented." (L17–22). **Behaviour: identifier-gap recording (anti-fabrication).**
- Explicit authorised scope and prohibited acts: "do not rewrite the ADR, do not redesign the architecture, do not introduce new architectural goals, evidence-backed only" (L45–47). **Behaviour: commission scope bounding.**
- Standardised review shape mandated: seven sections including a mandated verdict scale PASS / PASS WITH AMENDMENTS / REQUIRES REWORK (L35–43). **Behaviour: standardised review structure with verdict scale.**
- Inputs consumed enumerated, including fresh estate verification ("verified fresh this session", L90–131) and a recorded governance gap: no commissioning record existed for the ADR drafting itself, "Recorded as a governance gap, not a ratification blocker" (L127–131). **Behaviour: input enumeration; fresh verification; concern triage (gap vs blocker).**

## Phase 4 — Draft Review (2026-10-26)

```text
Artefact: .fugue/history/ECOS-ecosystem-expansion/ADR-0101-DRAFT-REVIEW/
          ADR-0101-DRAFT-REVIEW.md
Verdict:  PASS WITH AMENDMENTS (L20)
```

Key recorded facts:

- Review functioned as challenge, not endorsement: omissions catalogued (a set of SU determinations "absent from the draft", L33–38), a hidden scoping assumption identified (L39–41), two ratified-baseline interactions requiring reconciliation (L27–32). **Behaviour: review-as-challenge with finding classification.**
- Estate conflicts categorised as migration distance, not design errors: "They are expected for a foundational target-state ADR… each marks work a successor tranche must perform" (L126–130). **Behaviour: conflict categorisation.**
- Read-only discipline declared and honoured: "Nothing in this review rewrites the ADR; all amendments are recorded as intent in Section 6" (L56–57). **Behaviour: review-without-mutation.**
- Fidelity checking against the shared understanding as primary comparison basis (fidelity table, L65–81). **Behaviour: fidelity verification against upstream consensus artefact.**

## Phase 5 — Amendment Cycle (2026-10-26 → 2026-10-27)

### 5a. Authority clarifications recorded mid-cycle

```text
Artefact: ADR-0101-AMENDMENT-REVIEW.md §1.2–1.3
```

- Two authority positions (Clar-1: identity = ADR-0101, compatibility = ADR-0006; Clar-2: ADR-0101 governs Plugin-originated Registry Objects only) were **validated against the estate and ratified baselines rather than accepted on assertion** ("Validation (Observed)", L54–79, L89–103). **Behaviour: clarification validation.**

### 5b. Amendment validation caught non-application (the decisive challenge event)

```text
Artefact: ADR-0101-AMENDMENT-REVIEW.md §1.1
```

- The review found the artefact **had not been amended**: "The artefact under review has not been amended" (L18–19); a line-verified table shows all fifteen amendment items absent (L23–39); repo-wide search plus git-untracked status corroborate (L41–44). **Behaviour: amendment-application verification sweep — challenge prevented unearned progression.** The ratification would have proceeded against an unamended draft had this check not existed.
- Verification consequence recorded: "amendment validation cannot diff" without a version-control baseline; commit recommended to make the amendment trail verifiable (L121–124). **Behaviour: provenance recommendation (git baseline).**

### 5c. Amendment application as a separately authorised act

```text
Artefact: ADR-0101-DRAFT-REVIEW/ADR-0101-FINAL-VALIDATION-REVIEW.md (2026-10-27)
```

- Explicit authorised/not-authorised split: "Authorised by commission: amendment application, final validation, ratification readiness determination / Not authorised…: ratification, status change, README amendment" (L8–9). **Behaviour: act-scope separation (application ≠ ratification).**
- Application performed as "additive or a targeted replacement; the core model, section structure, and normative spine are unchanged" (L17–18); per-amendment line-locator verification table for all 17 items (A-1…A-15 + 2 clarifications, L33–56). **Behaviour: minimal-diff amendment application with locator verification.**
- Post-application re-validation against every ratified baseline, each verdict recorded (ADR-0006, ADR-0095–0100 — "no contradiction", L64–99). **Behaviour: baseline re-validation after mutation.**
- Verdict PASS with non-blocking concerns explicitly "recorded for the authority's ratification act" (L105–120), including the ADR-0006 "Proposed" status irregularity triaged as separate programme business (L107–109). **Behaviour: concern triage and handoff to authority.**

## Phase 6 — Ratification Preparation (2026-10-27)

```text
Artefact: .fugue/history/ECOS-ecosystem-expansion/ADR-0101-RATIFICATION/
          00-COMMISSION-RECORD.md
```

- Commission authorises preparation of two artefacts only; explicitly "Not Authorised: Modification of [the ADR]; Ratification of ADR-0101 (status change remains an authority act); Update of README" (L19–26). **Behaviour: preparation/execution separation — the executor prepares, the authority decides.**
- Executor state verification recorded before preparation: ADR Status Draft, untracked in git, numbering collision check performed (L37–43). **Behaviour: pre-work state verification.**

## Phase 7 — Ratification Act and Effects (2026-10-27)

```text
Artefacts: ADR-0101-RATIFICATION/ADR-0101-RATIFICATION-CHECKLIST.md
           ADR-0101-RATIFICATION/ADR-0101-RATIFICATION-RECORD.md
Act:       AD-ADR-0101-RATIFICATION-01 (Authority Date 2026-10-27)
```

- Checklist executed "immediately before ratification" (checklist L4, per inventory §4.7); post-ratification actions executed only "following AD-ADR-0101-RATIFICATION-01" (checklist L51–54). **Behaviour: effects gated on the authority act.**
- Ratification record enumerates **Inputs Considered** across four tiers (authority discussions, evidence reviews, review trail, ratified baselines — L28–55). **Behaviour: full traceability chain in the authority record.**
- Authority determination recorded with successor-binding rule: "Successor ADRs shall consume ADR-0101 as foundational guidance" (L150–151) and "consumed, not re-litigated" (L82). **Behaviour: consume-not-re-litigate successor rule.**
- Deferred determinations explicitly carried forward, none ratification-blocking (L126–133). **Behaviour: open-question handoff into successors.**
- Operational effects partially gated even after the act: "git commit of the ratification package remains pending explicit authority request" (L3, L153; corroborated by checklist L66–70). **Behaviour: post-act housekeeping still authority-gated.**
- Ownership boundaries recorded (owns / does not own / separately owned, L86–109). **Behaviour: boundary recording in the authority record.**

---

# 3. Governance Behaviours Catalogue

Behaviours observed in this trail, catalogued for later cross-trail pattern analysis. Each is a **recorded observation, not an evaluated pattern**.

| ID | Behaviour | Phases | Key Citations |
|---|---|---|---|
| GB-0101-01 | Artefact-role declaration (artefacts state what they are and are not) | 0 | SU L14–27 |
| GB-0101-02 | Shared understanding formed before decision creation | 0 | SU (whole); ADR Programme Record L12–14 |
| GB-0101-03 | Rejection recording (rejected positions enumerated) | 0 | SU L476–530 |
| GB-0101-04 | Managed uncertainty with deferral routing | 0, 7 | SU L532–555; RR L126–133 |
| GB-0101-05 | Evidence/acceptance separation declared at commissioning | 1 | D1 L10 (DP-7) |
| GB-0101-06 | Evidence-class labelling (Present/Implied/Missing/Unknown) | 1, 4 | D1 L11; DR L7 |
| GB-0101-07 | Negative evidence by recorded search | 1 | D1 L11, §4/§6 |
| GB-0101-08 | Locator discipline (file + line for every claim) | 1, 4, 5c | D1 L23–31; FV L33–56 |
| GB-0101-09 | Evidence-readiness gate before drafting | 1→2 | D12 verdict (RR L40) |
| GB-0101-10 | Programme structuring before drafting (mapping, ordering, boundaries) | 2 | ADR Programme Record §4–§7 |
| GB-0101-11 | Outcome-neutrality commitment (no pre-selection) | 2, 4 | APR §8; DR L45–49 |
| GB-0101-12 | Commission recording with explicit authorised/not-authorised scopes | 3, 5c, 6 | CR L45–47; FV L8–9; RC L19–26 |
| GB-0101-13 | Identifier-gap recording (no ID invented) | 3, 5a, 6 | CR L17–22; AM L4; RC L5 |
| GB-0101-14 | Standardised review structure with mandated verdict scale | 3, 4 | CR L35–43; DR L20 |
| GB-0101-15 | Fresh estate verification per session | 3, 4, 5b | CR L90–131; AM L21–44 |
| GB-0101-16 | Concern triage (blocker / non-blocking / governance gap) | 3, 4, 5c | CR L127–131; FV L105–120 |
| GB-0101-17 | Review-as-challenge (omissions, ambiguities, assumptions surfaced) | 4 | DR L20–57 |
| GB-0101-18 | Review-without-mutation | 4, 5a | DR L8, L56–57 |
| GB-0101-19 | Fidelity verification against upstream consensus artefact | 4 | DR L65–81 |
| GB-0101-20 | Clarification validation (authority positions validated, not assumed) | 5a | AM §1.2–1.3 |
| GB-0101-21 | Amendment-application verification sweep (caught non-application) | 5b | AM §1.1 L14–44 |
| GB-0101-22 | Minimal-diff amendment application with locator verification | 5c | FV L17–18, L33–56 |
| GB-0101-23 | Baseline re-validation after mutation | 5c | FV L64–99 |
| GB-0101-24 | Act-scope separation (application ≠ ratification) | 5c, 6 | FV L8–9; RC L19–26 |
| GB-0101-25 | Preparation-without-mutation (status at preparation recorded) | 6 | RC L21–22, L37–43 |
| GB-0101-26 | Effects gated on the authority act | 7 | Checklist L51–54 |
| GB-0101-27 | Full traceability chain in the authority record | 7 | RR L28–55 |
| GB-0101-28 | Consume-not-re-litigate successor rule | 7 | RR L81–82, L150–151 |
| GB-0101-29 | Open-question handoff into successors | 7 | RR L126–133 |
| GB-0101-30 | Post-act housekeeping still authority-gated (commit pending) | 7 | RR L3, L153 |
| GB-0101-31 | Boundary recording in the authority record (owns / does not own) | 7 | RR L86–109 |

Legend: SU = Shared Understanding; D1 = Evidence Preparation D1; APR = ADR Programme Record; CR = Draft Review Commission; DR = Draft Review; AM = Amendment Review; FV = Final Validation Review; RC = Ratification Commission; RR = Ratification Record.

---

# 4. Hypothesis Encounter Record

Encounters only — **no hypothesis is asserted as proven**. Population: one trail.

| Hypothesis | Encounter | Trail Evidence | Encounter Status |
|---|---|---|---|
| EH-01 Evidence Before Authority | Strong | Evidence preparation (Phase 1) preceded drafting; D12 readiness gate (GB-0101-09); review preceded ratification throughout | SUPPORTED IN TRAIL |
| EH-02 Independent Challenge Improves Governance | Strong | PASS WITH AMENDMENTS verdict with 15 findings (GB-0101-17); amendment review caught complete non-application (GB-0101-21) — the single highest-value challenge event in the trail | SUPPORTED IN TRAIL |
| EH-03 Amendment Packages Are First-Class Artefacts | Strong | A-1…A-15 enumerated, individually validated (AM §1.1 table), applied with per-item locators (FV L33–56) | SUPPORTED IN TRAIL |
| EH-04 Ratification Is Distinct From Draft Approval | Strong | Preparation without mutation (GB-0101-25); status change effected only by the act (GB-0101-26); commit still pending afterwards (GB-0101-30) | SUPPORTED IN TRAIL |
| EH-05 Open Questions Are Governance Assets | Strong | SU OQ-1…OQ-3 routed; ADR OQ-1/OQ-5 deferred; deferred determinations carried to successors (GB-0101-04, GB-0101-29) | SUPPORTED IN TRAIL |
| EH-06 Programme Governance Emerges Above ADR Governance | Strong | Programme record with mapping/ordering/boundaries pre-drafting (GB-0101-10); commission clarifies sibling scopes pre-drafting (CR L49–64) | SUPPORTED IN TRAIL |
| EH-07 State Isolation Is A Governance Concern | Not exercised | The ADR-0101 trail is ECOS-internal; no state-isolation behaviour observed in this trail. Encounter: NONE | NOT ENCOUNTERED |

---

# 5. Trail-Level Observations (inventory of irregularities, for later pattern analysis)

Recorded without evaluation:

1. **Commission identifier absence.** Every commission in this trail arrived via "authority chat direction" with no AD- disposition ID; the gap was recorded each time rather than an ID invented (GB-0101-13). Whether this recurs across trails is a cross-trail question.
2. **Drafting-phase commissioning gap.** The draft review itself recorded that no commissioning record existed for the ADR's drafting (CR L127–131). (Forward pointer only: later trails include drafting-phase commission records — cross-trail comparison is later-stage work.)
3. **Version-control exposure.** The ADR was untracked in git through drafting, amendment validation, and ratification preparation; the amendment review and final validation both flagged the missing diffability (AM L121–124; FV L119–120). The commit landed later (git log, commit 781d0f40).
4. **Upstream status irregularity.** ADR-0006's status field reads "Proposed" while serving as the designated compatibility owner (FV L71–73, L107–109); triaged as separate programme business.
5. **Ratification record as embedded authority act.** For this trail, the authority act AD-ADR-0101-RATIFICATION-01 has no standalone file; the ratification record is "the permanent authority record of ratification" (RR L3). Consistent with the structural variation already recorded in the FM-M4 Evidence Inventory §4.9.
6. **Amendment non-application event.** The Phase 5b finding (amendments believed applied but absent) is the trail's most significant quality event; the challenge mechanism caught it. Its recurrence or absence in later trails is a cross-trail question.

---

# 6. Boundary Compliance

- No governance standard defined. No governance model defined. No review taxonomy defined. No authority model defined. No governance ADR proposed.
- Hypotheses remain unproven; encounter statuses are trail-local.
- No evidence artefact was modified; all citations are read-only references.
- Behaviours catalogued only (Section 3); evaluation of necessity, essentiality, and standardisation candidacy belongs to later FM-M4 stages per the Evidence → Analysis → Model → Recommendation discipline.

```text
FM-M4
STATE = OPEN

Stage:
Governance Evidence Review — ADR-0101 trail COMPLETE

Trails Reviewed: 1 of 6 (ADR-0101)

Next:
ADR-0102 evidence trail (chronological reconstruction, same method)
```

---

End of Evidence Review