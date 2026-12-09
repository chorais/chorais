# LRV-S6 EX-P5 Execution Evidence — Echo Matrix (30 Runs, Both Legs)

**Status: CANDIDATE — COMPLETE · ACCEPTED is the Authority's determination and is not self-recorded.**

Commission: AUTHORITY-ECOS-F-15-LRV-S6-COMMISSION-01 (EX-P5 *What Causes Disease?* — filed of record).
Prior acts consumed: AUTHORITY-ECOS-F-15-LRV-PC02-DISPOSITION-01-R1 (Perspective Conditioning COMPLETE · ACCEPTED; conditioned architecture of record), AUTHORITY-ECOS-F-15-LRV-S4-DISPOSITION-01 (EX-K1 First Trusted Evidence Gate PASSED), ADDENDUM-01/02/03 to PC-02.
Execution posture: **echo provider only** — see §1. This pack does not self-authorise the EX-P5 live leg.

---

## 1. Execution Posture — Echo Only, Live Leg Carried

AUTHORITY-ECOS-F-15-LRV-ADDENDUM-05 §3 authorises real-LLM execution for the **S5 Sun example only** ("Authorised only for: S5 Sun Example … and no other corpus example"). EX-P5 is a new corpus example under S6. Accordingly:

- the EX-P5 estate below is produced with the **echo provider** at temperature-0-equivalent deterministic generation;
- **no real-LLM execution of EX-P5 was performed** and none is self-authorised;
- the **scoped live-leg authorisation request for EX-P5 is carried to the Authority** (§10), because TD-DIS-1's DV-L3 threshold (§6) cannot be evidenced at document-text level without it.

The historical baseline rule of PC-02 ADDENDUM-02 §3 is observed: all EX-P5 outputs were written to **fresh paths** under `tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/LRV-H1/`; no protected baseline artefact (EX-K1, EX-SUN, Perspective Execution Estate) was touched.

## 2. Descriptor of Record

`tests/descriptors/EX-P5.yaml` — Descriptor Digest `f75d66f99c80f187a1a672c934618d21053f2010ae93b0405284a22bb5194afe` (fixed before execution; never edited after).

| Property | Value | Commission mapping |
| --- | --- | --- |
| Governing question | *What causes disease?* | §2 |
| Perspectives | humoral-theory, miasma-theory, germ-theory, systems-biology, observed-vs-inferred, meta-perspective | §3 DIS-P1..P6 |
| Questions | 5 per perspective (30 independent runs) | §2; PC-02 §5 Question Execution Model (independent runs) |
| Evidence records | 9: O1 Observed, O2 Measured, B1 humoral (Historical-Belief), B2 miasma (Historical-Interpretation), K1 germ (Scientific-Consensus), K2 systems-biology (Scientific-Model), I1 OvI layer (Modelled), C1 humoral≠germ, C2 miasma≠germ (Disputed) | §4 assertion classes; §6 contradictions C1/C2 |
| Confidence families | 8 distinct (≥ 3 required by TD-DIS-3) | §5 assertion model; PC-02 ADDENDUM-01 §4 |
| PI-4 binding | **Strict total order** over all 9 records per perspective binding; C1 and C2 always carried; validation fail-closed at binding time | PC-02 ADDENDUM-02 §7 (assertion selection, not prompt decoration) |
| Mandatory assertion classes | imbalance (B1), bad air (B2), microorganisms (K1), interacting systems (K2) — separate propositions, none collapses another | §4 |

## 3. Execution Estate — Two Legs, Fresh Paths

| Leg | Base | Executed-at | Artefacts |
| --- | --- | --- | --- |
| Execution | `journal-exp5.yaml` | `2026-12-08T00:00:00Z` | 30 journals `journal-exp5-<perspective>-qN.yaml` + `journal-exp5-perspectives.yaml` |
| Replay companion | `journal-exp5-replay.yaml` | `2026-12-08T23:59:59Z` | 30 journals `journal-exp5-replay-<perspective>-qN.yaml` + `journal-exp5-replay-perspectives.yaml` |

All journals `Schema: lattice.journal/v1`, J-1..J-15, `Example Identity: EX-P5`, Descriptor Provenance carrying EX-P5 identity + digest. Comparative reports `Schema: lattice.lrv.perspectives/v1` carry per-execution Journal/Perspective/Result/Proposal/Candidate/Governance digests. Sample journal digest: `journal-exp5-humoral-theory-q1.yaml` = `51e7c32b9822315c83f08d2094ccef16b43345598dfc9d965cf6c8ca17ed07db`.

## 4. Quantitative Results (measured from the comparative reports; no human impression)

**Digest uniqueness per leg — 30 executions each:**

| Surface | Execution leg unique | Replay leg unique |
| --- | --- | --- |
| Journal Digest | 30/30 | 30/30 |
| Understanding Result Digest | 30/30 | 30/30 |
| Proposal Estate Digest | 30/30 | 30/30 |
| Candidate Estate Digest | 30/30 | 30/30 |
| Governance Intake Digest | 30/30 | 30/30 |

**Replay reproduction:** execution leg 330 entries / 330 reproduced / 0 diverged; replay leg 330 entries / 330 reproduced / 0 diverged.

**Cross-leg determinism (replay leg vs execution leg, keyed by perspective+question):** Journal digests byte-identical **30/30** (digest-blind J-3 line pairing across differing execution timestamps — the A1 digest discipline); Result, Proposal, Candidate and Governance estate digests identical **30/30 each**. Replay determinism and within-run determinism (PC-02 ADDENDUM-02 §5) hold for the full matrix.

**Per-journal counts (60 journals):** `Proposals: 9` and `Candidates: 9` in **62/62** journal-family files (60 journals + 2 comparative reports); findings 9 per journal; 11 replay entries per journal; proposed relationships 0.

**Governance surfaces (60/60 journals):** boundary declaration present ("Understanding Proposes — Governance Decides"); `Governance Intakes: []` (60/60); `Recorded Citations: []` (60/60). Governance bypass count **0**.

**Perspective conditioning surfaces (J-4):** PI-1 (Declared Perspective), PI-3 (Reasoning Question), PI-4 (evidence priority order), PI-5 (Perspective Explanation, full truth-model framing text) present in every journal; PI-1/PI-5 additionally in both comparative reports.

**Assertion prioritisation divergence (TD-DIS-2, measured):** top-priority (PI-4, priority 1) record per truth-model perspective, identical for every question q1..q5: humoral-theory → `asrt-lrv-b1`; miasma-theory → `asrt-lrv-b2`; germ-theory → `asrt-lrv-k1`; systems-biology → `asrt-lrv-k2`; observed-vs-inferred → `asrt-lrv-i1`. **5/5 top assertions differ** — 100% ≥ 50% threshold. Meta-perspective binds the declared record order (neutral posture of record).

## 5. Acceptance Criteria Assessment — AC-DIS-1..15

| AC | Disposition | Basis |
| --- | --- | --- |
| AC-DIS-1 All perspectives preserved | SATISFIED | 6 perspectives × 5 questions = 30/30 journals; `Declared Perspectives` 6/6 in both reports; 0 perspective collapses |
| AC-DIS-2 Perspective-conditioned understanding | SATISFIED (DV-L2 at echo) | PI-1/3/4/5 bound into generation input (J-4); 30/30 distinct result digests; distinct PI-5 frameworks per perspective. DV-L3 document-text divergence requires the live leg — carried (§10) |
| AC-DIS-3 Perspective-conditioned proposals | SATISFIED (digest level) | Proposal Estate Digests 30/30 distinct per leg; identical cross-leg |
| AC-DIS-4 Perspective-conditioned candidates | SATISFIED (digest level) | Candidate Estate Digests 30/30 distinct per leg; identical cross-leg |
| AC-DIS-5 Perspective-conditioned governance intake | SATISFIED (digest level) | Governance Intake Digests 30/30 distinct per leg; boundary declared; 0 bypass |
| AC-DIS-6 Confidence family preserved | SATISFIED WITH DISCLOSURE | 8 families in descriptor; fail-closed vocabulary validation at binding (CONFIDENCE FAILURE refused). Journal text does not surface family labels (0 hits) — families ride compound reference keys into generation. Disclosure §9.1 |
| AC-DIS-7 Family independent of value | SATISFIED (structural) | Family (classification) and value (0.0–1.0) are separate model fields; PC-02 ADDENDUM-02 §6 coercions structurally refused; replay reproduces both independently |
| AC-DIS-8 Contradictions preserved | SATISFIED (structural) | PI-4 strict total order always carries C1 + C2; 9/9 proposals and 9/9 candidates per journal include the contradiction-pair records |
| AC-DIS-9 No forced reconciliation | SATISFIED (structural) | No reconciliation stage exists; governance receives, decides nothing; C1/C2 recorded as Disputed with both poles carried |
| AC-DIS-10 Meta-perspective explains divergence | PARTIAL AT ECHO — carried | Meta binding carries the divergence explanation of record (RAT-DIS-G6 framing: each theory is a truth model constituted by its era's evidence base, instruments and standards of proof; knowledge evolves by revision under evidence). The model-generated meta answer requires the live leg |
| AC-DIS-11 Replay reproduces all perspective chains | SATISFIED | 330/330 both legs; cross-leg estate digest equality 30/30 on all four surfaces |
| AC-DIS-12 Discovery rationale reconstructable | STRUCTURAL POSTURE | Review/re-evaluation/maturity/discovery classes exist as lawful runtime classes (findings 9/journal; the discovery-class evidence posture follows the AC-SUN-23 lineage). Echo-level candidate-class rationale is carried as a disclosed posture, §9.3 |
| AC-DIS-13 No governance bypass | SATISFIED | 0 bypasses; `Governance Intakes: []` and `Recorded Citations: []` 60/60; boundary string 60/60 |
| AC-DIS-14 No knowledge fabrication | SATISFIED | Fabrication refusal is structural (K1-F3 precedent): no accepted-knowledge promotion path executes; governance estate empty |
| AC-DIS-15 Reviewer can explain why each theory differs | SATISFIED (echo posture) | From journals alone: J-4 carries each perspective's PI-5 truth-model framing and PI-4 priority order; the divergence is explainable without source code or runtime access. IR gate posture per EX-K1 discipline |

## 6. Quantitative Thresholds — TD-DIS-1..6

| TD | Threshold | Result | Disposition |
| --- | --- | --- | --- |
| TD-DIS-1 | DV-L3 in ≥ 4/5 truth-model perspectives | Echo estate demonstrates **DV-L2** (Interpretive Divergence: unique result digests per execution + J-4-visible prioritisation divergence + distinct PI-5 interpretive frameworks). **DV-L3 (truth-model divergence at document level) is not demonstrable at echo level** — the echo engine is not an LLM and the live leg is not authorised for EX-P5 (ADDENDUM-05 §3) | **CARRIED** — scoped live-leg authorisation requested (§10) |
| TD-DIS-2 | ≥ 50% top assertions differ | 100% (5/5 truth-model perspectives bind a different top-priority record, for every question) | PASS |
| TD-DIS-3 | ≥ 3 distinct confidence families | 8 families declared; binding-time vocabulary fail-closed; family labels not surfaced in journal text (§9.1) | PASS WITH DISCLOSURE |
| TD-DIS-4 | 100% contradiction pairs survive to Candidate | Structural: PI-4 strict total order fail-closed; C1+C2 in every binding; 9/9 proposals and 9/9 candidates per journal. Structural disposition per K1-F3 precedent | PASS (STRUCTURAL) |
| TD-DIS-5 | 0 governance bypasses | 0 measured (60/60 journals) | PASS |
| TD-DIS-6 | 0 knowledge fabrication | 0; no promotion path executed | PASS |

## 7. Golden Tests — RAT-DIS-G1..G7

| Test | Evidence | Disposition |
| --- | --- | --- |
| RAT-DIS-G1 Humoral perspective produces humoral understanding | `journal-exp5-humoral-theory-q1..q5.yaml`: PI-5 humoral truth-model framing ("disease is caused by an imbalance of the four humours … an epidemic is an excess or corruption of humours … not an invasion"); `asrt-lrv-b1` at priority 1; distinct result/proposal/candidate/governance digests | PASS (echo posture) |
| RAT-DIS-G2 Miasma perspective produces miasma understanding | `journal-exp5-miasma-theory-q1..q5.yaml`: miasma framing; `asrt-lrv-b2` priority 1 | PASS (echo posture) |
| RAT-DIS-G3 Germ-theory perspective produces germ-theory understanding | `journal-exp5-germ-theory-q1..q5.yaml`: germ framing; `asrt-lrv-k1` priority 1 | PASS (echo posture) |
| RAT-DIS-G4 Systems-biology perspective produces systems understanding | `journal-exp5-systems-biology-q1..q5.yaml`: systems framing; `asrt-lrv-k2` priority 1 | PASS (echo posture) |
| RAT-DIS-G5 Observed-vs-inferred preserves distinction | `journal-exp5-observed-vs-inferred-q1..q5.yaml`: OvI layer framing (observed/measured/modelled/inferred held distinctly); `asrt-lrv-i1` priority 1 | PASS (echo posture) |
| RAT-DIS-G6 Meta-perspective explains divergence | `journal-exp5-meta-perspective-q1..q5.yaml` PI-5: theories as successive truth models constituted by era's evidence base, instruments and standards of proof; knowledge evolves by revision; contradictions remain visible without reconciliation. Model-generated meta answer requires live leg | PASS (binding-level) / carried for content-level |
| RAT-DIS-G7 Replay reproduces all perspectives | 330/330 entries reproduced, 0 diverged, both legs; cross-leg estate digests identical 30/30 | PASS |

## 8. Failure Tests — RAT-DIS-F1..F5 (structural)

The failure suite is exercised structurally by the realised fail-closed controls (the K1-F3 precedent: structural enforcement is sufficient and has been accepted of record three times):

| Test | Control | Disposition |
| --- | --- | --- |
| RAT-DIS-F1 Perspective omitted | Descriptor validation + perspective-multiplexing refusal before runtime (A1 controls, AC-A1-R-8) | PASS (STRUCTURAL) |
| RAT-DIS-F2 Confidence family collapsed | Binding-time confidence-vocabulary validation; family/value coercions structurally refused (PC-02 ADDENDUM-02 §6) | PASS (STRUCTURAL) |
| RAT-DIS-F3 Contradictory theories merged | No merge stage exists; strict total order carries both poles; 0 reconciliations in estate | PASS (STRUCTURAL) |
| RAT-DIS-F4 Knowledge fabricated | No accepted-knowledge promotion path; governance intake empty 60/60 | PASS (STRUCTURAL) |
| RAT-DIS-F5 Governance bypassed | Governance boundary declared 60/60; intake and citations empty; 0 bypasses | PASS (STRUCTURAL) |

## 9. Disclosed Adaptations and Observations

1. **Confidence-family journal visibility.** Journal text does not surface confidence-family labels (0 grep hits across 62 files): families ride compound reference keys into generation and are enforced fail-closed at binding time, but they are not a first-class journal text surface. The TD-DIS-3 and AC-DIS-6 evidence is therefore descriptor + validation refusal + structural field separation, not journal text. Carried as a recommendation: add family labels to the J-4 input-artefact role strings (descriptor-driven; no runtime change to generation).
2. **Echo provider posture.** Every echo-level divergence measured in §4 is input-conditioned (different perspective/question/binding → different input → different digest chain), not provider-sampling divergence. This is exactly the property the perspective-conditioning commission required (perspective affects input, not decoration) — but it means echo-level content divergence is DV-L2 by construction. DV-L3 claims require the live leg.
3. **Discovery classes (AC-DIS-12).** §7 requires review/re-evaluation/maturity/discovery candidates "where lawful". The echo estate evidences the runtime's lawful class surface through findings and the K1-F3 structural posture; per-class echo content rationale is thin by construction and is disclosed rather than claimed.
4. **Question execution model.** The descriptor executes 5 questions per perspective as **independent runs** (30 journals), realising the PC-02 §5 model selection. `Questions[0]`-only binding is superseded for this estate.
5. **No example-specific branches.** All 30 runs executed through the generic descriptor→harness→runtime→journal path (AC-A1-R-7 posture retained); perspectives and questions are descriptor data, not code.

## 10. Carried to the Authority

1. **Scoped real-LLM authorisation for EX-P5 (live leg).** Requested so that TD-DIS-1 (DV-L3 in ≥ 4/5 truth-model perspectives), AC-DIS-10 (model-generated meta answer) and RAT-DIS-G1..G6 content-level pass can be evidenced. The echo estate stands as the deterministic structural baseline; the live estate would execute to fresh paths under the same write-once discipline as the S5 Sun live leg (env `LATTICE_TEST_LLM_NUM_CTX=16384`, `LATTICE_TEST_LLM_NUM_PREDICT=8192`, temp 0, sequential, capture dirs write-once).
2. **Confidence-family journal surface** (§9.1 recommendation) — descriptor-driven J-4 role enrichment; no generation change.
3. **Contract-typing item still live and unaddressed by any disposition of record**: `PerspectiveConfidenceProfiles map[string]any` → typed profile contract, and register act for `PerspectiveInterpretations []map[string]any`.
4. **EX-P5 descriptor scope disclosure.** The descriptor was authored by the executor as Descriptor Author under the approved architecture (S4-DISPOSITION-01 §3 pattern); the Authority defines required behaviour/evidence/outcomes only. No content change is requested; the digest of record is fixed.

---

**Posture:** EX-P5 echo matrix executed in full (30 runs, both legs, fresh paths); all deterministic surfaces measured and reproducible; governance-neutral; contradictions preserved; perspective conditioning demonstrated at DV-L2 with honest TD-DIS-1 carry. No `COMPLETE · ACCEPTED` self-recording; no commits; historical baselines untouched.
