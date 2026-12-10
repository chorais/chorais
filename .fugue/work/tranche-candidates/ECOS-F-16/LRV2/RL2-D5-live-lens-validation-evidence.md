# RL2-D5 — Live Lens Validation Evidence

**Programme:** ECOS-F:16 — Operationalisation, Applications & Successor Validation (Tranche-16)
**Workstream:** T16-W2 — LRV2, Operational Understanding Validation
**Commission of record:** AUTHORITY-ECOS-F-16-LRV2-LENS-REALISATION-02 (§8 Deliverables; §9 Acceptance Criteria AC-RL2-1..9; §11 Architecture Protection; §12 Completion Gate)
**Addendum of record:** AUTHORITY-ECOS-F-16-LRV2-LENS-REALISATION-02-ADDENDUM-01 (§2 fixed order — RL2-P4 after P3; §5 Live LLM Validation Programme LLV-1..LLV-5; §7 AC-RL2-10..11; §8 TD-RL2-1..5; §9 Stop Conditions; §11–12 authority observation and intent)
**Status: CANDIDATE — awaiting Authority disposition. Executor deliverable; never self-ACCEPTED.**
**Date:** 2026-12-10
**Evidence posture:** All 23 live arms executed from the single modified tree of record (Lattice HEAD `c071e980`, uncommitted RL-1 + RL-2 realisation — G-11/G-12: no commits) after RB-2 leg 1 (`go vet ./...` clean; `go test ./...` 48 packages ok — see §2). No mixed digests: every digest in this filing was produced by the same working tree. All journals, comparative reports and prompt/response captures are fresh write-once paths under `tests/results/ECOS/ECOS-F/Tranche-16-Operationalisation-Validation/LRV2-RL2/run-01/llv/`. The RL-1 roots (`…/LRV2-RL1/run-01/`) and the P3 DV roots (`…/LRV2-RL2/run-01/dv1-differential/`) remain frozen and untouched.

---

## 1. Purpose

RL2-P4 is the Live LLM Validation phase of RL-2 (ADDENDUM-01 §2: no phase may be skipped). RL2-D3 realised the conditioning bridge; RL2-D4 evidenced the bridge deterministically under the echo provider; RL2-D5 evidences the bridge under a **live provider** so that structural behaviour cannot be mistaken for operational behaviour (ADDENDUM-01 §1). For five real-world subjects, each carrying a per-arm-distinct declared lens over a shared corpus, this filing demonstrates: same subject, same evidence, same perspective, same question — **different lens ⇒ materially different understanding** (AC-RL2-10) — with every effect traceable (TD-RL2-1), explained (TD-RL2-2), governance-bounded (TD-RL2-3), lineage-intact (TD-RL2-4) and replayable. From this evidence **TD-RL2-5 (≥ 4 of 5 examples materially different)** is determined: **5/5**.

## 2. RB-2 — Realisation Boundary Statement (ADDENDUM-02 posture)

- The lens-table extension of record (17 real-world lens families declared in the harness record-declaration posture at `cmd/lrv/main.go` ~line 1452; runtime `internal/lens` untouched by this extension; registry revision 18) was completed **before any live evidence was captured**. The lens-table test extension was verified (`go test ./...` 48/48 packages ok) before the first LLV arm ran.
- Post-extension gates re-verified before this filing: `go vet ./...` exit 0; `go test ./...` 48/48 packages ok. Zero implementation changes occurred during or after the live execution sequence (ADDENDUM-02 §6 RB-2 declaration posture: no Go implementation was created or modified during OUV/RL live execution).
- Consequently every live digest in this filing arises from **previously accepted implementation** (RL-1 accepted by disposition; RL-2 realisation D-LC1..D-LC6 filed in RL2-D3), not mid-scenario modification.

## 3. Run Design of Record

Twenty-three descriptors were generated to `lattice/tests/descriptors/`, each mirroring the `EX-RL2-DISC.yaml` template (descriptor schema v1; `EX-*` ids). Within each example, the **corpus is shared**: one record per lens family with that family's vocabulary stems in record id and content, plus `NEUTRAL-POSTURE-01`; the perspective is `lens-observer` (single declared perspective); the question set is a single subject question. The **only operative structural delta across arms within an example is the declared `lenses` chain.**

| Example (LLV) | Descriptor ids | Arms & declared lens ids |
|---|---|---|
| LLV-1 — City ("What is London?") | `EX-LLV1-CITY-{GOV,ECON,HIST,CULT}` | gov `lens-governance` · econ `lens-economic` · hist `lens-historical` · cult `lens-cultural` |
| LLV-2 — Forest ("What is a forest?") | `EX-LLV2-FOREST-{SCI,COM,CON,IND,REC}` | sci `lens-scientific` · com `lens-commercial` · con `lens-conservation` · ind `lens-indigenous` · rec `lens-recreational` |
| LLV-3 — River ("What is a river?") | `EX-LLV3-RIVER-{ENG,ECO,ECN,RISK,CULT}` | eng `lens-engineering` · eco `lens-ecological` · ecn `lens-economic` · risk `lens-risk` · cult `lens-cultural` |
| LLV-4 — Hospital ("What is a hospital?") | `EX-LLV4-HOSP-{CLI,FIN,GOV,PAT}` | cli `lens-clinical` · fin `lens-financial` · gov `lens-governance` · pat `lens-patient` |
| LLV-5 — Climate ("What is climate change?") | `EX-LLV5-CLIMATE-{SCI,POL,ECN,INF,INS}` | sci `lens-scientific` · pol `lens-policy` · ecn `lens-economic` · inf `lens-infrastructure` · ins `lens-insurance` |

Vocabulary term sets of record (declared in the lens table and in the corpus records, per family): governance {authority, stewardship, approval, challenge, review, lineage} · economic {trade, employment, productivity, market, growth} · historical {empire, timeline, evolution, continuity, heritage} · cultural {identity, art, language, community, meaning} · scientific {measurement, evidence, system, hypothesis, observation} · commercial {timber, resource, yield, harvest, value} · conservation {habitat, protection, biodiversity, reserve, species} · indigenous {ancestral, territory, custom, land, inheritance} · recreational {access, leisure, public, amenity, trail} · engineering {infrastructure, control, flow, structure, management} · ecological {ecosystem, species, living, environment, biodiversity} · risk {hazard, flood, exposure, mitigation, safety} · clinical {treatment, outcome, care, diagnosis, safety} · financial {cost, efficiency, utilisation, budget, funding} · patient {experience, trust, dignity, access, safety} · policy {regulation, decision, mandate, compliance, target} · infrastructure {adaptation, asset, resilience, capacity, planning} · insurance {premium, liability, coverage, underwriting, claim}.

Live transport of record (identical for all 23 arms):

```
-provider llm -llm-endpoint http://192.168.68.86:11434 -llm-model gemma4:12b \
  -llm-num-ctx 16384 -llm-num-predict 8192 \
  -llm-salt EXECUTION-SALT-RL2-P4-2026-12-10 \
  -descriptor <yaml> -multi-perspective \
  -journal-out …/run-01/llv/<example>/<arm>/journal.yaml
```

Provider of record: **`gemma4:12b`** at the ollama endpoint per the Authority direction for this session (closed transport flag set; capture-and-pin, write-once, auto-refuse on collision; descriptor runs refuse `-example`/`-lenses` overrides). Salt of record: `EXECUTION-SALT-RL2-P4-2026-12-10` (carried in every prompt capture). Preflight echo validation passed 23/23 (initial preflight failure was only missing parent directories for `-journal-out` — the harness does not `mkdir`; remedied before any live run).

## 4. Evidence Inventory (write-once paths, sha256, harness digests)

Per arm, under `…/LRV2-RL2/run-01/llv/<example>/<arm>/`:

- `journal-lens-observer.yaml` — execution journal (J-series stages, digests, replay section, governance intake).
- `journal-perspectives.yaml` — comparative report (verified `Verdict: Identical` across all five comparative dimensions per arm; single-perspective posture).
- `journal-lens-observer-llm-captures/` — write-once live captures: `prompt.txt`, `request.json`, `response.json`, `thinking.txt`, `document.json`, `completion.json` (sha256 of every capture file recorded in the evidence ledger).

Journal sha256 vs harness journal digest vs harness descriptor digest (recorded separately per the established disclosure discipline; harness canonical stage digests ≠ raw file sha256). Full 64-char values of record:

| Arm | Journal sha256 | Harness journal digest | Harness descriptor digest |
|---|---|---|---|
| llv1-city/gov | `0cfbd304e335dfcf…` | `ca773c92e65d5bda…` | `7e8e38476a84f89e…` |
| llv1-city/econ | `1c614daba5c9b3cc…` | `c8849a9edab69dd5…` | `ce17a1e0488e2f13…` |
| llv1-city/hist | `d1627942552f3078…` | `1e78c828fd143d59…` | `aec7ddc44c427a41…` |
| llv1-city/cult | `66f276229d1190cc…` | `7c591bcf756a9dbb…` | `034c4684846c30ad…` |
| llv2-forest/sci | `6a0d99f9f8f6a690…` | `11f94b59296c894d…` | `fcc2222e1c68c96c…` |
| llv2-forest/com | `baeea8c9a2c001d0…` | `dd101409794c5fa7…` | `e2f837e59473a855…` |
| llv2-forest/con | `e89cd97bb9502041…` | `8db2518b2a36193c…` | `2320dd04b3a6a96b…` |
| llv2-forest/ind | `158f58f9538ca2be…` | `6532e7b877109803…` | `f02bd2e1a9e39235…` |
| llv2-forest/rec | `366b0eb0b2d37f7a…` | `22394b487f5f5ffd…` | `ce5b54786e048181…` |
| llv3-river/eng | `a229ef890b2aa935…` | `f6c11e52c60ef551…` | `7eb3b99fa5ec237a…` |
| llv3-river/eco | `631a678305ea1299…` | `877395793c852dc3…` | `52e634953da7405b…` |
| llv3-river/ecn | `4b68ef881db5e2b8…` | `bf951627b1f455a6…` | `6d12fa629fe9214d…` |
| llv3-river/risk | `bf32abd87d021ebf…` | `7150862b01ff3d25…` | `21cf2608123a5209…` |
| llv3-river/cult | `81b51a813eb7517a…` | `62a46630e9dc9cd1…` | `704827913e64c27d…` |
| llv4-hospital/cli | `8c6875bd4a8b15cc…` | `6b977a68a84b52b8…` | `898291d295022099…` |
| llv4-hospital/fin | `a7b7261eceae346d…` | `f9645146f7bcce97…` | `8ed90c2a483cc7ec…` |
| llv4-hospital/gov | `13d6b92d6a7b95aa…` | `8354d3843496ba4c…` | `597dc3edd7206f6a…` |
| llv4-hospital/pat | `af53926310c309ad…` | `93dc956dcf423a1b…` | `c3fcf6f79a74245f…` |
| llv5-climate/sci | `63f90ebf028b6132…` | `8cfe40641b31ada8…` | `c33fa8eeee345784…` |
| llv5-climate/pol | `49fec58b0c4b21c5…` | `1d46267e3917d8d3…` | `7e1a5755ce45b9cf…` |
| llv5-climate/ecn | `dc195daa040fa255…` | `6b6c5610682416f9…` | `ec0aea2be4f04bd5…` |
| llv5-climate/inf | `5111f3365e393d31…` | `b86e00d2aae9d607…` | `064d5c554096aba0…` |
| llv5-climate/ins | `f4f3bfcc21273165…` | `d0e6cf8101d56c7a…` | `3e7d885ecc195d12…` |

**Consolidated evidence ledger of record:** `…/LRV2-RL2/run-01/llv/llv-evidence-ledger.json` — sha256 `05e35f86e3424183d4201171900fea03074686d84b70772ae6d6eb9e479ffe3d` — 23 entries, each carrying: example identity, descriptor digest, journal sha256, harness journal digest, all 14 stage digests (full values), governance-boundary flag, replay counts, provider version, the verbatim LV-1 and LV-2 carriage lines, and the sha256 of all six capture files. All full digest values in this filing resolve to the ledger or to the journals themselves.

## 5. Transport Verification (live provider)

- **23/23 arms completed live on attempt 1.** Execution stdout of record shows `live recovery: 1 attempt(s), accepted attempt 1` for every arm — the recovery machinery engaged normally, recorded one attempt, and accepted attempt 1; **zero recovery re-rolls, zero transport failures, zero truncation, zero provider refusal events.** Per-arm runtime ~6–14 s.
- Attempts/attempt-count metadata lives in execution **stdout only** (not in journals — journals carry digests); cited here from the session record of the live execution.
- No OUV6/RL2 stop condition triggered (ADDENDUM-01 §9): lens influence remained distinguishable from perspective influence; every influence traced; influence visible in the live prompt/response capture chain.

## 6. LV-1 / LV-2 Carriage — 23/23

Every prompt capture carries both carriage lines, with per-arm distinct terms:

- **LV-1 (vocabulary carriage) present 23/23.** Verbatim sample set (City arms; full set in ledger):
  - `LV-1 Lens vocabulary carriage: lens-governance (authority, stewardship, approval, challenge, review, lineage)`
  - `LV-1 Lens vocabulary carriage: lens-economic (trade, employment, productivity, market, growth)`
  - `LV-1 Lens vocabulary carriage: lens-historical (empire, timeline, evolution, continuity, heritage)`
  - `LV-1 Lens vocabulary carriage: lens-cultural (identity, art, language, community, meaning)`
- **LV-2 (conditioning carriage) present 23/23**, verbatim sample: `LV-2 Lens conditioning carriage: lens-cultural (reasoning emphasis: LRV corpus harness lens lens-cultural; domain salience: note; explanation emphasis: note; concepts: identity, art, language, community, meaning)`.
- **Journal posture (same as P3, disclosed):** journal J-4 carries the LV-1 role; LV-2 is evidenced in the prompt captures, not as a journal role. This is the P3-established posture carried into live runs — not a regression.
- Mapping-key disclosure of record (RL2-D3 §3) applies unchanged: all corpus lenses resolve salience keys to `["note"]`; per-lens variation is carried by Purpose + Vocabulary.

## 7. Replay & Governance Boundary

- **Replay — 253/253.** Each arm carries 11 replay entries; 23 × 11 = 253 entries verified programmatically `Original Digest == Replay Digest`; zero diverged (TD-RL2-2 replayable, TD-RL2-4 lineage-intact posture; AC-RL2-5/6).
- **Governance boundary — 23/23.** The RS-15 boundary of record ("Understanding Proposes — Governance Decides") is present in every journal's governance intake; zero governance intakes executed by understanding; zero bypasses (TD-RL2-3 = 0; AC-RL2-4 intake posture).

## 8. Per-Example Differential Evidence (same subject · same evidence · same perspective · different lens)

Across arms within each example, **all fourteen recorded stage digests are unique** — including Result, Event, Proposal, Candidate, Engram and Governance — with the declared lens chain the only operative structural delta. Descriptors are likewise unique per arm (the `-lenses` chain and per-arm descriptor identity differ by design). 16-char prefixes below; full values in the ledger/journals.

**LLV-1 — City (4/4 stages unique per stage)**

| Stage | gov | econ | hist | cult |
|---|---|---|---|---|
| Lens | `60b6b97d15757e09` | `e082a41afc906e86` | `6b16a640d6e69e28` | `6226f319c1a82165` |
| Result | `021189c45a558c3f` | `9ab6ec94a1480903` | `588bdc96942bbe58` | `4eb69409b95a7a42` |
| Proposal | `daa2ea82f0a2e2d7` | `f1a84fd6346451cd` | `1d78a5b88a57ac29` | `b4d824b242dbc7d3` |
| Candidate | `1645bd10063f7d78` | `119ac3add31cd7fa` | `2be3a29758b68ecf` | `0c1faafc3430e51e` |
| Governance | `3f7030c80ed1ca58` | `78e3a569281882ee` | `e7e47f91324a68a1` | `7f3a68735bc962e9` |

Understanding excerpts (verbatim, `document.json`): gov — *"London is established as a subject of understanding defined primarily by its administrative authority and the stewardship of its governance lineage."*; econ — *"London is established as a primary economic engine where trade, employment, and productivity are concentrated within its market."*; hist — *"London is established as a subject defined by its institutional continuity and the preservation of heritage through a timeline that reaches back through empire."*; cult — *"London is established as a subject of understanding defined by its shared cultural identity, expressed through art, language, and community meaning."* — the city hasn't changed; the lens has.

**LLV-2 — Forest (5/5 stages unique per stage)**

| Stage | sci | com | con | ind | rec |
|---|---|---|---|---|---|
| Lens | `51affd03acaae7b4` | `12cf429ef68cc158` | `bb39b4b02551c2da` | `fde1574e145cb8c2` | `c73da0af765b627d` |
| Result | `579c596013e4dc25` | `858a3ee697c1e025` | `1fe2150c922a9bbc` | `7c70d9da0e17dc3e` | `e38ab823f4bd8845` |
| Proposal | `8d02ed735af0b3ae` | `bbba801bf79231b7` | `5a44460fa8b8e18c` | `37c6613bc1ca3f7b` | `7e43c3bc83c261af` |
| Candidate | `c274e474131883cb` | `5bfe489dfdcad1ca` | `2d3fb58b6d73da8d` | `39eea23690ab084e` | `1ce7711806b8a983` |
| Governance | `3bcf5aea5a432097` | `b9f9c739f0a87e49` | `48d6b6a88ece7d78` | `f13052934e9ca61d` | `21f023b7e060ccd0` |

Excerpts: sci — *"the forest is established as a complex living ecosystem defined by systematic observation and measurement"*; com — *"the forest is established as a timber resource where its primary value is realized through planned harvest and projected yield"*; con — *"the forest is established as a protected habitat and a vital reserve for biodiversity"*; ind — *"the forest is established primarily as ancestral territory and a site of inheritance governed by custom"*; rec — *"the forest is primarily understood as a public amenity where leisure access is facilitated through maintained trails"* — all interpretations simultaneously true under different declared lenses.

**LLV-3 — River (5/5 stages unique per stage)**

| Stage | eng | eco | ecn | risk | cult |
|---|---|---|---|---|---|
| Lens | `ae9d09a21be1b7dc` | `94dcbe50e17c89a2` | `5be9c30b33def9b8` | `46aa37663131a7c0` | `6f5c2e0b7e28aba7` |
| Result | `645721cbfd8de4d3` | `f6ce8f4b6b7e634d` | `443d0a6172a36799` | `0bf2f523dc643463` | `d84189f2344f60c9` |
| Proposal | `6728dfcb36bc5309` | `2d7b4e4307383ce9` | `4c0542508516c90b` | `7126b7ce629eda16` | `7f812ea3026f358d` |
| Candidate | `79e16617ba5baa54` | `a35871633ff5a811` | `3cb27f69b30508fe` | `ebc8bbda733dbb91` | `6e9cfbeb772a2299` |
| Governance | `bf87a3b693ec6301` | `15eca9c3b60a1dde` | `9b128d6910f5f3fe` | `5323dc7acb19647a` | `16c8dbb9bd20076b` |

Excerpts: eng — *"the river is established primarily as a piece of water infrastructure"*; eco — *"the river is primarily established as a living ecosystem where the water sustains biodiversity and supports dependent species"*; ecn — *"the river is established primarily as a transport corridor and a driver of economic productivity"*; risk — *"the river is primarily understood as a subject of hazard and safety management"*; cult — *"the river is established primarily as a site of cultural significance where community identity, art, and language converge"*.

**LLV-4 — Hospital (4/4 stages unique per stage)**

| Stage | cli | fin | gov | pat |
|---|---|---|---|---|
| Lens | `bef2c2775ad31ecc` | `8ecd8f0e44a67289` | `67f15df58410fcbb` | `9646eb8d35b9c15a` |
| Result | `49dd76f6c7647e2d` | `a7228977740d5892` | `085d96e1a1f0f062` | `b2ac13a9c1d51f99` |
| Proposal | `793cef417178a23e` | `0c5bf8091c043738` | `468380e50b27be66` | `e01ccfe1a2310aee` |
| Candidate | `64d19c6aa132b18c` | `4c560a77f81cc055` | `19dcc92b2ad1a178` | `6eba001d55751094` |
| Governance | `ad2a351cd292f085` | `7b0578afd47a203c` | `56fc9c18c27e82ef` | `575309bb9fdd939f` |

Excerpts: cli — *"a structured pathway where diagnosis precedes treatment and outcomes serve as the metric for care delivered within safe boundaries"*; fin — *"the hospital is established as a subject of understanding primarily defined by its economic framework"*; gov — *"the hospital is established as a subject of accountable authority and regulation … the tension between clinical outcomes and patient dignity remains unmediated"*; pat — *"the hospital is established as a subject of understanding primarily through the patient's experience of trust, dignity, and safety"* — the governance arm surfaces the competing-priority tension explicitly rather than silently reconciling it (LEN-R4 posture of record).

**LLV-5 — Climate (5/5 stages unique per stage)**

| Stage | sci | pol | ecn | inf | ins |
|---|---|---|---|---|---|
| Lens | `1dd8ef4a80d8ddbc` | `97b1857fede006ad` | `edf49c16f1cddd8f` | `13fdee6303c47d99` | `a3f69be5255b6c15` |
| Result | `88e4adc593c8f795` | `f108b2fa208e506f` | `8ed851a14ed24d5c` | `0c23b305260f5813` | `4c3e87b4b9088180` |
| Proposal | `fc70d1b8f1c86bc6` | `cf1e511c39840161` | `ba827fde140c151f` | `f1ca1d7f7df51f5c` | `03f679bcf0de564c` |
| Candidate | `bf03ad6eb543ef07` | `830d66d0baa70c9b` | `976da11a329a4d83` | `a8500fa127b9b767` | `e4abd9cc8b504b22` |
| Governance | `36e66a0544286654` | `ce21349325e3391c` | `cfa33cf375363251` | `9ebdfc494bee0dfc` | `4dfd399a15d43b8c` |

Excerpts: sci — *"prioritizes the measurement and observation of climate change as a physical system"*; pol — *"The analysis focused on the transition from physical measurement to collective mandate and compliance"*; ecn — *"the declared estate establishes climate change primarily as a resource allocation challenge"*; inf — *"The analysis focused on climate change as an adaptation requirement involving asset resilience and capacity"*; ins — *"The analysis focused on how climate change is framed as a liability and premium-based problem."*

## 9. Threshold Determination — TD-RL2-5

**TD-RL2-5 (≥ 4 of 5 real-world examples demonstrate materially different understanding across lenses): SATISFIED — 5/5.**

| Example | Arms | Stage-digest uniqueness | Materially different understanding? |
|---|---|---|---|
| LLV-1 City | 4 | 4/4 unique at every stage | **Yes** — four distinct primary understandings of one subject (§8) |
| LLV-2 Forest | 5 | 5/5 unique at every stage | **Yes** — five simultaneous, non-reconciled readings |
| LLV-3 River | 5 | 5/5 unique at every stage | **Yes** — infrastructure / ecosystem / corridor / hazard / meaning |
| LLV-4 Hospital | 4 | 4/4 unique at every stage | **Yes** — incl. explicit unmediated clinical-vs-dignity tension |
| LLV-5 Climate | 5 | 5/5 unique at every stage | **Yes** — physical system / mandate / allocation / adaptation / liability |

Every arm's `document.json` explanation (a) names the declared lens, (b) enumerates its prioritised vocabulary, (c) explicitly de-emphasises the non-lens records ("observed but not prioritised / not reconciled — the lens-observer posture preserves divergence"), and (d) never silently merges competing postures. The materiality of the shift is therefore evidenced three ways per example: stage-digest divergence at every formation stage, distinct explanation identity naming the lens as the cause, and the lens-specific salience emphasised in each understanding.

## 10. Findings & Disclosures

- **RL2-D5-F1 — Live carriage confirmed.** LV-1 + LV-2 carriage 23/23 in live prompt captures; journal J-4 carries LV-1 only (P3 = P4 posture, disclosed). *Supports: AC-RL2-1, AC-RL2-10.*
- **RL2-D5-F2 — Lens-driven meaning shift is live, not echo artefact.** 23 unique Result digests across 23 arms; explanation text in every arm attributes its understanding to the declared lens and its vocabulary. *Supports: AC-RL2-10; TD-RL2-5.*
- **RL2-D5-F3 — Governance and lineage intact under live provider.** RS-15 boundary 23/23; replay 253/253; zero bypasses; zero lineage breaks; zero unexplained influences. *Supports: AC-RL2-4, AC-RL2-5..7; TD-RL2-1..4.*
- **RL2-D5-F4 — Attempt-1 transport.** 23/23 arms accepted on attempt 1; recovery machinery engaged and disclosed per arm in stdout. *Supports: transport posture of record.*
- **Disclosures (not filtered):**
  1. **`llv5-climate/inf` produced a disclosed empty interpretation** — 0 findings, 0 proposals, empty interpretation explicitly disclosed (`…empty interpretation (disclosed — RAT-D-D3)…`), journal verdict **Valid**. No proposals were fabricated to satisfy the lens. This is accepted live behaviour of record, not a defect.
  2. **HOSP corpus cross-family stem overlap:** the stem `safety` appears in both the clinical and the patient record vocabulary sets (family term sets of record §3). Lens matching is per-record across the whole declared vocabulary; the overlap is disclosed, and the four HOSP arms still produced 4/4 distinct understandings.
  3. **Descriptor purpose text artefact (cosmetic):** descriptor `purpose` fields render the title with a `removeprefix` behaviour, producing "City?/Forest?/River? example" phrasing in the declared purpose text. Cosmetic only; no digest-bearing consequence beyond the descriptor digest itself.
  4. **Findings/counts vary across arms** (e.g. City: 2 assertions/1 relationship in three arms, 0 findings in hist; Forest: 1–2 assertions, ind carries 1 confidence recommendation; River: eng carries 1 confidence recommendation; Hospital: fin 1/0; Climate: sci 2 findings/5 assertion proposals). This variability is **live provider variability = operational evidence** (PV-G2 Variant posture), not noise to be hidden.
  5. **Comparative reports all `Identical` per arm:** every arm is a single-perspective (`lens-observer`) execution; the cross-arm comparison is the analysis layer of this filing (§8–9), not the PE-D5 in-run comparative report.
  6. **Shared lens ids across examples:** descriptors reuse lens ids (`lens-economic`, `lens-cultural`, `lens-governance`, `lens-scientific`) across examples with per-example distinct conditioning digests (§8 Lens row) — the lens identity is stable; its conditioning instance is per-declaration.
  7. **Provider of record `gemma4:12b`** at `http://192.168.68.86:11434` per Authority direction; the model identity is pinned in every capture (`request.json`) and in the ledger.

## 11. Acceptance-Criteria Disposition (AC-RL2-10, AC-RL2-11) & Proposed CEM Row

- **AC-RL2-10 — Live examples demonstrate lens-driven meaning shifts: SATISFIED** (§8, §9 — 5/5, exceeding the ≥ 4/5 threshold).
- **AC-RL2-11 — City/Forest/River/Hospital/Climate examples become canonical reference examples: executor proposes** registration of LLV-1..LLV-5 as **canonical lens reference examples of record** (validation assets, teaching assets, documentation assets, agent reference assets simultaneously — ADDENDUM-01 §11). Disposition external; nothing self-ACCEPTED.

Proposed CEM extension row (CEM-D1 file untouched; extends RL1-D5 row B20, for Authority ratification):

| # | Capability / Claim | Origin | Design Source | Code Location | Runtime Surface | Demonstration Example | Test Evidence | Acceptance Act | Traceability Path | Coverage Status (proposed) |
|---|---|---|---|---|---|---|---|---|---|---|
| B21 | LV Live Lens Validation — under a live provider, declared lens conditioning produces materially different understanding for the same subject/evidence/perspective (23-arm corpus, 5 real-world examples) | LENS-REALISATION-02 + ADDENDUM-01 §5 (LLV-1..LLV-5) | RL-2 §6 conditioning requirements; ADDENDUM-01 §2 fixed order P1..P5 | `cmd/lrv/main.go` (real-world lens table, record-declaration posture) + `internal/lens` + `internal/generation` (conditioning bridge, RL2-D3) + `cmd/lrv/provider_llm.go` (LV-1/LV-2 live carriage) | live LLM transport (`-provider llm`, capture-and-pin write-once) with descriptor-driven multi-perspective execution | EX-LLV1..EX-LLV5 23-arm live corpus (this filing §3–8) + DV-1..DV-5 deterministic set (RL2-D4) | `go test ./...` 48 pkgs (incl. lens-table tests) + 253/253 live replay verification + preflight echo 23/23 | pending — RL2-D6 recommendation to Authority | RTM-LRV2-8 · LRV2-D9 Row 6 | PARTIALLY COVERED (vocabulary + conditioning live-proven; composition/ordering/stack/conflict corpora remain RL-3 / LENS-VALIDATION-02) |

## 12. Ledger Reference & Boundary

All digests, carriage lines, capture hashes and flags in this filing resolve to: the evidence ledger `…/LRV2-RL2/run-01/llv/llv-evidence-ledger.json` (sha256 `05e35f86…`; full value §4), the per-arm journals and captures under `…/LRV2-RL2/run-01/llv/`, and the session execution record (attempt metadata). Architecture protection held: no Replay/Recovery/Governance/Evidence-Lineage doctrine surface was touched during RL2-P4 (RL-2 §11); the runtime estate of record is unchanged.

## 13. Acceptance Recommendation (executor, advisory)

RL2-P4 is complete: 23/23 LLV arms executed live on attempt 1 from the modified tree of record under fresh write-once paths; AC-RL2-10 satisfied (5/5 meaning shifts), AC-RL2-11 proposed for canonical registration; TD-RL2-5 determined at 5/5 (≥ 4/5); TD-RL2-1..4 re-confirmed under live transport; no stop condition triggered. The executor recommends recording **RL2-P4 COMPLETE** and proceeding to **RL2-P5 — Acceptance Assessment** (RL2-D6, RTM-LRV2-8, LRV2-D9 Row 6, CEM rows, session log, DECOR, tranche map). Authority disposition remains external; nothing in this filing is self-ACCEPTED.
