# M5-D2 — Lifecycle Extension Draft

## FM-M5 / M5-T1 — Programme Dormancy, Reactivation and State Queryability

```text
Programme:    FM-M5
Tranche:      M5-T1
Deliverable:  M5-D2 — Lifecycle Extension Draft (conditional; authorisation
              recorded in §1.2)
Status:       DRAFT — NOT ADOPTED
Adoption:     None. This document adopts nothing. Every construct herein is a
              proposal awaiting the M5-D3 authority determination (Ruling R4;
              IC-5).
Date:         2026-11-03
```

---

# 1. Draft Summary

## 1.1 What this draft proposes

A minimal lifecycle extension to Fugue, exactly on the shape M5-D1 assessed (§9 of `M5-D1-programme-dormancy-evidence-assessment.md`):

```text
ONE new state          DORMANT (programme-level; entered only from INTER-TRANCHE)
TWO transitions        INTER-TRANCHE → DORMANT   (dormancy act)
                       DORMANT → INTER-TRANCHE   (restart act)
TWO record types       PROGRAMME-DORMANCY-01     (consolidating queryability record)
                       PROGRAMME-RESTART-01      (restart-act record)
```

- **REACTIVATED is not a state.** It is a transition, implemented by an authority act, evidenced by PROGRAMME-RESTART-01 (M5-D1 §6.2, K-7). The draft respects the higher burden AG-M5-D2-2 places on this construct and adopts the evidence's resolution.
- **RETIRED needs no new mechanism.** Retirement is already implemented by the programme-close path (HITL-3 precedent, E6; M5-D1 §7.2, K-9). The draft records the distinction and adds nothing.
- **Queryability is the design driver.** The dormancy record is a single machine-readable file that standalone answers the operator questions in one read, consuming all detail by reference (AG-M5-2; AG-M5-D2-3).
- **The model is general.** Nothing in the specification names a specific programme. ADR-GOV appears only as a worked example instantiation, clearly marked non-authoritative (AG-M5-D2-6; AG-M5-6).

## 1.2 Authorisation basis

M5-D2 is conditional under the FM-M5-T1 Opening Commission ("M5-D2 Lifecycle Extension Draft — Conditional. Only authorised if evidence supports adoption of lifecycle extension concepts"). M5-D1 found the evidence supports drafting (gap genuine, K-1…K-5; minimal shape identified, §9; necessity proven, §5). Authority direction received 2026-11-03: "Proceed directly to M5-D2 under the existing authority of FM-M5-T1 Opening Commission. No additional commission is required." This draft is accordingly issued under the tranche's existing authority with the additional drafting guidance AG-M5-D2-1…6 applied throughout (§10 records the application).

## 1.3 What this draft does not do

- It does **not** modify any skill, any state domain outside `.fugue/state/fm-m5/`, or any programme's records (R1, R3; IC-5).
- It does **not** adopt, ratify or apply anything — M5-D3 determines; ratification/application is successor work (IC-5).
- It does **not** transition ADR-GOV, declare it dormant, or create ADR-GOV authority (AG-M5-D2-6; R1).
- It does **not** create programme governance, portfolio constructs, ownership structures, prioritisation or funding machinery (IC-3; AG-M5-D2-4).

---

# 2. Drafting Inputs

| Input | Used for |
|---|---|
| M5-D1 §9 (minimal extension shape) | The specification skeleton (§3) — one state, two transitions, two records |
| M5-D1 §8.1 (minimum information set) | The PROGRAMME-DORMANCY-01 field set (§3.4) |
| M5-D1 §5 (necessity proof) | Consolidate-by-reference discipline: no duplicate populations |
| M5-D1 §12 (design inputs) | Marker naming (§3.5), closure-time generation option (§6), skill consumption rules (§5) |
| ECOS `prior-tranche.md` (E7) | Single-surface creation precedent; closure-time creation point |
| Working-state marker semantics (E13) | Priority-1 machine consumption; skill integration (§5) |
| AG-M5-1…7 | Smallest solution; queryability first; necessity proven; DORMANT ≠ RETIRED; state ≠ transition; generality; rejection available |
| AG-M5-D2-1…6 | Authority drafting guidance (application recorded at §10) |
| Rulings R1–R5 | Evidence-only ADR-GOV; no governance; state-domain exclusivity; M5-D3 exclusivity; smallest extension |

---

# 3. Lifecycle Extension Specification

## 3.1 State definition: DORMANT

```text
DORMANT (programme-level)

Semantics:
  The programme is valid, restartable and evidence-preserving, but has
  no authorised work and no planned tranche. It is NOT a waypoint between
  an executed tranche and an identified successor (that is INTER-TRANCHE's
  observed semantics, K-3); it is an indefinite park with recorded restart
  conditions.

Entered only from:   OPEN · INTER-TRANCHE
Exited only to:      OPEN · INTER-TRANCHE   (via the restart act)
```

### 3.1.1 Entry conditions (all objectively checkable from recorded state)

```text
C1  No active tranche       — no active-tranche.md with Status: ACTIVE in the
                              programme's state domain
C2  No planned or authorised successor work — no successor charter, planned
    tranche or authorised next step recorded in the tranche map, programme
    map or closure records
C3  Programme remains valid and restartable — restart conditions are recorded
    as checkable conditions on recorded state (not scheduled or
    ambition-based triggers)
C4  Populations preserved — governance corpus, active questions, active
    concerns and deferred territory remain recorded and are consumed by
    reference; the dormancy act mutates none of them
```

**Generality check (AG-M5-6).** The conditions are state-marker facts, not programme-specific judgements. Counter-example verified in M5-D1 (E7): ECOS is inter-tranche *with* a drafted successor charter and a prior-tranche reference — it fails C2 and is not dormancy-eligible. The criterion is state-based.

### 3.1.2 Dormancy prohibition

```text
D-1  A programme carrying a recorded completion determination (programme-close
     eligible: completion authority + determination, E6) shall NOT enter
     DORMANT. Its terminal path is the existing programme-close / retirement
     path. This preserves the DORMANT ≠ RETIRED distinction (K-8) as a
     checkable rule rather than a convention.
```

### 3.1.3 Dormancy is a recording act, not a mutation act

The dormancy act creates the state marker and record. It does not resolve, transfer, renumber or reclassify any question, concern or governance item; it does not alter any accepted-governance corpus. M5-D1 §4.2 verified that nothing in the observed evidence requires state mutation to declare dormancy — the populations are already correctly recorded in the closing tranche's carry-forward records (E12) and remain owned by the programme's authority.

## 3.2 Transitions (two — no others)

```text
OPEN · INTER-TRANCHE ──── dormancy act ────▶ OPEN · DORMANT
OPEN · DORMANT ────────── restart act ─────▶ OPEN · INTER-TRANCHE
```

### 3.2.1 Dormancy act (INTER-TRANCHE → DORMANT)

- **Form:** an ordinary authority act — a dormancy commission authorising the transition, exactly like every observed lifecycle transition in the corpus (M5-D1 §3.2: no self-executing transition exists).
- **Sequence:** verify C1–C4 → create `programme-dormancy.md` in the programme's state domain (§3.4 template) → promote a copy to programme records as `PROGRAMME-DORMANCY-<NN>.md` (the promotion pattern used by every other state artefact, M5-D1 §8.2) → record the act in programme records.
- **Effect:** state semantics change only. No population is mutated (§3.1.3). No governance is created. No question is resolved.

### 3.2.2 Restart act (DORMANT → INTER-TRANCHE)

- **Form:** an ordinary authority act consuming the dormancy record. The observed revival pattern is *recommendation/condition → authority act → transition* (K-6, n≥2); the restart act is that pattern applied to the recorded restart conditions.
- **Sequence:** an authority authorises restart, citing which recorded restart condition(s) now hold and the evidence of change → create `PROGRAMME-RESTART-<NN>.md` in programme records (§3.4.2) → retire the live dormancy marker by verbatim preservation to programme records (the ECOS state-retirement precedent, E7) → the programme stands at OPEN · INTER-TRANCHE.
- **Then:** the existing tranche-open machinery operates **unchanged**. No new opening path is created; no special-cased DORMANT→ACTIVE edge exists.

### 3.2.3 Edges explicitly not created

```text
DORMANT → ACTIVE-TRANCHE    NOT OBSERVED anywhere in the corpus (K-13);
                            rejected — revival always passes through the
                            observed opening sequence
INTER-TRANCHE-from-ACTIVE → DORMANT (mid-tranche parking)   NOT OBSERVED
                            (K-14); tranche-level pausing is the existing
                            precondition taxonomy's territory (E9); out of
                            scope
DORMANT → PROGRAMME CLOSED  No such edge is needed: a dormant programme that
                            is later completed takes the ordinary
                            assessment → closure path after restart, exactly
                            as any inter-tranche programme would. No direct
                            dormancy→closure shortcut is proposed.
```

**Residual flagged for M5-D3:** M5-D1 surfaced one residual uncertainty — the restart destination (DORMANT→INTER-TRANCHE vs a direct DORMANT→ACTIVE edge). This draft adopts DORMANT→INTER-TRANCHE because the evidence supports it (§6.2 of M5-D1: no corpus instance ever bypasses the opening sequence), but records the choice as a determination point, not a silent decision.

## 3.3 Record types (two)

### 3.3.1 PROGRAMME-DORMANCY-01 — the consolidating queryability record

Role (from the necessity proof, M5-D1 §5): **consolidation and state semantics, not re-recording.** Every field consumes existing records by reference; the record creates no duplicate population (R5).

**Field set (from M5-D1 §8.1):**

| # | Field | Answers | Consumes by reference |
|---|-------|---------|------------------------|
| 1 | Programme + current state (DORMANT) | "what were we doing" (with last-tranche summary) | last tranche closure act |
| 2 | Reason for dormancy | "why did this stop" | dormancy commission |
| 3 | Last tranche + closure reference | "what was the last decision" | closure act |
| 4 | Governance position | "what governance applies" | programme record / corpus listing |
| 5 | Active questions (count + register references) | "what remains unresolved" | carry-forward records (CF-A class) |
| 6 | Active concerns (identifiers + statuses) | "what remains unresolved" | carry-forward records (CF-B class) |
| 7 | Deferred territory + status | "what remains unresolved" | carry-forward records (CF-C class) |
| 8 | Restart conditions (checkable) | "can it restart / what would justify restart" | recorded at the dormancy act |
| 9 | Date + authority (provenance) | "who decided, when" | dormancy act |

**Sequencing:** the live instance is numbered PROGRAMME-DORMANCY-01; a later dormancy episode (after a restart and a subsequent re-park) is PROGRAMME-DORMANCY-02, and so on. Each episode has its own record; only the live one sits in the state domain.

### 3.3.2 PROGRAMME-RESTART-01 — the restart-act record

**Field set (from M5-D1 §9.3):**

| # | Field | Content |
|---|-------|---------|
| 1 | Dormancy record consumed | locator + dormancy episode identifier |
| 2 | What changed | the evidence that a restart condition now holds |
| 3 | Why restart | which recorded restart condition(s) are satisfied, with locators |
| 4 | Authorising basis | the authority act / commission |
| 5 | Destination state | OPEN · INTER-TRANCHE (per §3.2.2) |

Not a state (K-7). A record of the act, in programme records.

## 3.4 Marker and file naming (M5-D1 §12 design input resolved)

### 3.4.1 The live dormancy marker

```text
Path:      .fugue/state/<programme-domain>/programme-dormancy.md
Status:    DORMANT
```

**Design decision — one file serving as both state marker and queryability record.** The alternatives were (a) a separate bare state marker plus a separate record, or (b) this single combined file. The draft selects (b), the single combined file, because:

1. **One read answers everything** (AG-M5-2, AG-M5-D2-3) — a separate bare marker would force a second read to answer any operator question, recreating the multi-record reconstruction cost the extension exists to remove (E11).
2. **Fewest files** (AG-M5-1) — one artefact instead of two.
3. **Precedent-consistent** — the ECOS `prior-tranche.md` is itself a combined state-reference artefact in the state domain (E7); the pattern is already machine-consumed.
4. **Priority-1 semantics hold** (E13) — skills already resolve operational state from working-state markers; a single `Status: DORMANT` marker in the programme's state domain slots into that consumption model without new machinery.

Naming follows the existing programme-local domain convention (`programme-inputs.md`, `programme-open-report.md`): `programme-dormancy.md`. The record-type identifier (PROGRAMME-DORMANCY-<NN>) is carried inside the file header and on the promoted copy.

### 3.4.2 Marker template

```markdown
# Programme Dormancy — <PROGRAMME>

> Authoritative Fugue working-state marker (Priority 1 evidence).
> Record type: PROGRAMME-DORMANCY-<NN>. Live dormancy marker for <PROGRAMME>.
> Promoted copy: <programme-records-path>/PROGRAMME-DORMANCY-<NN>.md
> Created by dormancy act <ACT-ID> (<date>). This marker is a recording act:
> it creates no governance, resolves no questions, transfers no ownership,
> and mutates no programme population.

Status: DORMANT
State: OPEN · DORMANT
Programme: <PROGRAMME>
Dormancy act: <ACT-ID>
Date: <YYYY-MM-DD>
Authority: <authority grant / commission reference>

## Reason for dormancy

<One paragraph: why the programme stopped and why it is parked rather than
closed.>

## Last tranche and last decision

Last tranche: <Tn> (closed <date>) — closure record: <locator>
Last decision: <one-line summary of the final authority decision> — <locator>

## Governance position

Accepted governance in force: <corpus identifiers> — consumed by reference:
<locator(s)>. Unchanged by this act.

## Unresolved populations (consumed by reference — unchanged by this act)

Active questions: <count> ACTIVE — register references: <locator(s)>
Active concerns: <identifiers + statuses> — <locator(s)>
Deferred territory: <territory + status> — <locator(s)>
Residual risks / irregularities: <identifiers or "none recorded"> — <locator(s)>

## Restart conditions (all checkable against recorded state)

R1  <condition — objectively checkable against a named recorded artefact>
R2  <condition>

## Restart pathway

Restart requires an authority act consuming this record, citing which
restart condition(s) hold with evidence. The restart act restores
OPEN · INTER-TRANCHE (recorded as PROGRAMME-RESTART-<NN>); the existing
tranche-open machinery then operates unchanged. No direct
DORMANT → ACTIVE-TRANCHE transition exists.
```

### 3.4.3 PROGRAMME-RESTART-01 template

```markdown
# Programme Restart — <PROGRAMME>

> Record type: PROGRAMME-RESTART-<NN>. Record of the restart act. This is a
> record, not a state (the programme's post-restart state is
> OPEN · INTER-TRANCHE).

Status: EXECUTED
Programme: <PROGRAMME>
Restart act: <ACT-ID>
Date: <YYYY-MM-DD>
Authority: <authority grant / commission reference>

Dormancy record consumed: <locator> (dormant since <date>)
What changed since dormancy: <evidence, with locators>
Why restart: restart condition(s) <Rn> now hold — <evidence locators>
Destination state: OPEN · INTER-TRANCHE
Marker disposition: programme-dormancy.md retired verbatim to
<programme-records-path>/PROGRAMME-DORMANCY-<NN>.md
```

## 3.5 State-domain layout

```text
.fugue/state/<programme-domain>/
    programme-dormancy.md        ← live marker+record while DORMANT
    (existing domain files unchanged)

<programme records>/<tranche or programme level>/
    PROGRAMME-DORMANCY-<NN>.md   ← promoted copy of each episode
    PROGRAMME-RESTART-<NN>.md    ← restart-act records
```

While DORMANT, the programme's state domain keeps its existing files untouched; `programme-dormancy.md` is additive. At restart, the dormancy marker is retired by verbatim preservation (E7 precedent) — never overwritten or deleted.

---

# 4. Worked Example Instantiation (NON-AUTHORITATIVE)

This example exists only to demonstrate that the field set stands alone. It consumes ADR-GOV **strictly as evidence** (AG-M5-D2-6; R1). It is not a transition act, not a declaration of dormancy, and creates no authority over ADR-GOV. Any future ADR-GOV dormancy would be a separate authority act under the adopted methodology, if M5-D3 adopts this extension.

```text
Programme:              ADR-GOV
State:                  OPEN · DORMANT (hypothetical — illustrative only)
Reason for dormancy:    T4 closed with DG-04 (ADR-GOV-0106 REQUIRE
                        ADDITIONAL EVIDENCE); no authorised work; no
                        planned tranche; work paused pending methodology
                        amendment (FM-M5) — restartable.
Last tranche / decision: ADR-GOV-T4 (closed 2026-11-03); final decision
                        ADR-GOV-T4-CLOSURE-01 — closure with 0106 deferred.
Governance position:    0101–0105 ACCEPTED GOVERNANCE (consumed by reference)
Active questions:       39 ACTIVE (CF-A; closure record locator)
Active concerns:        IC-A…IC-E (IC-D: Expanded But Thin) (CF-B)
Deferred territory:     ADR-GOV-0106 (CF-C)
Restart conditions:     e.g. R1 — FM-M5 methodology amendment ratified and
                        applied; R2 — authority authorises recommencement
Entry criteria check:   C1 ✓ (no ACTIVE marker) · C2 ✓ (no planned tranche)
                        C3 ✓ (conditions above) · C4 ✓ (populations consumed
                        by reference, untouched)
```

Every value above is a locator-based consumption of an existing record (E1–E3, E12, E14) — demonstrating the consolidate-by-reference discipline. The example is discarded with this draft; it adopts nothing.

---

# 5. Agent and Skill Consumption Rules (M5-D1 §12 design input)

Specification for **future application** — no skill is modified by this draft (IC-5: application follows ratification).

```text
S-1  Marker priority — programme-dormancy.md with Status: DORMANT in a
     programme's state domain is Priority-1 state evidence, same ladder
     position as active-tranche.md (E13).

S-2  fugue-startup — on finding a DORMANT marker, report: programme DORMANT,
     reason, last decision, restart conditions (from the record fields).
     Do not treat the programme as work-ready; do not propose opening.
     The record is the answer; no replay.

S-3  fugue-tranche-open — if a DORMANT marker is present in the target
     programme's state domain: STOP before preconditions. A restart act is
     required first (authority act consuming the dormancy record). After
     the restart act restores INTER-TRANCHE, normal opening preconditions
     apply unchanged — no special DORMANT pathway.

S-4  fugue-reconcile — unchanged. It already STOPs without an ACTIVE marker
     (E13); a dormant programme correctly cannot be reconciled because it
     has no active tranche.

S-5  fugue-tranche-closure — unchanged in behaviour, with one OPTIONAL
     provision for M5-D3 to adopt or reject (§6): where a closure act
     records no authorised successor work and no planned tranche, the
     skill may OFFER to generate a draft PROGRAMME-DORMANCY-01 as a
     post-closure convenience (the ECOS prior-tranche.md creation point,
     Phase 13 precedent, E7). The offer generates a DRAFT record only;
     dormancy itself still requires the separate dormancy authority act.

S-6  State-query skills / operators — the dormancy record is the single
     query surface. Structured fields (count, statuses, conditions) are
     machine-consumable; no reconstruction, no historical replay.
```

Design posture (AG-M5-D2-5): simple records, stable identifiers (`programme-dormancy.md`; PROGRAMME-DORMANCY-<NN>; PROGRAMME-RESTART-<NN>), minimal reconstruction. Prose appears only where a field consumes a source record by reference.

---

# 6. Optional Provision: Closure-Time Generation (flagged for M5-D3)

M5-D1 §12 left open whether fugue-tranche-closure should offer dormancy-record generation. The draft resolves the design as follows and submits it for determination rather than embedding it:

- **Proposal:** S-5 above — an optional *offer* to generate a draft PROGRAMME-DORMANCY-01 when a closure act records no authorised successor work.
- **Evidence basis:** ECOS's `prior-tranche.md` was created at closure Phase 13 (E7) — the creation point is observed. ADR-GOV's post-T4 condition shows the same point passed *without* a reference artefact (E8), which is precisely the deficit.
- **Why an offer, not an act:** dormancy is an authority act (§3.2.1). Generation at closure cannot self-execute the transition — the corpus has no self-executing transitions (M5-D1 §3.2). The offer saves drafting labour; the authority act confers state.
- **Smallest-solution check (AG-M5-1):** if M5-D3 judges this provision unjustified, the core extension (§3) is unaffected. The provision is severable.

---

# 7. Queryability Validation (AG-M5-D2-3 acceptance test)

The draft is evaluated against the authority's five operator questions:

| Question | Answered by | In one read? |
|---|---|---|
| Where are we up to? | Fields 1 + 3 (state, last tranche, last decision) | Yes — marker file |
| Why did this stop? | Field 2 (reason for dormancy) | Yes |
| Can it restart? | Field 8 (checkable restart conditions) + restart pathway | Yes — conditions, not ambitions |
| What remains unresolved? | Fields 5–7 (+ residual risks line) by reference | Yes — counts/identifiers in-file, detail one hop away |
| What was the last decision? | Field 3 | Yes |

Plus the corpus's seventh question — *what governance applies* — answered by Field 4. **Contrast with the pre-extension condition:** M5-D1 §5 showed all seven questions required replaying ≥3 records across 2+ domains, and the composite question ("is this programme parked, and where is its state?") was unanswerable at any cost (E8, E10, E11). The extension converts that to one file read. This is the primary problem solved (AG-M5-2).

If a construct did not materially improve these answers, it was cut: REACTIVATED-as-state (answers nothing the restart record doesn't), RETIRED-as-new-mechanism (answers nothing the programme-close path doesn't), any direct DORMANT→ACTIVE edge (shortens nothing; bypasses the observed opening sequence). All three cut (AG-M5-D2-3 honoured).

---

# 8. Boundary Compliance

| Boundary | Compliance |
|---|---|
| Lifecycle extension, not programme governance (AG-M5-D2-4; IC-3) | §3 creates a state, two acts, two records — no ownership structure, no portfolio management, no prioritisation, no funding, no cross-programme governance anywhere in the specification |
| No new authority model (M5-D1 §9.4) | Dormancy and restart are ordinary authority acts — the only transition form the corpus observes (M5-D1 §3.2) |
| No mutation of programme populations (C4; §3.1.3) | Dormancy is a recording act; consumption is by reference only |
| Generality (AG-M5-D2-6; AG-M5-6) | §3 names no programme; §4 is a marked non-authoritative example; the ECOS counter-example (§3.1.1) demonstrates state-based criteria |
| ADR-GOV untouched (R1) | Nothing in this draft transitions, reclassifies or authorises anything for ADR-GOV; §4 is explicitly non-authoritative |
| State-domain exclusivity (R3; IC-1) | The marker design (§3.5) uses the programme's own state domain; this draft's only write is its own programme-record file plus the M5-T1 marker status line |
| Adoption discipline (R4; IC-5) | Every construct is a proposal; M5-D3 renders the determination; skill changes are application work after ratification |

## 8.1 What the draft explicitly does NOT create

- No governance framework, portfolio model, prioritisation or ownership structure (IC-3)
- No new authority model — no new act *type*, only two new instances of the observed act form
- No direct DORMANT→ACTIVE-TRANCHE edge, no mid-tranche parking, no dormancy→closure shortcut (§3.2.3)
- No skill modification, no state mutation outside FM-M5's own domain, no ADR-GOV authority (§1.3)
- No duplication of question/concern/governance populations — consolidate by reference only (R5)

---

# 9. Determination Points Submitted to M5-D3

This draft is written to make M5-D3's determination concrete. The authority is asked to determine:

```text
DP-1  Adoption outcome — ADOPT / PARTIALLY ADOPT / REJECT of the §3
      specification as a whole.
DP-2  Combined marker+record design (§3.4.1) — adopted as drafted, or split
      into separate marker + record files.
DP-3  Restart destination (§3.2.2) — DORMANT → INTER-TRANCHE as drafted
      (evidence-backed, M5-D1 §6.2), or a direct DORMANT → ACTIVE edge
      (evidence-contrary; flagged residual).
DP-4  Closure-time generation provision (§6) — adopt S-5 as drafted, adopt
      a modified form, or reject as severable.
DP-5  Dormancy prohibition D-1 (§3.1.2) — adopt as a checkable rule.
DP-6  If adopted in any form: that application (skill amendments, template
      promotion into skill docs) is successor ratification/application work
      under IC-5, not part of M5-T1's tranche execution.
```

DP-1 is the mandatory determination (R4). DP-2…DP-5 are design confirmations within it; DP-6 is a recorded sequencing fact. A PARTIALLY ADOPT outcome would most naturally consist of DP-1 = PARTIALLY ADOPT with the §3 core adopted and some subset of DP-2…DP-5 adjusted or declined — matching M5-D1's determination candidate, under which REACTIVATED-as-state and RETIRED-as-new-mechanism are already resolved to non-constructs.

---

# 10. Authority Drafting Guidance Application

| # | Guidance | Application in this draft |
|---|----------|---------------------------|
| AG-M5-D2-1 | Keep the extension minimal | §3: one state, two transitions, two records; §3.2.3 and §8.1 enumerate the cut constructs; nothing added without an M5-D1 evidence anchor |
| AG-M5-D2-2 | DORMANT primary; higher burden on RETIRED/REACTIVATED | §3 adopts only DORMANT; REACTIVATED resolves to transition+act+record per evidence (§1.1); RETIRED resolves to the existing programme-close path; neither gains a new mechanism |
| AG-M5-D2-3 | Optimise for operator queryability | §7 is the acceptance test; every construct was cut unless it materially improved an answer; combined marker+record design (§3.4.1) chosen for single-read answers |
| AG-M5-D2-4 | Preserve separation from governance | §8 boundary table; §8.1 explicit non-creation list; no ownership/portfolio/prioritisation/funding/cross-programme construct anywhere |
| AG-M5-D2-5 | Design for agent consumption | §5 skill consumption rules; stable identifiers; structured fields; §3.4 templates are simple record shapes, not prose workflows |
| AG-M5-D2-6 | ADR-GOV evidence only | §4 marked NON-AUTHORITATIVE; §3 names no programme; no transition, declaration or authority created for ADR-GOV |

Standing guidance AG-M5-1…7 remained in force and were applied as recorded in M5-D1 §10, carried forward into this draft's design decisions.

---

# 11. Conclusion

M5-D2 is complete: a draft lifecycle extension specifying exactly the minimal shape the evidence supports — one new state (DORMANT, entered only from INTER-TRANCHE under objectively checkable criteria, with a checkable prohibition preserving the DORMANT ≠ RETIRED distinction), two authority-act transitions (dormancy in, restart out — the restart restores INTER-TRANCHE so the existing opening machinery operates unchanged), and two minimal consume-by-reference record types whose live dormancy marker doubles as the single-surface queryability file. REACTIVATED is specified as a transition + act + record, not a state; RETIRED is left to the existing programme-close path. Six determination points (DP-1…DP-6) are submitted for M5-D3.

Nothing is adopted by this document. The constitutional gate is M5-D3.

```text
Confidence Score: 85
Confidence Level: HIGH
```

Basis: every factual claim restates M5-D1's fresh-verified evidence with its locators (E1–E14; K-1…K-15) — re-verified by reading M5-D1 and the primary precedents (E7 `prior-tranche.md`; E13 skill marker rules) directly this session; the specification is analytical work anchored entirely on that evidence base; the field set is M5-D1 §8.1 verbatim in structure; the boundary positions restate verified rulings. Residual uncertainty, surfaced not silently decided: DP-2…DP-5 are design confirmations within the authority's discretion, and DP-3 (restart destination) carries M5-D1's explicitly flagged residual — the draft's choice is evidence-backed but remains M5-D3's to confirm. The confidence measures the draft's grounding, not the determination's outcome.

---

*End of M5-D2 — Lifecycle Extension Draft*