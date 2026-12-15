# FM-D1 — Fugue Methodology Marker Allocation Report (FM-M8)

Commission: AUTHORITY-FUGUE-METHODOLOGY-WORK-STATE-AND-TRANCHE-LIFECYCLE-ASSESSMENT-01 §2 · Executor: Zed · Date: 2026-12-15 · Status: REPORT — allocation recorded; ratification reserved to the Authority.

## 1. FM Register Inspection (FM-WA-01, FM-WA-14)

All FM-series identifiers verified against authoritative records (repo-wide grep for `FM-M1..M10` across `.fugue/`, `docs/`, `.agents/`; every hit inspected):

| Identifier | Status | Authoritative record(s) |
|---|---|---|
| FM-29 | Unapproved methodology finding (outside the FM-M series) | `.fugue/history/governance/FM-29_PROGRAMME_GOVERNANCE_LAYER.md`; rehearsal working state `.fugue/state/fm-29-validation/` (registry notes it is an unapproved finding) |
| FM-M1 / FM-M2 | Ratified (Ratification Directive) | `.fugue/history/governance/FM-M1_M2_RATIFICATION_DIRECTIVE.md`; disposition `AD-FM-M12-R1_FM-M1_M2_RATIFICATION_DISPOSITION.md`; trial evidence `FM-M1_M2_TRIAL_EVIDENCE.md` |
| FM-M3 | Ratified (Authority Context Capture) | `.fugue/history/governance/FM-M3_AUTHORITY_CONTEXT_CAPTURE.md`, `FM-M3_METHODOLOGY_REVIEW.md`; disposition `AD-FM-M3-R1_FM-M3_RATIFICATION_DISPOSITION.md` |
| FM-M4 | CLOSED programme (governance institutionalisation) | `.fugue/history/governance/FM-M4/` (closure `FM-M4-CLOSURE-01.md`, programme record, gap analyses) |
| FM-M5 | CLOSED programme 2026-11-03 (dormancy + programme registry capability) | `.fugue/history/governance/FM-M5/` (closure `programme-history/programme-closure-record.md`, determination `FM-M5-EVIDENCE-REVIEW-01.md`); retired working domain `.fugue/state/fm-m5/` |
| FM-M6 | CONSUMED — retired methodology programme ("FM-M6 — DECOR Model Conformance"), closed/retired 2026-11-19 | `.fugue/history/governance/FM-M6/FM-M6-T1/` (closure `FM-M6-T1-CLOSURE-01.md`, authority record, DECOR rulings M6-R1..M6-R4); retired working domain `.fugue/state/fm-m6/programme-retired.md` |
| FM-M6-CANDIDATE | OPEN future concern (concern ID, **not** a marker) | `.fugue/future/FM-M6-CANDIDATE-project-scope-future-concern.md` (FUTURE CONCERN — recorded; do not pursue; D-ACT-4 design-input addendum linked 2026-12-15) |
| FM-M7 | ADOPTED · ACTIVE directive + application record (Fugue-Fast Operational Model) | `.fugue/history/governance/FM-M7_FUGUE_FAST_OPERATIONAL_MODEL.md`, `FM-M7_APPLICATION-01_FUGUE_FAST_OPERATIONALISATION.md` (both recorded 2026-11-22) |
| FM-M8 | **UNALLOCATED** | Repo-wide search: zero occurrences |
| FM-M9 / FM-M10 | **UNALLOCATED** | Sole "FM-M9" occurrence is a corrected historical typo: `.fugue/history/DEMO-ALIGNMENT/DEMO-AL-3/session-log.md` L208 ("delegated under FM-M9 — correction, FM-M7"); no FM-M10 occurrences |

## 2. Allocation Convention (observed)

No separate register file formalises allocation; the convention is established by precedent across the corpus:

1. **Sequential next-unused number** in the FM-M series (M1/M2 → M3 → M4 → M5 → M6 → M7); mistaken numbers are corrected, never consumed (the DEMO-AL-3 FM-M9→FM-M7 correction demonstrates that an erroneous reference does not allocate an identifier).
2. **Records placed at `.fugue/history/governance/`** (persistent governance records; FM-M7 placement note names this convention explicitly).
3. **Programme-form markers** (M4, M5, M6) additionally receive `.fugue/history/governance/FM-M<n>/` record directories and retired working domains at `.fugue/state/fm-m<n>/`; **directive-form markers** (M7) may be recorded as single persistent records without a programme.
4. **Concern IDs are not markers**: `FM-M6-CANDIDATE` is a future-concern identifier; the M6-R4 disambiguation ruling (`.fugue/history/governance/FM-M6/FM-M6-T1/DECOR.md` L23) confirms identifier collisions resolve by citing the ruling, and future identifier collisions are resolved by citing the FM-M6-T1 Authority Record.

## 3. Allocation Determination

**FM-M8 is the next valid Fugue Methodology marker.** It is hereby **allocated and reserved** for the work-state and tranche-lifecycle methodology lineage arising from AUTHORITY-FUGUE-METHODOLOGY-WORK-STATE-AND-TRANCHE-LIFECYCLE-ASSESSMENT-01, with this package recorded at `.fugue/history/governance/FM-M8/` per convention item 2. Allocation is a recording act only (commission §2: marker allocation is not implementation authority); FM-M8 becomes operative only through a separate Authority ratification of the proposed amendment (FM-D10/FM-D12).

No identifier is duplicated (FM-WA-14); no existing methodology work is renumbered; no competing sequence is created.

## 4. Disclosed Wrinkle — "FM-M6" references in D-ACT-4

D-ACT-4 (`.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-FUGUE-D-ACT-4-WORK-STATE-GOVERNANCE-CLARIFICATION-01.md` §3) states "FM-M6 remains the appropriate future governance-formalisation concern" and "FM-M6 SHALL consume the D-ACT-1 execution evidence and WR-D1..D12 assessment as design inputs. FM-M6 REMAINS UNIMPLEMENTED."

Per M6-R4, the marker **FM-M6** denotes the retired DECOR Model Conformance programme and cannot host new methodology work. The D-ACT-4 reference is therefore read — consistently with its own scope enumeration (working-artefact lifecycle, programme/tranche ownership, promotion, historical preservation, reference migration, working-copy retirement, cross-programme transfer, retention, archive protection, authority requirements) and with the D-ACT-4 design-input addendum already recorded in the concern document — as referring to the **FM-M6-CANDIDATE future concern** (project scope / themes / cross-cutting artefacts), whose "Project Working Artefacts" gap is exactly the subject matter of this commission. This reading is recorded here and in FM-D4; final interpretive confirmation is reserved to the Authority (FM-D12 recommendation R-2). This is not an allocation ambiguity: the marker itself is unambiguously FM-M8.

## 5. Acceptance

FM-WA-01 PASS · FM-WA-02 PASS · FM-WA-14 PASS. FM-M6 preserved pending the FM-D4 overlap determination; FM-M6-CANDIDATE untouched.
# FM-D10 — Proposed Methodology Amendment Text

Status: **DRAFT — NOT RATIFIED.** Prepared per commission §10/§13 as a proposal only; no methodology modification is effected by this document or by this assessment. Ratification, amendment or rejection is an Authority act. Style follows the FM-M7 directive convention (recorded verbatim on ratification; placed at `.fugue/history/governance/`).

---

```text
FM-M8
Fugue Methodology Directive
Work-State and Tranche Lifecycle Model

Status:      PROPOSED — awaits Authority ratification
Series:      Fugue Model methodology amendments (FM-M series)
Precedent:   D-ACT-1 bounded pattern; WS-5 recording determination;
             PWA-6/CR-05 disposition mechanism
Design inputs: WR-D1..D12; DACT1-D1..D12; D-ACT-1..4 instruments;
             FM-M6-CANDIDATE future concern (consumed by reference)
```

### 1. Purpose

Fugue recognises five record classes and a permissive Project Working Artefact
surface, but has no general lifecycle for dispositioning project working
artefacts or associating their continuing work with programme, tranche and
workstream governance. This directive supplies that lifecycle without
creating a new record class, archive location, or authority shortcut.

### 2. Ownership Rules (O)

O-1 Ownership of a project working artefact is established, in precedence
    order, by: (1) a live Authority commission naming the population;
    (2) the owning programme's authoritative state-domain records;
    (3) the programme registry (derived, non-authoritative); (4) the
    future-concern register. Naming or directory proximity is never
    ownership evidence.

O-2 An artefact with unresolved ownership is retained without mutation and
    classified as ownership-unresolved; it is an Authority decision input,
    never self-dispositioned.

O-3 An open tranche owns only what its commissions create or expressly
    name. Open status is not ownership of related artefacts.

### 3. Alignment Rules (A)

A-1 Project work enters a tranche only through formal commissioning under
    the serial-commissioning discipline in force (e.g. R-17-4).
A-2 A closed tranche is never reopened to preserve evidence; preservation
    into its record node is a byte-faithful, additive Authority act.
A-3 A programme without an open tranche receives artefact questions as
    decision inputs; a new tranche opens only via the tranche-open
    lifecycle under its own commission.
A-4 The existence of a work directory, candidate material or evidence
    never creates a tranche, activates an uncommissioned tranche, or
    constitutes implementation authority.

### 4. Routing Rules (W)

W-1 Every classified project working artefact routes to exactly one of:
    (A) continue under existing commission authority; (B) commission or
    work-unit proposal (no implementation before the instrument);
    (C) historical promotion/preservation under §6; (D) future-concern
    routing; (E) cross-programme return under §7; (F) ownership-unresolved
    hold under O-2.
W-2 Classification is never commissioning and never implementation authority.

### 5. Recording Rules (S, E)

S-1 Implementation narrative belongs to the owning tranche session log:
    work-unit creation, implementation transitions, authority changes,
    material governance observations, reconciliation outcomes, evidence
    references, acceptance and closure milestones.
S-2 A mid-tranche session log is established by Authority determination or
    ratified rule, with disclosure (no opening log; where pre-establishment
    narrative lives), an identity/record anchor, a pre-establishment status
    table by reference, and no retrospective duplication or backfill.
S-3 The session log records narrative only; it never duplicates the
    evidence corpus. External evidence is cited by exact path + stable
    locator (+ work unit, Authority instrument, validation status, digest
    where preservation requires).
S-4 Session logs live inside their owning tranche directory and cite other
    tranches' logs by path + locator; content is never duplicated across
    tranche boundaries.
S-5 The active-tranche Working-State record remains the authoritative
    current-position marker; the session log is the narrative record.
E-1 Evidence placement uses existing governed locations: test results at
    the configured results path; approved design artefacts in the
    approval-gated design directory; working-state governance documents in
    the programme state domain; Authority instruments in programme history.
E-2 A substantial project-scoped in-flight artefact with no compliant home
    requires a narrow Authority working-surface request; no default work
    directory is created.

### 6. Preservation and Retirement Rules (H, R)

H-1 Historical promotion follows the ten-stage Work-State Preservation
    Pattern: inventory → classify (assessment labels only) → verify
    ownership → authorise destination (existing permitted locations only;
    no new archive class) → preserve byte-faithfully → verify destination
    digests → map references additively → assess dependencies → determine
    retirement eligibility → retire only under authority.
H-2 Individual evidence artefacts are preserved in full; no summary or
    consolidated digest replaces them.
H-3 Historical documents are never rewritten to repair paths; reference
    corrections use additive mapping records (source path, destination,
    digests, citations, authority reference).
H-4 Pre-existing historical records are verified unmodified by any
    preservation act.
H-5 Reproducibility material is retained until its continuing necessity is
    separately determined.
R-1 Working-copy retirement requires: verified preservation; explicit
    population listing; reference mapping complete; no active consumer;
    no specialised-lifecycle prohibition; no unique-evidence loss; a
    recorded retirement manifest; recoverable snapshot before removal.
R-2 No partial deletion for inventory tidiness; no wildcard cleanup.
R-3 Any stage failure stops the affected population and returns it for
    Authority disposition; rollback never rewrites accepted history.

### 7. Cross-Programme Rules (X)

X-1 Cross-programme transfer requires verified ownership, owner-governance
    approval, an authorised destination, verified digests, a complete
    reference-migration plan, and individual attributability.
X-2 No transfer disrupts an active tranche, reopens a closed programme, or
    bypasses a specialised lifecycle.
X-3 Active material of another programme is retained in place.

### 8. Specialised-Record Precedence (P)

P-1 ADR candidates, accepted ADRs, future concerns/FCQR records and XM8
    preservation evidence follow their established lifecycles; nothing in
    this directive relocates, retires, closes or reassigns them through
    ordinary work-state disposition.
P-2 Where this directive and a specialised lifecycle could both apply, the
    specialised lifecycle governs.

### 9. Closure (C)

C-1 Recorded outputs of an open tranche are mutable while it is open and
    protected at closure, per the standing history exception.
C-2 Tranche closure consumes the session log, DECOR and recorded evidence
    as closure evidence; post-closure amendments require explicit
    Authority approval (Ratified Records semantics).

### 10. Relationship to Prior Instruments

This directive generalises the D-ACT-1 bounded precedent without converting
it into standing permission; it adopts the WS-5 recording determination's
C-1..C-3 semantics as general rules; it consumes FM-M6-CANDIDATE as a
design input and does not close it (disposition is a separate Authority
act). PWA-6/CR-05 remains the disposition mechanism where this directive
does not apply.
```

---

## Ratification Notes for the Authority

1. Rule numbering is provisional; the Authority may renumber on issue.
2. FM-D9 §1 lists the bounded skill amendments that would operationalise S-1..S-5, E-1..E-2, H-1..H-5 and R-1..R-3; alternatively a dedicated skill may carry the P-1..P-10 pattern.
3. Upon ratification the directive text should be recorded verbatim at `.fugue/history/governance/FM-M8/` (or the Authority-designated location) per the FM-M7 convention, and any application to specific programmes proceeds by the FM-M5/M7 application-record precedent.
# FM-D11 — Acceptance and Migration Test Matrix

**Status:** COMPLETE — read-only assessment; no migration executed.
**Commission:** AUTHORITY-FUGUE-METHODOLOGY-WORK-STATE-AND-TRANCHE-LIFECYCLE-ASSESSMENT-01
**Authority:** figurativelycthulhu · **Executor:** Zed · **Programme:** Fugue Methodology · **Marker:** FM-M8 (allocated, FM-D1)
**Deliverable reference:** commission §11 (FM-WA-01..16) and §12 (FM-D11).

---

## 1. Acceptance Matrix — FM-WA-01..FM-WA-16

| ID | Requirement | Determination | Evidence (path + locator) | Result |
|----|-------------|---------------|---------------------------|--------|
| FM-WA-01 | Existing FM allocation register inspected | FM-M1..M7 series inspected at `.fugue/history/governance/`; FM-29 unapproved finding noted; no competing allocation sequence found | FM-D1 §2–§3; `.fugue/history/governance/` (FM-M1_M2 ratification, FM-M3, FM-M4-CLOSURE-01, FM-M5 closure, FM-M6/FM-M6-T1 DECOR M6-R4, FM-M7 operational model) | PASS |
| FM-WA-02 | Next valid marker allocated or reserved | **FM-M8** allocated. Verified free: repo-wide search finds no FM-M8/FM-M9/FM-M10 identifier anywhere; sole "FM-M9" occurrence is a corrected typo in `DEMO-ALIGNMENT/DEMO-AL-3/session-log.md` L208 | FM-D1 §4–§5 | PASS |
| FM-WA-03 | FM-M6 relationship explicitly determined | **Outcome C** — new, independently numbered FM commission (FM-M8) that consumes FM-M6-CANDIDATE by reference as a design input. Outcome A impossible (M6-R4: FM-M6 marker consumed, programme retired); B and D rejected with reasons | FM-D4 §3–§5; `.fugue/history/governance/FM-M6/FM-M6-T1/DECOR.md` L23 (M6-R4) | PASS |
| FM-WA-04 | D-ACT-1..4 evidence assessed | All four instruments plus the reconciliation, active-tranche confirmation, WS-5 compatibility report and WS-5 recording determination consumed and classified into binding rules / exceptions / precedents / gaps | FM-D2 (8-activity table, rule-class distinction) | PASS |
| FM-WA-05 | Existing governance distinguished from proposed changes | Binding existing rules separated from gaps **G-A..G-I**; proposed model (FM-D10) contains only the gap-filling rules, each traced to a governing precedent | FM-D3 §2–§3; FM-D10 §1 | PASS |
| FM-WA-06 | Programme and tranche ownership rules established | Ownership precedence O-1 (commission → state domain → registry → future register; naming/directory proximity never ownership evidence), O-2 unresolved-hold, O-3 open-tranche scope | FM-D5 §2; FM-D10 §2 | PASS |
| FM-WA-07 | Existing open-tranche alignment addressed | Scenario S-1 (artefact → open tranche): enters only via commissioning A-1; open status is not blanket ownership (O-3) | FM-D5 §3 (S-1..S-6); FM-D10 §3 | PASS |
| FM-WA-08 | New-tranche criteria addressed | Tranche creation only via the tranche-open lifecycle under its own commission (A-3); artefacts never create or activate tranches (A-4) | FM-D5 §5; FM-D10 §3 | PASS |
| FM-WA-09 | Session-log adoption addressed | Session-log lifecycle S-1..S-5 covering mid-tranche establishment, narrative scope, path+locator citation, cross-tranche citation discipline, and active-tranche Working-State primacy | FM-D6 §3; FM-D10 §5 | PASS |
| FM-WA-10 | Historical preservation lifecycle specified | Ten-stage Work-State Preservation Pattern (inventory → classify → verify ownership → authorise destination → preserve byte-faithfully → verify digests → map references → assess dependencies → determine retirement eligibility → retire only under authority) | FM-D7 §2; FM-D10 §6 H-1 | PASS |
| FM-WA-11 | Retirement and reference integrity addressed | R-1..R-3 retirement gates; H-3 additive reference mapping; H-2 no summary replaces individual evidence; historical documents never rewritten | FM-D7 §4–§6; FM-D10 §6 | PASS |
| FM-WA-12 | Cross-programme approval requirements preserved | X-1..X-3 generalise D-ACT-2 gates D2-G1..G10; owner-governance approval mandatory; active material of another programme retained in place | FM-D8 §2–§3; FM-D10 §7 | PASS |
| FM-WA-13 | ADR/FCQR/XM8 governance preserved | P-1..P-2 specialised-record precedence: established lifecycles govern; nothing in the directive relocates, retires, closes or reassigns them | FM-D10 §8; verified against `.fugue/work/adr-candidates/`, `.fugue/future/`, XM8 records (all unmodified) | PASS |
| FM-WA-14 | No existing methodology identifier duplicated | FM-M8 confirmed unallocated; FM-M1..M7 identifiers left intact; no renumbering proposed | FM-D1 §5 | PASS |
| FM-WA-15 | No governance skill or configuration modified | Read-only assessment. Git status at HEAD `10ac75ff` shows the only new content is the additive FM-M8 package; `.agents/skills/`, `.fugue/fugue-config.yaml`, `.fugue/work/README.md` (PWA-1..8) all unmodified | `git --no-optional-locks status`; FM-D9 §4 (impact proposals only) | PASS |
| FM-WA-16 | Future implementation commission prepared | Four-step implementation sequencing defined; two skill-amendment options identified for Authority selection; implementation commission recommendation issued in FM-D12 R-4 | FM-D9 §5; FM-D12 R-4 | PASS |

**Verdict: FM-WA-01..16 — ALL PASS.** No criterion was satisfied by modifying governance; all were satisfied by assessment and proposal.

---

## 2. Migration Tests — M-01..M-10

These are assertions of current verified state and of the forward-only adoption path a ratified FM-M8 would take. **No migration has been executed**; "no change" is itself the test outcome for M-01..M-07.

### M-01 — Existing open tranches unaffected

- CHORAIS-MVP-ER-01: OPEN · ACTIVE-TRANCHE at `.fugue/state/CHORAIS-MVP-ER/active-tranche.md` — unmodified by this assessment.
- ECOS-F:17: OPEN · ACTIVE at `.fugue/state/ecos/active-tranche.md` — unmodified.
- Registry rows (`.fugue/programmes/INDEX.md` L56–L57) untouched.
- **Result: PASS** — assessment produced zero state mutations.

### M-02 — ECOS-F:17 session log already exists

- Verified: `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-17-Applications-Trust/session-log.md` exists. ECOS-F tranches 2–17 all follow the `<tranche-record-node>/session-log.md` convention.
- If FM-M8 is ratified, S-1..S-5 apply to ECOS-F:17 **forward only**; no backfill, no restructure of the existing log.
- **Result: PASS** — no retrospective application required.

### M-03 — CHORAIS-MVP-ER-01 session log already adopted

- Established mid-tranche under the WS-5 Workstream Recording Determination C-1 (ADOPT): `.fugue/history/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/session-log.md`.
- Mid-tranche establishment disclosures (no opening log; pre-establishment narrative by reference; no backfill) already recorded; FM-M8 S-2 codifies the same pattern for future cases rather than rewriting this one.
- **Result: PASS** — no retrospective application or duplication.

### M-04 — M6-R4 citations resolve

- FM-D4 and FM-D10 cite `.fugue/history/governance/FM-M6/FM-M6-T1/DECOR.md` L23 (ruling M6-R4: FM-M6 marker consumed; programme retired). Locator verified live.
- **Result: PASS.**

### M-05 — No record class invented

- The five established record classes (state / work / history / future / programmes) and the Project Working Artefact surface are unchanged. FM-M8 proposes rules *within* existing classes; the DRAFT directive explicitly creates "no new record class, archive location, or authority shortcut" (FM-D10 §1).
- **Result: PASS.**

### M-06 — Specialised lifecycles untouched

- ADR candidates (`.fugue/work/adr-candidates/` under CM-1..CM-5), future concerns (`.fugue/future/`, incl. FM-M6-CANDIDATE and its D-ACT-4 design-input addendum), and XM8 preservation records are unmodified.
- **Result: PASS.**

### M-07 — Held populations unaffected

- The twenty-five held D-ACT-1 populations, the WS-1 working-path-citation hold, RC-WS4-6 reproducibility material and DEMO-AL-MINI-1 remain in `.fugue/work/` under PWA-6/CR-05 disposition authority (D-ACT-4 §2). This assessment neither releases nor touches them.
- **Result: PASS.**

### M-08 — Ratification migration path

- If ratified: directive text is recorded verbatim at `.fugue/history/governance/FM-M8/` (or the Authority-designated location) per the FM-M7 placement convention; application to specific programmes proceeds by the FM-M5/M7 application-record precedent.
- No historical record is rewritten; prior Authority acts remain valid under PWA-6/CR-05 where FM-M8 does not apply (FM-D10 §10).
- **Result: PASS** (path defined; execution reserved to the separate implementation commission).

### M-09 — In-flight ECOS-F:17 compatibility

- ECOS-F:17 WS-G/WS-S commissions proceed under their existing authority; X-3 retains active material in place; nothing in FM-M8 forces adoption, restructure or transfer of ECOS working state.
- **Result: PASS** — forward-only, non-disruptive.

### M-10 — WS-5 recording-model compliance

- WS-5, when separately commissioned under CHORAIS-MVP-ER-01, will record per the already-determined pathway: session log and Authority instruments under `.fugue/history/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/` (normal tranche operation; the standing history exception keeps recorded outputs of an open tranche mutable while open); execution/validation evidence at `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/`; approved design artefacts at `docs/design/`; governance working documents at `.fugue/state/CHORAIS-MVP-ER/`. No default `.fugue/work/` population.
- FM-M8 S-1..S-5 / E-1..E-2 codify this exact model; ratification changes nothing for WS-5, which is already governed by the WS-5 recording determination.
- **Result: PASS** — FM-M8 is consistent with, and would merely generalise, the in-force WS-5 determination.

---

## 3. Rule-code traceability

Every rule family in the FM-D10 draft traces to a deliverable; the ten-stage preservation pattern is deliberately un-coded ("Stage 1..10") so that the P-code family remains reserved for specialised-record precedence (P-1..P-2) — no code collision exists in the draft.

| FM-D10 family | Rules | Source deliverable |
|---------------|-------|--------------------|
| O (ownership) | O-1..O-3 | FM-D5 §2 |
| A (alignment) | A-1..A-4 | FM-D5 §3, §5 |
| W (routing) | W-1..W-2 | FM-D6 §2 |
| S (session log) | S-1..S-5 | FM-D6 §3 |
| E (evidence placement) | E-1..E-2 | FM-D6 §4 |
| H (preservation) | H-1..H-5 | FM-D7 §2–§4 |
| R (retirement) | R-1..R-3 | FM-D7 §5 |
| X (cross-programme) | X-1..X-3 | FM-D8 §2 |
| P (specialised precedence) | P-1..P-2 | FM-D3 §2; FM-D7 §7 |
| C (closure) | C-1..C-2 | FM-D6 §5 |

---

## 4. Verdict

FM-WA-01..16: **ALL PASS.** Migration tests M-01..M-10: **ALL PASS** (as verified current-state assertions and a defined forward-only ratification path). No migration, no governance modification, no working-copy movement and no historical rewrite occurred at any point in this assessment.

The package is decision-ready for Authority determination (FM-D12).
# FM-D12 — Authority Decision Briefing and Implementation Commission Recommendation

**Status:** COMPLETE — decision-ready package for Authority determination. No implementation authority exercised or implied.
**Commission:** AUTHORITY-FUGUE-METHODOLOGY-WORK-STATE-AND-TRANCHE-LIFECYCLE-ASSESSMENT-01
**Authority:** figurativelycthulhu · **Executor:** Zed · **Programme:** Fugue Methodology · **Marker:** FM-M8 (allocated, FM-D1)
**Acceptance basis:** FM-WA-01..16 and M-01..M-10 ALL PASS (FM-D11).

---

## 1. Assessment summary

The completed Chorais MVP work-state activities (reconciliation, D-ACT-1..4, active-tranche confirmation, WS-5 compatibility and recording determinations) established, case by case, a complete lifecycle for project working artefacts that Fugue governance currently covers only in fragments. This assessment consumed that evidence, verified that no existing FM marker or lifecycle already supplies the missing general rules (FM-D1, FM-D3), resolved the FM-M6 relationship (FM-D4), and produced a decision-ready DRAFT directive — **FM-M8, the Work-State and Tranche Lifecycle Model** (FM-D10) — with rule families O (ownership), A (alignment), W (routing), S (session log), E (evidence placement), H (preservation), R (retirement), X (cross-programme), P (specialised precedence) and C (closure), plus the ten-stage Work-State Preservation Pattern.

## 2. Key findings

1. **Marker allocation: FM-M8.** FM-M1..M7 consumed; no FM-M8/M9/M10 exists anywhere in the repository (FM-D1 §5). Allocation is registration, not implementation authority.
2. **FM-M6 relationship: Outcome C.** FM-M8 is a new, independently numbered commission that consumes the **FM-M6-CANDIDATE future concern** by reference as a design input. Outcome A is impossible (M6-R4: FM-M6 marker consumed, programme retired); Outcomes B and D rejected (FM-D4). The concern's status is unchanged by this assessment.
3. **Governance gaps G-A..G-I** (disposition lifecycle, mid-tranche session-log establishment, in-flight substantial artefacts, artefact–tranche association, reference migration, cross-programme transfer, promotion outside closure, retirement eligibility) are covered by existing binding rules only in part; the draft supplies the remainder without weakening any protection (FM-D3).
4. **Precedent discipline preserved.** D-ACT-1 remains a bounded precedent (Preserve → Verify → Map → Assess → Retire Only When Eligible), generalised by *proposal only*; no successful individual act is converted into standing permission (FM-D2 rule-class distinction; FM-D10 §10).
5. **WS-5 recording model already in force.** The WS-5 Workstream Recording Determination (C-1..C-3) is adopted as general rules S-1..S-5/E-1..E-2 in the draft — ratification would change nothing for WS-5, which is governed by that determination today.

## 3. Decisions required of the Authority

| ID | Decision | Options | Recommendation |
|----|----------|---------|----------------|
| **R-1** | Determine the FM-M8 directive (FM-D10) | Ratify as drafted / ratify as amended / reject | **Ratify or amend.** The draft is traced rule-by-rule to accepted evidence and creates no new record class, archive location or authority shortcut |
| **R-2** | Confirm the reading of D-ACT-4's "FM-M6" reference | Confirm as the FM-M6-CANDIDATE *concern* (concern ID, not the consumed FM-M6 marker) / reject | **Confirm** (FM-D1 §4). The reference is to the open future concern; M6-R4 makes any other reading impossible |
| **R-3** | Disposition FM-M6-CANDIDATE upon ratification | Explicitly record CONSUMED-BY-FM-M8 / leave open | **Record CONSUMED-BY-FM-M8 as an explicit Authority act at ratification** — never silently. Until then the concern remains OPEN and unchanged |
| **R-4** | Authorise the separate implementation commission | (a) bounded amendment to `.agents/skills/fugue-governance/SKILL.md` §8/§9 + work-model S-rules + tranche-open/reconcile cross-references; (b) dedicated new skill carrying the lifecycle | **Authority's choice** (FM-D9 §2–§3). If ratified, recommend a single narrow implementation commission executing exactly one option, with acceptance gates derived from FM-WA-01..16 |
| **R-5** | Confirm the marker allocation | Confirm FM-M8 / renumber on issue | **Confirm FM-M8**; rule numbering within the directive may be adjusted at issue without affecting the allocation |
| **R-6** | Adoption posture | Forward-only application / retrospective application | **Forward-only.** M-02/M-03 confirm existing session logs (ECOS-F:17, CHORAIS-MVP-ER-01) need no retrospective treatment; no backfill, no restructure, no historical rewrite |

## 4. WS-5 boundary (commission §15)

Completion of this FM assessment is **preferred before WS-5 commissioning but is not a prerequisite**: the WS-5 recording pathway is already determined and in force (WS-5 Workstream Recording Determination, C-1..C-3), and WS-5's substantive commissioning discipline is unchanged by this assessment.

**WS-5 REMAINS NOT OPENED.** Nothing in the FM-M8 package opens, gates, delays or re-scopes WS-5. Per the Active-Tranche Status Confirmation and the D-ACT-1 Acceptance disposition, WS-5 and subsequent CHORAIS-MVP-ER workstreams record under normal tranche operation: session log and Authority instruments under `.fugue/history/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/`, evidence at governed locations, active state at `.fugue/state/CHORAIS-MVP-ER/active-tranche.md` — with no default `.fugue/work/` population.

## 5. Governance safeguards maintained throughout

- All thirteen standing pauses: **IN FORCE** (untouched).
- R-17-4 serial commissioning: **BINDING**.
- R-17-6 concern preservation: **BINDING**.
- ADR / FCQR / XM8 lifecycles: **UNMODIFIED** (P-1..P-2 precedence).
- PWA-6/CR-05: **RETAINED** as the disposition mechanism pending FM-M8 ratification (D-ACT-4).
- No programme reopened; no tranche altered; ECOS-F:17 OPEN · ACTIVE status preserved (M-01, M-09).
- No `.fugue/work/` population created (commission §13); the package lives at `.fugue/history/governance/FM-M8/` per the FM-M7 placement precedent.
- No remote push performed.

## 6. Stop conditions

None triggered. FM marker allocation was unambiguous (verified repo-wide); FM-M6 ownership was reconcilable by reference without supersession; no existing lifecycle was bypassed; no new record class was required; no historical evidence was modified; no governance skill had to be changed to complete the assessment (FM-D9 proposes amendments only).

## 7. Executor recommendation

**PROCEED TO AUTHORITY DETERMINATION.** The recommended decision set is R-1 ratify/amend, R-2 confirm concern reading, R-3 explicit CONSUMED-BY-FM-M8 act at ratification, R-4 single narrow implementation commission, R-5 confirm allocation, R-6 forward-only adoption. The implementation commission (R-4) is the only step that may modify governance skills or configuration, and it must not be conflated with this assessment.
# FM-D2 — Recent Work-State Governance Activity Summary

Commission §3 · Executor: Zed · Date: 2026-12-15 · Programme of origin: Chorais MVP Execution Realisation (CHORAIS-MVP-ER-01, OPEN AND ACTIVE). All citations path + locator; source records preserved unmodified.

## 1. Activity Inventory

| # | Activity | Authority instrument | Primary records (path) | Outcome |
|---|---|---|---|---|
| 1 | Work-state reconciliation (read-only estate assessment) | AUTHORITY-CHORAIS-MVP-ER-01-FUGUE-WORK-STATE-RECONCILIATION-01 (+ DISPOSITION-01) | `.fugue/work/AUTHORITY-CHORAIS-MVP-ER-01-FUGUE-WORK-STATE-RECONCILIATION-01/` — WR-D1..D12; execution record `WR-EXEC-D-ACT-3-NARROW-RETIREMENT-EXECUTION-RECORD-01.md` | 954-file inventory; W-A..W-I classification; ownership matrix; four-act decision register; decisive finding **F1**: no established lifecycle defines work-directory archival/relocation/retirement — PWA-6/CR-05 explicit authority act is the only disposition mechanism |
| 2 | D-ACT-1 historical preservation + conditional retirement | AUTHORITY-CHORAIS-MVP-ER-01-FUGUE-D-ACT-1-HISTORICAL-PRESERVATION-01 (+ acceptance disposition) | `.fugue/work/AUTHORITY-CHORAIS-MVP-ER-01-FUGUE-D-ACT-1-HISTORICAL-PRESERVATION-01/` — DACT1-D1..D12; preserved evidence `.fugue/history/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/` (tranche-grouped layout: `workstreams/{WS-1,WS-3,WS-4}/<COMMISSION>/` + tranche-root commission dirs) | 396/396 files preserved byte-faithfully (35 commission populations); 399 pre-existing records untouched; 9 populations (64 files) retired only after verified gates; 25 populations HELD pending reference-migration authority; RC-WS4-6 reproducibility retained; ADR/FCQR/XM8 riders verified |
| 3 | D-ACT-2 cross-programme ownership | AUTHORITY-CHORAIS-MVP-ER-01-FUGUE-D-ACT-2-CROSS-PROGRAMME-DISPOSITION-01 | `.fugue/work/AUTHORITY-CHORAIS-MVP-ER-01-FUGUE-D-ACT-2-CROSS-PROGRAMME-DISPOSITION-01/` — D2-D1..D6 | Transfer eligibility accepted; execution HELD pending owner approval (gates D2-G1..G10); ECOS-F:17 active material RETAIN IN WORK; DEMO-AL-MINI-1 held for clarification |
| 4 | D-ACT-3 narrow retirement | AUTHORITY-CHORAIS-MVP-ER-01-FUGUE-D-ACT-3-NARROW-RETIREMENT-01 | `.fugue/work/AUTHORITY-CHORAIS-MVP-ER-01-FUGUE-WORK-STATE-RECONCILIATION-01/D-ACT-3-RETIREMENT-VERIFICATION-RECORD-01.md` | Verified retirement of 2 `__pycache__` files + `.DS_Store` + `tmp-wsb5-preserve/` (executed before D-ACT-1 Phase A; timing reconciled; D3-01..10 PASS; no further deletion authorised) |
| 5 | D-ACT-4 governance clarification | AUTHORITY-CHORAIS-MVP-ER-01-FUGUE-D-ACT-4-WORK-STATE-GOVERNANCE-CLARIFICATION-01 | Programme history (verbatim) | PWA-6/CR-05 retained as current authority; eight interim work/state/history rules recorded; D-ACT-1 recognised as bounded precedent (Preserve → Verify → Map → Assess Retirement → Retire Only When Eligible); FM-M6 designated future-formalisation concern with design-input linkage to WR/D-ACT-1 evidence (addendum recorded in `.fugue/future/FM-M6-CANDIDATE-project-scope-future-concern.md`) |
| 6 | Active-tranche status confirmation | AUTHORITY-CHORAIS-MVP-ER-01-ACTIVE-TRANCHE-STATUS-CONFIRMATION-01 | `.fugue/state/CHORAIS-MVP-ER/active-tranche.md` (additive section) + programme history | CHORAIS-MVP-ER-01 OPEN AND ACTIVE; WS-1/3/4 CLOSED; WS-5 NOT OPENED; concurrent open tranches recognised (ECOS-F:17 preserved); R-17-4 serial commissioning binding; work/state/history separation confirmed |
| 7 | WS-5 governance compatibility report | Required by D-ACT-1-ACCEPTANCE-AND-WORKSTREAM-GOVERNANCE-DETERMINATION-01 §10 | `.fugue/state/CHORAIS-MVP-ER/WS5-FUGUE-WORKSTREAM-GOVERNANCE-COMPATIBILITY-01.md` | Determination **B SUPPORTED WITH CONDITIONS**; Work Model binding rule verified (implementation narrative belongs to the tranche session log, work-model.md L77–80); three bounded conditions C-1 (mid-tranche session-log adoption), C-2 (substantial in-flight artefacts), C-3 (evidence discoverability) returned; no governance veto |
| 8 | WS-5 recording determination (C-1..C-3) | AUTHORITY-CHORAIS-MVP-ER-01-WS5-WORKSTREAM-RECORDING-DETERMINATION-01 | Programme history (verbatim) + `.fugue/history/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/session-log.md` (established) + `.fugue/state/CHORAIS-MVP-ER/active-tranche.md` (additive record) | C-1 ADOPTED (session log established mid-tranche, disclosure recorded, no retrospective duplication); C-2 existing governed locations first (no default `.fugue/work/`); C-3 path+locator citation mandatory; WR5-01..10 PASS |

## 2. Rule-Class Distinction (commission §3)

- **Existing binding Fugue rules**: Governance Core record-class model (five classes; Working State = `.fugue/state/`; Promotion one-way Working State → Programme Records; SKILL.md §7–§9); Work Model session-log binding (work-model.md L77–80, L328, L372); tranche-open skill session-log placement/anti-bleed rule (fugue-tranche-open SKILL.md L574–586); PWA surface rules PWA-1..PWA-8 (`.fugue/work/README.md`, established by ADR-SKILLS AS-T2-D1 under ratified AS-T1 D5-4); fugue-config history exception (recorded outputs of an open tranche mutable while open, protected at closure).
- **Authority-specific exceptions**: D-ACT-1..4 dispositions (each individually authorised under PWA-6/CR-05); WS-5 recording determination (act-specific adoption); active-tranche status confirmation (act-specific multi-programme clarification). None is self-executing general law (commission §3 principle honoured).
- **Established execution precedents**: D-ACT-1 preservation pattern; mid-tranche session-log establishment with disclosure-and-anchor structure; tranche-grouped historical layout; additive active-tranche recording; owner-gated cross-programme transfer assessment.
- **Unresolved methodology gaps**: see FM-D3.
- **Proposed generalisations**: see FM-D5..FM-D10 (proposals only; no rule is created by this assessment).

## 3. Acceptance

FM-WA-04 PASS · FM-WA-05 PASS (binding/exception/precedent/gap distinction made above and in FM-D3).
# FM-D3 — Existing Fugue Lifecycle and Gap Assessment

Commission §§1, 4 · Executor: Zed · Date: 2026-12-15. Governing question (§4): how should Fugue recognise, classify and disposition project working artefacts, then associate their continuing work and evidence with the correct programme, tranche and workstream lifecycle?

## 1. Governing Sources Inspected

| Source | Location | Coverage |
|---|---|---|
| Fugue Governance Core | `.agents/skills/fugue-governance/SKILL.md` | §7 History Root; §8 Record-Class Model (five classes, Promotion semantics, Project Artefact rules); §9 tranche/programme lifecycle (dormancy FM-M5, registry FM-M5-APPLICATION-02) |
| Fugue Work Model | `.agents/skills/fugue-governance/work-model.md` | L77–80 binding session-log rule; L328/L372 session log as tranche record |
| Execution model | `.agents/skills/fugue-governance/execution-model.md` | Evidence-discipline role of session logs (L354, L364) |
| Tranche lifecycle | `.agents/skills/fugue-tranche-open/SKILL.md` | Record locations; opening session log; placement/anti-bleed rule L574–586 |
| Tranche closure | `.agents/skills/fugue-tranche-closure/SKILL.md` | Closure evidence consumption; record protection at closure |
| Reconciliation | `.agents/skills/fugue-reconcile/SKILL.md` | Consumption of tranche recorded outputs |
| Fugue config | `.fugue/fugue-config.yaml` | `tranche_based_execution`, `session_logging`, `test_results_path`, `design_directory` (approval-required), history exception |
| PWA surface | `.fugue/work/README.md` (PWA-1..PWA-8, AS-T2-D1) | Project Working Artefact stratum; PWA-6/CR-05 external-authority disposition |
| Future concerns | `.fugue/future/` (register, FCQR process) | Deferred-work routing |
| ADR lifecycle | `docs/adr/` corpus; `.fugue/work/adr-candidates/` (CM-1..CM-5) | Specialised ADR governance |
| XM8 preservation | XM8 ledgers + programme history | Specialised freeze/re-freeze governance |
| Prior methodology art | `.fugue/history/governance/FM-M4/` (gap analyses), FM-M6-CANDIDATE | Pre-identified gaps (project working artefacts stratum, cross-cutting ownership, themes) |

## 2. What Existing Governance Already Covers (no change needed)

1. **Record classes and locations** — Working State (`.fugue/state/`), Programme Records (history root), Ratified Records, Archived Records, Project Artefacts, plus the permissive PWA stratum (`.fugue/work/`) are all defined with authority and mutability semantics (Governance Core §8; PWA-1..8).
2. **Commissioning and implementation authority** — workstream commissioning via Authority instruments in programme history; implementation only under an open active tranche; R-17-4 serial commissioning.
3. **Session logging at tranche open** — the tranche-open skill creates `session-log.md` at `<history root>/<programme>/<tranche>/` and binds narrative scope and anti-bleed.
4. **Recorded-output mutability and closure protection** — config history exception + Ratified Records at closure.
5. **Future-concern routing** — `.fugue/future/` register and FCQR.
6. **Specialised lifecycles** — ADR (corpus + candidates), FCQR, XM8 all pre-established and out of scope for any generalisation.
7. **Programme/tranche state and discovery** — state domains authoritative; registry derived (R-1..R-6).

## 3. Methodology Gaps (F-codes continue WR-D1 F1/F2)

- **G-A — Work-state disposition lifecycle (WR-D1 F1, confirmed).** No established lifecycle defines archival, relocation, retirement or historical promotion of project working artefacts. Every transition currently requires a bespoke PWA-6/CR-05 authority act (D-ACT-1..4 each needed one). Repetition cost and inconsistency risk grow with every commission.
- **G-B — Mid-tranche session-log establishment.** The tranche-open skill creates session logs only at opening. Adoption for an already-open tranche (C-1) was resolved act-specifically (WS-5 recording determination); no general rule defines the establishment procedure (disclosure, anchor, no-backfill) or when it is required.
- **G-C — Substantial in-flight artefacts without a work/ surface.** Where an Authority discourages `.fugue/work/` (post D-ACT-1-ACCEPTANCE disposition §5) and an artefact exceeds session-log narrative (C-2), no rule names the compliant home (repo convention locations vs a narrow Authority-named working surface).
- **G-D — Artefact-to-programme/tranche association (FM-M6-CANDIDATE gap).** How a project working artefact attaches to an open tranche, a closed tranche, a tranche-less programme, another programme, or no owner is unformalised; "open tranche ≠ owner of everything" is practised but not written as a rule.
- **G-E — Reference migration.** Additive old-to-new reference mapping (DACT1-D4) is precedent; no rule requires mappings, forbids citation-breaking moves, or governs redirects/indices.
- **G-F — Cross-programme transfer.** Owner-gated transfer (D-ACT-2, D2-G1..G10) is act-specific; no general rule states the approval requirement or the "no transfer reopens a closed programme" boundary.
- **G-H — Historical promotion outside tranche closure.** Governance Core §8 defines Promotion (Working State → Programme Records) but not bulk evidence preservation into an open tranche's record node with retirement of working copies — the D-ACT-1 pattern.
- **G-I — Retirement eligibility.** Dependency-free retirement (D-ACT-3) has no general criteria (dependency sweep, digest recomputation, citation preservation, stop-on-dependency).

## 4. Coverage Verdict

Existing governance covers the **static** model (classes, locations, authority semantics) and the **forward** lifecycle (commission → implement → record → reconcile → close) but leaves the **work-state transition** layer (G-A..G-I) to bespoke authority acts. This is exactly the gap WR-D1 F1/F2 identified and D-ACT-4 deferred to methodology formalisation. FM-WA-05 PASS: the boundary between binding rules (§2) and proposed changes (FM-D5..FM-D10) is explicit throughout this package.
# FM-D4 — FM-M6 Overlap and Dependency Analysis

Commission §9 · Executor: Zed · Date: 2026-12-15 · Marker allocated: FM-M8 (FM-D1).

## 1. The Two FM-M6-Bearing Records

| Record | Nature | Status |
|---|---|---|
| FM-M6 (marker) — DECOR Model Conformance | Methodology programme, single tranche FM-M6-T1 | CLOSED · RETIRED 2026-11-19; marker consumed; ruling M6-R4 (`.fugue/history/governance/FM-M6/FM-M6-T1/DECOR.md` L23): "FM-M6 as used by this tranche denotes the DECOR Model Conformance methodology programme … FM-M6-CANDIDATE (project scope/themes future concern) is unaffected and not pursued"; future collisions resolve by citing the FM-M6-T1 Authority Record |
| FM-M6-CANDIDATE | Future concern (concern ID, not a marker) | FUTURE CONCERN — recorded, do not pursue (`.fugue/future/FM-M6-CANDIDATE-project-scope-future-concern.md`); registered by AS-T1-CLOSE-01 (2026-11-04); D-ACT-4 design-input addendum linked 2026-12-15; status unchanged |

The concern's substance: the Project → Programme → Tranche → Work Unit hierarchy is formalised down to tranche, but **Project Scope itself is not a first-class operational model**; a missing stratum ("Project Working Artefacts") and cross-cutting ownership/themes questions were recorded for future exploration — with explicit non-conclusions (ADR-SKILLS did not conclude FM-M6 should be opened).

## 2. Overlap with the Present Subject Matter

| FM-M6-CANDIDATE theme | This commission's subject | Overlap |
|---|---|---|
| Project Working Artefacts stratum | Project work recognition, classification, disposition (§§1, 4, 10) | Direct |
| Cross-cutting ownership (outputs spanning programme/tranche/work-unit) | Programme/tranche alignment model (§5), cross-programme rules (§5; FM-D8) | Direct |
| Themes | Cross-cutting concerns routing; future-concern routing ≠ commissioning (§5 principles, §6-D) | Partial — themes themselves remain unimplemented and out of scope here |
| Project-level discovery surfaces | Session-log/evidence placement and discoverability (§7; FM-D6) | Partial |
| Provenance at project level | Reference migration, historical promotion (§8; FM-D7) | Direct |

D-ACT-4 §3 additionally enumerated the work-state lifecycle scope (working-artefact lifecycle, ownership, promotion into authoritative history, historical preservation, reference migration, working-copy retirement, cross-programme transfer, retention and reproducibility, archive protection, authority requirements) and bound the WR/D-ACT-1 evidence to it as design inputs — the same scope this commission now assesses.

## 3. Outcome Determination (commission §9)

**Outcome C — a new, independently numbered FM commission (FM-M8) — with explicit, non-silent consumption of the FM-M6-CANDIDATE concern as a design input.**

Rationale:

1. **Outcome A is impossible as stated.** The FM-M6 marker denotes the retired DECOR programme (M6-R4); no new methodology work can be numbered FM-M6. D-ACT-4's reference to "FM-M6" is therefore readable only as the FM-M6-CANDIDATE concern (FM-D1 §4).
2. **Outcome B is rejected.** "Extending FM-M6" would either attach work to a retired programme's marker (prohibited by M6-R4) or add a sub-concern to an already open future concern while leaving the lifecycle unimplemented — duplicating, not discharging, the methodology obligation, and compounding the identifier ambiguity the M6-R4 ruling exists to contain.
3. **Outcome D is rejected.** FM-D3 establishes the work-state transition layer (G-A..G-I) is genuinely uncovered; clarification alone cannot close G-A.
4. **Outcome C avoids duplicate methodology authority.** FM-M8 is the single, next-valid marker for the work-state/tranche-lifecycle lineage; the FM-M6-CANDIDATE concern is consumed **by reference** as a design input (exactly as D-ACT-4 already linked WR/D-ACT-1 evidence to it) rather than being re-implemented in parallel. One lineage, one amendment, no competing allocation sequence (commission §2).

## 4. FM-M6 Preservation (no silent supersession)

- The FM-M6 marker's historical meaning (DECOR conformance, M6-R1..M6-R4) is preserved unmodified; FM-M8 records cite M6-R4 when disambiguating.
- FM-M6-CANDIDATE's status is **unchanged by this assessment** (still FUTURE CONCERN — recorded; do not pursue).
- **Recommended (Authority act, not executed here)**: upon ratifying the FM-M8 amendment, the Authority may disposition FM-M6-CANDIDATE as CONSUMED-BY-FM-M8 (concern closed by explicit authority reference, per the concern's own "Recommended Future Trigger"), since FM-M8's scope subsumes the concern's Project-Working-Artefacts and cross-cutting-ownership themes. Themes as a concept remain recorded-not-implemented and may be re-registered if still wanted. Until that Authority act, the concern remains open and untouched.

## 5. Dependency Graph

AS-T1-CLOSE-01 (registers concern) → PWA-1..8 (AS-T2-D1 implements surface) → WR-D1 F1/F2 (gap evidenced) → D-ACT-4 (FM-M6 designated future-formalisation concern; design inputs linked) → **this commission (FM-M8 allocated; FM-D1..D12)** → [future] FM-M8 ratification → [future] concern disposition + skill/config amendments.
# FM-D5 — Programme and Tranche Alignment Model

Commission §5 · Executor: Zed · Date: 2026-12-15 · Status: PROPOSED MODEL (no rule created by this document; generalisation prepared for the FM-M8 amendment, FM-D10).

## 1. Core Answer to the §4 Question (summary)

A project working artefact is **recognised** by the existing PWA/record-class semantics, **classified** by assessment labels (W-A..W-I, WR-D4 pattern — labels only, never lifecycle states), **owned** by its authoritative programme via a live ownership record (state domain, programme registry row, or commission identifier — never filename inference, WR-D3 pattern), and **associated** with a tranche only through formal commissioning into that tranche's workstream lifecycle. Work and evidence then follow the tranche's session-log and record-location rules, and end their life through the preservation/retirement pattern (FM-D7).

## 2. Association Scenarios (commission §5)

| Scenario | Governing treatment | Binding source today | Proposed rule (FM-D10) |
|---|---|---|---|
| S-1 Existing open tranche | Work units enter **only** via an Authority commission naming the workstream (R-17-4 serial commissioning); recording via that tranche's session log + governed evidence locations; open tranche is **not** automatically owner of every related artefact — ownership follows the commission's scope and the artefact's origin | Work Model L77–80; R-17-4; WS-5 recording determination C-1..C-3 | A-1, S-1..S-3 |
| S-2 Existing closed tranche | A closed tranche is **not reopened** to preserve evidence; preservation into its history node requires an explicit Authority act and is byte-faithful + additive (D-ACT-1 evidence: pre-existing records 0-modified) | Ratified Records mutability (Governance Core §8); D-ACT-1 gates | H-1..H-4, R-1..R-3 |
| S-3 Existing programme without an open tranche | Artefacts route to the owning programme's authority as a **decision input**; no implicit tranche creation; a new tranche opens only via the tranche-open lifecycle with its own commissioning (existence of a work directory never justifies a tranche — commission §5 principle 3) | Registry discipline R-1..R-6; tranche-open lifecycle | T-1, T-2 |
| S-4 Separately owned active programme | Cross-programme material returns to the owning programme under owner-governance approval (D-ACT-2 gates D2-G1..G10); no transfer by proximity; open status of another tranche is unaffected | D-ACT-2; active-tranche confirmation §3–4 | X-1..X-4 |
| S-5 Uncommissioned future tranche | Artefacts relating to it remain project working artefacts (PWA semantics) or route to the future-concern register; routing is **not** commissioning (commission §5 principle 5); no tranche may be treated as active merely because its artefacts exist | Future-concern process; PWA-2/3 | F-1 |
| S-6 Unresolved or disputed owner | Retain **without mutation** in current location; classify W-I (ownership unresolved); return as an Authority decision input; never guess ownership from naming (WR-D3 discipline) | WR-D4 W-I; D-ACT-2 (DEMO-AL-MINI-1 held) | O-1 |

## 3. Concurrent-Existence Clarification

Multiple programmes and tranches may be open concurrently (CHORAIS-MVP-ER-01 and ECOS-F:17 both OPEN · ACTIVE — registry OPEN section); open status confers **no blanket implementation authority** (R-17-4; active-tranche confirmation §4). Alignment model consequence: an artefact's presence in a multi-tranche estate never implies multi-tranche ownership; each association is per-commission.

## 4. Tranche-Creation Criteria (FM-WA-08)

A new tranche is justified only when all of: (a) an owning programme exists or is established via programme-open; (b) an Authority commission defines scope, acceptance and completion; (c) serial-commissioning discipline permits opening (R-17-4 and successors); (d) no existing open tranche is the correct home under S-1. The completed D-ACT-1 tranche-grouped layout (`.fugue/history/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/workstreams/…`) is the historical-promotion consequence of tranche identity, never a trigger for creating one.

## 5. Ownership Establishment (FM-WA-06)

Ownership is established, in precedence order, by: (1) a live Authority commission naming the artefact population; (2) the owning programme's authoritative state domain records; (3) the programme registry (derived, non-authoritative — R-1/R-4); (4) the future-concern register (for deferred material). Filename or directory naming is never ownership evidence (WR-D3: all populations attributed via live state domains, registry and commission identifiers).

## 6. Acceptance

FM-WA-06 PASS · FM-WA-07 PASS · FM-WA-08 PASS. Proposed rules A-1, S-1..S-3, T-1..T-2, X-1..X-4, F-1, O-1 are drafted in FM-D10.
# FM-D6 — Workstream Commissioning and Session-Log Model

Commission §§6–7 · Executor: Zed · Date: 2026-12-15 · Status: PROPOSED MODEL (generalisation only; WS-5 recording determination remains the operative authority for CHORAIS-MVP-ER-01).

## 1. Workstream Formalisation — the A–F Routing (commission §6)

Every classified project working artefact routes to exactly one disposition:

| Route | Meaning | Governing authority | Evidence |
|---|---|---|---|
| A — Existing commissioned work | Continue under its existing Authority commission | The commission instrument itself | WS-1/WS-3/WS-4 execution commissions |
| B — Uncommissioned but relevant work | Prepare a commission or work-unit proposal for the owning tranche; **no implementation begins** | Future Authority instrument; R-17-4 | WS-5 preparatory posture (recording governance without implementation authority) |
| C — Completed evidence | Assess historical promotion/preservation per FM-D7 | PWA-6/CR-05 act until FM-M8 ratified | D-ACT-1 (396/396 preserved) |
| D — Deferred work | Route through the future-concern process (`.fugue/future/`, FCQR) | Future-concern governance | Seven currency concerns (Stream G, population 15) |
| E — Cross-programme material | Return to owning programme under owner approval | D-ACT-2 gates | REGISTRY-ARCHITECTURE, adr-extraction, ECOS-F-15/16, semantic-matrix-capture.txt (all HELD pending owner authority) |
| F — Unresolved ownership | Retain without mutation; Authority clarification | W-I discipline | DEMO-AL-MINI-1 (held) |

**Classification is never commissioning**: no artefact may be treated as commissioned implementation merely because it has been classified (commission §6; honoured throughout WR-D4/D-ACT-1..4).

## 2. Session-Log Lifecycle Model (commission §7)

### 2.1 Opening tranches (existing governance — unchanged)

`fugue-tranche-open` creates `session-log.md` at `<history root>/<programme>/<tranche>/` at opening; placement inside the owning tranche directory; anti-bleed rule (cite other logs by path+locator; never duplicate content across tranche boundaries; SKILL.md L574–586).

### 2.2 Mid-tranche establishment (new generalisation — S-rules for FM-D10)

- **S-1 Requirement trigger.** An open tranche without a session log SHALL establish one before its next commissioned work unit records narrative — via an Authority determination (as WS-5 recording determination did) or under a ratified general rule; the establishment is itself a recorded session entry.
- **S-2 Disclosure.** Mid-tranche establishment discloses: no opening log existed; where pre-establishment narrative lives (active-tranche record sections, programme-history instruments, preserved evidence); that no retrospective duplication or backfill occurs.
- **S-3 Anchor structure.** The log opens with a tranche identity/record anchor (locations, opening instrument, commissioning discipline, standing pauses), a pre-establishment status table citing closure instruments by reference only, and the recording rules of record — mirroring `.fugue/history/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/session-log.md` §1–§3.
- **S-4 Narrative scope.** Exactly the Work Model binding set (work-model.md L77–80): work-unit creation, implementation transitions, authority changes, material governance observations, reconciliation outcomes, evidence references, acceptance/closure milestones.
- **S-5 Citation control.** External evidence cited by exact path + stable locator (+ originating work unit, Authority instrument, validation status, digest where preservation requires); the log never duplicates the evidence corpus (C-3; anti-bleed).
- **S-6 Working-State primacy.** `.fugue/state/<programme>/active-tranche.md` remains the authoritative position marker (current tranche position); the session log is the narrative record — the two are complementary, neither subsumes the other.

### 2.3 Closure protection

Recorded outputs of an open tranche are mutable while open (config history exception) and become protected at tranche closure (Ratified Records). Evidence born in tranche-record locations therefore requires **no later relocation** — the principal preservation advantage of the session-log pathway over `.fugue/work/` populations (WS5 compatibility report §6).

## 3. Evidence Placement (commission §7/§10)

| Evidence kind | Location |
|---|---|
| Implementation narrative, transitions, governance observations | Tranche session log |
| Execution/validation test evidence | `tests/results/<programme>/<tranche>/` (config convention) |
| Approved design artefacts | `docs/design/` (approval-gated per config) |
| Working-state governance documents awaiting disposition | `.fugue/state/<programme>/` (compatibility-report pattern) |
| Authority instruments | Programme history (verbatim) |
| Substantial project-scoped in-flight products with no compliant home | Narrow Authority working-surface request — never a default `.fugue/work/` population (C-2) |

## 4. Acceptance

FM-WA-09 PASS. Session-log rules S-1..S-6 drafted for ratification in FM-D10.
# FM-D7 — Historical Preservation and Retirement Lifecycle Proposal

Commission §8 · Executor: Zed · Date: 2026-12-15 · Status: PROPOSED LIFECYCLE (generalisation of the accepted D-ACT-1 bounded precedent; the precedent itself confers no standing permission — D-ACT-4 §5).

## 1. Determination

The D-ACT-1 sequence SHOULD become a formal Fugue lifecycle pattern (the "Work-State Preservation Pattern"), applicable whenever completed project working artefacts are promoted to history or their working copies retired — always under an explicit Authority act per population until/unless a ratified standing rule narrows that requirement. It generalises three evidenced precedents: D-ACT-1 (bulk preservation + conditional retirement), D-ACT-3 (narrow dependency-free retirement), and the WS-5 recording determination (evidence born in historical locations avoids later relocation).

## 2. The Ten-Stage Pattern

| Stage | Requirement | Evidence produced |
|---|---|---|
| P-1 Inventory | Full population enumerated from live state, not naming patterns | Source manifest with per-file SHA-256 (DACT1-D1 pattern) |
| P-2 Classify | Assessment labels only (W-A..W-I); labels never confer lifecycle status | Classification record (WR-D4 pattern) |
| P-3 Verify ownership | Per FM-D5 §5 precedence; unresolved → W-I hold | Ownership matrix (WR-D3 pattern) |
| P-4 Authorise destination | Existing permitted historical location verified against Governance Core §7/§9 and config; **no new archive class invented**; stop if none permitted | Destination assessment (DACT1-D2 pattern) |
| P-5 Preserve byte-faithfully | Copy with metadata; original filename and commission identity preserved; **individual artefacts preserved, never replaced by summaries/digests** | Preservation execution record |
| P-6 Verify destination | Per-file digest match source vs destination; pre-existing records 0-modified | Verification results |
| P-7 Map references | Additive old-to-new reference map (path, digests, commission, authority, citations, working-copy status); **no historical document rewritten to repair paths** | Reference mapping (DACT1-D4 pattern) |
| P-8 Assess dependencies | Open commissions, tests/scripts, ADR/FCQR/XM8, reproducibility, accepted citations | Dependency assessment (DACT1-D6 pattern) |
| P-9 Determine eligibility | RETIREMENT-ELIGIBLE / RETAIN IN WORK / HOLD FOR AUTHORITY per population; any unresolved dependency ⇒ retain | Eligibility register (DACT1-D8 pattern) |
| P-10 Retire under authority | Only listed populations, only after P-1..P-9 verified; recoverable snapshot + exact removal manifest; post-removal re-verification of historical copies and Git state; stop on any unexpected dependency | Retirement record + post-execution inventory |

## 3. Mandatory Protections (commission §8 — none weakened)

- **Historical immutability**: P-7 forbids rewriting; pre-existing records verified unmodified (HP-10, HP-12 pattern).
- **ADR lifecycle**: candidates remain under CM-1..CM-5; accepted ADRs in `docs/adr/`; no promotion/relocation via cleanup (D-ACT-1 exclusion honoured).
- **FCQR ownership**: no concern closed, merged or reassigned by preservation or retirement.
- **XM8 preservation**: freeze ledgers, pre-edit manifest copies, digest chains, lockdown evidence preserved in full; live manifest untouched by any retirement.
- **Programme closure restrictions**: no closed programme reopened by archival (D-ACT-2 D2-G8).
- **Active-tranche protection**: recorded outputs of open tranches remain governed by the config history exception; preservation never reclassifies an active tranche.
- **Reproducibility**: accepted baselines (e.g. RC-WS4-6) retained until continuing necessity separately determined (D-ACT-1 §8.4 pattern).

## 4. Deviation and Failure Handling (from D-ACT-1 §§13, 17)

Any stage failure stops the affected population (not the whole act): failure evidence preserved, previous state restored where safe and authorised, digests recomputed, discrepancy recorded, population returned for Authority disposition. Rollback never rewrites accepted history.

## 5. Born-In-Place Preference

For work conducted under the session-log pathway, evidence is created directly in tranche-record locations and is historical at birth — P-1..P-7 collapse to a verification exercise and P-10 applies only to genuinely transient artefacts. The pattern therefore **biases future work toward governed in-place locations** and makes bulk preservation exceptional.

## 6. Acceptance

FM-WA-10 PASS · FM-WA-11 PASS (reference integrity via P-7; retirement via P-9/P-10). Pattern text for ratification in FM-D10 (H-1..H-8, R-1..R-5).
# FM-D8 — Cross-Programme Ownership and Transfer Rules

Commission §§5, 10 · Executor: Zed · Date: 2026-12-15 · Status: PROPOSED RULES (generalisation of D-ACT-2, which remains the operative instrument for the populations it names).

## 1. Principle

Cross-programme material is governed by its **authoritative owning programme**. Residence in `.fugue/work/` (or any working surface) confers no ownership and no transfer authority. Ownership is verified per FM-D5 §5; a programme's closure is never bypassed by moving its records elsewhere; no closed programme is silently reopened; no uncommissioned tranche becomes active because its artefacts exist.

## 2. Transfer Rules (X-1..X-4)

- **X-1 Owner verification first.** Confirm the owning programme and its authoritative state (state domain wins over registry per registry discipline R-1/R-4) before any transfer assessment.
- **X-2 Owner approval mandatory.** No transfer without the receiving/owning programme's governance approval, recorded as an authority act naming the population, destination and acceptance conditions (D-ACT-2 gates D2-G1..G2).
- **X-3 Destination and preservation.** Destination must be an existing permitted location in the owning programme's records; source digests verified; reference-migration plan complete (P-7 pattern); transfer individually attributable (D2-G3..G5, D2-G10).
- **X-4 Non-disruption.** No active tranche disrupted (D2-G7); no closed programme reopened (D2-G8); no specialised lifecycle bypassed (D2-G9); active material of another programme (e.g. ECOS-F:17 working state) is **RETAIN IN WORK** in place, never transferred (D-ACT-2 §5).

## 3. Populations Currently Gated (status preserved; no action by this assessment)

| Population | Owner | Status |
|---|---|---|
| `REGISTRY-ARCHITECTURE/` | Registry Architecture (closed programme records) | TRANSFER ELIGIBLE, owner approval required (195 citations — WR-D8) |
| `adr-extraction/` | Existing ECOS records | TRANSFER ELIGIBLE, owner approval required |
| `tranche-candidates/ECOS-F-15/`, `ECOS-F-16/` | ECOS-F historical records | TRANSFER ELIGIBLE, owner approval required |
| `semantic-matrix-capture.txt` | Existing ECOS evidence destination | TRANSFER ELIGIBLE, owner approval required |
| `DEMO-AL-MINI-1` | Undetermined | HOLD for owner confirmation (W-I) |
| `tranche-candidates/ECOS-F-17/` | ECOS (open tranche) | RETAIN IN WORK |

## 4. Acceptance

FM-WA-12 PASS · FM-WA-13 PASS (ADR/FCQR/XM8 untouched; no transfer executed). X-1..X-4 drafted for ratification in FM-D10.
# FM-D9 — Governance Skill and Configuration Impact Matrix

Commission §10 · Executor: Zed · Date: 2026-12-15 · Status: PROPOSAL IMPACT ONLY — no skill, configuration or governance document was modified by this assessment (FM-WA-15 PASS).

## 1. Impact Matrix (for the proposed FM-M8 ratification + implementation commission)

| Governance surface | Current state | Proposed amendment (if FM-M8 ratified) | Change class |
|---|---|---|---|
| `.agents/skills/fugue-governance/SKILL.md` | Five record classes; §7 History Root; §8 Promotion; §9 lifecycle states | New subsection under §8 or §9: "Work-State Transition (FM-M8)" — the ten-stage preservation/retirement pattern (P-1..P-10), alignment rules (A-1, T-1..T-2, O-1), reference-migration rule | Skill content addition (bounded) |
| `.agents/skills/fugue-governance/work-model.md` | Session-log binding L77–80 | Add S-1..S-6 session-log lifecycle rules incl. mid-tranche establishment | Skill content addition (bounded) |
| `.agents/skills/fugue-tranche-open/SKILL.md` | Opening session log; anti-bleed L574–586 | Cross-reference S-rules; optional establishment helper (non-mandatory) | Reference addition |
| `.agents/skills/fugue-reconcile/SKILL.md` | Consumes tranche recorded outputs | Note discoverability expectation for path+locator-cited external evidence (C-3) | Reference addition |
| `.fugue/fugue-config.yaml` | Locations, protected surfaces, history exception | No change required (all proposed locations pre-exist); optional future key only if Authority directs | None proposed |
| `.fugue/work/README.md` (PWA-1..8) | PWA stratum rules | Add pointer note that disposition transitions follow FM-M8 once ratified (PWA-6/CR-05 remains the act mechanism) | Documentation pointer |
| `.fugue/future/FM-M6-CANDIDATE-project-scope-future-concern.md` | FUTURE CONCERN, design-input addendum | Only via a separate Authority disposition act upon ratification (CONSUMED-BY-FM-M8 recommendation, FM-D4 §4) | Authority act (not a skill change) |
| New skill (option) | — | Optional `fugue-work-state-disposition` skill implementing P-1..P-10 as a rehearsal/execution aid; strictly alternative to the SKILL.md subsection — the Authority selects one | New skill (optional, separate commission) |

## 2. Non-Goals

- No new record class (Governance Core §8 classes unchanged; assessment labels W-A..W-I remain labels).
- No new archive directory or location convention (destinations are existing permitted locations only — D-ACT-1 destination-assessment discipline).
- No change to ADR (CM-1..CM-5), FCQR, XM8, dormancy (FM-M5), or registry (FM-M5-APPLICATION-02) governance.
- No weakening of any commission §8 protection.

## 3. Sequencing Recommendation

1. Authority ratifies (or amends) the FM-M8 directive text (FM-D10).
2. Authority dispositions FM-M6-CANDIDATE (FM-D4 §4 recommendation).
3. Separate implementation commission executes the selected skill/config amendments with its own verification gates.
4. Existing in-flight tranches (CHORAIS-MVP-ER-01, ECOS-F:17) adopt affected recording rules at their next natural boundary — no retrospective application (historical records are never rewritten to conform).
