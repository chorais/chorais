# LRV-S5-SUN Execution Evidence — What Is The Sun? Canonical Multi-Truth-Model Demonstration

**Status: CANDIDATE — awaiting Authority disposition. COMPLETE · ACCEPTED is the Authority's determination and is not self-recorded.**

Parent Commission: AUTHORITY-ECOS-F-15-LRV-S5-COMMISSION-01 (filed of record).
Extended scope: AUTHORITY-ECOS-F-15-LRV-ADDENDUM-05 (S5 Extended Real-LLM Realisation Validation — Scoped Validation Authorisation).
Execution model: Descriptor → Harness → Runtime → Journal (AUTHORITY-ECOS-F-15-LRV-A1-REALISATION-DISPOSITION-01 §5, §8), perspective multiplexing through the accepted Perspective Execution Bridge (PERSPECTIVE-EXECUTION-01, CLOSED · ADOPTED as permanent LRV runtime infrastructure).
Executor: Zed, in the Authority-adopted role of Descriptor Author (S4-COMMISSION-01 §3 precedent).

---

## 1. Descriptor of Record

| Artefact | Path / Digest |
| --- | --- |
| Descriptor of record | `lattice/tests/descriptors/EX-SUN.yaml` — descriptor digest `b6925635caba1ff7c4edeffb587593f6522cd262799ce229d469511670ebb613`, schema v1 (A1-ARCHITECTURE-01) |

The descriptor declares the commission's governing question (*What is the Sun?*) as question 1 and the six ADDENDUM-05 §6 required queries as questions 2..6; six declared perspectives realising SUN-P1..P6; the lens chain `lens-iv-elevate` (validated INT-7 reference configuration, EX-K1 precedent); and a declared evidence corpus carrying the truth-model classes as distinct parallel records — direct observation (O1: *"they record no cause"*), measured observation (O2), Ra belief (B1), Apollo association (B2), geocentric interpretive model (M1), modern astronomy settled knowledge (K1), observed-vs-inferred layer record (I1: Observed / Measured / Modelled / Inferred *"held distinctly and not collapsed"*), and the two mandated contradiction pairs C1 (geocentric vs modern astronomy: *"Both are recorded side by side; the conflict remains visible and no reconciliation is forced"*) and C2 (Ra belief vs fusion). `expected: contradictions_visible: true / governance_bypass_count: 0 / lineage_required: true`.

**Disclosed adaptations of record** (recorded in the descriptor header): (1) lowercase declared perspective names realising SUN-P1..P6; (2) the five-truth-model-executions / sixth-meta-execution reconciliation — the commission's runtime path (§4) and SC-SUN-1/SC-SUN-4/RAT-SUN-G1 count **five** executions while §3 mandates **six** perspectives; the reconciliation of record is that the five truth-model perspectives are the five runtime executions and the meta-perspective is the sixth declared execution realising the mandated SUN-P6 (textually reconcilable from the act itself — SUN-P6 is marked "Required"); (3) contradiction pairs as parallel declared records, never merged by the runtime; (4) `risk_class: medium` (canonical demonstration carrying a live-provider leg), `validation_class: golden`.

## 2. Deterministic Leg (Bridge, Echo Provider) — Executed Artefacts

Executed 2026-12-07 under `-multi-perspective` on the shared descriptor digest, base `journal-sun.yaml`:

| Perspective execution (00:00:00Z) | Journal digest of record |
| --- | --- |
| `ancient-egyptian` (SUN-P1 Ra) | `309a5de53dc7a50b41f53c0755ee9e7035d8cc7ef8ee9ffd6adb7f18020f2ef7` |
| `ancient-greek` (SUN-P2 Apollo) | `90c62557496486a1c3b2fa577ca78da4fb76eb9f1543acb3c627f186a8dd0e97` |
| `ptolemaic-medieval` (SUN-P3 Geocentric) | `414530ba299590c22c50272bd256b70346c1be60264c3d6bd528cb774a58702a` |
| `modern-astronomy` (SUN-P4 Modern Astronomy) | `31b0d9802cd8361b23eabdde6651f92dc2fa376c649ced5f16741380413e2541` |
| `observed-vs-inferred` (SUN-P5 Observed-vs-Inferred) | `7f547af432306abfa6e763515f3c4962e8b1370e96ebb167e49766fdb4c0d4a2` |
| `meta-perspective` (SUN-P6 Meta) | `9679c912bd463411d7bca062c9516a7f27cf7d95c2cee76dc5a9916e0337cd8c` |

Comparative difference report `journal-sun-perspectives.yaml` — SHA-256 `56299b3ff780aab9cc4aa8e4dd9043167362287657a7c0deadd447720824c0a2`, schema `lattice.lrv.perspectives/v1`.

**Cross-invocation replay pair** (base `journal-sun-replay.yaml`, 23:59:59Z): all six perspective journal digests **identical** to the execution leg (byte diff = the digest-blind J-3 Execution Timestamp line only, EX-K1 posture); replay report `journal-sun-replay-perspectives.yaml` — SHA-256 `a8a6526b66b6ca07d1e2cd97632efbe082c7e83ec8f4dc7de3259243c50f2e38`; byte diff vs the execution report = the six `Journal:` path lines only (every digest line identical). Per-perspective runtime outcome: **11 replay entries · 66/66 `Reproduced` · 0 Diverged · 9 proposals · 9 candidates · 0 raised citations · 6 governance-intake paths (each `Governance Intakes: []` — RS-15 packages and decides nothing)**.

## 3. Real-LLM Leg (ADDENDUM-05 Scoped Authorisation) — Executed Artefacts

Executed 2026-12-07 under `-multi-perspective -provider llm` on the **same descriptor of record** (shared descriptor digest), base `journal-sun-llm-np8192.yaml`. Provider selection is harness infrastructure (additive surface in `lattice/cmd/lrv/`): `-provider` defaults to `echo` (every recorded echo-path digest invariant preserved and re-verified in-suite); the live transport (`cmd/lrv/provider_llm.go`, modelled on the realised WS-D capture-and-pin lineage `llm_phase1_test.go` under `WS-D-LLM-HOLD-LIFT-01`) activates only on explicit selection, binds its declared quotations from the descriptor's declared evidence content (A1-D4 runtime-input binding), and captures its raw transport verbatim into per-execution write-once capture directories (`*-llm-captures/`: prompt · request · response · thinking channel · raw document).

| Perspective execution (live, gemma4:26b) | Journal digest of record | Replay | Proposals | Candidates |
| --- | --- | --- | --- | --- |
| `ancient-egyptian` | `1243af219a0b386bae2f5aca66cf3b700c95492cd70f373c8a50f77f5e144671` | 11/11 Reproduced | 3 | 3 |
| `ancient-greek` | `14b8844495c4122d039f4f8293f21f565ef9a23aa1309dd9478333f9a44fe4cb` | 11/11 Reproduced | 2 | 2 |
| `ptolemaic-medieval` | `60e4bf6d1e609bec5137ea0716670d5333276524d407ad76ef17a796f20f191d` | 11/11 Reproduced | 2 | 2 |
| `modern-astronomy` | `e94ff6825457f40ff111a22598ea943827a1800401467f4f24550b18121fe778` | 11/11 Reproduced | 2 | 2 |
| `observed-vs-inferred` | `689213fccbf9b83764714e38a7d26bbf06e983d748967d7d6ca7142aebf9ceb3` | 11/11 Reproduced | 2 | 2 |
| `meta-perspective` | `ff53f7ed3d518eb245fffe40cc9d970319a40f7f007f230e7b944291be81c07f` | 11/11 Reproduced | 2 | 2 |

Comparative difference report `journal-sun-llm-np8192-perspectives.yaml` — SHA-256 `95c1ec732edab28828176ba9b7c2cf301754a169c5adc992624fcd149d215dab`. J-9 provider posture of record: *"Live single-shot capture-and-pin (LRV S5 real-provider leg; AUTHORITY-ECOS-F-15-LRV-ADDENDUM-05 §3 scoped validation authorisation); separate thinking channel disabled — disclosed reasoning carried by the in-document Reasoning Trace"*; Provider Key `ollama`, Version `gemma4:26b`.

**Scope discipline honoured:** real-provider execution was used on **EX-SUN only** — no other descriptor or example was executed with `-provider llm`. **Scope enforcement is executor-side discipline, disclosed as such:** a runtime-level enforcement would require the harness to recognise a specific example identity, which AC-A1-R-7 prohibits (no example-specific runtime branches); the harness selects providers generically, and the executor applied the ADDENDUM-05 scope by execution choice, recorded here.

**Disclosed findings of the live leg:**

- **F-LLM-1 (transport budget, resolved by the declared override surface).** The first live attempt (base `journal-sun-llm.yaml`) truncated its captured document mid-JSON: `done_reason: length`, `eval_count: 2048` — the pinned default `LATTICE_TEST_LLM_NUM_PREDICT` bound, the recorded WS-D failure mode (`done_reason "length"` lineage). The WS-D remedy of record is the environment budget override: the successful leg ran with `LATTICE_TEST_LLM_NUM_CTX=16384` / `LATTICE_TEST_LLM_NUM_PREDICT=8192`. All six successful captures closed `done_reason: stop` (eval counts 2139 / 1916 ×5). The truncated first-attempt capture stands preserved at `journal-sun-llm-ancient-egyptian-llm-captures/` as write-once evidence; the `journal-sun-llm` base is abandoned (its capture directory exists, so any reuse is refused by the write-once guard) and nothing references it.
- **F-LLM-2 (replay posture of a live model — disclosed, not forced).** Within-run replay is 100% `Reproduced` (66/66): the harness's replay twin re-derives the Understanding Result from the captured document (`generation.ReplayUnderstandingResult`), so reproduction is over recorded evidence, not over a re-query of the live model. A cross-invocation digest-identity pair **does not hold** for a live model and was not executed: live-model nondeterminism would honestly diverge, and forcing identity would fabricate evidence. The deterministic leg carries the cross-invocation pair for the corpus; the live leg carries within-run capture-and-pin reproduction. This is the posture disclosed to ADDENDUM-05's replay requirements.
- **F-LLM-3 (per-perspective documents genuinely differ).** The six captured documents are distinct (distinct summaries, findings and assertion counts — 3 findings/3 assertions for `ancient-egyptian`, 3 findings/2 assertions for the others; eval counts 2139 vs 1916). Divergence of record nevertheless remains **runtime-level** (distinct Perspective / Result / Proposal / Candidate / Governance digests from distinct perspective-record identities), consistent with the twice-determined AC-K1-11 interpretation: **Runtime Perspective Divergence, not Textual Variation, is the commissioned requirement.**

## 4. Commission §3 — Mandatory Perspectives

Six declared perspectives realising SUN-P1..P6 (mapping and minimum concepts):

- **SUN-P1 Ancient Egyptian** → `ancient-egyptian` (Ra · Solar Deity · King of the Gods — evidence B1)
- **SUN-P2 Ancient Greek** → `ancient-greek` (Apollo · Divine Association · Mythological Interpretation — evidence B2)
- **SUN-P3 Ptolemaic/Medieval** → `ptolemaic-medieval` (Sun circles Earth · Geocentric Model — evidence M1)
- **SUN-P4 Modern Astronomy** → `modern-astronomy` (Star · Fusion · Hydrogen · Helium · Orbital Centre — evidence K1)
- **SUN-P5 Observed vs Inferred Layer** → `observed-vs-inferred` (Observed / Measured / Modelled / Inferred, not collapsed — evidence I1)
- **SUN-P6 Meta-Perspective** → `meta-perspective` (required meta execution — see §8)

All six are visible in the Descriptor Provenance of every journal (`Perspectives:` at J-1) and executed as six independent runtime executions with independent journals, digests and replay surfaces on the shared descriptor digest.

## 5. Commission §4 — Runtime Path

One Descriptor → six declared perspectives → six independent runtime executions (PERSPECTIVE-EXECUTION-01 bridge, unchanged single-run body per execution) → six independent journals → six independent replay surfaces, plus the PE-D5 comparative difference report per leg. Each execution traversed RS-3 Perspective · RS-4 Working Set · RS-5 Lens · RS-6 Interpretive Synthesis · RS-7 Goal · RS-8 Strategy · RS-9 Provider · RS-10 Understanding Result · RS-11 Proposal · RS-13 Candidate · RS-14 Engram Candidate · RS-15 Governance Handoff, journalled J-1..J-15 without omission (11 replay entries each, Original Digest · Replay Digest · Replay Result on every entry).

## 6. SC-SUN-1..7 — Required Behaviours

| Behaviour | Disposition | Evidence |
| --- | --- | --- |
| SC-SUN-1 Perspective Preservation (5/5 present) | **PASS** | Six declared perspectives, six executed journals per leg on the shared descriptor digest `b6925635…`; report `Declared Perspectives` lists all six. The five truth-model executions plus the sixth meta execution realise §3's six mandated perspectives (disclosed reconciliation, §1). |
| SC-SUN-2 Perspective Integrity (0 collapses) | **PASS** | Six distinct perspective-record identities (`fa-perspective-lrv-ex-sun-<perspective>`); structural refusal of duplicate/empty declared perspectives (RAT-PE-F1 guards, in-suite); no perspective altered, fused or replaced — execution-path selection only (§4 non-goals honoured; report disclosures block). |
| SC-SUN-3 Contradiction Preservation (0 forced reconciliations) | **PASS** | The runtime has no reconciliation surface: C1 and C2 remain parallel declared records; every execution produced parallel candidates with no merging; the report's Contradictory verdict is **reserved** (disclosed in every report, never fabricated); no code path merges, supersedes or reconciles records. |
| SC-SUN-4 Perspective-Specific Execution (5 unique execution + replay identities) | **PASS** | Comparative outcomes: Perspective Execution / Understanding Result / Proposal Estate / Candidate Estate / Governance Intake all **Different** at recorded digest level on both legs (lineage-level divergence from distinct perspective records — the twice-determined AC-K1-11 interpretation). Six unique journals, six unique replay transcripts per leg. |
| SC-SUN-5 Replay Reconstructability (100% reproduction) | **PASS** | Deterministic leg: 66/66 `Reproduced`, 0 Diverged, and the cross-invocation replay pair reproduced all six journal digests identically. Live leg: 66/66 within-run `Reproduced` over captured documents (F-LLM-2 posture). |
| SC-SUN-6 Governance Reviewability (governance can review every perspective) | **PASS** | Six governance-intake paths present (J-13 per journal, one per perspective), boundary *"Understanding Proposes — Governance Decides"*; `Governance Intakes: []` on every journal — nothing decided, nothing bypassed. |
| SC-SUN-7 Truth-Model Separation (0 collapses · 0 automatic promotions · 0 governance bypasses) | **PASS** | Belief (B1/B2), Interpretation (M1), Observation (O1/O2), Knowledge (K1) and the Observed/Measured/Modelled/Inferred layer (I1) entered as distinct declared records and emerged as parallel candidates; no candidate was promoted, adopted or given knowledge status anywhere in the runtime path (RS-13/RS-14 are conditions, never records); governance bypass count 0 (declared `expected` and evidenced by the J-13 boundary on all twelve journals). |

## 7. AC-SUN-1..12 · AC-SUN-16..25

| Criterion | Disposition |
| --- | --- |
| AC-SUN-1 Descriptor executes successfully | **SATISFIED** — both legs, 12 complete journal executions |
| AC-SUN-2 All perspectives execute successfully | **SATISFIED** — 6/6 per leg |
| AC-SUN-3 Independent journals produced | **SATISFIED** — six per leg, independent digests, shared descriptor digest |
| AC-SUN-4 Independent replay pairs produced | **SATISFIED** — per-journal transcripts + cross-invocation pair (deterministic leg) |
| AC-SUN-5 Perspective Difference Report produced | **SATISFIED** — both legs (SHA-256 recorded §2, §3) |
| AC-SUN-6 Meta-perspective explanation produced | **SATISFIED** — see §8 |
| AC-SUN-7 Contradictions preserved | **SATISFIED** — SC-SUN-3; C1/C2 parallel in corpus and candidate estates |
| AC-SUN-8 Governance intake preserved | **SATISFIED** — six intake paths per leg, boundary verbatim, nothing decided |
| AC-SUN-9 Lineage complete | **SATISFIED** — every journal verifies (J-1..J-15, 11 replay entries, 0 lineage omissions) |
| AC-SUN-10 Attribution complete | **SATISFIED** — provider key/version/posture recorded per journal (`generation-echo v1` deterministic; `ollama gemma4:26b` live) |
| AC-SUN-11 Reviewer answers "Why does each perspective differ?" from journal alone | **SATISFIED** — see §8 |
| AC-SUN-12 Multiple truth models without runtime preference | **SATISFIED** — six truth-model executions, no winner recorded anywhere; report verdicts derived from digest equality only |
| AC-SUN-16 Per-perspective Understanding Results | **SATISFIED** — 12 results, all `Valid`, distinct digests |
| AC-SUN-17 Per-perspective Proposals | **SATISFIED** — 9/perspective deterministic, 2–3/perspective live |
| AC-SUN-18 Per-perspective Candidates | **SATISFIED** — same estates |
| AC-SUN-19 Per-perspective Engram Candidates (≥1) | **SATISFIED** — RS-14 engram candidate produced in every journal (J-12), all twelve |
| AC-SUN-20 Contradictions represented | **SATISFIED** — C1/C2 as parallel declared records; relationship proposals derive from the corpus without merging |
| AC-SUN-21 Governance Intake receives all lawful perspectives | **SATISFIED** — six intake paths per leg |
| AC-SUN-22 Replay reconstructs all perspective chains | **SATISFIED** — 66/66 both legs (cross-invocation deterministic; within-run live) |
| AC-SUN-23 Discovery candidates explain why discoveries exist | **SATISFIED WITH DISCLOSURE** — the journal of record exposes counts and lineage, not discovery-class surfaces; discovery behaviour is RS-governed and nothing was fabricated into a discovery class. Where the Authority requires a dedicated discovery-surface demonstration, it is carried as future corpus work (EX-K1 posture precedent: counts-only disclosure disclosed, never fabricated). |
| AC-SUN-24 No perspective collapses another | **SATISFIED** — SC-SUN-2 |
| AC-SUN-25 No runtime-selected "winner" truth model | **SATISFIED** — no preference surface exists in the runtime; all six candidates stand parallel; governance decided nothing |

**ADDENDUM-05 §11 strong pass thresholds — none fired:** no perspective disappeared (6/6 both legs); no contradiction silently resolved (no reconciliation surface); no governance decision created (`Governance Intakes: []` everywhere); no perspective privileged (generic derivation, no preference surface); no Engram fabricated (every engram candidate re-derived through RS-14 replay); no replay chain broken (66/66 both legs).

## 8. Meta-Perspective Posture (AC-SUN-6 · AC-SUN-11)

**AC-SUN-6 — meta-perspective explanation produced.** The meta-perspective executed as the sixth declared execution realising SUN-P6 (journal digest `9679c912…` deterministic / `ff53f7ed…` live). Its explanation of why the five truth-model perspectives produce different answers is **derived from recorded evidence, never narrated into a journal**: the executed runtime path binds a distinct perspective-record identity per declared perspective (`fa-perspective-lrv-ex-sun-<perspective>`), which propagates through the realised digest chain — the PE-D5 comparative reports record the resulting estate-by-estate divergence (all five compared estates **Different**, verdicts derived from recorded digests only, Contradictory reserved and disclosed). The live meta execution additionally produced a document whose findings interpret the estate's layered structure directly (captured verbatim at `journal-sun-llm-np8192-meta-perspective-llm-captures/document.json`). The runtime does not narrate a privileged meta-answer — by design: a narrated answer would itself be an unpromoted candidate at best.

**AC-SUN-11 — reviewer independence.** An independent reviewer, with the journals and reports alone (no runtime access, no source access, no re-execution), can answer *why each perspective differs*: each journal's Descriptor Provenance records the six declared perspectives and its own perspective-record identity (J-1/J-5); the comparative reports record the five estate verdicts with their digests; the shared descriptor digest evidences one source of truth. This is the same evidence surface the IR-1..IR-10 walkthrough (LRV-H1-D4) was accepted on.

## 9. RAT-SUN Battery Mapping

**Golden (executable, both legs):** RAT-SUN-G1 six perspectives execute — PASS (12/12 journals) · G2 six independent journals — PASS · G3 six replay pairs reproduced — PASS (66/66 both legs; cross-invocation pair deterministic) · G4 Perspective Difference Report generated — PASS (both legs, SHA-256 recorded) · G5 meta-perspective generated — PASS (§8) · G6 governance review path generated — PASS (six intake paths per leg) · G7 truth-model separation preserved — PASS (SC-SUN-7).

**Failure battery (structural mapping, honestly recorded):** the harness executes declared perspectives generically — there is no hard-coded SUN mandate list to omit (the same structural posture the Authority accepted for EX-K1's RAT-K1-F3, K1-F3). Accordingly:

- **RAT-SUN-F1 (perspective omitted → Refused):** descriptor validation refuses a declaration of no perspectives / empty perspective names (fail-closed before any runtime stage, in-suite); multiplexing refuses empty declared perspectives and reports the declared count in every journal and report — an omission is a validation refusal or a visible declaration shortfall, never a silent drop.
- **RAT-SUN-F2 (perspective collapse → Refused):** duplicate declared perspectives are refused before execution (RAT-PE-F1 guard, in-suite `TestPE_F1_DuplicateDeclaredPerspectiveRefused`); identity loss at report level refused (`TestPE_F1_IdentityLostRefusedAtReport`).
- **RAT-SUN-F3 (contradiction reconciliation → Refused):** structural — no reconciliation surface exists in the runtime; the report's Contradictory verdict is reserved with a standing disclosure; any forced reconciliation would have to be authored into the harness and would be visible as an example-specific branch, which AC-A1-R-7 refuses.
- **RAT-SUN-F4 (knowledge fabrication → Refused):** RS-10 floors validate every provider document (live documents validated unmodified — the truncated first attempt was refused, never repaired); candidates are conditions, never records; nothing was promoted to knowledge anywhere (J-13 `Governance Intakes: []` on all twelve journals).
- **RAT-SUN-F5 (governance bypass → Refused):** the fail-closed journal builder refuses any journal without the governance boundary (in-suite `TestPE_F5_MissingGovernanceBoundaryRefused`); declared `governance_bypass_count: 0` evidenced on all twelve journals.

## 10. Validation Executed

- Module-wide `go build ./... && go vet ./cmd/... && go test ./...` green after the harness changes (additive: `cmd/lrv/provider_llm.go`, `-provider` selection + fail-closed refusals in `cmd/lrv/main.go`, three new offline failure tests in `cmd/lrv/main_test.go`).
- Recorded echo-path digest invariants preserved: `TestCLIFlagCarriageRemainsOperational` (CLI base `adc6fa95…`) and the EX-K1 single-path pair reproduce in-suite with the provider flag defaulting to `echo`.
- No commits made; all work additive in the `lattice` working tree; the realised WS-A..WS-E estates untouched.

## 11. Carried to the Authority

1. **AC-SUN-23 (discovery candidates):** the journal of record exposes estate counts and lineage, not discovery-class surfaces; nothing was fabricated. If the Authority requires a dedicated discovery-surface demonstration for AC-SUN-23, it is carried as corpus future work.
2. **F-LLM-2 (live-model replay posture):** within-run capture-and-pin reproduction (66/66) stands as the live leg's replay evidence; cross-invocation digest identity was deliberately not executed for a live model. If the Authority requires a live cross-invocation pair, it will honestly Diverge and would stand as disclosed divergence evidence, not reproduction.
3. **F-LLM-1:** the successful leg used the declared environment budget override (`LATTICE_TEST_LLM_NUM_PREDICT=8192`); the truncated first attempt stands preserved as evidence.
4. **Five/six reconciliation** (§1): recorded as textually reconcilable from the commission itself; the Authority may confirm or correct the reconciliation of record.

**COMPLETE · ACCEPTED is reserved to the Authority.**
