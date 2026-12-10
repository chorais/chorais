# LRV2-D9 — Operational Realisation Crosswalk

Status: CANDIDATE — never self-ACCEPTED; disposition belongs to the Authority.
Parent acts: AUTHORITY-ECOS-F-16-LRV2-COMMISSION-01 (New Deliverable § New Deliverable LRV2-D9);
AUTHORITY-ECOS-F-16-LRV2-OUV-4-01-RUN-01 §13 (populate for Model-1 Exchange Fabric).
Role: this file is the implementation precursor to the full D9 and to the
LRV2-P2-IMPLEMENTATION-LEDGER requested before OUV-1 began (Authority review of P2 readiness).
It is seeded now with evidence available through OUV-4 run-01 and will be extended after
OUV-5 and OUV-6 run. Rows are populated from real filed evidence only.

Required columns: WS-F Model · Code Realisation · Operational Scenario · Evidence Pack · Acceptance Criteria · Traceability Reference.

---

## Row 1 — Model-1 Exchange Fabric

| Column | Record |
| --- | --- |
| WS-F Model | WSF-D7-OD1 (disposition IMPLEMENT IN LATTICE; LRV2 is realisation authority). Attribution also to WSF-D3 Distributed Fabric Model, WSF-D4 Knowledge Exchange Matrix, WSF-D5 Operational Governance Model, WSF-D6 Cross-Service Replay & Recovery Analysis, Tranche-15 governance & evidence-lineage foundations (AC-LRV2-21). |
| Code Realisation | `lattice/internal/exchange/exchange.go`, `lattice/internal/exchange/import.go` (+ `exchange_test.go`); executable surface `lattice/cmd/lattice-exchange/main.go`. Implementation mtime of record: 15:37–15:38, preceding all OUV-4 run-01 evidence (22:35–22:40). |
| Operational Scenario | OUV-4 run-01 matrix OUV4-M1..OUV4-M10 — all executed, all PASS, zero stop conditions (OUV4-S1..S6, STA-1..STA-5 NOT TRIGGERED). Participants S1/Srv1 (origin steward, fs estate) and S2/Srv2 (receiving steward, sqlite estate) only; no additional participants. |
| Evidence Pack | `lattice/tests/results/ECOS/ECOS-F/Tranche-16-Operationalisation-Validation/LRV2/OUV-4/run-01/` — execution-gate.yaml, ouv4-run-01-record.yaml, seeds/, estates/ (s1-fs, s2-sqlite, refusal-receiver), exchange-points/ (xp-m1-s1-to-s2, xp-m2-export [clean, never imported], xp-m2-tampered, xp-m3-gate-refusal, xp-m9-s2-to-s1), scenarios/m1..m10, matrices/ouv4-sa1 + ouv4-sa2, variance-ledger/ouv3-d1-extension.yaml, reports/ouv4-d1..d9. |
| Acceptance Criteria | AC-LRV2-48..60 assessed against run-01 evidence; AC-LRV2-61 (Addendum-01) remains operative; AC-LRV2-62..70 assessed via M7/M8/M9/M10 and SA-1..SA-5 checks. TD-LRV2-19/20/21 = 4/4 = 100%; TD-LRV2-22/23/24 = 0 (all CANDIDATE of record). |
| Traceability Reference | RTM-LRV2-1 (`lattice/tests/results/.../LRV2/rtm-lrv2-operational-lineage.yaml`); session-log §28; registry caps-chain refresh 421. |

Key digests of record (Model-1): sun-star origin `02e77f52…fdea` · disease-micro `b070c41c…a734` · antibiotics XCHG-003 `55264512…0e8c` · sun-fusion XCHG-004 `941c8ac3…abf8` · M2 tampered post-sha `e5363d82…da1e` · M3 composed vacuous artefact `50768746…8e25`.

---

## Row 2 — Persistent Understanding (OUV-1)

| Column | Record |
| --- | --- |
| WS-F Model | WS-F operational-model input + accepted Tranche-15 foundations (replay doctrine, evidence lineage); LRV2-D2 corpus OUV-1. |
| Code Realisation | `lattice/cmd/lattice` persist subcommand (`go run ./cmd/lattice persist` from lattice root; invocation form recorded in run-01 evidence). |
| Operational Scenario | OUV-1 run-01 — persistence, restart, reload, continuation, lineage preservation against `lrv2_ouv1_estate`. |
| Evidence Pack | `lattice/tests/results/.../LRV2/OUV-1/run-01/`. |
| Acceptance Criteria | AC-LRV2-6 (persistence does not invalidate lineage), AC-LRV2-23 (knowledge remains explainable after restart/reload). TD-LRV2-7 = 0 unexplained persistence transitions (CANDIDATE of record). |
| Traceability Reference | RTM-LRV2-2. |

---

## Row 3 — Knowledge Evolution Under Change (OUV-2)

| Column | Record |
| --- | --- |
| WS-F Model | Accepted Tranche-15 foundation — Knowledge Evolution Model; WS-F operational-model input; LRV2-D2 corpus OUV-2. |
| Code Realisation | `lattice/internal/evolution/` (record.go, execute.go, foundation.go, request.go, outcome.go). Evolution machinery frozen before evidence run; session-log records "no code modified during the evidence run". |
| Operational Scenario | OUV-2 run-01 — EV-1 new evidence, EV-2 extension, EV-3 refinement, EV-4 operational evolution recording, EV-5 historical lineage inspection against the established long-lived estate. |
| Evidence Pack | `lattice/tests/results/.../LRV2/OUV-2/run-01/`. |
| Acceptance Criteria | AC-LRV2-2, AC-LRV2-3, AC-LRV2-5, AC-LRV2-15, AC-LRV2-21, AC-LRV2-22. TD-LRV2-3/4/5 = 0 unexplained mutations / 0 lineage breaks / 0 governance bypasses (CANDIDATE of record). |
| Traceability Reference | RTM-LRV2-3. |

---

## Row 4 — Provider Diversity (OUV-3)

| Column | Record |
| --- | --- |
| WS-F Model | LRV2-D1-OD2 disposition APPROVED (four-provider matrix); accepted Tranche-15 foundations — perspective conditioning, confidence families. |
| Code Realisation | `lattice/cmd/lrv` provider execution machinery (clean-room reference instrument retained permanently per AUTHORITY-ECOS-F-16-LRV2-ADDENDUM-01; lrv mods 13:12–13:13 precede all OUV runs). |
| Operational Scenario | OUV-3 run-01 — provider diversity, provider failure, provider recovery, provider replacement across the approved matrix (gemma4:26b · gemma4:12b · gpt-oss:latest @ http://192.168.68.86:11434); PEX-1..PEX-10 protocol. |
| Evidence Pack | `lattice/tests/results/.../LRV2/OUV-3/run-01/`; OUV3-D1 provider variance ledger (extended under OUV-4 as variance-ledger/ouv3-d1-extension.yaml — 9 entries, 0 unclassified). |
| Acceptance Criteria | AC-LRV2-27..36, AC-LRV2-37..42. TD-LRV2-8..13 and TD-LRV2-14..18: 100% classified/traceable/explained; 0 drifts / 0 breaks / 0 unclassified (CANDIDATE of record). |
| Traceability Reference | RTM-LRV2-4. |

---

---

## Row 5 — Lens Vocabulary Realisation (RL-1)

Added 2026-12-10 under AUTHORITY-ECOS-F-16-LRV2-LENS-REALISATION-01-RL1 §4 (traceability
requirement: RTM · CEM · LRV2-D9). CANDIDATE of record; never self-ACCEPTED.

| Column | Record |
| --- | --- |
| WS-F Model | Lens Chain + Interpretive Eligibility Set (RS-5/RS-6; CEM-D1 B4; RTM-1 §B4) extended by AUTHORITY-ECOS-F-16-LRV2-LENS-REALISATION-01-RL1 (RL-1 Lens Vocabulary Realisation; ADDENDUM-01 runtime placement + non-LRV validation); sequencing per AUTHORITY-ECOS-F-16-LRV2-SEQUENCING-DETERMINATION-01. |
| Code Realisation | `lattice/internal/lens/vocabulary.go` (ResolveVocabulary — runtime owner); `lattice/internal/generation/provider.go:111-122` (Conditioning.LensVocabularies); `lattice/internal/generation/echo.go:202-235,270-290` (LV-1 carriage + notice/absence, gated `len(cond.LensVocabularies) > 0`); `lattice/cmd/lrv/main.go` (record declaration only); `lattice/cmd/lattice/understand.go` (operational surface). Implementation mtimes 2026-12-10T11:36–11:45+0000, all preceding the evidence runs (RB-2 gate; D-L3 echo.go amendment pre-run). HEAD `c071e980`. |
| Operational Scenario | RL-1 run-01 — LV-1 four-arm descriptor differential (No Lens / lens-governance / lens-operational / lens-preservation; single operative delta = lens chain) + RL1-O1 four-arm operational-surface run through `cmd/lattice understand` against a shared estate (ADDENDUM-01 §6/§7). |
| Evidence Pack | `lattice/tests/results/ECOS/ECOS-F/Tranche-16-Operationalisation-Validation/LRV2-RL1/run-01/` — lv1-d4-differential/ (4 descriptors, 4 journals, differential-analysis.yaml); rl1-o1/ (estate/ with FA-LENS Vocabulary-bearing records, estate-craft-journal.yaml, understand-*.txt captures, operational-surface-analysis.yaml); rtm-lrv2-7-lens-vocabulary-realisation.yaml. |
| Acceptance Criteria | AC-RL-1..14 (executor observation: all OBSERVED, CANDIDATE pending Authority ratification — RL1-D6). Replay/recovery/governance/lineage doctrine untouched; all replay entries Original==Replay. |
| Traceability Reference | RTM-LRV2-7 (`LRV2-RL1/run-01/rtm-lrv2-7-lens-vocabulary-realisation.yaml` — new append-only write-once file per RTM-LRV2-5 precedent); CEM-D1 extension rows proposed in RL1-D5 candidate (B4 remains the base row; LV-1 vocabulary conditioning recorded as proposed post-acceptance extension, CEM-D1 file itself untouched). |

---

## Row 6 — Lens Conditioning Bridge (RL-2)

Added 2026-12-10 under AUTHORITY-ECOS-F-16-LRV2-LENS-REALISATION-02 §7 (traceability
requirement: RTM · CEM · LRV2-D9). CANDIDATE of record; never self-ACCEPTED.

| Column | Record |
| --- | --- |
| WS-F Model | Lens Chain + Interpretive Eligibility Set (RS-5/RS-6; CEM-D1 B4; RTM-1 §B4) extended by AUTHORITY-ECOS-F-16-LRV2-LENS-REALISATION-02 + ADDENDUM-01 (RL-2 Lens Conditioning Bridge — the lens analogue of PC-02 Perspective Conditioning; fixed order RL2-P1..P5). Lens conditioning vocabulary-gated over declared FA-LENS records (binding rationale disclosed in RL2-D3 §3); architecture protection — Replay/Recovery/Governance/Evidence-Lineage Doctrine unaltered. |
| Code Realisation | `lattice/internal/lens/conditioning.go` (LensConditioning canonical projection; ResolveConditioning — vocabulary-gated fail-closed; ConditioningDigest); `lattice/internal/generation/provider.go` (Conditioning.LensConditionings; ProviderExecution.LensConditioningDigest; conditional digest line); `lattice/internal/generation/echo.go` (LV-2 trace + salience/absence notes + explanation disclosure); `lattice/internal/generation/proposal.go` + `candidate.go` (structured carriage + conditional digest lines); `lattice/cmd/lrv/main.go` (binding + real-world lens table + WithLensChain invocation — LC-5 closure); `lattice/cmd/lattice/understand.go` (operational surface); `lattice/cmd/lrv/provider_llm.go` (LV-LLM-1 closed — live LV-1/LV-2 carriage). HEAD `c071e980` (working-tree realisation disclosed per G-11/G-12); `go vet`/`go test` 48 pkgs clean before evidence (RB-2). |
| Operational Scenario | RL-2 run-01 — DV-1..DV-5 deterministic five-arm differential (single operative delta = declared lens chain; DV-5 via new descriptor EX-RL2-DISC, declared absence-disclosed posture) + RL2-O1 five-arm operational-surface run through `cmd/lattice understand` against a shared estate + LLV-1..LLV-5 live corpus (23 arms, gemma4:12b @ endpoint of record, capture-and-pin, execution salt EXECUTION-SALT-RL2-P4-2026-12-10). |
| Evidence Pack | `lattice/tests/results/ECOS/ECOS-F/Tranche-16-Operationalisation-Validation/LRV2-RL2/run-01/` — dv1-differential/ (5 descriptors, 5 journals + comparative reports); rl2-o1/ (estate/, estate-craft-journal.yaml, understand-<arm>.txt x5); llv/ (llv1-city..llv5-climate, llv-evidence-ledger.json sha256 05e35f86e3424183d4201171900fea03074686d84b70772ae6d6eb9e479ffe3d); rtm-lrv2-8-lens-conditioning-bridge.yaml. |
| Acceptance Criteria | AC-RL2-1..11 (executor observation: all OBSERVED, CANDIDATE pending Authority ratification — RL2-D6; AC-RL2-11 canonical registration of LLV-1..LLV-5 proposed, disposition external). TD-RL2-1..4 = 100%/0/0/0; TD-RL2-5 = 5/5 (threshold ≥ 4/5). All 308 replay entries (55 deterministic + 253 live) Original==Replay; RS-15 governance boundary 0 bypasses. |
| Traceability Reference | RTM-LRV2-8 (`LRV2-RL2/run-01/rtm-lrv2-8-lens-conditioning-bridge.yaml` — new append-only write-once file per RTM-LRV2-5/7 precedent); CEM-D1 extension row proposed in RL2-D5 §11 (B21 — LV Live Lens Validation; CEM-D1 file itself untouched). |

---

## Materialisation status note (updated 2026-12-10)

- OUV-5 Operational Recovery / RTM-LRV2-5 — materialisation ledger of record:
  `lattice/tests/results/ECOS/ECOS-F/Tranche-16-Operationalisation-Validation/LRV2/OUV-5/run-01/rtm-lrv2-5-operational-recovery.yaml` (accepted by AUTHORITY-ECOS-F-16-LRV2-OUV-5-DISPOSITION-01 §12). Full D9 row for OUV-5 to be added in the crosswalk update cycle.
- OUV-6 Governed Runtime Behaviour / RTM-LRV2-6 — materialisation ledger of record:
  `lattice/tests/results/ECOS/ECOS-F/Tranche-16-Operationalisation-Validation/LRV2/OUV-6/run-01/rtm-lrv2-6-operational-governance.yaml` (accepted by AUTHORITY-ECOS-F-16-LRV2-OUV-6-DISPOSITION-01). Full D9 row for OUV-6 to be added in the crosswalk update cycle.
- The master lineage estate `LRV2/rtm-lrv2-operational-lineage.yaml` remains untouched.

Per the ratified execution order, full D9 completion follows the LRV2 assessment cycle; this
file is seeded early under OUV-4 RUN-01 §13 and extended at crosswalk-update time (RL-1 Row 5
and RL-2 Row 6 added 2026-12-10). No acceptance criterion is self-declared satisfied by this document.
