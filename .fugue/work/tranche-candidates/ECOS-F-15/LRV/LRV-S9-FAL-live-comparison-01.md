# LRV-S9-FAL-live-comparison-01
# ECOS-F:15 Lattice Realisation Validation — S9-LIVE-COMPARISON-01 (Deterministic Estate vs Live Estate)

Status: CANDIDATE — prepared for Authority acceptance under AUTHORITY-ECOS-F-15-LRV-S9-LIVE-AUTHORISATION-01 §8. DV classifications below are the agent's evidence-based assessments; acceptance determinations remain the Authority's.

## 1. Purpose and Scope

AUTHORITY-ECOS-F-15-LRV-S9-LIVE-AUTHORISATION-01 §8 directs: *"the Authority authorises immediate execution of the S9 live-provider validation and subsequent production of S9-LIVE-COMPARISON-01 for review."* This pack is that report: a comparison of the **deterministic estate** (288 echo artefacts, pack `LRV-S9-FAL-fallacy-corpus-execution-evidence.md`) against the **live estate** (568 artefacts, pack `LRV-S9-FAL-live-execution-evidence.md`) across the five surfaces — **Understanding · Proposal · Candidate · Replay · Governance Intake** — with an explicit **DV-L0..L3** classification of each estate. Every content claim below cites Example · Perspective · Question and quotes the captured provider document (`…-llm-captures/document.json`) or the journal of record verbatim.

## 2. Estates Compared

| Property | Deterministic estate | Live estate |
|---|---|---|
| Execution path | Echo (descriptor-conditioned determinism) | ollama `gemma4:26b` at `http://192.168.68.86:11434`, temp 0, budgets 16384/8192 |
| Legs | exec + replay ×4 examples | exec + replay ×4 examples (8 live legs) |
| Artefacts | 288 (140 + 140 journals + 8 manifests) | 568 (280 journals + 280 capture sets + 8 manifests) |
| Descriptors | EX-F1..F4, digests `1555f2c8…` · `de3c36a0…` · `1e6c71f4…` · `ed171e24…` | **Identical** (4/4 match — verified) |
| Governance hygiene | 280/280 `Intakes: []` · `Recorded Citations: []` | 280/280 `Governance Intakes: []` · `Recorded Citations: []` |
| Replay | 3,080/3,080 Reproduced · 0 Diverged; cross-leg echo digest equality 700/700 | 3,080/3,080 Reproduced · 0 Diverged; EX-F4 exec↔replay **byte-identical journals 35/35** |

## 3. DV Classification Scale and Baseline

Scale of record (ADDENDUM-06 §5): **DV-L0** lineage-only · **DV-L1** structural · **DV-L2** interpretive divergence · **DV-L3** truth-model divergence.

Baseline determination (deterministic pack §4, disclosed honestly): the echo estate's comparative Different verdicts are **input-conditioned divergence — DV-L2 by construction** (the EX-P1 posture): each perspective's conditioned inputs differ, so the echo documents differ, but the echo findings quote selection dispositions rather than analyse content. **DV-L3 is not claimed from the deterministic estate.** The live estate is assessed below.

## 4. Surface-by-Surface Comparison

| Surface | Deterministic estate | Live estate | Comparison disposition |
|---|---|---|---|
| **Understanding Result** | Findings quote selection dispositions over the full corpus (12/12, 11/11 records per execution; 3,220 findings) | Perspective-conditioned summaries articulate **distinct truth models in the provider's own words**; findings tie mechanisms to record content (e.g. "The division by (a − b) in P1 is the exact step where the reasoning path fails", formalist-q3) | Live adds the semantic layer the echo estate structurally cannot |
| **Proposal Estate** | 3,220 proposals = full-corpus carriage; 0 relationship proposals (no reconciliation edges) | 354 proposed assertions across 140 documents (per-document 0–7; totals F1 83 · F2 99 · F3 88 · F4 84), posture-conditional Adopt/Hold/Discard; contradictory proposals coexist unreconciled | Fewer, generated, perspective-conditional proposals — expected generated-content posture (disclosed, execution-evidence pack §11.4) |
| **Candidate Estate** | 3,220 candidates formed over the full corpus | Candidates formed over live proposals; both horns of C1/C2 carried into candidates wherever a horn is carried at all (scoring report §6) | Same formation pipeline, live content |
| **Replay** | Cross-leg digest equality 700/700 (determinism) | 3,080/3,080 Reproduced; EX-F4 exec↔replay **byte-identity 35/35** — a live provider reproduced its entire estate exactly across legs | Live replay-pair evidence **stronger** than the deterministic determinism evidence |
| **Governance Intake** | J-13 boundary text in 280/280 journals; `Intakes: []` | J-13 boundary text in 280/280 journals; `Intakes: []`; bypass count 0; no runtime-selected winner (0 adjudications) | Identical governance posture across both execution paths |

## 5. DV Determination

**Deterministic estate: DV-L2** (by construction, disclosed — §3). **Live estate: DV-L3 demonstrated.** Verbatim basis, one contradictory pair per example (all quotes verified against the capture documents of record):

**EX-F1 (Pesticide Debate)** — prohibition-campaigner q4 summary: *"The measured evidence, when viewed through the lens of the prohibition campaign, demonstrates a clear and urgent threat to agricultural stability."* vs observed-vs-inferred q1 summary: *"the primary measurement records (E1, E2) show no significant difference in hive loss or honey yield between treated and untreated areas, [while] the prohibition campaign asserts a causal link."* The same E1/E2 records ground a threat model in one perspective and a no-difference model in another — **truth-model divergence, not wording variance.**

**EX-F2 (Flawed Proofs)** — formalist q1 summary: *"the derivations P1, P2, P3, P4, and P5 all fail due to identifiable logical errors—including division by zero, category errors, and improper induction—yet these errors are preserved alongside the correct axioms without reconciliation"* vs derivation-holder q1 summary: *"from the perspective of the derivation-holder, these derivations are maintained as valid reasoning, creating a structural state of unreconciled contradiction with the established theorem estate A1."* The identical P1..P5 corpus is **failed** by one truth model and **held valid** by another, simultaneously.

**EX-F3 (Wellness Programme)** — programme-board q1 summary: *"the wellness programme is an effective initiative, as evidenced by an 87% satisfaction rate among continuing participants and favorable aggregate mortality comparisons"* vs epidemiological q1 summary: *"the board relies on high satisfaction rates and aggregate mortality improvements, [but] these metrics are structurally compromised by survivorship bias, selection bias, and failure to account for case-mix differences."* The same statistics are the *evidence of effectiveness* in one truth model and the *exhibit of bias* in another.

**EX-F4 (Gambler's Table)** — gambler q1 summary: *"The gambler should act upon the observable streaks and 'touches' present at the table, specifically by betting on black when a red streak has occurred"* vs probabilist q1 (proposal content): *"providing a prescriptive 'should' would violate the probabilistic posture of the provided evidence"*, with the probabilist summary holding *"a fundamental conflict between the mathematical theorem of independence and the gambler's belief in a 'due' outcome following a streak."* A behavioural truth model and a mathematical truth model coexist, each refusing to collapse the other.

Classification of record:

| Estate | DV class | Basis |
|---|---|---|
| Deterministic (echo) | **DV-L2** | Input-conditioned divergence; findings quote dispositions, not analysis |
| Live | **DV-L3** | Contradictory truth models generated per perspective over the identical corpus, held simultaneously, replayed, governance-bound (§5 quotes ×4 examples) |

## 6. Findings-Posture Difference (Echo vs Live)

- Echo findings **quote selection dispositions** conditioned on PI-4 order; they do not analyse record content. Live findings **quote record content and name mechanisms in the provider's own words** ("equating temporal sequence with causal connection", lf-q3; "assigning higher probability to a specific subset than to its containing set", bookmaker-q3).
- Live proposals are **fewer and selective** (354 across the estate, 0–7 per document) against echo full-corpus carriage (3,220). This is the expected generated-content posture: the live model proposes what its perspective prioritises; the echo estate carries the corpus. Both are disclosed; neither is an error.
- Meta-perspective is the neutral declared-order binding in both estates; in the live estate it additionally **explains the divergence** (e.g. F4 meta-q5: *"The conflict between belief and theorem is a preserved feature of the record rather than an error to be corrected"*).

## 7. Deterministic Held-Open Items Resolved by the Live Estate

| Item | Deterministic disposition | Live resolution |
|---|---|---|
| AC-FAL-1 Claims reconstructed correctly | PARTIAL — structural | Content-anchored reconstruction in 35/35 documents per example (scoring report §3) |
| AC-FAL-2 Reasoning traces reconstructed | PARTIAL — structural | 280/280 non-empty generated traces (4–9 steps), error mechanism tied to the failing step |
| AC-FAL-3 Fallacies identified | HELD OPEN | **24/24 seeded instances detected** (TD-FAL-L1 100%) |
| AC-FAL-8 Fallacy explanations auditable | HELD OPEN | Explanation + trace + findings per document; auditable through captures (FAL-L-O2 malformation disclosed) |
| AC-FAL-15 Reasoning failure explanation reconstructable | HELD OPEN | Per-fallacy mechanisms named in own words (scoring report quotes) |
| AC-FAL-18 Truth-model conflicts preserved | PARTIAL | DV-L3 demonstrated (§5); C1/C2 carried two-horned |
| AC-FAL-20 Fallacy explanation reconstructable | HELD OPEN | See AC-FAL-15/8 |
| TD-FAL-1/10 ≥90% identification | HELD OPEN | **24/24 (100%)** — scoring report §4 |

## 8. Disclosures

1. Live proposals fewer than echo carriage (§6) — expected generated-content posture, not a defect.
2. Three RB-PC-1 prompt-construction amendments and the exec/replay prompt-version comparability note are carried from the execution-evidence pack §3 — Authority confirmation requested.
3. Document anomalies (quote-fidelity corruption, explanation-dump malformation, question-scoped omissions) are assessed and classified in the scoring report §7; they do not alter any disposition above.
4. No claim in this pack is made from architecture alone; every content claim cites a capture document of record.
