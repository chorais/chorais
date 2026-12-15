# D2-D1: Receiving-Programme Authority Matrix

Commission: AUTHORITY-CHORAIS-MVP-ER-01-FUGUE-D-ACT-2-CROSS-PROGRAMME-DISPOSITION-01
Deliverable: D2-D1 (§7)
Executor: Zed · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01
Status: ASSESSMENT ONLY — NO TRANSFER EXECUTED

Governing disposition §2 authorises transfer *assessment* only; execution is HELD PENDING OWNER APPROVAL (gates D2-G2). This matrix records the verified owning programme and proposed receiving destination for each population, grounded in WR-D3/WR-D7 and current Fugue state inspection (2026-12-15).

| Population | Verified owning programme | Programme state (verified) | Proposed receiving destination | D2-G1 | D2-G2 (owner approval) |
|---|---|---|---|---|---|
| `REGISTRY-ARCHITECTURE/` (50 files) | REGISTRY-ARCHITECTURE | **FORMALLY CLOSED 2026-11-26** (state: `.fugue/state/REGISTRY-ARCHITECTURE/`; history: `.fugue/history/REGISTRY-ARCHITECTURE/` incl. `programme-charter.md`, `programme-completion-model.md`) | Its programme-history records under `.fugue/history/REGISTRY-ARCHITECTURE/`, via the closed programme's own governance | PASS | **PENDING** — closed programme; approval must come through its recorded owner-governance without reopening it (D2-G8) |
| `adr-extraction/` (11 files) | ECOS (ECOS-F:01..09 material) | ECOS programme ACTIVE; F:1..9 historically closed per ladder | ECOS-F programme history (Tranche-1..9 records) under `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/` | PASS | **PENDING** |
| `tranche-candidates/ECOS-F-15/` | ECOS (ECOS-F:15) | F:15 **CLOSED 2026-12-07** | ECOS-F Tranche-15 historical records | PASS | **PENDING** |
| `tranche-candidates/ECOS-F-16/` | ECOS (ECOS-F:16) | F:16 **CLOSED 2026-12-10** (AUTHORITY-ECOS-F-16-TRANCHE-CLOSURE-01) | ECOS-F Tranche-16 historical records | PASS | **PENDING** |
| `semantic-matrix-capture.txt` (1 file) | ECOS (ECOS-F:5:1 invariant corpus, rev 11) | F:5 historically closed | ECOS-F Tranche-5 reproducibility records, preserved with digest | PASS | **PENDING** — medium risk; cited as reproducibility evidence |
| `tranche-candidates/DEMO-AL-MINI-1-chord-visualise-mermaid.md` (1 file) | DEMO-ALIGNMENT (candidate; no opened tranche observed) | W-I — ownership unresolved | **UNDetermined** | FAIL (W-I) | **HELD FOR OWNER CONFIRMATION** (disposition §2) |
| `tranche-candidates/ECOS-F-17/` | ECOS (ECOS-F:17) | **OPEN · ACTIVE** (sole open ECOS-F tranche, opened 2026-12-10; confirmed in AT-05/AT-06 inspection) | **RETAIN IN WORK** — no transfer (disposition §2, §5) | n/a | n/a — excluded |

## Gate posture

- D2-G1 (owning programme verified): PASS for six of seven populations; FAIL (W-I hold) for DEMO-AL-MINI-1.
- D2-G2 (receiving-programme approval recorded): **UNRESOLVED for all transfer-eligible populations.** No receiving-programme owner-governance approval is currently recorded anywhere in the estate. Transfer execution is therefore HELD for every population.
- D2-G8 (no closed programme reopened): REGISTRY-ARCHITECTURE is closed; any approval must be additive and attributable through its recorded history/governance, never by resuming programme activity.

No transfer occurs under this deliverable.
