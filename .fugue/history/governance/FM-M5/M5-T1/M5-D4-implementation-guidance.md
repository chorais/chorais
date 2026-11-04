# M5-D4 — Implementation Guidance

## FM-M5 / M5-T1 — Programme Dormancy, Reactivation and State Queryability

```text
Programme:     FM-M5
Tranche:       M5-T1
Deliverable:   M5-D4 — Implementation Guidance (conditional; condition
               satisfied by M5-D3 PARTIALLY ADOPT)
Status:        GUIDANCE — NOT APPLICATION
Scope:         Guidance for Programmes, Agent Skills, State Queries and
               the Evidence Population, for the capability adopted by
               M5-D3. Per DP-6, application is successor work; this
               document performs none.
Date:          2026-11-03
```

---

# 1. Guidance Summary

This document provides implementation guidance for the lifecycle capability adopted by M5-D3 (PARTIALLY ADOPT, AO-02):

- **G-1 — Programme procedure:** how a dormancy act and a restart act are executed for any programme, as step sequences with verification duties.
- **G-2 — Agent skill application:** what future skill amendments should change, where, and in what order — for the successor application work. No skill is modified by this document.
- **G-3 — State query guidance:** how operators and agents answer the queryability questions from a dormant programme's single record, including the absence fallback and contradiction rule.
- **G-4 — Evidence population guidance:** classification, by-reference integrity, preservation and integrity checks for dormancy records.
- **Application sequencing** — the recommended structure of the successor application work, and the acceptance checks it must satisfy.

**Design freeze.** Per the authority direction, this guidance does not revisit capability design. The capability reference is fixed: **M5-D2 §3 as dispositioned by M5-D3** (`M5-D2-lifecycle-extension-draft.md` §3; `M5-D3-authority-determination.md` §4). Where this guidance restates the specification, it does so for operational convenience and defers to the adopted records on any divergence.

# 2. Adopted Capability Reference (fixed)

```text
Adopted by M5-D3 (PARTIALLY ADOPT, AO-02):

  State          DORMANT — entered only from OPEN · INTER-TRANCHE,
                 under entry conditions C1–C4 (M5-D2 §3.1.1)
  Prohibition    D-1 — a programme carrying a completion determination
                 takes the existing retirement path; it shall not enter
                 dormancy (DP-5; M5-D2 §3.1.2)
  Transitions    INTER-TRANCHE → DORMANT (dormancy act)
                 DORMANT → INTER-TRANCHE (restart act)
                 No DORMANT → ACTIVE edge (DP-3; M5-D2 §3.2.3)
  Records        PROGRAMME-DORMANCY-NN — combined live marker +
                 queryability record (DP-2; M5-D2 §3.4.1–§3.4.2)
                 PROGRAMME-RESTART-NN — restart-act record (M5-D2 §3.4.3)
  Excluded       Closure-time generation (DP-4 severed): closure
                 activities shall not produce dormant-state artefacts;
                 dormancy is an explicit, separate authority act
  Effect         Capability adopted, not applied (DP-6) — no skill
                 modified, no programme transitioned by the adoption
```

---

# 3. G-1 — Programme Procedure

## 3.1 Dormancy act (OPEN · INTER-TRANCHE → OPEN · DORMANT)

Executed only under an explicit dormancy authority act (a dormancy commission or equivalent authority grant). Step sequence:

```text
D-Step 1  Authority — obtain the dormancy authority act. No dormancy
          occurs without it (no self-executing transition exists in the
          corpus; M5-D1 §3.2).

D-Step 2  Verify entry conditions against recorded state, each with a
          documentary locator:
            C1  no active-tranche.md with Status: ACTIVE in the
                programme's state domain
            C2  no planned or authorised successor work recorded in the
                tranche map, programme map or closure records
            C3  restart conditions are recorded and checkable against
                named recorded artefacts (not scheduled or
                ambition-based)
            C4  governance corpus, active questions, active concerns
                and deferred territory are each present in existing
                records (typically the closing tranche's carry-forward
                records, CF-A…CF-F class)

D-Step 3  Verify the D-1 prohibition: confirm no completion determination
          is recorded for the programme. If one exists, STOP — the
          programme's terminal path is the existing programme-close /
          retirement path, not dormancy.

D-Step 4  Compose programme-dormancy.md using the M5-D2 §3.4.2 template.
          Discipline: every field value is either an identifier/count
          drawn from a named record or a locator to one. The record
          consumes; it does not re-record or assess (R5 discipline).

D-Step 5  Place the marker in the programme's own state domain
          (.fugue/state/<programme-domain>/programme-dormancy.md) and
          promote a copy to programme records as
          PROGRAMME-DORMANCY-<NN>.md (the promotion pattern every other
          state artefact uses; M5-D1 §8.2).

D-Step 6  Record the act in programme records (session log /
          determination record), including: the authority grant, the
          C1–C4 and D-1 verification results with locators, and the
          marker/record locations.

D-Step 7  Confirm non-mutation: no question resolved, transferred or
          renumbered; no concern reclassified; no governance corpus
          change; no existing domain file altered. Dormancy is a
          recording act (M5-D2 §3.1.3).
```

**Failure handling:** if any entry condition cannot be evidenced, the act does not proceed — record the failed check and return the programme to OPEN · INTER-TRANCHE unchanged. A partially-evidenced dormancy is never recorded.

## 3.2 Restart act (OPEN · DORMANT → OPEN · INTER-TRANCHE)

Executed only under an explicit restart authority act:

```text
R-Step 1  Authority — obtain the restart authority grant citing which
          recorded restart condition(s) (R1, R2, … from the dormancy
          record) are claimed to hold.

R-Step 2  Fresh verification — verify the claimed condition(s) against
          the named recorded artefacts. An assertion that a condition
          holds is not evidence that it holds.

R-Step 3  Create PROGRAMME-RESTART-<NN>.md in programme records using
          the M5-D2 §3.4.3 template (dormancy record consumed; what
          changed; which conditions hold with locators; authorising
          basis; destination state).

R-Step 4  Retire the live marker by verbatim preservation to programme
          records (the ECOS state-retirement precedent, E7). Never
          overwrite or delete it. The retired copy retains its episode
          number; the live name programme-dormancy.md is released.

R-Step 5  The programme stands at OPEN · INTER-TRANCHE. The existing
          tranche-open machinery then operates unchanged — no special
          pathway, no DORMANT → ACTIVE edge (DP-3).
```

## 3.3 Episode lifecycle rules

```text
E-1  One live dormancy marker per programme at any time.
E-2  Live marker is always named programme-dormancy.md in the
     programme's state domain; it carries its record-type identifier
     (PROGRAMME-DORMANCY-<NN>) in the header.
E-3  Episode number NN increments per dormancy episode (01, 02, …);
     each episode has its own promoted record and its own restart
     record if restarted.
E-4  A dormancy → restart → re-dormancy sequence produces
     PROGRAMME-DORMANCY-02 with fresh C1–C4 verification; the prior
     episode's records are history, not live state.
E-5  Retired markers are verbatim-preserved copies; they are evidence
     of past episodes, never live state.
```

## 3.4 Compatibility and migration

- **No retrofit.** The capability applies prospectively, via explicit authority acts. Existing inter-tranche programmes are not reclassified by adoption or application (DP-6).
- **ADR-GOV** remains evidence only and unchanged (R1; AG-M5-D2-6). Its eventual park, if ever authorised, would be a separate dormancy act consuming this capability under the then-current application state — never an automatic consequence of FM-M5.
- **No dormancy-from-closure.** A programme closing its final tranche does not become dormant as a side effect (DP-4 severed). If an authority wants dormancy after a closure, it issues a dormancy act afterwards, and the C1–C4 checks run against the post-closure recorded state.

---

# 4. G-2 — Agent Skill Application Guidance (for successor work)

Per DP-6 and IC-5, skill amendments are successor ratification/application work. This section records *what* the application should change and *where* — it does not perform it. Recommended amendment set:

| Skill | Guidance |
|---|---|
| **fugue-governance** (core) | Add DORMANT to the programme lifecycle state vocabulary; record the marker-priority position of `programme-dormancy.md` (same Priority-1 ladder position as `active-tranche.md`, E13); record the two transitions and the D-1 prohibition. This is the foundation amendment — apply first so consuming skills inherit consistent semantics. |
| **fugue-startup** | In state resolution: detect `programme-dormancy.md` with `Status: DORMANT` → report the dormant state with its reason, last decision and restart conditions (all in-file); do not treat the programme as work-ready; do not propose opening. No replay required — the record is the answer. |
| **fugue-tranche-open** | In Phase 1/2 state checks: if a DORMANT marker is present in the target programme's state domain, STOP before preconditions and require a restart authority act first. After the restart act restores INTER-TRANCHE, proceed through the unchanged opening path. Do **not** add any DORMANT→ACTIVE opening route (DP-3). |
| **fugue-reconcile** | No behavioural change required — it already STOPs without an ACTIVE marker. Optionally document DORMANT as a recognised, expected STOP cause so it is not surfaced as an anomaly. |
| **fugue-tranche-closure** | No behavioural change (DP-4 severed). If application documentation touches this skill at all, record explicitly: closure shall not generate dormancy artefacts; a post-closure dormancy requires a separate authority act consuming the adopted capability. |
| **fugue-programme-determine / programme-close** | No change. The D-1 prohibition routes completion-determined programmes to the existing retirement path; retirement semantics are untouched. |

**Application discipline:**

```text
A-1  Amendments go through established ratification/application practice
     (IC-5) — the adoption of capability does not self-apply.
A-2  Apply the governance-core amendment first; consuming skills second.
A-3  Each amendment is separately verifiable; do not bundle unrelated
     changes into the same application act.
A-4  Templates become canonical exactly as M5-D2 §3.4 records them, as
     dispositioned by M5-D3 — no drift, no "improvements" during
     transcription.
A-5  Application itself transitions no programme (DP-6). A dormant
     programme first appears only when an authority issues a dormancy
     act.
```

---

# 5. G-3 — State Query Guidance

## 5.1 Query patterns (single-record answers)

For a programme with a live `programme-dormancy.md`:

| Operator question | Where answered | Form |
|---|---|---|
| Where are we up to? | `Status: DORMANT` + State line + Last tranche/decision fields | Direct |
| Why did this stop? | Reason-for-dormancy field | Direct |
| Can it restart? | Restart-conditions field + Restart-pathway field | Direct (conditions, not ambitions) |
| What remains unresolved? | Questions/concerns/deferred-territory fields (counts + identifiers in-file; detail one hop via locators) | Direct + reference |
| What was the last decision? | Last-decision field with locator | Direct + reference |
| What governance applies? | Governance-position field with locators | Reference |

Agent consumption posture (AG-M5-D2-5): fields are structured lines (`Status:`, counts, identifiers, locators) — machine-parsable without replay. Detail is always exactly one hop away through the cited locator; the record is never the *only* copy of anything.

## 5.2 Absence fallback

```text
Q-1  No programme-dormancy.md in a programme's state domain → the
     programme is NOT dormant. Do not infer dormancy from prose notes in
     closed markers or closure acts. Fall back to existing inter-tranche
     discovery (prior-tranche reference where present, closure records,
     programme map).
Q-2  A retired dormancy record in programme records (not in the state
     domain) is history of a past episode — it is not live state.
```

## 5.3 Contradiction rule

If a DORMANT marker coexists with contradicting state in the same domain — e.g. an `active-tranche.md` with `Status: ACTIVE` — that is a state contradiction: surface it and stop, per the governance core's contradiction handling. Never reconcile it silently by picking one artefact.

---

# 6. G-4 — Evidence Population Guidance

## 6.1 Classification discipline

```text
V-1  Statements in a dormancy record about programme state (Status,
     counts, identifiers, last decision) are OBSERVED — drawn from
     named recorded artefacts.
V-2  The reason for dormancy and the restart conditions are
     AUTHORITY-RECORDED content of the dormancy act — they record the
     authority's determination, not an agent's assessment.
V-3  The dormancy record contains no INFERRED or ANALYTICAL content: it
     consumes and consolidates; it does not assess. Any analytical work
     belongs in the act that precedes dormancy, not in the record.
```

## 6.2 By-reference integrity

```text
V-4  Every non-identifying field carries a locator to its source record.
V-5  No population is duplicated: question registers, concern registers,
     governance corpora and carry-forward records remain in their own
     records. The dormancy record holds counts, identifiers and
     pointers only.
V-6  Counts must agree with their referenced registers at composition
     time (e.g. the active-question count equals the referenced
     register's active population). A mismatch is a composition error —
     fix the record before filing, never the register.
```

## 6.3 Preservation

```text
V-7  Live markers are working state; promoted copies and retired markers
     are programme records and receive the applicable post-closure /
     post-episode protection.
V-8  Retired markers are preserved verbatim (E7 precedent) — SHA-style
     fidelity expected where the application defines it; never edited
     after retirement.
V-9  The dormancy record is Priority-1 evidence while live. Consumers
     may rely on it for state resolution without replaying programme
     records; its promoted copy is the durable form of the same
     content.
```

## 6.4 Integrity checks (at any dormancy or restart act)

```text
V-10 Marker present ⇔ programme DORMANT (no marker without the act; no
     act without the marker).
V-11 Episode numbering is continuous and unique across the programme's
     history.
V-12 Restart records cite the exact dormancy episode consumed.
V-13 After a restart act: no live dormancy marker remains in the state
     domain; the verbatim copy exists in programme records.
V-14 After a dormancy act: existing domain files are byte-unchanged
     except for the additive marker.
```

---

# 7. Application Sequencing (successor work structure)

Recommended structure of the successor ratification/application work (not executed by FM-M5):

```text
S-1  Ratification/application authority act adopting the guidance into
     the skill documentation set (per IC-5 practice).
S-2  Governance-core amendment (state vocabulary, marker priority,
     transitions, D-1 prohibition).
S-3  Consuming-skill amendments (startup, tranche-open; optional
     reconcile documentation) — after S-2.
S-4  Template canonicalisation (M5-D2 §3.4 templates as dispositioned).
S-5  Acceptance checks (§8) executed against the amended skills.
S-6  No programme is transitioned by S-1…S-5. First live dormancy
     occurs only when a programme authority separately issues a
     dormancy act.
```

FM-M5's own tranche execution ends with this guidance. The capability stands adopted-but-unapplied at M5-T1 closure — a normal, intended posture under DP-6, and itself consistent with the dormancy capability's philosophy: state recorded, restart conditions known, work explicitly not yet authorised.

# 8. Acceptance Checks for Future Application

```text
AC-1  No skill documentation asserts or implements a DORMANT → ACTIVE
      transition edge.
AC-2  No skill generates dormancy artefacts at closure, automatically or
      semi-automatically (DP-4).
AC-3  fugue-tranche-open STOPs on a live DORMANT marker and requires a
      restart act.
AC-4  fugue-startup reports dormant state with reason, last decision and
      restart conditions from the single record.
AC-5  Canonical templates match M5-D2 §3.4 as dispositioned by M5-D3,
      verbatim.
AC-6  Application transitions no programme; ADR-GOV remains untouched.
AC-7  D-1 prohibition is represented wherever dormancy entry is
      described.
```

---

# 9. Boundary Compliance

| Boundary | Compliance |
|---|---|
| Guidance, not application (DP-6; IC-5) | No skill, state domain or programme is modified by this document; its only write is its own programme-record file and the tranche marker status line |
| No design revisit (authority direction) | §2 is a fixed reference to the adopted specification; procedures restate it without alteration; any apparent divergence defers to M5-D2/M5-D3 |
| Lifecycle, not governance (IC-3; AG-M5-D2-4) | G-1…G-4 create no ownership, portfolio, prioritisation, funding or cross-programme construct |
| ADR-GOV evidence only (R1; AG-M5-D2-6) | §3.4 records the non-retrofit and non-transition posture explicitly |
| State-domain exclusivity (R3; IC-1) | All guidance addresses programme-owned state domains and skill documentation; nothing touches protected or foreign domains |
| Determination exclusivity (R4) | No outcome is rendered here; M5-D3's determination stands as made |

---

# 10. Conclusion

M5-D4 is complete. The guidance converts the adopted capability into executable procedure: a seven-step dormancy act and five-step restart act with verification duties and failure handling; a per-skill amendment map for the successor application work, ordered core-first with the DP-4 severance enforced; single-record query patterns with an absence fallback and contradiction rule; and evidence-population discipline keeping dormancy records observed-and-authority-recorded, by-reference, and preserved verbatim. The capability leaves FM-M5 adopted-but-unapplied, exactly as DP-6 sequenced.

```text
Confidence Score: 88
Confidence Level: HIGH
```

Basis: no new design is introduced — every procedure is a mechanical decomposition of the adopted specification (M5-D2 §3 as dispositioned by M5-D3) against precedents already fresh-verified in M5-D1 (verbatim preservation E7; marker priority E13; carry-forward record form E12; the no-self-executing-transition observation underpinning D-Step 1). The skill-amendment map rests on the skill behaviours read this session (reconcile STOP rule; tranche-open ACTIVE-marker STOP). Residual uncertainty: none material to the guidance itself — application timing, act form and ratification mechanics remain successor-authority discretion by design (DP-6), and are flagged as such rather than predicted.

---

*End of M5-D4 — Implementation Guidance*