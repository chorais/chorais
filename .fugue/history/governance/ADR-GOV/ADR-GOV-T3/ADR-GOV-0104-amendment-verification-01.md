# ADR-GOV-0104 Amendment Verification 01

| Field | Value |
|---|---|
| Programme | ADR-GOV |
| Tranche | ADR-GOV-T3 |
| ADR | ADR-GOV-0104 |
| Subject | Ratification and Authority Governance |
| Action Type | Amendment Verification |
| Status | COMPLETE |
| Authority Basis | ADR-GOV-0104 Amendment Application and Verification 01 Commission; ADR-GOV-0104 Amendment Disposition 01; ADR-GOV-0104-amendment-pack-01.md; ADR-GOV-0104-draft-review.md |
| Verified Artefact | The fully mutated `ADR-GOV-0104-draft.md` itself (per commission: not the pack, not the disposition record) |
| Outcome | **PASS WITH OBSERVATIONS** |

---

# 1. Verification Summary

All three accepted amendments (AM-01, AM-02, AM-03) are applied and verified against the mutated draft directly. The verification sweep found two residual defect instances the pack's recorded loci did not cover — one stale reference created by AM-01's deletion, one superseded D11 locator — both repaired during verification under the authorised change descriptions of AM-01 and AM-02 respectively, and recorded here. Total mutations: **7 line-level** (5 as packed; 2 verifier-discovered repairs within authorised scope). The commission's AM-02 "where required" language and AM-01's "no duplicate governance / no broken references" verification targets authorise both repairs.

No determination change, no register change, no dependency re-adjudication, no boundary change, no drift.

# 2. V-01 — Amendment Fidelity

| AM | Locus | Observed result (read from mutated draft) | Outcome |
|---|---|---|---|
| AM-01 | §5.1 table, former item 12 row | Row deleted; §5.1 now contains exactly 11 items, numbered 1–11, item 11 (authority condition recording, thin-basis flagged) last; no replacement text introduced | **APPLIED** |
| AM-02a | §2.1 | Locator now reads "(conditional approval L237–238; conditions L242–254)"; sentence order preserved; no other word changed | **APPLIED** |
| AM-02b | §8 traceability row | Now reads "FM-M4-D11-AUTHORITY-01 §6 L237–238 (approval), L242–254 (conditions), L274, L285–289" | **APPLIED** |
| AM-02c* | §5.1 item 11 basis | Now reads "D11 §6 L237–238 (approval), L242–254 (conditions), L274, L285–289"; locator-only change | **APPLIED** (verifier-discovered; see §3) |
| AM-03a | §3.7 | Label now "[OBSERVED — 31 commissions across 11 enumerated categories]"; parenthetical records "category-count basis, checkable by sum; per-instance locators not held in a register"; [OBSERVED] classification retained | **APPLIED** |
| AM-03b | §5.1 item 9 | Now "31 commissions, 11 categories | T3-D4 §2.2 (category-count basis, checkable by sum); session logs" | **APPLIED** |

\* Not a pack locus — repaired under AM-02's authorised scope during verification.

# 3. V-02 — Negative Verification (and the verifier-discovered repairs)

The verifier reviewed the fully mutated draft and ran negative sweeps for superseded strings (`L237–241`, `restated`, `items 1–12`, item-12 table row, `30+`). Results:

| Sweep | Result |
|---|---|
| "L237–241" anywhere in draft | **Absent** — after repair of a third instance at §5.1 item 11 (see below) |
| "restated" / item-12 row | **Absent** |
| "items 1–12" | **Absent** — after repair (see below) |
| "30+" | One remaining instance: §3.10.1 prose "(7 acts, 30+ commissions, across two programmes and three tranches)" — see OBSERVATION VO-2 |

**VR-1 (repaired under AM-01 scope):** §8's traceability row still cited "§5.1 items 1–12" after item 12's deletion — a stale reference created by the deletion itself. AM-01's verification targets ("no duplicate governance remains"; pack V-02 "broken references / stale citations") require its repair. Changed to "§5.1 items 1–11". Locator-only; no content change.

**VR-2 (repaired under AM-02 scope):** §5.1 item 11's basis still cited the superseded locator "D11 §6 L237–241/…". The commission's AM-02 verification target is "All D11 locators accurate"; the authorised change is "repair locator citations … where required". Repaired to the verified locators, consistent with the §8 row. Locator-only; no content change.

**Why the pack missed both:** the pack's loci were derived from the review's F-1/F-2 findings, which cited §2.1 and §8. The item 11 locator and the §8 items-range reference were collateral sites — invisible to the review's locus list, visible only to a sweep of the mutated draft. This is precisely the failure mode the commission anticipated by directing the verifier to review the mutated draft itself rather than rely on the pack.

**VO-2 (OBSERVATION — retained):** §3.10.1's prose "30+ commissions" was left unchanged. Rationale: AM-03's finding and authorised change concern the *mechanical checkability of the §5.1 item 9 basis and the §3.7 instance statement*, not global count phrasing; "30+" remains substantively accurate of a population of 31; minimal-diff discipline (AR-01) forbids rewriting unaffected content. The two amended statements and this prose instance are consistent (31 is within "30+"). Flagged for ratification-review awareness; no defect asserted.

# 4. V-03 — Determination Preservation

Read directly from the mutated draft:

- §3.0 governing rule: unchanged — mechanics codifiable only where observed as recurring, coherent, mechanically checkable form; structure recorded observed-absent
- §3.10 (all four subsections): unchanged — continuity = Observed Behaviour + Inferred Property + Not-Observed Mechanism; variation NOT OBSERVED; single-authority population characteristic not adopted as requirement
- §4 NA-01…NA-12: unchanged
- §5.2 exclusions: unchanged
- §5.3 expected shape: unchanged, still labelled [ANALYTICAL]

**Determination unchanged in substance: Authority Mechanics → Codifiable; Authority Structure → Observed-Absent, Explicitly Non-Adopted. AR-02 holds.**

# 5. V-04 — Mechanics vs Structure Boundary

Re-tested the review's primary challenge on the mutated draft:

- §3.6: the gate proposal remains [ANALYTICAL]; the one-mechanism-or-two question remains deferred to OQ-0104-03 — verified verbatim
- §3.7: the only change is the AM-03 precision restatement; the behaviour recorded remains process mechanics, not authority identity
- §3.10: byte-identical to the reviewed draft
- NA-07: unchanged — characteristic [OBSERVED], requirement non-adopted

**No mechanics→structure drift introduced. AR-03 holds.**

# 6. V-05 — Dependency Consumption

- §5.0 unchanged: the codifiability sufficiency criterion remains consumed by reference to 0103 AD-08 and 0105 AD-10 — and with item 12 deleted, the draft now contains **no** re-adjudication of adopted governance anywhere (F-1 fully corrected; §9's zero-re-adjudication claim now accurate)
- §3.4 [DEPENDENCY] marker (0105 consumption) unchanged
- 0101/0102/0103 consumption statements (§8 dependency row) unchanged
- **AR-04 holds.**

# 7. V-06 — D11 Condition Integrity

All four conditions remain dispositioned exactly as reviewed (§2.4 table, §3.10.1–3.10.4, §4 NA-02/NA-03/NA-07): single-authority population = observed characteristic, not adopted; continuity = behaviour observed / property inferred / mechanism not observed; variation = not observed, repetition distinguished; mechanics-vs-governance = applied as organising distinction. The AM-02 locator repairs change citation accuracy only. **No condition collapsed, ignored or assumed away.**

# 8. V-07 — Open Question Integrity

§6 verified unchanged: OQ-0104-01…05 all present, ACTIVE, owned, traceable, unresolved; the 34 inherited questions carried by reference with ownership unchanged; OQ-T3-01/02 consumed as originating concerns with ownership retained at T3-D4; OQ-T3-03 left attached to T3-D4. Population remains **39 active questions**. No resolution, transfer, renumbering, creation or removal. **AR-05 holds.**

# 9. V-08 — Boundary Compliance

No amendment created authority-structure governance, programme governance, 0106 governance, successor scope or architectural governance. §4 NA-12 and §5.2 item 9 unchanged; OQ-T3-03 still unconsumed; closure acts still consumed as evidence only.

# 10. V-09 — Evidence-Class Integrity

Fresh sweep of the mutated draft: [OBSERVED] / [INFERRED] / [ANALYTICAL] / [NOT OBSERVED] labels correct throughout §3.0, §3.6–§3.11, §4 and §5. The AM-03 restatement retained [OBSERVED] with the same evidence class. No TL-01-class defect introduced or revealed. **AR-06 holds.**

# 11. V-10 — Drift Assessment

| Drift type | Finding |
|---|---|
| Content drift | None — all non-locus content byte-identical; the two verifier-discovered repairs are locator/reference corrections within authorised amendment scope |
| Evidence drift | None — no instance count, evidence class or evidence basis changed beyond AM-03's authorised precision restatement (same population, same classification, better checkability) |
| Register drift | None — §6 unchanged in every entry |
| Boundary drift | None — §4, §5.2, §9 boundary claims all unchanged and now accurate |

**ZERO DRIFT**

# 12. Observations Recorded

| ID | Observation |
|---|---|
| VO-1 | Two residual defect instances (VR-1, VR-2) existed outside the pack's recorded loci and were repaired during verification under AM-01/AM-02 authorised scope. Mutation count: 7 line-level, not the pack's expected 5. The deviation is recorded here with evidence; both repairs are locator/reference-only |
| VO-2 | §3.10.1 prose "30+ commissions" retained (see §3) — consistent with the amended statements; flagged for ratification-review awareness |
| VO-3 | A sentence-order error was made and corrected during application of AM-02a (the §2.1 paragraph was momentarily reordered before being restored to its original order with only the locator changed). The final text was verified against the pre-amendment reading: sentence order preserved, locator-only change. Recorded for honesty of execution; the mutated draft is unaffected |

# Verification Outcome

**PASS WITH OBSERVATIONS**

All mandatory checks pass; zero drift; determination, register, dependencies and boundaries preserved. The observations record execution history and one retained phrasing, none of which affects the draft's readiness.

**Next Stage: ADR-GOV-0104 Ratification Review — AUTHORISED** (per commission: "Upon successful verification").

---

End of ADR-GOV-0104 Amendment Verification 01.