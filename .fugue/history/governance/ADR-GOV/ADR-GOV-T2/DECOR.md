# ADR-GOV-T2 DECOR
## Tranche Declaration of Governance

---

# Document Metadata

| Field | Value |
|---------|---------|
| Programme | ADR-GOV |
| Tranche | ADR-GOV-T2 |
| Document Type | Tranche DECOR |
| DECOR Anchor | DECOR-ADR-GOV.T2 (ADR-GOV-T2 Tranche Activation) |
| Status | ACTIVE |
| Activated | 2026-11-02 |
| Activated By | Programme authority (user) — ADR-GOV-T2 Opening Commission |
| Charter Provenance | TIER-3 (commission; session-log.md is charter-of-record) |
| Classification | Constitutional |
| Discipline | Governance |

---

# 1. Governance Rulings (recorded at activation, binding)

| # | Ruling | Content |
|---|---|---|
| R1 | No resolution outside governance | No open question may be resolved during T2 setup, evidence preparation or draft creation, unless such resolution becomes part of an explicitly enacted governance process (commission C-01) |
| R2 | Three-way distinction | T2 shall distinguish Observed Open Question Behaviour, Analytical Organisation and Proposed Governance at all times (commission C-02) |
| R3 | TL-01 check mandatory | The T1 recurring failure shape — analytical or inferred content labelled OBSERVED — shall be explicitly checked during drafting (commission C-03; T1 lesson TL-01) |
| R4 | Ownership stability | Open questions remain attached to their owning ADR unless governance explicitly determines otherwise; no ownership transfer by implication (commission C-04) |
| R5 | Destination mapping non-binding | The T1 reconciliation destination mapping remains analytical, non-binding and non-governance until evaluated by ADR-GOV-0105 (commission C-05) |

---

# 2. Mandate and Scope

ADR-GOV-T2 exists to evaluate the open-question governance gap left explicitly non-adopted by ADR-GOV-T1:

- T1 adopted Open Question Preservation (ADR-GOV-0103 AD-07)
- T1 explicitly non-adopted Open Question Destination Governance (0102 NA-12, 0103 NA-11)

The tranche determines whether governance should define:

- Open Question Destination Rules — and if so, how destinations are selected (TO-07)
- Open Question Ownership, Transfer, Closure and Escalation behaviour (TO-08)
- whether the existing population provides sufficient evidence to establish Open Question Governance as accepted governance (TO-09)

and shall identify codifiable open-question behaviour versus insufficiently evidenced behaviour using the T1 codifiability discipline (TO-10), while preserving governance continuity for all active open-question registers (TO-11).

Primary governance candidate:

```text
ADR-GOV-0105  Open Question Governance
```

---

# 3. Programme Alignment

Supported Programme Outcomes

- GO-2 — Candidate ADR Population: carries ADR-GOV-0105 into governed drafting
- GO-3 — Evidence-Faithful Drafting: observed open-question behaviour remains distinguishable from inferred behaviour and analytical organisation
- GO-4 — Condition Compliance: D11 authority conditions, BC-01…BC-05, IC-01…IC-06
- GO-5 — Gap and Risk Visibility: D6 gaps and D8 risks remain visible; nothing silently resolved

Programme Acceptance Criteria Supported

- SC1/SC2 — 0105 completes the review lifecycle or carries an explicit evidence-justified deferral, with ratification record and authority decision
- SC3 — observed/inferred/unobserved distinctions maintained
- SC4 — weakly-evidenced concerns explicitly treated
- SC5 — contributes to the eventual programme determination

Inherited Programme Obligations

| Obligation | Source | Disposition |
|---|---|---|
| Destination governance and execution responsibilities shall be explicitly reviewed | FM-M4-D11-AUTHORITY-01 §6 (ADR-GOV-0105 authority condition) | Adopted by this tranche |
| Open questions remain preserved and transferred unless separately dispositioned | ADR-GOV-0103 AD-07 (accepted governance) | Adopted by this tranche |
| 26 active open questions remain unresolved and visible | T1-CLOSURE-01 Carry-Forward Record | Adopted by this tranche (C-01/R1) |

Relevant Programme Constraints

- BC-01…BC-05, IC-01…IC-06 (FM-M4-D11-AUTHORITY-01 §7; D9 §6)
- IC-A…IC-E weakly-evidenced concerns (Charter §8)
- SP-01…SP-03 constitutional separation (Charter §6)

---

# 4. Non-Goals

- Do not begin ADR-GOV-0104 (Ratification and Authority Model)
- Do not begin ADR-GOV-0106 (Programme Governance and Closure)
- Do not resolve the 26 active open questions (outside an enacted governance process)
- Do not create authority governance
- Do not create programme governance
- Do not create governance templates
- Do not create governance skills

---

# 5. Routed DECOR Items

Items transferred from ADR-GOV-T1 under ADR-GOV-T1-CLOSURE-01 (Carry-Forward Record):

| Source (predecessor ref + locator) | Item | Destination | Disposition |
|---|---|---|---|
| T1-CLOSURE-01 §Open Questions | 26 active open questions (OQ-0101-01…09, OQ-0102-01…09, OQ-0103-01…08) | T2 evidence population (primary) | Adopted — unresolved, preserved, owned by their ADR registers |
| T1-CLOSURE-01 §Deferred Governance | ADR-GOV-0105 territory: open-question destination governance | This tranche | Adopted — the gap this tranche evaluates |
| T1-CLOSURE-01 §Deferred Governance | ADR-GOV-0104 territory (authority); 0106 territory (object scales, between-cycle, programme closure); future-evidence territory | Later tranches | Deferred — out of T2 scope |
| T1-CLOSURE-01 §Weakly Evidenced Concerns | IC-A…IC-E | All ADR-GOV activity | Carried Forward — visible, unresolved, never silently resolved |
| T1-CLOSURE-01 §Tranche Lessons | TL-01…TL-06 | T2 drafting and review discipline | Adopted — TL-01 labelling check (R3), TL-02 one-OQ-per-concern, TL-03 register/cross-reference integrity, TL-04 explicit codifiability criteria, TL-05 verification effectiveness, TL-06 dependency consumption |
| T1-CLOSURE-01 §Successor Recommendation | 0105 PROCEED | This opening | Adopted — realised by the T2 Opening Commission; recommendation created no scope (per T1-CLOSURE-01) |
| ADR-GOV-T1-Reconciliation-Report.md §4.4 | Analytical open-question destination mapping | T2 evaluation input | Adopted as analytical input only — non-binding, non-governance (R5) |

---

# 6. Inherited Constraints and Standing Pauses

- No standing pauses name this tranche; none lifted, none carried
- FM-M4 historical records immutable (FM-M4-CLOSURE-01 §7)
- ECOS untouched (SP-01; CB-01 lineage)
- T1 records protected post-closure: cited by path + locator, never modified
- Working state exclusively `.fugue/state/adr-gov/`; records exclusively `.fugue/history/governance/ADR-GOV/ADR-GOV-T2/`
- `.fugue/state/` root files belong to a prior programme — never touched

---

# 7. Exit Expectations

Closure/ratification of ADR-GOV-T2 will require:

- ADR-GOV-0105 completed through the full governance lifecycle (draft → draft review → amendment → amendment verification → ratification review → authority determination), or an explicit evidence-justified deferral
- TO-07…TO-11 dispositioned
- SC-01…SC-05 satisfied
- All 26 open questions still visible, traceable and accounted for; none resolved outside an enacted governance process
- T1 adopted governance unmodified and un-re-adjudicated
- No ECOS contamination; no FM-M4 modification; no 0104/0106 scope consumed
- Tranche reconciliation and closure assessment per the programme pattern

---

End of DECOR — ADR-GOV-T2 ACTIVE