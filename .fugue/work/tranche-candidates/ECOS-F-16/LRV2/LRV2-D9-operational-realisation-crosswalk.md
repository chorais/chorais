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

## Not yet populated (deliberate)

- OUV-5 Operational Recovery — no run yet; no row.
- OUV-6 Governed Runtime Behaviour — no run yet; no row.
- RTM-LRV2-5 / RTM-LRV2-6 correspondingly remain COMMISSIONED, NOT MATERIALISED in the RTM file.

Per the ratified execution order, full D9 completion follows D3..D6; this file is seeded
early only because AUTHORITY-ECOS-F-16-LRV2-OUV-4-01-RUN-01 §13 requires the Model-1 row now.
No acceptance criterion is self-declared satisfied by this document.
