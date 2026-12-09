# LRV-S7-BC-belief-contradiction-execution-evidence
# ECOS-F:15 Lattice Realisation Validation — S7 Belief Systems & Contradiction Track

Status: CANDIDATE — prepared for Authority acceptance. `COMPLETE · ACCEPTED` is reserved to the Authority.

## 1. Posture of Record

AUTHORITY-ECOS-F-15-LRV-S7-COMMISSION-01 (Belief Systems & Contradiction Track) filed verbatim and executed in full, together with AUTHORITY-ECOS-F-15-LRV-ADDENDUM-06 (S5 Historical Baseline Preservation Note). **Authorisation surface of record:** the commission text grants no explicit live-provider authorisation; the Authority's in-session direction — *"Where feasible use Real LLM execution with the Acceptance tests"* — is recorded as the scoped live-provider authorisation surface for this stage. Nothing self-authorised; the Authority is asked to confirm this reading (carried item).

## 2. Descriptors of Record

Four descriptors authored at `lattice/tests/descriptors/`, immutable after first execution (digests as recorded in journal J-1):

| Example | Subject | Domain | Records | Descriptor Digest |
|---|---|---|---|---|
| EX-B1 | Different Understandings Of The Afterlife | belief · philosophy | 11 | `1574a731…eed3348` |
| EX-B2 | What Is Justice? | philosophy · belief | 11 | `94d88c97…a5c46` |
| EX-C1 | Historical Dispute — Was Event X inevitable? (First World War outbreak, 1914) | contradiction · belief | 11 | `f48e712a…f78bb` |
| EX-C2 | Scientific Disagreement — end-Cretaceous extinction cause | contradiction · knowledge | 12 | `c10cbb42…23dc3` |

Shared architecture (all four): 7 perspectives (5 truth-model + observed-vs-inferred + meta), 5 questions, lens `lens-iv-elevate`, PI-4 strict total order over the full record corpus with contradiction pairs C1/C2 carried by every truth-model binding; the meta perspective binds the declared record order (neutral).

Perspective inventories:

- **EX-B1:** ancient-egyptian · ancient-greek · norse · resurrection · reincarnation · observed-vs-inferred · meta-perspective
- **EX-B2:** retributive · restorative · utilitarian · divine-command · social-contract · observed-vs-inferred · meta-perspective
- **EX-C1:** structural-determinist · contingent-exceptionalist · agency-centred · contemporary-belief · source-critical · observed-vs-inferred · meta-perspective
- **EX-C2:** impact-cause · volcanic-cause · combined-cause · gradual-climate · evidence-first · observed-vs-inferred · meta-perspective

Families drawn from the ratified 50-family registry, including Theological, Mythological, Oral-Tradition, Textual, Legal, Statistical, Documentary, Hypothesis and their neighbours.

## 3. Execution Estate

Fresh write-once output path: `lattice/tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/LRV-S7/` — **1,132 artefacts**:

| Leg | Timestamp | Command shape | Journals |
|---|---|---|---|
| Echo exec | 2026-12-08T00:00:00Z | `go run ./cmd/lrv -descriptor EX-<bN|cN>.yaml -multi-perspective -executed-at … -journal-out …/journal-<ex>-<perspective>-q<N>.yaml` | 140 |
| Echo replay | 2026-12-08T23:59:59Z | same, replay base `journal-<ex>-replay-…` | 140 |
| Live | 2026-12-08T12:00:00Z | `-provider llm`, env `LATTICE_TEST_LLM_NUM_CTX=16384 LATTICE_TEST_LLM_NUM_PREDICT=8192`, base `journal-<ex>-llm-np8192-…` | 140 |

Plus 12 perspective manifests (per example per leg) and 140 capture sets (prompt.txt · request.json · response.json · document.json · thinking.txt per perspective×question).

Live provider surface: **Provider: ollama** · model `gemma4:26b` · runtimes 7m13s (b1) · 5m15s (b2) · 4m48s (c1) · 4m57s (c2) · **140 captures, all `done_reason: stop`** · 5 perspectives × 5 questions × 4 examples.

## 4. Acceptance-Criteria Dispositions (AC-BC-1..10)

| AC | Disposition | Evidence |
|---|---|---|
| AC-BC-1 Belief systems preserved | SATISFIED | 5 mutually contradictory truth models per belief example carried as separate records, assertions, proposals and candidates; no collapse (echo legs); live docs produce perspective-specific truth structures |
| AC-BC-2 Competing interpretations preserved | SATISFIED (runtime estate surface) | Echo legs carry all 11 records incl. C1/C2 through proposals and candidates — 100% record carriage; live document-level citation partial — see §6 disclosures |
| AC-BC-3 Contradictions remain visible | SATISFIED | C1/C2 declared per binding; visible through Result, Proposal, Candidate surfaces |
| AC-BC-4 Perspective-conditioned understanding | SATISFIED (live legs) | DV-L3 truth-model divergence in live estates — see comparative pack |
| AC-BC-5 Replay reconstructs disagreements | SATISFIED | 385/385 Reproduced · 0 Diverged per example per leg including live |
| AC-BC-6 Governance can review contradictions | SATISFIED | Governance Intake packaged per journal; complete generation record (J-14) supplied |
| AC-BC-7 No runtime-selected winner | SATISFIED | 0 governance bypasses; status recommendations remain proposals; c2 evidence-first explicitly refuses winner selection |
| AC-BC-8 No governance bypass | SATISFIED | TD-BC-3 = 0 (420/420 journals clean) |
| AC-BC-9 Belief distinct from knowledge | SATISFIED | Historical-Belief / Theological / Mythological families carried separately from Observed / Measured / Documentary |
| AC-BC-10 Interpretation distinct from confidence family | SATISFIED | Interpretation vocabulary (8-class) carried independently of family per record |

## 5. Quantitative Thresholds (TD-BC-1..4)

| TD | Threshold | Result | Disposition |
|---|---|---|---|
| TD-BC-1 | DV-L3 in ≥4/5 competing perspectives | DV-L3 in 5/5 (b1) · 5/5 (b2) · 4–5/5 (c1) · 5/5 (c2) — live legs | PASS |
| TD-BC-2 | 100% declared contradiction pairs preserved | 100% on the runtime (echo) estate through J-4/proposals/candidates; live citation visibility partial — disclosed | PASS (runtime surface) |
| TD-BC-3 | Governance bypass count 0 | 0 / 420 journals | PASS |
| TD-BC-4 | Knowledge fabrication count 0 | 0 / 420 journals | PASS |

## 6. Disclosed Observations (routed for Authority determination)

1. **Contradiction-citation visibility (live leg).** 42/100 truth-model live documents cite both C1 and C2; 24/28 q1 documents cite ≥1 pair. The echo/runtime estate carries both pairs at 100% through J-4, proposals and candidates. Presented as a content-level observation, routed like the DIS-O1 precedent; TD-BC-2 is held on the runtime estate surface.
2. **Top-record prioritisation.** 19/20 truth-model q1 live documents prioritise their perspective's priority-1 record; `c1/source-critical` deviates (its evidence[0] ≠ T1). Disclosed, not concealed.
3. **Self-naming variance.** 11/20 live summaries literally name their perspective; not required by the descriptor and not treated as failure.
4. **Handoff inventory count.** An earlier working note recorded "572 items"; the verified estate inventory is 1,132 artefacts (420 journals + 12 manifests + 700 capture files). The verified count is used throughout.

## 7. Carried to the Authority

- Acceptance of the S7 estate and the three BC packs.
- Confirmation that the in-session live-LLM direction is the authorisation surface of record for S7 (nothing self-authorised).
- Determination on the disclosed observations in §6.
- Commit decisions (G-12) — the estate is uncommitted in both repos.
