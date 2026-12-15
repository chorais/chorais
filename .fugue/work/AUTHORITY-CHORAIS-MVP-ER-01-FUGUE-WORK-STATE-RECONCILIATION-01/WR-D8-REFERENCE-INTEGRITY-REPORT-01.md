# WR-D8 — Reference Integrity and Migration Impact Report

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-FUGUE-WORK-STATE-RECONCILIATION-01 (§12)
**Authority:** figurativelycthulhu · **Executor:** Zed · **Date:** 2026-12-15
**Data:** `WR-D8-reference-counts-01.json` (mechanical citation counts per top-level directory across `.fugue/history/`, `.fugue/state/`, `.fugue/future/`, `.fugue/programmes/`, `docs/`).

## 1. Measured citation counts

| Top-level entry | Citations | Interpretation |
|---|---|---|
| `REGISTRY-ARCHITECTURE/` | 195 | Highest-density population; deeply woven into authoritative records |
| `adr-candidates/` | 103 | ADR lifecycle citations (candidates, promotion records, dispositions) |
| `tranche-candidates/` | 95 | ECOS-F candidate/tranche references |
| `adr-extraction/` | 30 | ECOS-F extraction citations |
| MVP commission dirs (each) | 1–9 | Every MVP population is cited at least once |
| `WS3-COMMISSIONING-INPUTS/` | 1 | Consumed inputs; single citation |
| `tmp-wsb5-preserve/` | 1 | Single legacy citation |
| `semantic-matrix-capture.txt` | (ECOS-cited) | Reproducibility corpus citation |
| `README.md`, `.DS_Store` | — | Governance surface / artefact |

**Finding R-1 (matches WR-D1 F4):** No population is unreferenced. Every relocation therefore invalidates at least one citation unless mapping is provided.

## 2. Reference classes observed

| Class | Examples | Breakage mode |
|---|---|---|
| Relative-path references from history/state records | `../work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-*/…` | Move changes resolution path silently |
| Programme-history links | closure dispositions citing evidence corpora | Evidence chains become unverifiable |
| ADR references | candidate history, promotion evidence | CM-lifecycle traceability broken |
| FCQR references | concern records citing commission deliverables | Closure criteria lose their evidence |
| Digest references | WR-D2 directory digests; XM8 manifest digests | Digest re-verification becomes impossible at old paths |
| Test/script dependencies | parser baselines, fixture scripts in evidence dirs | Reproduction of accepted results fails |

## 3. Mandatory reference-migration plan (for any future move)

Any relocation act SHALL include, per affected population:

1. **Frozen inventory citation** — cite WR-D2 manifest digest for the population as the preservation baseline.
2. **Reference inventory** — enumerate every citing record (mechanically derivable from the WR-D8 JSON).
3. **Redirect mapping** — an additive, attributable mapping file (old path → new path) placed at an authorised location; historical documents are **not rewritten** (Commission §12).
4. **Digest re-verification** — post-move recompute of population digests proving content immutability (WR-18 repeatability).
5. **Spot verification** — a sample of citations re-resolved through the mapping.

Historical documents SHALL NOT be edited merely to repair paths; the mapping mechanism is the authorised repair.

## 4. Inventory-baseline staleness observation

`.fugue/work.txt` (the Commission §4 inventory baseline, repo-level, **outside** `.fugue/work/`) records "97 directories, 951 files"; observed 2026-12-15: 43 top-level entries / 954 files + `__pycache__` (2 bytecode files). Drift is fully explained by post-snapshot commission directories (WS3-XM8-REFREEZE, WS3-FCQR, WS3-CLOSURE-DISPOSITION, this commission's dir). Recorded as observation F6/WR-D1 — **not modified by this assessment** and not treated as a conflict.

## 5. Conclusions

- RI-1: No move can be executed safely without the §3 mapping discipline; this is why every action in WR-D11 is **after-act** with mapping as a precondition.
- RI-2: REGISTRY-ARCHITECTURE (195×) and adr-candidates (103×) are the two populations where relocation risk is highest; the former routes through D-ACT-2, the latter is proposed **RETAIN IN WORK** with no move at all.
- RI-3: Reference integrity is currently intact — nothing has moved, nothing is broken (WR-14 verified).
