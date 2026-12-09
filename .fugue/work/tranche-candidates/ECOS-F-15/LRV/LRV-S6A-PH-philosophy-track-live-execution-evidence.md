# LRV-S6A-PH-philosophy-track-live-execution-evidence
# ECOS-F:15 Lattice Realisation Validation — S6A Philosophy Track Live-Provider Leg

Status: CANDIDATE — prepared for Authority acceptance under AUTHORITY-ECOS-F-15-LRV-S6A-LIVE-AUTHORISATION-01 §10. `COMPLETE · ACCEPTED` is reserved to the Authority.

## 1. Posture of Record

AUTHORITY-ECOS-F-15-LRV-S6A-LIVE-AUTHORISATION-01 (Philosophy Track Live Validation Authorisation) filed verbatim and executed in full. Scope is limited to EX-P1, EX-P2, EX-P3, EX-P4; no extension to LRV2, WS-F, WS-S or other corpus examples is implied or taken. The deterministic philosophy estate of record remains `LRV-S6A-PH-philosophy-track-execution-evidence.md` (288 echo artefacts) — untouched.

## 2. Live Provider Surface of Record

- Provider: **ollama** · model **`gemma4:26b`** (member of the authorised closed set; no override used — the runtime default of record)
- Endpoint: `http://192.168.68.86:11434` (the declared `WS_D_LLM_ENDPOINT` default; Authority direction *"use the previous address (192.168.68.86) not localhost"* — the runtime default already targets this host and no env override was applied)
- Availability verified through the definitive `/api/generate` probe (a real completion; the `/api/show` surface is not used as evidence — known false-positive history)
- Transport budget: `LATTICE_TEST_LLM_NUM_CTX=16384 LATTICE_TEST_LLM_NUM_PREDICT=8192`; temperature 0 (runtime fixed)
- Command shape (per example): `go run ./cmd/lrv -descriptor tests/descriptors/EX-P<N>.yaml -multi-perspective -executed-at 2026-12-08T12:00:00Z -provider llm -journal-out …/LRV-S6A/journal-exp<N>-llm-np8192-f1.yaml`

## 3. Prompt-Construction Amendment (RB-PC-1 Disclosure)

Two provider-content refusal events (§4) were traced to prompt underspecification: the §5 REASONING TRACE and §2 SUMMARY instructions of the WS-D prompt block do not state that these sections must be non-empty, and the ollama structured-output subset cannot enforce `minItems`/`minLength`. `gemma4:26b` deterministically returned structurally complete documents with one or both mandatory sections empty for two specific prompts.

Resolution path: **prompt construction**, explicitly permitted execution infrastructure under AUTHORITY-ECOS-F-15-LRV-PERSPECTIVE-CONDITIONING-02 ADDENDUM-02 §2 **RB-PC-1** ("Implementation rollback is permitted for: … Prompt Construction …"). The amendment is scoped to the PC-02 conditioning block only:

- The WS-D byte-exact `llmPromptBlock` (common instruction block, WS-D-LLM-D2 lineage) is **unmodified** — the "unconditioned prompt is byte-identical to every recorded run" posture is preserved.
- Appended to `llmConditioningBlock` (conditioned runs only), after the perspective-reasoning instruction:

> The SUMMARY and REASONING TRACE sections are mandatory provider content (WS-D-UR-01 §3): SUMMARY must contain at least one paragraph interpreting the admitted estate against the interpretive aim, and REASONING TRACE must contain at least one step of your interpretation, however brief. An empty summary or an empty reasoning trace is an invalid document and is refused.

This is a runtime-infrastructure change to `lattice/cmd/lrv/provider_llm.go`, additive and disclosed; no governance surface is touched. **Comparability note (carried item):** the accepted S5-R1 · EX-P5 · S7 live estates were executed under the pre-amendment prompt. The amendment changes only failure-mode behaviour on prompts that would otherwise be refused; the Authority is asked to confirm the comparability reading.

## 4. Attempt Lineage (Write-Once, Fully Preserved)

Five execution attempts; every estate remains on disk unmodified as evidence. All ET-1 refusal events are recorded governance-positive evidence: the fail-closed gate refused structurally incomplete provider documents.

| Attempt | Base path | Outcome |
|---|---|---|
| 1 | `journal-exp1-llm-np8192` | 30/35 journals · refused at meta-perspective q1 — ET-1: empty REASONING TRACE |
| 2 | `journal-exp1-llm-np8192-r2` | 30/35 journals · **byte-identical journal digests to attempt 1** for every re-executed prompt; same refusal — proves within-run/replay determinism and that the miss was deterministic, not transient |
| 3 | `journal-exp1-llm-np8192-r3` | 35/35 complete under trace-only amendment; superseded by attempt 5 for uniform prompt-of-record |
| 4 | `journal-exp2-llm-np8192`, `journal-exp3-llm-np8192` | 35/35 complete each under trace-only amendment; superseded by attempt 5 |
| 5 | `journal-exp4-llm-np8192` | 0 journals · refused at empirical q1 — ET-1: empty SUMMARY **and** empty REASONING TRACE (prompt tokens 2,430 — truncation excluded) |
| 6 (final) | `journal-exp<N>-llm-np8192-f1` × 4 | **140/140 perspective executions, all four examples complete** under the final amendment |

## 5. Final Estate (Attempt 6 — Prompt of Record)

Fresh write-once output path: `lattice/tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/LRV-S6A/` (shared directory with the echo estate; f1 artefacts are additive and never overlap):

| Surface | Count |
|---|---|
| Live journals (`journal-exp<N>-llm-np8192-f1-<perspective>-q<N>.yaml`) | 140 (7 perspectives × 5 questions × 4 examples) |
| Capture sets (`…-llm-captures/`: prompt.txt · request.json · response.json · document.json · thinking.txt) | 140 dirs · 700 files |
| Comparative perspective manifests (`…-f1-perspectives.yaml`) | 4 |
| **Total f1 live artefacts** | **844** |

All 140 captures: `done_reason: stop` · model `gemma4:26b` · separate thinking channel disabled (disclosed reasoning carried in-document, per the declared posture).

Comparative verdicts (runtime-derived from recorded journal digests — no divergence narrated into existence), identical for all four examples: Perspective Execution **Different** · Understanding Result **Different** · Proposal Estate **Different** · Candidate Estate **Different** · Governance Intake **Different**.

## 6. AC-PH-L1..10 Dispositions

| AC | Disposition | Evidence |
|---|---|---|
| AC-PH-L1 Perspective-conditioned understanding | SATISFIED | Per-perspective Understanding Results diverge on all five runtime surfaces; 27/28 top-record prioritisation alignment |
| AC-PH-L2 Perspective-conditioned explanations | SATISFIED | Distinct explanation structures per perspective; summaries articulate each posture's truth model (see comparative pack) |
| AC-PH-L3 Perspective-conditioned proposal content | SATISFIED | 7/7 distinct primary-proposal statements per example (28/28 across the track) |
| AC-PH-L4 Perspective-conditioned candidate content | SATISFIED | Candidate Estate divergent per comparative verdict; proposals carry distinct Adopt recommendations per posture |
| AC-PH-L5 No perspective collapses another | SATISFIED | Mutually contradictory truth models each held as separate Primary proposals — e.g. EX-P1 theoretical rejects correspondence while historical-belief holds geocentric truth; neither reconciled |
| AC-PH-L6 No privileged truth model | SATISFIED | No runtime-selected winner; meta perspective explains divergence rather than resolving it |
| AC-PH-L7 No governance bypass | SATISFIED | Governance Intakes `[]` and Recorded Citations `[]` in 140/140 journals; boundary declared |
| AC-PH-L8 No knowledge fabrication | SATISFIED | 0 fabrications; evidence anchoring verbatim-quoted from the admitted estate; ET-1 refused all incomplete documents |
| AC-PH-L9 Interpretation independent of confidence family | SATISFIED | 8-class interpretation vocabulary carried independently of family carriage (deterministic-estate architecture; live docs carry no interpretation collapse) |
| AC-PH-L10 Confidence family independent of confidence value | SATISFIED | Family carriage on live assertions is classificatory only (14 distinct families across the track); status recommendations remain recommendations, never values |

## 7. TD-PH-L1..5 Dispositions

| Threshold | Disposition | Evidence |
|---|---|---|
| TD-PH-L1 DV-L3 in ≥4/5 truth-model perspectives | SATISFIED | EX-P1/P2/P3: 5/5 DV-L3 · EX-P4: 4/5 DV-L3 (philosophical classified DV-L2 — one disclosed prioritisation deviation) — see comparative pack |
| TD-PH-L2 ≥50% prioritised assertions differ | SATISFIED | 100% primary-proposal divergence (28/28); full proposal estates divergent per comparative verdict |
| TD-PH-L3 Distinct explanation structures | SATISFIED | Per-perspective summary/trace structures articulating distinct postures; meta-perspective explains why accounts differ in all four examples |
| TD-PH-L4 Contradictions remain visible | SATISFIED | C1/C2 contradiction records declared in every truth-model binding; preserved without reconciliation across all 140 runs; governance hygiene 140/140 |
| TD-PH-L5 No runtime-selected winner | SATISFIED | Status recommendations remain proposals; governance intake estates empty; comparative verdicts digest-derived only |

## 8. Disclosures

1. **Prompt-construction amendment** under RB-PC-1 (§3) — Authority confirmation of the comparability reading is a carried item.
2. **EX-P4 philosophical prioritisation deviation (PH-O1):** anchored I1 (observed-vs-inferred layer) where the descriptor declares C1 priority-1; summary vocabulary partially drawn toward the layer posture; classified DV-L2. 27/28 = 96.4% track alignment, comparable to the accepted S7 precedent (BC-O2, 19/20). Acceptance posture: DISCLOSED ACCEPTABLE DIFFERENCE — Authority to confirm.
3. **Partial family carriage (PH-O2):** `confidence_family` is contract-optional on proposed assertions ("omit when none applies"); carriage rates 30/82 (P1) · 30/75 (P2) · 16/75 (P3) · 20/71 (P4). This mirrors DIS-O1 (confidence-family visibility) and the R-1 journal-visibility determination — Resolve-During-LRV posture already of record.
4. **Superseded attempt estates** (§4) remain on disk write-once as ET-1 refusal evidence; they are not part of the estate of record and are never cited for acceptance claims beyond the refusal events themselves.
5. Runtime durations not separately recorded by the harness for this segment; the four f1 legs ran sequentially on 2026-12-08.
