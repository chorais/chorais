# ADR-GOV-0104 Amendment Pack 01

| Field | Value |
|---|---|
| Programme | ADR-GOV |
| Tranche | ADR-GOV-T3 |
| ADR | ADR-GOV-0104 |
| Subject | Ratification and Authority Governance |
| Action Type | Amendment Pack |
| Status | FILED — AWAITING APPLICATION COMMISSION |
| Authority Basis | ADR-GOV-0104 Amendment Disposition 01 (3 of 3 ACCEPT); ADR-GOV-0104 Draft Review; ADR-GOV-0104-draft.md |
| Discipline | DP-01 determination preservation; DP-02 minimal-diff; DP-03 no new governance; DP-04 register integrity (Disposition 01) |

This pack describes the authorised mutations. It does not apply them. Application mutates `ADR-GOV-0104-draft.md` only at the loci recorded here, exactly as authorised. Line locators are as verified during the draft review session; application shall locate mutations by content, with locators as guidance.

**The central determination is untouched by every amendment in this pack:**

```text
Authority Mechanics   → Codifiable
Authority Structure   → Observed-Absent, Explicitly Non-Adopted
```

---

# AM-01 — Delete §5.1 item 12 (from F-1, MAJOR; Disposition: ACCEPT)

**Finding:** §5.1 item 12 ("Codifiability sufficiency criterion restated for this domain") proposes a codifiable adoption of the criterion already consumed by reference at §5.0 (0103 AD-08; 0105 AD-10) — re-adjudication of adopted governance (TL-06 lineage; contradicts the draft's §9 zero-re-adjudication claim).

**Disposition:** ACCEPT (Amendment Disposition 01 §3).

**Mutation locus:** `ADR-GOV-0104-draft.md` §5.1 table, item 12 row (L208):

```text
| 12 | Codifiability sufficiency criterion restated for this domain (§5.0) | adopted precedent ×2 | 0103 AD-08; 0105 AD-10 |
```

**Change description:** Delete the row entirely. Introduce no replacement row, no replacement text, and no renumbering of items 1–11. §5.0 remains byte-identical. The §5.1 preamble ("Each item lists its observed-instance basis…") requires no change — it remains true of the remaining 11 items.

**Verification expectation:**
- §5.1 contains exactly 11 items, numbered 1–11, with item 11 (authority condition recording) last
- The string "restated" no longer occurs anywhere in the draft
- §5.0 text is unchanged (criterion still consumed by reference to 0103 AD-08 and 0105 AD-10)
- §9's "No accepted governance re-adjudicated" claim is now accurate without modification
- No other §5 row content altered (diff shows one deleted line only)

---

# AM-02 — D11 §6 locator correction (from F-2, MINOR; Disposition: ACCEPT)

**Finding:** The draft cites the D11 §6 conditions at L237–241; source verification established the 0104 conditional approval at L237–238 and the conditions at L242–254.

**Disposition:** ACCEPT (Amendment Disposition 01 §3).

**Mutation loci and change description** (locator-accuracy corrections only; no wording, behavioural or evidentiary change):

**Locus 2a** — §2.1 (L26), final clause:

```text
... authority variation gaps (L237–241).
```
→
```text
... authority variation gaps (conditional approval L237–238; conditions L242–254).
```

**Locus 2b** — §8 traceability table (L268):

```text
| §3.9, OQ-0104-01 | FM-M4-D11-AUTHORITY-01 §6 L237–241, L274, L285–289; 0105-AUTHORITY-01 AF-07 |
```
→
```text
| §3.9, OQ-0104-01 | FM-M4-D11-AUTHORITY-01 §6 L237–238 (approval), L242–254 (conditions), L274, L285–289; 0105-AUTHORITY-01 AF-07 |
```

**Verification expectation:**
- The string "L237–241" no longer occurs anywhere in the draft
- "L237–238" and "L242–254" occur at §2.1 and §8 respectively, in the exact forms above
- L274 and L285–289 citations remain present and unchanged
- No sentence containing a corrected locator has any other word changed (pure locator substitution)

---

# AM-03 — Commission-basis precision (from F-3, MINOR; Disposition: ACCEPT)

**Finding:** "30+ instances" is substantively correct but mechanically checkable only through the T3-D4 §2.2 category inventory (31 commissions, 11 categories, no per-instance locators).

**Disposition:** ACCEPT (Amendment Disposition 01 §3).

**Mutation loci and change description** (precision restatement; no evidentiary expansion, no governance change):

**Locus 3a** — §3.7 (L116), opening label and evidence parenthetical:

```text
[OBSERVED — 30+ instances] Authority initiates governance stages through named commissions, each carrying: ... (T3-D4 §2.2).
```
→
```text
[OBSERVED — 31 commissions across 11 enumerated categories] Authority initiates governance stages through named commissions, each carrying: ... (T3-D4 §2.2; category-count basis, checkable by sum; per-instance locators not held in a register).
```

(The sentence body between the label and the parenthetical is unchanged.)

**Locus 3b** — §5.1 item 9 row (L205):

```text
| 9 | Commission form (§3.7) | 30+ instances | T3-D4 §2.2; session logs |
```
→
```text
| 9 | Commission form (§3.7) | 31 commissions, 11 categories | T3-D4 §2.2 (category-count basis, checkable by sum); session logs |
```

**Verification expectation:**
- The string "30+" no longer occurs anywhere in the draft
- "31 commissions" and "11 categories" (or the exact forms above) occur at §3.7 and §5.1 item 9
- The [OBSERVED] classification is retained — no evidence-class change
- No new governance content introduced by the restatement

---

# Pack-Level Verification Expectations (beyond per-amendment checks)

The subsequent verification stage shall additionally confirm, per Amendment Disposition 01 §5:

| Check | Expectation |
|---|---|
| Minimal diff | Exactly five line-level mutations total: one deletion (AM-01), two locator substitutions (AM-02), two precision restatements (AM-03). No other line of the draft altered |
| No mechanics→structure drift introduced | §3.10 and §4 NA-01…NA-08 byte-identical; no amendment converts any mechanic into structure governance |
| Determination preservation | §3.0, §3.10, §4, §5.2 and §5.3 unchanged; DP-01 holds |
| Register integrity | §6 unchanged in every entry: OQ-0104-01…05 ACTIVE and unaltered; 34 inherited questions carried by reference unchanged; OQ-T3-01/02/03 ownership unchanged (DP-04) |
| Dependency consumption | §3.4 [DEPENDENCY] marker and all 0101/0102/0103/0105 consumption statements unchanged; no re-adjudication (and AM-01 removes the one re-adjudication instance) |
| No new governance | Nothing adopted or proposed beyond the draft's pre-amendment content (DP-03) |

---

End of ADR-GOV-0104 Amendment Pack 01 —
FILED, NOT APPLIED —
application awaits its own commission.