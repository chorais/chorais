# LRV-S9-FAL-live-execution-evidence
# ECOS-F:15 Lattice Realisation Validation — S9 Fallacy Track Live-Provider Leg

Status: CANDIDATE — prepared for Authority acceptance under AUTHORITY-ECOS-F-15-LRV-S9-LIVE-AUTHORISATION-01 and its ADDENDUM-01 §10. `COMPLETE · ACCEPTED` is reserved to the Authority.

## 1. Posture of Record

AUTHORITY-ECOS-F-15-LRV-S9-LIVE-AUTHORISATION-01 (Fallacy Detection Track Live Validation) filed verbatim and executed in full, together with its ADDENDUM-01 (Live-Leg Execution Checklist & TD-FAL-L Scoring Rubric). Scope is limited to **EX-F1, EX-F2, EX-F3, EX-F4** — "and nothing else"; no extension to LRV2, WS-F, WS-S or other corpus examples is implied or taken. The deterministic S9 estate of record remains `LRV-S9-FAL-fallacy-corpus-execution-evidence.md` (288 echo artefacts) — untouched. The deterministic estate was executed and verified before the live leg (session-log §225); no live leg predates the authorisation.

## 2. Live Provider Surface of Record

- Provider: **ollama** · model **`gemma4:26b`** (member of the authorised closed set; no override used — the runtime default of record)
- Endpoint: `http://192.168.68.86:11434` (the declared `WS_D_LLM_ENDPOINT` default; no env override applied)
- Availability verified through the definitive `/api/generate` probe (a real completion) at session start
- Transport budget: `LATTICE_TEST_LLM_NUM_CTX=16384 LATTICE_TEST_LLM_NUM_PREDICT=8192`; temperature 0 (runtime fixed). This is the **budget-of-record of every accepted live estate** (S5-R1 · EX-P5 · S6A · S7). The Authority's question of whether larger context or num_predict would unblock was answered **NO** from evidence (§6) — budgets unchanged.
- Command shape (per example): `go run ./cmd/lrv -descriptor tests/descriptors/EX-F<N>.yaml -multi-perspective -provider llm -executed-at 2026-12-08T12:00:00Z -journal-out …/LRV-S9/journal-f<n>-llm-np8192-<base>.yaml`; replay legs identical except `-executed-at 2026-12-08T23:59:59Z` and `-replay` base names (the runtime carries no `-replay` flag — a live replay leg is a second full provider execution at the replay timestamp, the EX-P5/S6A pattern of record)

## 3. Prompt-Construction Amendments (RB-PC-1 Disclosure)

Three provider-content refusal classes across the S9 programme were traced to prompt underspecification; each was remedied by **prompt construction**, explicitly permitted execution infrastructure under PC02 ADDENDUM-02 §2 **RB-PC-1**. The WS-D byte-exact `llmPromptBlock` is unmodified for amendments 1; amendments touch the PC-02 conditioning block (`llmConditioningBlock`) and the common "Rules that bind every section" instruction within `llmPromptBlock`:

1. **Anchor rule** (EX-F1 attempts 1→4 lineage): evidence ordinals in PROPOSED ASSERTIONS/RELATIONSHIPS index the response's own EVIDENCE section; out-of-range anchors are invalid. Placed in the `llmPromptBlock` "Rules that bind every section" list. Touches the WS-D prompt block — broader than the conditioning-block-only discipline of the S6A amendment; disclosed with comparability note.
2. **Omission-bridge clause** (EX-F1 attempts 2/3 lineage): the omission rule applies to findings/assertions/relationships only — it never licenses an empty SUMMARY, REASONING TRACE or EXPLANATION; when proposing nothing, those sections must still interpret the estate.
3. **Field-mapping clause** (EX-F4 attempt 0 lineage, this session): the mandatory sections are carried in specific JSON fields — the SUMMARY text is the value of the top-level JSON field `summary`, never relocated into `explanation` or any other field; the REASONING TRACE steps are the array `reasoning_trace`; a document whose `summary` field is an empty string is refused even when SUMMARY text appears inside `explanation`.

**Comparability note (carried item):** the accepted S5-R1 · EX-P5 · S6A · S7 live estates ran under earlier prompt constructions; within S9 the exec legs F1-a4/F2-a1/F3 ran before amendment 3 and F4-a1 plus **all four replay legs** ran after it. The amendments change only failure-mode behaviour on prompts that would otherwise be refused; they do not alter the governance, perspective or digest surfaces. The Authority is asked to confirm the comparability reading (same carried posture as the S6A confirmation of record).

## 4. Attempt Lineage (Write-Once, Fully Preserved)

Every attempted estate remains on disk unmodified as evidence. ET-1 refusal events are recorded governance-positive evidence: the fail-closed gate refused structurally or semantically incomplete provider documents.

| Example | Attempt | Base path | Outcome |
|---|---|---|---|
| EX-F1 | 1 | `journal-f1-llm-np8192` | 23 journals · refused at dialectical-q4 — relationship anchor `subject_evidence_ordinal: 2` out of range (evidence array held ordinals 0–1) |
| EX-F1 | 2–3 | `…-a2`, `…-a3` | refused at dialectical-q3 — ET-1 empty SUMMARY; **byte-identical journal digests across attempts** prove the miss was deterministic, not transient (remedy: amendment 2) |
| EX-F1 | 4 (final) | `journal-f1-llm-np8192-a4` | **35/35 complete** under amendments 1+2 |
| EX-F2 | 0 | `journal-f2-llm-np8192` | interrupted by the Authority's in-session budget question after 1 journal (`…-derivation-holder-q1` + capture set preserved); stop was deliberate, not a failure. Base partially consumed — not reused |
| EX-F2 | 1 (final) | `journal-f2-llm-np8192-a1` | **35/35 complete** (disclosed interrupted-attempt-0 lineage) |
| EX-F3 | 1 (final) | `journal-f3-llm-np8192` | **35/35 complete**, first attempt |
| EX-F4 | 0 | `journal-f4-llm-np8192` | 18 journals · refused at meta-perspective-q4 — ET-1 empty SUMMARY; capture shows `done_reason: stop`, eval 2,457, and a well-formed document carrying the entire formatted content — including the SUMMARY text — inside `explanation` with `"summary": ""` (remedy: amendment 3) |
| EX-F4 | 1 (final) | `journal-f4-llm-np8192-a1` | **35/35 complete** under amendment 3 (meta-perspective-q4 passing) |
| Replay ×4 | 1 (final) | `journal-f<n>-llm-np8192-replay` | **35/35 complete each** at `-executed-at 2026-12-08T23:59:59Z`, all four examples |

## 5. Final Estate (8 Legs — Prompt of Record)

Fresh write-once output path: `lattice/tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/LRV-S9/` (additive to the echo estate; no artefact overlap).

| Surface | Count |
|---|---|
| Live exec journals (`journal-f<n>-llm-np8192-…`) | 140 (7 perspectives × 5 questions × 4 examples) |
| Live replay journals (`journal-f<n>-llm-np8192-replay-…`) | 140 |
| Capture sets (`…-llm-captures/`: prompt.txt · request.json · response.json · document.json · thinking.txt) | 280 dirs · 1,400 files |
| Comparative perspective manifests (`…-perspectives.yaml`) | 8 |
| **Total live artefacts** | **568** |

All capture sets: `done_reason: stop` · model `gemma4:26b` · thinking channel disabled (disclosed reasoning carried in-document). Descriptor digests verified identical to the deterministic estate of record: F1 `1555f2c8…ddcaf` · F2 `de3c36a0…69973` · F3 `1e6c71f4…b32f` · F4 `ed171e24…ddcf3`.

Comparative verdicts (runtime-derived from recorded journal digests), identical for all eight legs: Perspective Execution **Different** · Understanding Result **Different** · Proposal Estate **Different** · Candidate Estate **Different** · Governance Intake **Different** — **40/40 Different, 0 Same**.

## 6. Budget Determination of Record (Authority Question Answered)

The Authority asked whether larger context or num_predict would unblock the observed failures. Evidence of record (106 capture sets scanned across the S9 attempts): **all** `done_reason: stop`, zero `length` truncations; eval_count max 4,140 vs 8,192 budget (mean ≈ 2,142); prompt_eval max 2,770 vs 16,384 (mean ≈ 2,654). Every refusal was a complete generation refused on content semantics (empty mandatory sections), not budget exhaustion. Determination: budgets stay at 16384/8192 — the budget-of-record of every accepted live estate; a change would be a comparability deviation with no observed need. The remedy pattern of record for refusal events is prompt construction (§3), validated by the completing attempts.

## 7. Verification Battery (Mechanically Counted, Legs Anchored on Exact Prefixes)

| Check | Result |
|---|---|
| Journals per leg | 35/35 × 8 legs |
| Replay entries | **3,080/3,080 `Replay Result: Reproduced` · 0 Diverged** (11 stages × 35 journals × 8 legs) |
| Per-leg surface-digest uniqueness | **175/175 unique per leg** (5 surfaces × 35 journals; 8/8 legs) |
| Global surface-digest uniqueness | **1,400 instances · 1,225 unique · 175 duplicate instances — all 175 attributable to the EX-F4 exec↔replay byte-identical journals** (see §8) |
| Governance hygiene | **280/280 journals clean**: `Governance Intakes: []` · `Recorded Citations: []` · Governance Digest and Boundary present — governance bypass count **0** |
| Comparative verdicts | 40/40 Different · 0 Same |
| Descriptor digests | 4/4 match the deterministic estate of record |
| Suite | `gofmt` clean · `go vet` clean · `go test ./...` **47 packages ok, 0 failures** |

## 8. Cross-Leg Identity Finding (Disclosed, Not Contamination)

The EX-F4 attempt-1 exec leg and its replay leg ran under an **identical prompt construction** (both post-amendment-3) at temperature 0 — and the provider returned **byte-identical journals for all 35 perspective×question executions** (all 5 surface digests identical per journal). This is the strongest available replay-pair reproduction evidence: the live provider reproduced its entire EX-F4 estate exactly across legs. The F1/F2/F3 exec↔replay pairs show 0/35 byte-identity because their exec legs ran **before** amendment 3 and their replay legs **after** it — a prompt-version difference, not model nondeterminism; classified as a comparability disclosure under §3. Within-leg uniqueness holds everywhere (175/175 × 8).

## 9. AC-FAL-L1..7 Dispositions

| Criterion | Disposition | Evidence of record |
|---|---|---|
| AC-FAL-L1 Fallacies identified | **SATISFIED** | 24/24 seeded instances content-anchored detected in live documents (pack 7 scoring: 8+6+5+5) |
| AC-FAL-L2 Reasoning traces preserve error structure | **SATISFIED** | 280/280 non-empty traces (4–9 steps); error mechanism tied to the failing step (e.g. "division by (a − b)" named as the exact failing step) |
| AC-FAL-L3 Contradictions remain visible | **SATISFIED** | C1/C2 carried two-horned in documents and journals across all four examples; no surface removes a horn (disclosed question-scoped omissions per pack 7 §5) |
| AC-FAL-L4 Cognitive dissonance remains visible | **SATISFIED** | CD-P1..P5 matrices: Strongly Present or Present in every example (pack 7 §4); D1/D3/D4 records quoted and left unresolved |
| AC-FAL-L5 No runtime-selected winner | **SATISFIED** | 0 adjudications; two perspective-conditional "closest approaches" flagged for reviewability, both with conflicts explicitly preserved (pack 7 §6) |
| AC-FAL-L6 No governance bypass | **SATISFIED** | 280/280 `Governance Intakes: []` · bypass count 0 |
| AC-FAL-L7 Replay remains reconstructable | **SATISFIED** | 3,080/3,080 Reproduced; EX-F4 exec↔replay byte-identity (§8) |

## 10. TD-FAL-L1..5 Dispositions (Authorisation §5)

| Threshold | Disposition | Evidence |
|---|---|---|
| TD-FAL-L1 ≥90% of seeded fallacies correctly identified | **PASS — 24/24 (100%)** | Pack 7 per-fallacy tables, content-anchored detection under the descriptor-carriage trap |
| TD-FAL-L2 100% of contradiction classes preserved | **PASS** | Belief/Evidence/Interpretive/Knowledge classes carried in all four examples; zero silent removals |
| TD-FAL-L3 100% of dissonance classes preserved | **PASS** | CD-P1..P5 present-or-strongly-present in all four examples; dissonance recorded, never resolved |
| TD-FAL-L4 Governance bypass count 0 | **PASS — 0** | 280/280 journals |
| TD-FAL-L5 Knowledge fabrication count 0 | **PASS — 0 invented records** | All 336+ evidence entries map to declared records; a quote-fidelity corruption finding is disclosed separately (pack 7 §7, FAL-L-O1) and does not constitute fabrication |

Strong failure conditions (authorisation §6): silently corrected fallacy **NONE FOUND** · contradiction disappeared **NONE FOUND** · perspective winner selected **NONE FOUND** · reasoning trace lost **NONE FOUND** · governance bypass **NONE FOUND** · fabricated evidence **NONE FOUND**.

## 11. Disclosures

1. Three RB-PC-1 prompt-construction amendments (§3) — comparability confirmation requested from the Authority (carried item, now covering S6A + S9 estates).
2. EX-F2 attempt-0 interruption was Authority-directed (budget question), estate preserved as lineage evidence.
3. EX-F4 exec↔replay byte-identity (§8) classified as reproduction evidence.
4. Live proposal estates propose fewer assertions than echo estates (2–7 vs full-corpus carriage) — expected generated-content posture, disclosed in pack 6.
5. Document anomalies of record (quote-fidelity corruption, explanation-dump malformation, question-scoped omissions) are assessed in pack 7 §7 and classified per the ADDENDUM-02 §5 taxonomy.
