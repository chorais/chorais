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
