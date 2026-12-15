# WR-D7 — Cross-Programme Placement Assessment

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-FUGUE-WORK-STATE-RECONCILIATION-01 (§8)
**Authority:** figurativelycthulhu · **Executor:** Zed · **Date:** 2026-12-15
**Mandatory restrictions applied (§8):** no closed programme reopened; no uncommissioned tranche treated as active merely because its artefacts exist; every proposed destination supported by an existing authoritative ownership record.

## 1. Placement assessment by cross-programme population

| Population | Files | Owner of record | Proposed destination (existing Fugue location) | Authority requirement | Risk |
|---|---|---|---|---|---|
| `REGISTRY-ARCHITECTURE/` | 50 | REGISTRY-ARCHITECTURE (**FORMALLY CLOSED 2026-11-26**) | Its programme-history records under `.fugue/history/REGISTRY-ARCHITECTURE/` — via the closed programme's own governance | **Owner-governance act** (D-ACT-2); the 195 citations must be reference-mapped | Incorrect treatment could either reopen closed-programme questions or orphan its working corpus |
| `adr-extraction/` | 11 | ECOS (ECOS-F:01..09 material) | ECOS-F programme history (Tranche-1..9 records) | Transfer act with ECOS owner approval (D-ACT-2) | Low — historical material, 30 citations |
| `tranche-candidates/ECOS-F-15/` | — | ECOS (F:15 CLOSED 2026-12-07) | ECOS-F Tranche-15 records | Transfer act (D-ACT-2) | Low |
| `tranche-candidates/ECOS-F-16/` | — | ECOS (F:16 CLOSED 2026-12-10) | ECOS-F Tranche-16 records | Transfer act (D-ACT-2) | Low |
| `tranche-candidates/ECOS-F-17/` | 2 | **ECOS — ECOS-F:17 ACTIVE (opened 2026-12-10)** | **RETAIN IN WORK** — active working material of the live tranche; final disposition belongs to ECOS owner governance | None proposed by this assessment | High if mishandled — do not retire or transfer while F:17 is live |
| `tranche-candidates/DEMO-AL-MINI-1-chord-visualise-mermaid.md` | 1 | DEMO-ALIGNMENT (candidate; tranche not observed opened) | RETAIN pending owner confirmation | Hold for clarification (D-ACT-2 rider) | Low |
| `semantic-matrix-capture.txt` | 1 | ECOS (ECOS-F:5:1 invariant corpus, rev 11) | ECOS-F Tranche-5 reproducibility records — preserve with digest | Transfer act (D-ACT-2) | Medium — corpus cited as reproducibility evidence |
| `tmp-wsb5-preserve/` | 1 | ECOS (ECOS-F:13, WS-B-5 PRESERVED 2026-12-04) | Retire candidate — see WR-D9 | Retirement act (D-ACT-3) | Low — single citation, superseded helper |

## 2. MVP-owned populations — placement within CHORAIS-MVP-ER

All 34 MVP commission directories belong to CHORAIS-MVP-ER-01 (WR-D3 §2). Their proposed destination — **for the Authority to decide**, not this assessment to execute — is the programme-history preservation mechanism used for accepted commissions. The placement matrix is consolidated in WR-D10.

## 3. §8 restriction verification

| Restriction | Verification |
|---|---|
| No closed programme reopened | REGISTRY-ARCHITECTURE remains CLOSED; proposals route through its records, not its "activity" |
| No uncommissioned tranche treated as active | DEMO-AL-MINI-1 remains a **candidate** (W-I pending owner confirmation); ECOS-F-17 treated as active **because the ECOS state domain records it as active**, not because its files exist |
| No programme-closure bypass via working directory | No proposal moves anything *into* any programme's working state; every proposed destination is an existing history/state location |
| Destination supported by ownership record | Every row's owner verified against `.fugue/state/` domains and `.fugue/programmes/INDEX.md` |

## 4. Conclusions

- XP-1: All cross-programme populations route through a **single consolidated transfer act** (D-ACT-2) with owner approval per programme — not dozens of separate proposals (per the Authority's stated preference).
- XP-2: `tranche-candidates/ECOS-F-17/` is the one population this assessment explicitly **holds out of scope for any action** — it is live ECOS working material.
- XP-3: REGISTRY-ARCHITECTURE transfer is the highest-citation (195×) move in the estate and therefore requires the fullest reference-mapping treatment of any population (WR-D8 §3).
