# RL2-D4 — Deterministic Differential Evidence

**Programme:** ECOS-F:16 — Operationalisation, Applications & Successor Validation (Tranche-16)
**Workstream:** T16-W2 — LRV2, Operational Understanding Validation
**Commission of record:** AUTHORITY-ECOS-F-16-LRV2-LENS-REALISATION-02 (§4 Mandatory Investigation LC-1..LC-5, §8 Deliverables, §9 Acceptance Criteria, §10 Quantitative Thresholds, §11 Architecture Protection, §12 Completion Gate)
**Addendum of record:** AUTHORITY-ECOS-F-16-LRV2-LENS-REALISATION-02-ADDENDUM-01 (§2 fixed order — RL2-P3 after P2; §3 RL2-X5 Differential Evidence; §4 Deterministic Validation Set DV-1..DV-5; §7 Acceptance Criteria AC-RL2-1..11; §8 Thresholds TD-RL2-1..5; §9 Stop Conditions)
**Status: CANDIDATE — awaiting Authority disposition. Executor deliverable; never self-ACCEPTED.**
**Date:** 2026-12-10
**Evidence posture:** All five DV arms re-run from the single modified tree of record (Lattice HEAD `c071e980`, uncommitted RL-1 + RL-2 realisation — G-11/G-12: no commits) after RB-2 leg 1 (`go vet ./...` clean; `go test ./...` 48 packages ok). No mixed digests: every digest in this filing was produced by the same working tree. All journals are fresh write-once paths under `tests/results/ECOS/ECOS-F/Tranche-16-Operationalisation-Validation/LRV2-RL2/run-01/` — the RL-1 roots (`…/LRV2-RL1/run-01/`) remain frozen and untouched.

---

## 1. Purpose

RL2-P3 is the Deterministic Differential Validation phase of RL-2 (ADDENDUM-01 §2: no phase may be skipped). RL2-D3 realised the conditioning bridge; RL2-D4 evidences that the realised bridge is **operationally influential and deterministic**: for the same declared corpus subject, perspective, binding and question set, changing only the lens chain changes the conditioning carriage, the understanding formation, the proposal estate, the candidate estate and the governance intake — and every effect is traceable, replayable and auditable (AC-RL2-1..9; TD-RL2-1..4).

## 2. Run Design of Record

Five arms; the single operative structural delta across the arms is the declared lens chain (ADDENDUM-01 §4: same corpus subject, changing only the lens):

| Arm | DV | Descriptor | Declared lens chain |
|---|---|---|---|
| nolens | DV-1 | `tests/descriptors/EX-LV1-NOLENS.yaml` | *(empty — baseline)* |
| gov | DV-2 | `tests/descriptors/EX-LV1-GOV.yaml` | `lens-governance` |
| op | DV-3 | `tests/descriptors/EX-LV1-OP.yaml` | `lens-operational` |
| pres | DV-4 | `tests/descriptors/EX-LV1-PRES.yaml` | `lens-preservation` |
| disc | DV-5 | `tests/descriptors/EX-RL2-DISC.yaml` (**new descriptor of record**) | `lens-discovery` |

- DV-1..DV-4 reuse the RL-1 `EX-LV1-*` descriptors **byte-unchanged** (file sha256s re-verified identical to the RL-1 recorded values: `30ab86b1…`, `6239abc9…`, `fa99a2e4…`, `213f7dba…`).
- DV-5 uses the new descriptor `EX-RL2-DISC` (sha256 `8f6993b3569f194a9fcbe859afbfb0a5ae7a330fb10ca06e760af114fa407c8f`; harness canonical descriptor digest `c7cd41d6c25f77b6aea6fabafc47b1a72e7af39cb5b0854405c61c1028a0ebcc`). **Design of record:** corpus, perspective, binding and question are byte-identical to the EX-LV1 arms; only `id`, `title`, `purpose` and `lenses` differ. No declared record of this corpus carries a discovery-vocabulary stem (traversal, collection, navigation, discovery, path), so the deterministic prediction of record for DV-5 is: full LV-1 + LV-2 carriage with **absence-disclosed salience on every item** — the NEUTRAL-POSTURE-01 corpus design extended to the whole estate. This posture was declared in the descriptor itself before execution.
- Provider: `generation-echo v1` (deterministic echo of record; BS-5 disclosed posture). Execution posture: `-descriptor … -multi-perspective` (descriptor-driven, single declared perspective `lens-observer`).
- No stop condition triggered (ADDENDUM-01 §9): lens influence remained distinguishable from perspective influence; every influence traced; influence visible outside `cmd/lrv` (§5 surface captures below).

## 3. Evidence Inventory (write-once paths, sha256, harness digests)

Journals (per arm: `journal-lens-observer.yaml` + comparative report `journal-perspectives.yaml`), all under `tests/results/ECOS/ECOS-F/Tranche-16-Operationalisation-Validation/LRV2-RL2/run-01/dv1-differential/`:

| Arm | Journal sha256 | Harness journal digest | Harness descriptor digest |
|---|---|---|---|
| nolens | `59fdf83ecd960f4be46d66e15f0f4cc7a5468bb0dc187cd325bba8620d98d564` | `1acd72be58ebbea9665953051ef5be0c86e293a6044084b80dae9e815853145a` | `6c38d34e3843aaaa96058a2d51a81e26147e6f794d9b67253cca9e6bee54e48a` |
| gov | `5d7fc693cf0d2aab1dd11f42a825601b53453484a3cc5100ca17fd55154d7989` | `748b1cb98feb623d21927e8506d0acc4222c2cd53a1aed025ff3bcf7f0361029` | `3690d6c9fd56d0569f1d61a339c8f099aab75f0021a1607628f78a60bd61a1e5` |
| op | `64d26a5b223384288655a6230f9d82392ed05fd110596d5b62917155656ea212` | `63207c0495fd971a7445816381b498340a56a647bbcab1670a0fca2bad6b838b` | `499b971e22aeb6c89e9710b66e95c46f9161a75ef6d8f80207bdb9baa4fb364b` |
| pres | `88a209d98baa10f4ce03b3cf4c442a5630d4905f7d2ee65e5f6808a1dc76250c` | `9ea314e99c05cbfb5cffb27ee5a9f81971fd20cbc15d7b58f1479b3ce978edf9` | `d03a87f3523030b6630cc591f1a3f35cd32517557245775afd4d6beb5d3322a3` |
| disc | `53919f0fe6a56d989907fa212616aea64724198c3a8159b34f0924dd2514941c` | `4ee8119f19ff82fa0459b20728c67d122878cc8617bcac573701f29b5ff8457e` | `c7cd41d6c25f77b6aea6fabafc47b1a72e7af39cb5b0854405c61c1028a0ebcc` |

Comparative report sha256s: nolens `9410da16…`, gov `72390bfc…`, op `b9665e0c…`, pres `0f38d7f9…`, disc `5d63646f…` (all verified `Identical` across every comparative dimension per arm).

Harness vs file digests are recorded separately (harness canonical stage digests ≠ raw file sha256), per the established disclosure discipline.

## 4. Stage Digest Table (harness canonical stage digests, 16-char prefixes; full values in the journals)

| Stage | nolens | gov | op | pres | disc |
|---|---|---|---|---|---|
| Perspective | `512c49daa9fe5a1e` | `b43e6264b2fe4924` | `fa5bd1b8186d2204` | `7b0799bbe23de9e8` | `17806e1d9a31c059` |
| Working Set | `13dca9966e98c083` | `fb5223570471f076` | `f7e505f57d955db6` | `a793d086da26c055` | `8921b150639c985a` |
| Weighted Evaluation | `886233c7547af52e` | `bae474c8fde8528c` | `9dc4df756f2d8a1b` | `80928b6866bd6b29` | `e6a59b54ee8e0089` |
| Lens | `57133ec86e4ba5fe` | `f6c8146f48e2bd24` | `66fb0acc4beeb8b7` | `e5065e1e0b4d4c42` | `768b179111a1f922` |
| Interpretive Eligibility Set | `4b68213b2cc0c38c` | `14ae2799f05c8c2c` | `b433bc3446519013` | `fe4f29aa45883fe5` | `86dad4597ef8bf92` |
| Interpretive Synthesis | `142957a0ca625e68` | `050ca49b6f233fe4` | `aa097354494b9828` | `494724b644af212c` | `9f1119f38eb9ab46` |
| Reasoning Goal | `df0596688c8f1fc9` | `9a082e2352cbc424` | `c5edc53657ef6ec0` | `cdeea75986d085a4` | `71370e3fb55b7c8c` |
| Understanding Strategy | `dc650343cadf4c0f` | `31220a8d714ae7ad` | `c42860fb049b3239` | `3254dffb4e2db9ab` | `f55877c740c0b6d5` |
| Result | `8d1835309772788e` | `018c553a5fb2f5a8` | `8b1106abc716f04d` | `f4c8f3fd7d5e2f94` | `5a7e65f10f362a63` |
| Event | `63055f8a90be3e39` | `e847f308c98d0cdd` | `03cadaa37a3304a3` | `6bf447a60be943c0` | `bc2aed365f2605bd` |
| Proposal | `2f1fbc430b8fb7d4` | `efc3467099f61fe2` | `7c1530c90c2acfae` | `dc5aad99c9ffa76b` | `a4258b5e1b1b07a2` |
| Candidate | `9cb7468d07aad639` | `ade63a7080eea647` | `f861649990bb39b6` | `4b703f42fe2640fa` | `e8b7e486ca0633a0` |
| Engram | `a620f32c6cdcff9b` | `7ae6e1d3f6b24aa6` | `a8cc3dc938c6a5ef` | `3ad02816d8813e5e` | `3596a3997a80f45e` |
| Governance | `f9c6a5b8f42519c9` | `ae949cb141a7beeb` | `19ab4de7c42cee15` | `45b93bb2b365e7bb` | `6c78c1f3a57e9c0d` |

Per-arm counts of record: 11 replay entries · 7 proposals · 7 candidates · 0 raised citations (every arm).

## 5. Verification Record

**V1 — DV-1 byte-identity (byte-identity law, runtime level).** All 13 recorded stage digests of the DV-1 nolens arm are **byte-identical** to the RL-1 recorded NOLENS arm (verified programmatically against `LRV2-RL1/run-01/lv1-d4-differential/differential-analysis.yaml`), and the DV-1 journal digest `1acd72be…` equals the RL-1 recorded journal digest. The RL-2 realisation left the no-lens runtime posture untouched: no LV lines, no conditioning digest line, no carriage key, unchanged digests — the AC-RL2-8 distinguishability baseline holds at runtime, not only in tests.

**V2 — DV-2..DV-4 pre-Lens continuity + LV-2 divergence.** The gov/op/pres arms reproduce the RL-1 recorded conditioned arms byte-identically through **Understanding Strategy** (Perspective, Working Set, Weighted Evaluation, Lens, Interpretive Eligibility Set, Interpretive Synthesis, Reasoning Goal, Understanding Strategy — all match the RL-1 recorded values), and diverge from **Result** onward (Result, Event, Proposal, Candidate, Engram, Governance all differ from the RL-1 recorded conditioned-arm values). This divergence is the RL-2 realisation itself: the conditioning salience ranking now enters formation (D-LC3 `condNote`), so conditioned understanding formation legitimately changed. Disclosed, expected, and the point of the realisation.

**V3 — within-RL2 differential.** Across the five arms, all ten post-Lens stages (Lens → Governance) differ; the only structural delta is the lens chain. From Result → Proposal → Candidate → Governance the vocabulary-carriage and conditioning-carriage divergence is visible in digest form (AC-RL2-1..4 evidence at these stages).

**V4 — replay.** 55/55 replay entries (11 per arm × 5 arms) verified `Original Digest == Replay Digest` programmatically; zero mismatches (AC-RL2-5 replayable, AC-RL2-6 auditable, TD-RL2-2/4 posture).

**V5 — governance boundary.** Every arm's J-13 Governance Intake carries the boundary of record (`Understanding Proposes — Governance Decides …`), zero governance intakes, zero recorded citations, zero raised citations (TD-RL2-3: 0 governance-bypass influences; lineage intact — TD-RL2-4: 0 lineage breaks).

## 6. Operational-Surface Captures (statement-level evidence; RL1-O1 posture repeated under the modified tree)

Surface: `cmd/lattice understand` (Operational Command Surface — outside `cmd/lrv`). Estate: `…/LRV2-RL2/run-01/rl2-o1/estate/` — crafted once by a plain `cmd/lrv` run with `-lenses lens-governance,lens-operational,lens-preservation,lens-discovery` (harness role: record declaration only). Craft journal: `rl2-o1/estate-craft-journal.yaml` (sha256 `d86ee467757027bae0ddacf7c4be48dac182a9622c2fa0d7e549229628656672`; harness digest `0237c9ed622629dcb0be9c93fc4e80f2d1d5d89ce1f0f3718be14135df3550f9`). Five runs against the SAME estate, same perspective record `fa-perspective-lrv-ex-k1-harness`, same question, same seven evidence ids, same confidence `0.86,0.75,0.91` — only `-lenses` differs.

Captures (`rl2-o1/understand-<arm>.txt`, sha256):

| Arm | sha256 |
|---|---|
| nolens | `d95c930c409349332d6739b0f30326d0d3c22a4a33b8d7a3ca0148a3b6de27b0` |
| governance | `ff8973a60499313793fe6ad4329b9c5b10a0128725ffc4c60923ae9964888429` |
| operational | `1200479301635a3bb1013314210f08f357419779cc6a4d85d6853954af14e311` |
| preservation | `2b4ab8bd5ddff1fc2988bc2d7f850bb9cbc97946b0d9be069046023a5b2eec6d` |
| discovery | `8bd36aaa28816729f730a48f88c9e87522cb28fbf7b7a38199a184981dc090c1` |

Stage digests (all five arms share ONE perspective record):

| Stage | nolens | governance | operational | preservation | discovery |
|---|---|---|---|---|---|
| Goal | `e7a23e2eb24f7ec8` | = | = | = | = |
| Strategy | `c39b274bc5f6dfd7` | = | = | = | = |
| Working Set | `9cf180e08daec255` | = | = | = | = |
| Result | `a22c5ab5fae392a2` | `4f562ba5f81f4ecb` | `a222dac2d390910e` | `a32ca41776901edb` | `676fe3f69e373ae9` |
| Document | `fa8449acf6306440` | `77ab11b6cd973fc9` | `5d1f07d78cbb3a2a` | `1e86c17bdd39eab7` | `703b7f06c4f65e20` |

**Every delta on this surface is purely lens-attributable** — Goal, Strategy and Working Set are identical across all five arms (the descriptor-naming artefact of §7 is absent here), and Result + Document are five unique digests.

Statement-level carriage of record:

- **Conditioning digests (stdout, one per conditioned arm — four unique values):** governance `0935cfcf920bda33…`, operational `4f8ac6d883c2ed41…`, preservation `e13cbf9a9ffb5c9b…`, discovery `69da54324f59b134…`; nolens prints none.
- **LV-1 + LV-2 trace lines** present in every conditioned arm; nolens shows zero carriage lines (0 matches of LV-1/LV-2/conditioning/salience patterns).
- **Matched salience:** e.g. governance finding [0] carries `… through lens vocabulary notice lens-governance:authority|approval under lens conditioning salience lens-governance:authority|approval over admitted item FA-ASSERTION/asrt-lrv-authority-approval-01 …`.
- **Double absence disclosure:** e.g. governance finding [2] carries `… with no declared lens vocabulary match (absence disclosed) with no lens conditioning salience match (absence disclosed) …` — absence is disclosed, never silent (TD-RL2-2 posture).
- **DV-5 discovery arm:** full carriage (`LV-1 lens vocabulary carriage: lens-discovery (traversal, collection, navigation, discovery, path)`; LV-2 line; conditioning digest `69da5432…`) with **all seven findings and all seven proposals carrying the absence disclosure** (14 absence notes) — exactly the descriptor's declared deterministic prediction. The lens exists, is carried, and its non-match is disclosed rather than silent.
- **LV-2 explanation disclosure** present verbatim in every conditioned arm: `Lens conditioning carriage (LV-2): reasoning emphasis, domain salience, explanation emphasis and concept salience ranking entered generation as declared inputs — a conditioning, never a governance surface.`

**Cross-surface comparability disclosure:** the RL2-O1 estate's FA-PERSPECTIVE record differs from the RL1-O1 estate's record by its declared lens chain section (this estate declares four lenses including `lens-discovery`; the RL-1 estate declared three). Consequence: the RL2-O1 surface digests are **not** expected to equal the RL1-O1 recorded surface digests (including the nolens arm). The comparability claim of record for this surface is the within-surface property (one shared perspective record → Working Set identical, every delta lens-attributable), which is verified above. The cross-RL byte-identity claim of record is carried by DV-1 (§5 V1), where it holds in full.

## 7. Attribution Analysis

- **Descriptor-arm naming artefact (disclosed, not hidden):** descriptor-driven runs name the internal perspective `fa-perspective-lrv-<descriptor-id>-lens-observer`; the DV-5 descriptor id `EX-RL2-DISC` therefore changes the Perspective, Working Set and Weighted Evaluation digests relative to the other arms **by naming alone** (workingset.go:463–474). Item composition is identical. Lens-attributable divergence runs from the Lens stage onward, as in RL-1. The RL2-O1 surface run eliminates this artefact entirely (§6).
- **Cross-RL digest comparability (disclosed):** the DV-2..DV-4 conditioned-arm journal digests differ from the RL-1 recorded conditioned-arm journal digests because the RL-2 realisation lawfully changed conditioned formation (LV-2 carriage, conditioning digest, lens-chain event wiring). This is not drift — it is the realised capability. All five DV arms were re-run from one modified tree; DV-1 proves the unconditioned posture is byte-preserved. No mixed digests anywhere in this filing.
- **LV-2 trace lines in DV stdout:** the descriptor-driven DV arms print the LV-1/LV-2 trace lines on run stdout; journals carry digests, not statements (evidence discipline of record). Statement-level LV-2 evidence is provided by the RL2-O1 surface captures (§6), which exercise the identical runtime code path.

## 8. Findings

- **RL2-D4-F1** — Changing only the lens chain changes the conditioning carriage and every post-Lens stage digest (five arms, single operative delta). *Supports: AC-RL2-1, AC-RL2-8; TD-RL2-1.*
- **RL2-D4-F2** — The conditioning enters formation: Result → Proposal → Candidate → Governance diverge per arm; statement-level salience notes appear in findings and proposals on the operational surface. *Supports: AC-RL2-2, AC-RL2-3, AC-RL2-4.*
- **RL2-D4-F3** — Lens influence is distinguishable from perspective influence by construction: perspective/question/evidence inputs are held identical per surface; DV-1 proves the unconditioned posture byte-identical to the accepted RL-1 record. *Supports: AC-RL2-8.*
- **RL2-D4-F4** — All 55 replay entries reproduce Original==Replay; conditioning is replayable and auditable. *Supports: AC-RL2-5, AC-RL2-6; TD-RL2-2.*
- **RL2-D4-F5** — Governance intake carried the boundary of record in every arm; zero bypasses, zero lineage breaks, zero unexplained influences. *Supports: AC-RL2-7; TD-RL2-2, TD-RL2-3, TD-RL2-4.*
- **RL2-D4-F6** — Lens behaviour is demonstrated outside `cmd/lrv` with statement-level carriage (LV-1, LV-2, conditioning digest, salience and absence notes) on the operational command surface. *Supports: AC-RL2-9 (reviewer explainability: §6 + §7 explain why two conditioned runs differ — the declared conditioning projection differs and its salience match/mismatch is disclosed per item).*

## 9. Threshold Determination (TD-RL2-1..4; TD-RL2-5 reserved for RL2-P4)

| Threshold | Value | Evidence |
|---|---|---|
| TD-RL2-1 — 100% of observed lens effects traceable | **Satisfied** | §4 table + §5 V2/V3: every divergent stage is digest-attributable to the declared chain via the conditioning projection (RL2-D3 §3) |
| TD-RL2-2 — 0 unexplained conditioning influences | **Satisfied** | §6: every carried item either discloses its salience match or its absence; §5 V4 replay explains every outcome |
| TD-RL2-3 — 0 governance-bypass influences | **Satisfied** | §5 V5: J-13 boundary of record, 0 intakes, 0 citations, 0 raised citations in all five arms |
| TD-RL2-4 — 0 lineage breaks caused by conditioning | **Satisfied** | §5 V4 (replay integrity) + V5 (governance/lineage boundaries intact) |

## 10. Limitations

- Echo provider (deterministic) for the differential of record; live-LLM validation is RL2-P4 (ADDENDUM-01 §5) and is not claimed here.
- Journals carry no statements; statement-level evidence is the RL2-O1 surface captures (§6).
- DV-5 exercises the discovery lens over a corpus with no discovery-vocabulary stems by declared design (absence-disclosed posture). Matched-salience discovery behaviour is additionally evidenced on the surface by the corpus-class records of the four exercised lens families and remains available for future discovery-vocabulary corpora (LENS-VALIDATION-02 scope).
- `Mapping-key` disclosure of record (RL2-D3 §3) applies unchanged: every corpus lens resolves domain/explanation salience keys to `["note"]`; per-lens variation is carried by Purpose and Vocabulary. Disclosed, not filtered.

## 11. Acceptance Recommendation (executor, advisory)

RL2-P3 is complete: the deterministic differential set DV-1..DV-5 executed from the modified tree under fresh write-once paths; AC-RL2-1..9 are evidenced (AC-RL2-10..11 are the live-validation criteria of RL2-P4); TD-RL2-1..4 are satisfied with the values of record above; no stop condition triggered. The executor recommends recording RL2-P3 COMPLETE and proceeding to **RL2-P4 — Live LLM Validation** (LLV-1 City … LLV-5 Climate) under the capture-and-pin posture, from which TD-RL2-5 (≥4/5 materially different) is determined. Authority disposition remains external; nothing in this filing is self-ACCEPTED.
