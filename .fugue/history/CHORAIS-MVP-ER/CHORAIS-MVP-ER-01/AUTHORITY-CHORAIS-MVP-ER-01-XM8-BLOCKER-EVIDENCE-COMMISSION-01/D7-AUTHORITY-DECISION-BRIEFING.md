# D7: Authority Decision Briefing

Commission: AUTHORITY-CHORAIS-MVP-ER-01-XM8-BLOCKER-EVIDENCE-COMMISSION-01
Executor: Zed. Date: 2026-12-14.
Classification: EVIDENCE ONLY — no implementation performed; decision inputs for Authority adjudication.

## §1 Executive summary

Both blockers that suspended the six-entry XM8 re-freeze are fully
evidenced. **Neither is a runtime or pipeline defect.** Both are preservation
staleness with concrete, independently justified corrective recommendations.

**Work Unit A (validation layer).** The accepted 12ae3728 fixture re-authoring
changed both golden-error fixtures' content and failure layer without
companion or manifest reconciliation. Verified: companions were truthful for
the 187dcde0-era fixtures (live-executed verbatim historical contents at HEAD,
D2 §1.4); the manifest's stale `.chord` pins are exactly the 187dcde0-era
digests (D2 §1.6); the current pipeline classifies both current fixtures
correctly at their authoritative layers (D1 §1.1–1.2). One root cause explains
the two golden-test reds, the dark-matrix case-3 red and the two manifest-stale
pins.
→ **Recommendation: TEST RE-BASELINE** via the additive split (D3 Option C):
re-baseline two companions; add one new unmarked scena-validation fixture
containing the verbatim original content; repoint dark case 3; optionally add
dark case 4. No parser, IR, validation or runtime change.

**Work Unit B (golden fingerprints).** Three pinned fingerprint values are
stale against authorised evolution: the admission pair drifted at `25392108`
(ECOS-F-8 gate rename) and `runtime_result` drifted at `a3ca5fc0` (WS-4; its
sibling companion was re-baselined in the same commit, the pin missed). The
artefacts are independently validated as correct; the pin file itself is
manifest-green and unmodified.
→ **Recommendation: RE-PIN JUSTIFIED** (D5): three fingerprint-value
substitutions in `tests/fixtures/mvp/golden_artifact_fingerprints.json`, the
pin-file manifest entry re-pinned, membership unchanged; the suspended
six-entry act converts to seven entries (posture P1) or — if D3 Option C is
adopted in full — nine entries plus one membership addition (posture P2, D6 §4).

## §2 Completion-gate assessment

### Gate E-1 — Validation integrity (VA-01..VA-09): **SATISFIED**

| ID | Evidence |
|---|---|
| VA-01 | D2 §1.2/§1.4/§1.7 — verbatim per-era contents, era-truth table, premise assessment |
| VA-02 | D1 §1.2 — actual failure layers demonstrated by direct execution (pytest + bare Python × 2 cwds) |
| VA-03 | D1 §1.1 — authoritative layer taxonomy with verified wrapping points |
| VA-04 | D1 §1.3–1.4 — sanity vs `run_chord_source` boundary explained (accepted L-2) |
| VA-05 | D3 §2 — no incorrect exception accepted; pipeline verified correct; Option D rejected |
| VA-06 | D3 §4 — correction limited to items C1–C4; C5 explicit no-change |
| VA-07 | D3 §4/§6 — no production surface touched by any proposed item |
| VA-08 | D3 §5 — positive/negative controls, incl. sanity-count change |
| VA-09 | D3 §6; D6 §1/§4 — regression and XM8 implications |

### Gate E-2 — Fingerprint integrity (GF-01..GF-09): **SATISFIED**

| ID | Evidence |
|---|---|
| GF-01 | D4 §1.1–1.2 — exactly three failures enumerated |
| GF-02 | D4 §1.2 — full pinned and observed values |
| GF-03 | D4 §1.3 — `_project_artifacts()` procedure verified; deterministic; hand-curated pin |
| GF-04 | D4 §1.4 — bisect attribution (ECOS-F-8; WS-4) |
| GF-05 | D4 §1.5 — artefact correctness independently validated |
| GF-06 | D4 §1.6 — no mutation performed |
| GF-07 | D5 §3 — exact modification set |
| GF-08 | D5 §3 constraints; §6 stop condition |
| GF-09 | D5 §5; D6 §1/§4 |

### Gate E-3 — Scope integrity: **SATISFIED**

Verified at session end (`git status --short`, 2026-12-14): working tree
contains only untracked `.fugue` additions — the commission history record and
the D1–D7 work directory. No production, fixture, test, pin-file or manifest
file modified; no re-pin executed; the six-entry re-freeze not resumed; WS-1
and WS-4 not reopened; WS-3 and WS-5 not opened.

### Gate E-4 — Decision readiness: **SATISFIED**

Both findings carry independently justified recommendations with exact
affected surfaces, acceptance tests and stop conditions (D3 §4–6; D5 §3–6;
D6 §4 postures).

## §3 Subsequent Authority actions (per commission §8)

1. **Dark-pipeline / golden-fixture determination.** Select D3 Option C —
   individually or in total (items C1–C4; C5 is no-change), or decline and
   direct an alternative option from D3 §3.
2. **Fingerprint determination.** Adopt D5 (three-value re-pin) or direct
   otherwise (RE-PIN JUSTIFIED / ARTEFACT CORRECTION / NO CHANGE / FURTHER
   AUTHORITY — the evidence supports RE-PIN JUSTIFIED).
3. **Six-entry resume posture.** Select P1 (seven-entry; Work Unit A deferred)
   or P2 (nine-entry + membership; all four attribution chains resolved in one
   sitting) from D6 §4, with the original act's checklists plus D5 §5.
4. Note: this commission grants **no implementation authority**; every
   corrective execution remains a separate authority act with its own
   before/after evidence (commission §8).

## §4 Stop conditions

**None triggered.** Recorded checks: no fixture, dark-test, parser, validation,
coordinator, System Probe, pin-file or manifest modification occurred; no
fingerprint re-pinned; the six-entry act not resumed; no validation-layer
equivalence or exception remapping performed; no standing pause violated.

## §5 Executor statement

D1–D7 are evidence packages made with cited, re-verified sources; each
distinguishes verified facts, interpretation and proposed action. Completion
determination and corrective authority remain reserved to the Authority. The
Executor does not self-certify.
