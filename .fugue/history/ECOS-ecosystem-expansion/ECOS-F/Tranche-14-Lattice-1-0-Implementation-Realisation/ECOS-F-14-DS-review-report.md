# ECOS-F-14-DS — Review Report

**Act:** AUTHORITY-ECOS-F-14-D-SCENARIOS-REVIEW-01
**Commission under review:** AUTHORITY-ECOS-F-14-D-SCENARIOS-COMMISSION-01
**Parent tranche:** ECOS-F:14
**Status:** REVIEW EXECUTED — RECOMMENDATION ONLY — INEFFECTIVE UNTIL AUTHORITY DISPOSITION
**Lattice baseline at execution:** `4cc637f` + uncommitted DS evidence estate
**Chorais baseline at execution:** `074b1877` + uncommitted governance estate

---

## 1. Executive Summary

The Canonical Scenario Corpus (F14-DS-D1..D10 plus the execution record) is assessed as an
**authentic, evidence-grounded, honestly-negative behavioural reference**. The scenarios demonstrably
emerge from the programme intent record rather than being synthetic; the gap register G-1..G-10 is
executable-evidence-backed and was independently re-verified during this review (digest-invariance
pairs confirmed verbatim in the Mode B transcript; Mode A 7/7 PASS confirmed in the test log); the
aha-moment register applies DEMONSTRATED / PARTIAL / NOT YET DEMONSTRABLE with an explicit honesty
rule and never writes a walkthrough as if unrealised behaviour existed.

The corpus's central finding — **G-1: discovery is perspective-invariant (SP-7 not met)** — is not a
defect of the corpus; it is the corpus correctly exposing the WTW-10 infrastructure/interpretation
boundary at behavioural level. This finding is consistent with, and independent corroboration of,
the F:14:4 determination adopted by AUTHORITY-ECOS-F-14-4-REVIEW-DISPOSITION-01.

**Recommended disposition: PASS WITH CONDITIONS** (conditions are routing/confirmation conditions on
gap dispositions, not corrections to the corpus).

---

## 2. Review Questions (SRQ-1..SRQ-7)

**SRQ-1 — Do the scenarios emerge from the programme corpus rather than being synthetic inventions?**
YES. Each scenario (D1 §5) carries an explicit origin: shared-understanding discussion references via
the F:14:4 d2 concept matrix, originating ADRs (ADR-0115/0117/0118 D-6/0126/0140 D-1/0146/0147/0148),
and the feasibility report. LS-7 additionally follows the commission's own §5 specification verbatim.
Origin claims are consistent with the F:14:4 Shared Understanding Matrix (47 concepts) — no scenario
introduces a concept absent from the programme record.

**SRQ-2 — Do LS-1..LS-7 accurately demonstrate the intended concepts?**
YES, within disclosed boundaries. SP-1..SP-4, SP-6 and SP-10 are genuinely demonstrated (competing
understanding stored, evolution for assertions, ambiguity/disagreement preserved, explanation chains,
explainability). SP-5/SP-8/SP-9 are PARTIAL with the partial part precisely characterised (lineage
plane vs content plane; records vs production machinery; classification-driven vs role-driven).
SP-7 is correctly recorded as NOT MET rather than massaged into a pass. The per-scenario validation
matrices and reconciliation tables satisfy Commission §6 and §9 respectively.

**SRQ-3 — Are the recorded gaps G-1..G-10 supported by executable evidence?**
YES. Independently re-verified during this review:
- G-1: digest pairs `9d8dd600…` (LS-1), `e929d81a…` (LS-3), `4c12e5f7…` (LS-7) confirmed byte-identical
  before/after perspective creation in `ECOS-F-14-DS-scenarios.log` (lines 42/90, 355/399, 773/828).
- G-3/G-6/G-4: the three intended honest failures (estate-inconsistency fail-closed, UPS-9 refusal,
  IR-1 refusal) are NOTE-bannered in the transcript and asserted as expectations in Mode A — the
  tests would fail if future change masked them.
- G-2: confirmed against `ECOS-F-14-DS-understanding-evidence/evidence-package.yaml` (echo
  demonstrator; placeholder `fa-understanding-event-000`).
- G-5, G-7, G-8, G-9, G-10: consistent with F:14:4 d6 and prior dispositions; G-9 carried forward
  rather than re-demonstrated (disclosed).
No gap was found unsupported; no undisclosed gap was found in the transcripts.

**SRQ-4 — Are the aha moments honestly classified?**
YES. D10's register (W-1..W-7) applies a stated honesty rule and its classifications are accurate:
W-1/W-3 fully DEMONSTRATED (preservation); W-2 DEMONSTRATED at the lineage/state plane with the
content plane withheld (G-3); W-4 DEMONSTRATED for coexistence with evidence-weighting NOT YET
DEMONSTRABLE (G-5); W-5 DEMONSTRATED for assertions with beyond-assertion evolution typed-refused
(G-6); W-6 PARTIAL (production, content, Signal-class gaps); W-7 DEMONSTRATED at the storage/query
plane with perspective-scoped and confidence-selective retrieval NOT YET OPERABLE (G-1, G-5).
No aha moment is overstated.

**SRQ-5 — Does the corpus explain how Lattice differs from traditional databases / document
repositories / knowledge bases / search systems / single-source-of-truth architectures?**
YES for the demonstrated plane. The W-1/W-3/W-4/W-7 aha texts articulate the differentiation through
observable operator-visible behaviour (last-write-wins vs coexisting contradiction; single truth vs
four coexisting definitions). The differentiation claims that depend on interpretive behaviour
(perspective-variant discovery, confidence-weighted retrieval) are explicitly NOT claimed — the corpus
distinguishes what Lattice does differently today from what it is intended to do differently.

**SRQ-6 — Does the corpus correctly expose the WTW-10 boundary?**
YES — this is one of the corpus's principal achievements. G-1/G-2/G-5/G-6/G-7 are, at behavioural
level, the same seam WTW-10 records at capability level: infrastructure objects exist (stored,
addressable, verifiable) while interpretive behaviour does not. D9 consolidates this into a single
mechanism-accurate document (discovery scope-set denial + B-7 fail-closed plane). The corpus neither
understates nor overstates the boundary.

**SRQ-7 — Should the corpus become the authoritative source for examples / training / documentation /
runbooks / acceptance tests / regression suites / demonstration material?**
YES, recommended — subject to the COND-DS conditions below, which exist to prevent the corpus's
demonstrated plane from being read as the complete intended behaviour. The Mode A suite
(`tests/scenarios_test.go`) is specifically well-suited as a regression corpus because it encodes the
honest gaps as expectations: any future implementation that silently changes the gap posture (e.g.
perspective-scoped discovery appearing without disposition) will break the suite and force a
conscious decision.

---

## 3. Review Checklist

### Section A — Scenario Authenticity

| Scenario | Origin grounded? | Behaviour matches intent? | Result |
|---|---|---|---|
| LS-1 Delayed Project | YES — competing-understanding discussions; ADR-0147/0140 D-1 | YES for preservation; SP-7 gap honestly recorded | CONFIRMED |
| LS-2 Corporate Reorganisation | YES — evolution/temporal-truth discussions; ADR-0148 | YES for lineage; G-3 content plane disclosed | CONFIRMED |
| LS-3 Product Strategy Conflict | YES — dissonance discussions; ADR-0118 D-6 | YES; G-1 disclosed | CONFIRMED |
| LS-4 Family Memory | YES — confidence discussions; ADR-0115 F1-D5 / ADR-0117 D-2 | YES for coexistence; G-5 disclosed | CONFIRMED |
| LS-5 Knowledge Evolution | YES — root-cause evolution; ADR-0148 UPS-2 | YES for assertions; G-6/G-10 disclosed | CONFIRMED |
| LS-6 Chorais Understanding Formation | YES — signal→engram chain; SM-14-D-6 | PARTIAL, correctly labelled (G-2/G-4/G-7) | CONFIRMED |
| LS-7 Meaning of "Customer" | YES — commission §5 specification; definitional-contextuality discussions | YES for coexistence; G-1/G-5 disclosed | CONFIRMED |

Disposition: **PASS**

### Section B — Gap Authenticity (G-1..G-10)

| Gap | Evidence re-verified | Result |
|---|---|---|
| G-1 perspective-invariant discovery | Digest pairs byte-identical (log lines 42/90, 355/399, 773/828); mechanism documented (scope-set denial + B-7) | CONFIRMED |
| G-2 production is operator craft | Echo demonstrator evidence package; placeholder understanding-event reference | CONFIRMED |
| G-3 retired content withheld; fail-closed discovery | NOTE-bannered intended failure; asserted in Mode A | CONFIRMED |
| G-4 no Signal class | IR-1 refusal verbatim in transcript; asserted in Mode A | CONFIRMED |
| G-5 confidence not retrieval-selective | Stored-confidence assertions pass; ordering invariance | CONFIRMED |
| G-6 evolution for assertions only | UPS-9 typed refusal verbatim; asserted in Mode A | CONFIRMED |
| G-7 content withheld on CLI surfaces | VISIBILITY-DENIED outcomes in LS-1/5/6 transcripts | CONFIRMED |
| G-8 no roles/permissions | Consistent with F:14:4 d6 / PSU-004 posture | CONFIRMED (carried) |
| G-9 anonymous mutation | Carried forward from F:14:4 d6, disclosed | CONFIRMED (carried) |
| G-10 derive-from-tip successor naming | `ls5-hypothesis-2-2` in transcript and Mode A comment | CONFIRMED |

Disposition: **PASS**

### Section C — Behavioural Truthfulness

What the scenarios **prove**: competing understanding, ambiguity and disagreement are preserved as
queryable structure; assertion evolution with retained lineage; deterministic explanation chains;
fail-closed behaviour when governance withholds content; mode equivalence across A/B/C.

What they **prove only partially**: temporal-truth content retrieval (G-3); engram production (G-2);
understanding formation (LS-6 chain exists as records); SP-5/SP-8/SP-9.

What they **do not prove**: discovery varying by perspective or lens (G-1); confidence-selective
retrieval (G-5); production understanding machinery (G-2); role-driven visibility (G-8); identity
attribution (G-9).

Disposition: **PASS** — the truthfulness boundary is drawn exactly where the evidence supports it.

### Section D — Educational Value

A new operator gains a genuine understanding of Lattice's differentiation from the walkthroughs: the
aha texts explain the *contrast* with single-source-of-truth behaviour in operator terms, and every
honest boundary is stated in the same operator language rather than internal jargon. The three
intended failures are pedagogically valuable (they teach the fail-closed posture). Reading the corpus
alone would **not** convey that perspective/lens behaviour is planned — but it never claims it, and
the gap register routes each gap explicitly, so no false impression is created.

Disposition: **PASS**

### Section E — Corpus Fitness

| Intended role | Fit assessment |
|---|---|
| Official Demonstration Corpus | SUITABLE — Mode B scripts and aha walkthroughs are demonstration-ready |
| Official Documentation Corpus | SUITABLE — D4 examples derive from executed scenarios, not invented ones |
| Official Regression Corpus | SUITABLE — Mode A suite encodes both working behaviour and gap postures as expectations |
| Official Acceptance Corpus | SUITABLE WITH CONDITIONS — acceptance use must carry the gap register, since the corpus deliberately does not demonstrate the interpretive layer |

Disposition: **PASS WITH CONDITIONS** (conditions carried into the recommendation).

---

## 4. Findings

**DS-RV-1 — SP-7 disposition required (Severity: MAJOR, routing).**
The corpus's central behavioural claim per Commission §3 (SP-7: discovery varies by perspective and
lens) is not met (G-1), with the mechanism identified (FA-PERSPECTIVE/FA-LENS outside the ratified
discovery scope set; no lens input to discovery). This is consistent with WTW-1 and the WTW-10
boundary adopted in AUTHORITY-ECOS-F-14-4-REVIEW-DISPOSITION-01, and aligns with the F:15 provisional
boundary (Interpretive Discovery, Perspective Execution, Lens Execution). The corpus correctly routed
rather than implemented it. The Authority should confirm G-1's routing destination (recommended: the
F:15 boundary) rather than leave it silently tracked.

**DS-RV-2 — Gap posture confirmation requested (Severity: MINOR, routing).**
G-3 (retired-content withholding + fail-closed post-retirement discovery), G-5 (confidence-selective
retrieval) and G-7 (perspective/lens/engram content plane) bound several aha moments and several
F:14:4 findings (WTW-2/3/4). The execution record recommends explicit Authority confirmation of
these postures. The review concurs: confirmed dispositions would let the corpus serve as an
acceptance corpus without ambiguity.

**DS-RV-3 — Mode A suite as gap sentinel (Severity: INFORMATIONAL, endorsement).**
`tests/scenarios_test.go` asserts the honest gaps as expectations (digest invariance, UPS-9, IR-1,
fail-closed estate inconsistency). This is a governance asset: it converts the gap register into an
executable regression contract. The review recommends the Authority recognise this suite as part of
the official regression corpus so that gap-posture changes require a conscious, reviewable decision.

**DS-RV-4 — LS-5 discovery-phase substitution (Severity: INFORMATIONAL, accepted).**
LS-5's discovery phase was executed in LS-6's estate (disclosed limitation 1 in the execution record).
The shared discovery pattern is evidenced end-to-end in LS-6. Accepted as disclosed; no corrective
action required.

---

## 5. Governance Compliance Statement

- No implementation change was made by the DS unit; the corpus is additive test/CLI/documentation
  evidence only.
- No ADR-0145..0150 touched; no D-3 activation; no pause lifted; Register Revision 14 preserved;
  F14-ARCH-1 Option B posture maintained throughout.
- F:14:4 determinations were treated as established context and not reopened; this review's findings
  corroborate, and do not contradict, AUTHORITY-ECOS-F-14-4-REVIEW-DISPOSITION-01.
- No commits or preservation executed by this review; recommendation-only.

---

## 6. Recommended Authority Disposition

**PASS WITH CONDITIONS**, with the following conditions:

- **COND-DS-A (SP-7/G-1 routing):** confirm the destination of G-1 — recommended as within the F:15
  provisional boundary (Perspective Execution / Lens Execution / Interpretive Discovery) adopted under
  COND-B of AUTHORITY-ECOS-F-14-4-REVIEW-DISPOSITION-01.
- **COND-DS-B (posture confirmations):** confirm postures for G-3, G-5 and G-7 so the corpus can serve
  as the official acceptance corpus without ambiguity.
- **COND-DS-C (regression recognition):** recognise `tests/scenarios_test.go` (Mode A suite) as part
  of the official regression corpus, encoding the gap register as executable expectations.
- **COND-DS-D (status discipline):** the corpus carries DEMONSTRATED / PARTIAL / NOT YET DEMONSTRABLE
  statuses; future derivatives (docs, training, onboarding) must preserve these statuses and must not
  present the demonstrated plane as complete intended behaviour — consistent with COND-D release
  positioning of the F:14:4 disposition.

Upon disposition, preservation of F14-DS-D1..D10, the execution record, this review report, the
lattice evidence logs and `tests/scenarios_test.go` is recommended, subject to an Authority
preservation grant.

*End of ECOS-F-14-DS review report.*
