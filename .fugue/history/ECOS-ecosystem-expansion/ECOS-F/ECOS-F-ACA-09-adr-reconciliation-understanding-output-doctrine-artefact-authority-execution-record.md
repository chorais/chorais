# ECOS-F
# ACA-09 Execution Record — ADR Reconciliation, Understanding Output Doctrine & Artefact Authority Determination

## Status

Execution Record — Complete

**Authority act:** `ECOS-F-ACA-09-adr-reconciliation-understanding-output-doctrine-artefact-authority-determination.md` (transcribed verbatim this session)
**Executed:** 2026-11-18
**Disposition coverage:** D-1 ✓ · D-2 ✓ · D-3 ✓ · D-4 ✓ · D-5 ✓ · D-6 ✓ · D-7 ✓ · D-8 ✓ · D-9 ✓ · D-10 → separate review document
**Registry impact:** NONE (no tranche opened; no programme state change — R-2 discipline)

---

# 0. Input Basis

```text
Authority act:      ACA-09, transcribed verbatim to this records root
Prior state:        ACA-07 executed (corpus reconciled, addenda in place)
                    ACA-08 executed (estate reviewed, ALIGNED WITH
                    CONDITIONS, AC-08-1..AC-08-5 open)
Conflict register:  ACA-08 execution record §3 (ADR-C01..C22), all
                    locators re-verified or corrected during this
                    execution (see §9)
Write scope:        17 ADR files under chorais/docs/adr/ + this records
                    root. No SU, PSU, IA, ontology or foundations file
                    modified by this act.
Method:             Addendum-only annotations (single authorised
                    in-body administrative correction: ADR-0143 §Status)
```

---

# 1. D-1 — Understanding Output Doctrine (ADR-C01, Critical) — EXECUTED

**Target:** `docs/adr/ADR-0116-knowledge-assertion-model.md` (449 → 507 lines)
**Mutation:** Appended `## Authority Reconciliation Annotations` at L453+, containing:

```text
ACA-09 D-1 Supersedence Annotation — Determination 6,
  Understanding Output Clause:
    superseded clause  body L301–303
                       ("the Assertion is not its output —
                         the Engram is.")
    superseding        ACA-09 D-1; ACA-07 D-5 (ontology Addendum C
    authority          C-R1); IA-05 §13, §14
    retained           the process-boundary half of the same bullet
    authority          and all other Det 6 bullets, in full
ACA-09 D-9 Clarification — Det 6 Collections Bullet (ADR-C16, Low):
    body L298–300 phrasing clarified per ACA-07 D-3 /
    foundations C-R1 (Collections are Reference Structures,
    not Knowledge owners); operative conclusion stands
Provenance block
```

ADR-0116 retains authority except the superseded clause, exactly per D-1's consequence.

---

# 2. D-2 — Understanding Event To Engram Doctrine (ADR-C02, Critical) — EXECUTED

**Target:** `docs/adr/ADR-0123-understanding-model.md` (1597 → 1655 lines)
**Mutation:** Appended `## Authority Reconciliation Annotations` at L1601+, containing:

```text
ACA-09 D-2 Supersedence Annotation — Event-To-Engram Output Model:
    superseded clauses D2 output guarantee (body L377–378
                       "producing exactly one primary Engram";
                       L412–418 Outputs block) and the D6
                       "Output Engram" field's guaranteed-single
                       semantics (L806–810)
    superseding        ACA-09 D-2; ACA-07 D-5 (ontology Addendum C
    authority          C-R1); IA-05 §2.2, §13, §14, §15
    authoritative      Event → Results/Candidates/Signals →
    model              Engram Construction → Zero To Many Engrams;
                       D6 field re-based as optional Engram
                       Construction lineage reference (zero..many)
    retained authority Determinism, Provenance, Attribution,
                       Event Identity, Event Lineage, Conflict
                       Behaviour (per D-2 consequence list), plus
                       D1 process boundary, D3 rehydration, D7
                       replay, D8 event lifecycle
Provenance block
```

---

# 3. D-3 / D-4 / D-5 — Artefact Record-Class Grants — RECORDED

The grants are authority acts recorded in the ACA-09 determination itself:

```text
D-3  canonical record-class status granted to:
     Evolution State, Evolution Evidence, Evolution Candidate
D-4  canonical record-class status granted to:
     Maturity Evidence, Maturity Candidate
     (ownership IA-08 per ACA-07 D-2)
D-5  canonical record-class status granted to:
     Dissonance Evidence, Dissonance Candidate
     (ownership IA-08 per ACA-07 D-2)
```

This discharges ACA-08 gap **G-2**. No separate corpus file was required to carry the grant: the granting instrument is the ACA-09 act, and the grant is operationalised in the estate through the ADR-0140 schema extension (§4 below), which records each class with its granting determination as provenance.

---

# 4. D-6 — Canonical Schema Authority (ADR-C15) — EXECUTED

**Target:** `docs/adr/ADR-0140-canonical-lattice-object-schema.md` (1408 → 1592 lines)
**Mutation:** Appended `## Authority Reconciliation Annotations` at L1412+ containing `### ACA-09 D-6 Enhancement — Canonical Schema Extension To Evolution, Maturity And Dissonance Artefact Families (ADR-C15)`:

```text
New contract family:   F-F — Evolution, Maturity And Dissonance
                       Records (continuing the ADR's own F-A..F-E
                       family-letter convention; no new naming
                       pattern invented)
Classes:               the seven ACA-09-granted classes, singular
                       forms as granted
Amendment path:        the ADR's own D2-5 (grant ratification +
                       this addendum = the amendment D2-5 requires);
                       D2-1/D2-2/D2-3 application recorded
IR-3:                  confirmed applicable to the new evidence
                       records (typed references, never embeddings)
F-4 follow-on:         Canonical Contract Register for F-F classes
                       recorded as TRACKED for Tranche A per
                       ACA-08 AC-08-5 — no register text authored
```

**Flagged to authority (recorded in the annotation, not resolved):** (a) IA-09 §2.4/§13.2 render candidate classes in the plural while the grants use singular forms — divergence routed to F-4 register production; (b) D2-5's text contemplates a ratifying ADR as the granting instrument, whereas the granting instrument here is the ACA-09 authority determination acting under D-6's explicit authorisation — instrument-form question flagged, D2-5 not redefined.

---

# 5. D-7 — Placement Doctrine (ADR-C14) — EXECUTED

**Target:** `docs/adr/ADR-0144-placement-policy-framework.md` (1806 → 1993 lines)
**Mutation:** Appended `## Authority Reconciliation Annotations` at L1810+ containing `### ACA-09 D-7 Enhancement — Placement Doctrine Extension To Registry, Evolution, Maturity And Dissonance Artefacts (ADR-C14)`:

```text
D-5c extension:    Registry Artefacts + the seven Evolution/Maturity/
                   Dissonance classes brought into per-class
                   replication scoping (within IA-09 §2.6/§13.4/N3)
Evolution State    reconstructability posture recorded: global
reconstructability addressability regardless of placement
                   (IA-09 §13.3/N4, ADR-0142 R-1); reconstruction
                   from Evolution Evidence as resilience-category
                   material under D-6 precedence
D-2d extension:    knowledge-state input surface extended read-only
                   to Registry and Evolution Artefact recorded
                   surfaces; prohibited-input set unchanged
Dormancy × tier ×  interplay determination recorded (IA-08 §11.2
placement         dormancy composed with ADR-0136 lifecycle/tier
                   vocabularies; the ADR-0136 crosswalk cross-
                   referenced, not duplicated)
ADR-0137           Maturity/Dissonance Evidence replication composes
composition       with recorded-state preservation; recovery
                   restores recorded state, never re-evaluates
```

---

# 6. D-8 — Lifecycle Reconciliation (ADR-C07, ADR-C13) — EXECUTED

**Target 1:** `docs/adr/ADR-0122-engram-model.md` (1260 → 1337 lines)
**Mutation:** Appended `### ACA-09 D-8 Enhancement — Engram Lifecycle Extension (ADR-C07)` at L1268+:

```text
Lifecycle extended with a Dormant state + hydration/rehydration
transitions (IA-08 §1.4/§2.4/§11-owned, per ACA-07 D-2);
Maturity and Dissonance recorded as IA-08-owned ASSESSED DIMENSIONS
adjacent to — never folded into — the validity state set;
"cognitive dissonance" → "Dissonance (IA-08)" naming alignment
acknowledged (body untouched)
```

**Target 2:** `docs/adr/ADR-0136-knowledge-lifecycle-and-storage-tiering.md` (1582 → 1668 lines)
**Mutation:** Appended `### ACA-09 D-8 Enhancement — Lifecycle Crosswalk And Dormancy/Tier Interplay (ADR-C13)` at L1590+:

```text
Lifecycle crosswalk: six-state knowledge lifecycle (ADR-0136, tiers/
archival/recovery mechanics) ↔ IA-08 Engram lifecycle (Engram
lifecycle state) — distinct state machines over overlapping
populations; ownership split per ACA-07 D-2 recorded.
Dormancy × tier interplay determination recorded at doctrine level
(no new tier names, states or state machines).
Fidelity note: IA-08 §2.4's example states are Active/Dormant/
Archived/Rehydrated; materialisation/hydration/pruning aspects come
from Foundations C-R6 extending IA-08 §11 — annotation cites §2.4
and C-R6 together rather than attributing the six aspects to §2.4 alone.
```

---

# 7. D-9 — Controlled ADR Reconciliation Pass — EXECUTED

Approved per AC-08-4. Clarification annotations appended (all addendum-only) to:

| # | File | Item(s) | Severity | Annotation range |
|---|------|---------|----------|------------------|
| 1 | ADR-0116 | ADR-C16 (Collections phrasing) — executed within the D-1 annotation | Low | L453+ |
| 2 | ADR-0119 | ADR-C05 (`contradicts` scope vs IA-08 Dissonance); ADR-C06 (`supersedes` scope) | Medium | L636–658 |
| 3 | ADR-0124 | ADR-C03 (D7 evolution scope); ADR-C04 (Governance Surface × Evolution Artefacts — policy-gated acceptance surface recorded, ownership untouched) | Medium | L1600–1622 |
| 4 | ADR-0126 | ADR-C08 (Discovery Traversal vs Impact Analysis Traversal naming) | Medium | L1412–1430 |
| 5 | ADR-0127 | ADR-C10 (Mesh estate vs Mesh snapshot — context-model side) | Medium | L1306–1344 |
| 6 | ADR-0131 | ADR-C19 (re-evaluation observation surfaces cross-reference) | Low | L1377–1395 |
| 7 | ADR-0132 | ADR-C09 (re-evaluation candidate provenance); ADR-C12 (trigger set ↔ IA-09 §7/§8 cross-reference) | Medium/Low | L1565–1625 |
| 8 | ADR-0133 | ADR-C10 (Mesh estate vs Mesh snapshot — visibility side) | Medium | L1491–1526 |
| 9 | ADR-0137 | Prospective preservation-envelope note for the ACA-09-granted evidence record classes (ties to G-2 closure) | — | L1767–1810 |
| 10 | ADR-0138 | ADR-C22 (prohibited-use composition for Maturity/Dissonance observation surfaces, prospective) | Low | L1783–1827 |
| 11 | ADR-0141 | GF-family posture vs IA-09 §2.3 Registry Artefacts; AF-04 upheld unaltered | — | L2111–2149 |
| 12 | ADR-0143 | ADR-C20 (D-3 admission scope for first-class artefact families) | Low | L1789–1830 |
| 13 | ADR-0143 | ADR-C21 — **administrative correction** (the act's one authorised in-body edit, see §9) | Low | body L53 |

**Discharge accounting against AC-08-4's scope ("ADR-C03..C10, C12..C14, C17..C22"):**

```text
C03, C04, C05, C06, C08, C09, C10, C12, C19, C20, C22  clarified ✓
C07, C13, C14                                          enhanced ✓ (D-7/D-8)
C15                                                    enhanced ✓ (D-6)
C16                                                    clarified ✓ (with AC-08-1)
C17                                                    No Action (ACA-08's own
                                                       disposition; C-R1 declares
                                                       F8-D3/ADR-0125 authoritative)
C18                                                    DEFERRED by its own ACA-08
                                                       wording ("minor wording
                                                       alignment at next
                                                       nomenclature revision") —
                                                       service-nomenclature is an
                                                       SU document, outside the
                                                       ADR pass scope; remains
                                                       recorded, non-blocking
C21                                                    administrative correction ✓
```

---

# 8. Mutation Inventory

| File | Before | After | Mutation |
|---|---|---|---|
| docs/adr/ADR-0116-knowledge-assertion-model.md | 449 | 507 | D-1 supersedence + C16 clarification (append) |
| docs/adr/ADR-0123-understanding-model.md | 1597 | 1655 | D-2 supersedence (append) |
| docs/adr/ADR-0140-canonical-lattice-object-schema.md | 1408 | 1592 | D-6 F-F schema extension (append) |
| docs/adr/ADR-0144-placement-policy-framework.md | 1806 | 1993 | D-7 placement extension (append) |
| docs/adr/ADR-0122-engram-model.md | 1260 | 1337 | D-8 lifecycle extension (append) |
| docs/adr/ADR-0136-knowledge-lifecycle-and-storage-tiering.md | 1582 | 1668 | D-8 crosswalk (append) |
| docs/adr/ADR-0119-relationship-vocabulary.md | 634 | 658 | C05/C06 (append) |
| docs/adr/ADR-0124-governance-stewardship-model.md | 1598 | 1622 | C03/C04 (append) |
| docs/adr/ADR-0126-discovery-model.md | 1410 | 1430 | C08 (append) |
| docs/adr/ADR-0127-discovery-context-model.md | 1305 | 1344 | C10 (append) |
| docs/adr/ADR-0131-discovery-analytics-model.md | 1375 | 1395 | C19 (append) |
| docs/adr/ADR-0132-mesh-re-evaluation-and-contradiction-model.md | 1564 | 1625 | C09/C12 (append) |
| docs/adr/ADR-0133-visibility-model.md | 1490 | 1526 | C10 (append) |
| docs/adr/ADR-0137-preservation-snapshot-backup-and-recovery.md | 1766 | 1810 | prospective note (append) |
| docs/adr/ADR-0138-operational-governance-and-knowledge-health.md | 1782 | 1827 | C22 (append) |
| docs/adr/ADR-0141-governance-framework-implementation-form.md | 2110 | 2149 | GF posture (append) |
| docs/adr/ADR-0143-node-and-mesh-membership-model.md | 1788 | 1830 | C20 (append) + C21 status correction (1 line, authorised) |

Grep-verified: 17 files carry `## Authority Reconciliation Annotations`; zero body-text changes except the single authorised ADR-0143 status line. (Note: `docs/adr/` is untracked in git, so verification was structural — pre-edit tail anchoring plus post-edit boundary inspection — not `git diff`.)

---

# 9. Execution Findings And Locator Corrections

All deviations from the ACA-08 register locators were verified against the live files and cited at their true locations, with the discrepancy noted inside the relevant annotation:

```text
IA-09 §2.3            true locator L149–165 (brief's ~L169+ was §2.4)
IA-09 N4              L1140–1144 (brief's ~L1118–1144 spans N3+N4)
ADR-0133 D11 substance L1086–1095 (reliability flag from ACA-08
                      discharged — spot-checked correct)
ADR-0138 L421–425     two negation lines within the L411–440 region
ADR-0126 provenance   Candidate Set provenance classes at D3 L526–550
                      (brief's ~L571–587 falls in D4 canonical pipeline)
ADR-0126 §11          L677–715 with §11.1 scoping at L679
IA-08 §2.4 fidelity   example states are Active/Dormant/Archived/
                      Rehydrated; materialisation/hydration/pruning
                      aspects derive from Foundations C-R6 extending
                      IA-08 §11 — cited jointly
AF-04 (ADR-0141)      lives in the header Provenance block L13–23;
                      no body §AF-04 exists — cited accordingly
```

**ADR-0143 administrative correction (the only in-body edit, authorised by D-9 "Correct Administrative Drift"):**

```text
Before (L53): **Draft.** Authored 2026-11-12 under the ECOS-F Stage 5 Commission
After  (L53): **Ratified.** Authored 2026-11-12 under the ECOS-F Stage 5 Commission
Provenance note appended at the end of the §Status paragraph (L65–68):
[Body status corrected from "Draft" under ECOS-F ACA-09 D-9 administrative-
drift correction (ACA-08 ADR-C21); header status Ratified unchanged. 2026-11-18.]
```

---

# 10. ACA-08 Conditions Disposition Map

```text
AC-08-1  DISCHARGED — ADR-0116 Det 6 annotated (D-1); ADR-0123 D2/D6
         re-scoped (D-2); ADR-C16 clarified. ADR-C01, ADR-C02 closed.

AC-08-2  NOT DISCHARGED — ACA-09 contains no scoping statement for
         reference-resolution degradation vs fail-closed discovery/
         visibility. ADR-C11 (prior finding AR-02) remains LIVE at
         Medium. Surface this to authority: ACA-09's purpose stated it
         would disposition "the outstanding conditions identified by
         ACA-08", but its dispositions D-1..D-9 do not cover AC-08-2.
         Per ACA-08 O7 this does not block Tranche A (record
         foundation); it must be dispositioned before any
         resolution-degradation behaviour is implemented against
         discovery/visibility (Tranche B exposure).

AC-08-3  DISCHARGED — G-2 closed by the D-3/D-4/D-5 record-class
         grants; operationalised via the ADR-0140 F-F extension.

AC-08-4  DISCHARGED — full pass executed per §7 above.

AC-08-5  CARRIED — ADR-0140 F-4 Canonical Contract Register and G-3
         crosswalk are tracked items for the Tranche A charter;
         G1/G2/G4a/G4b remain recorded future-tranche authority items.
```

---

# 11. Constraints Observed

```text
Addendum-only throughout; one authorised administrative in-body
  correction (ADR-0143 §Status), provenance-noted in place.
No new architectural concepts introduced (four slice agents each
  verified; ADR-0140's F-F family uses the ADR's own letter-series
  convention and its own D2-5 amendment path).
No ownership altered — the ACA-07 D-2 ownership map is recorded,
  not changed.
No ratified behaviour changed — all annotations scope their effect
  to the named clauses.
No ratification performed: all 29 ADRs retain Ratified status; IA
  contracts remain Candidates; PSUs remain advisory.
No tranche opened; no registry row written (R-2 discipline).
Standing gates unchanged: F10-OQ1 (Tranche B), F11-OQ2 (Tranche D),
  F10-FC8 (pre-build); G-09/G-10 recommended, non-gating.
ED-29..ED-32 untouched; ED-30's boundary respected.
ACA-09 D-10 discharged by separate document:
  ECOS-F-ACA-09-final-tranche-a-readiness-assessment.md
```
