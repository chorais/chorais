# FM-D7 — Historical Preservation and Retirement Lifecycle Proposal

Commission §8 · Executor: Zed · Date: 2026-12-15 · Status: PROPOSED LIFECYCLE (generalisation of the accepted D-ACT-1 bounded precedent; the precedent itself confers no standing permission — D-ACT-4 §5).

## 1. Determination

The D-ACT-1 sequence SHOULD become a formal Fugue lifecycle pattern (the "Work-State Preservation Pattern"), applicable whenever completed project working artefacts are promoted to history or their working copies retired — always under an explicit Authority act per population until/unless a ratified standing rule narrows that requirement. It generalises three evidenced precedents: D-ACT-1 (bulk preservation + conditional retirement), D-ACT-3 (narrow dependency-free retirement), and the WS-5 recording determination (evidence born in historical locations avoids later relocation).

## 2. The Ten-Stage Pattern

| Stage | Requirement | Evidence produced |
|---|---|---|
| P-1 Inventory | Full population enumerated from live state, not naming patterns | Source manifest with per-file SHA-256 (DACT1-D1 pattern) |
| P-2 Classify | Assessment labels only (W-A..W-I); labels never confer lifecycle status | Classification record (WR-D4 pattern) |
| P-3 Verify ownership | Per FM-D5 §5 precedence; unresolved → W-I hold | Ownership matrix (WR-D3 pattern) |
| P-4 Authorise destination | Existing permitted historical location verified against Governance Core §7/§9 and config; **no new archive class invented**; stop if none permitted | Destination assessment (DACT1-D2 pattern) |
| P-5 Preserve byte-faithfully | Copy with metadata; original filename and commission identity preserved; **individual artefacts preserved, never replaced by summaries/digests** | Preservation execution record |
| P-6 Verify destination | Per-file digest match source vs destination; pre-existing records 0-modified | Verification results |
| P-7 Map references | Additive old-to-new reference map (path, digests, commission, authority, citations, working-copy status); **no historical document rewritten to repair paths** | Reference mapping (DACT1-D4 pattern) |
| P-8 Assess dependencies | Open commissions, tests/scripts, ADR/FCQR/XM8, reproducibility, accepted citations | Dependency assessment (DACT1-D6 pattern) |
| P-9 Determine eligibility | RETIREMENT-ELIGIBLE / RETAIN IN WORK / HOLD FOR AUTHORITY per population; any unresolved dependency ⇒ retain | Eligibility register (DACT1-D8 pattern) |
| P-10 Retire under authority | Only listed populations, only after P-1..P-9 verified; recoverable snapshot + exact removal manifest; post-removal re-verification of historical copies and Git state; stop on any unexpected dependency | Retirement record + post-execution inventory |

## 3. Mandatory Protections (commission §8 — none weakened)

- **Historical immutability**: P-7 forbids rewriting; pre-existing records verified unmodified (HP-10, HP-12 pattern).
- **ADR lifecycle**: candidates remain under CM-1..CM-5; accepted ADRs in `docs/adr/`; no promotion/relocation via cleanup (D-ACT-1 exclusion honoured).
- **FCQR ownership**: no concern closed, merged or reassigned by preservation or retirement.
- **XM8 preservation**: freeze ledgers, pre-edit manifest copies, digest chains, lockdown evidence preserved in full; live manifest untouched by any retirement.
- **Programme closure restrictions**: no closed programme reopened by archival (D-ACT-2 D2-G8).
- **Active-tranche protection**: recorded outputs of open tranches remain governed by the config history exception; preservation never reclassifies an active tranche.
- **Reproducibility**: accepted baselines (e.g. RC-WS4-6) retained until continuing necessity separately determined (D-ACT-1 §8.4 pattern).

## 4. Deviation and Failure Handling (from D-ACT-1 §§13, 17)

Any stage failure stops the affected population (not the whole act): failure evidence preserved, previous state restored where safe and authorised, digests recomputed, discrepancy recorded, population returned for Authority disposition. Rollback never rewrites accepted history.

## 5. Born-In-Place Preference

For work conducted under the session-log pathway, evidence is created directly in tranche-record locations and is historical at birth — P-1..P-7 collapse to a verification exercise and P-10 applies only to genuinely transient artefacts. The pattern therefore **biases future work toward governed in-place locations** and makes bulk preservation exceptional.

## 6. Acceptance

FM-WA-10 PASS · FM-WA-11 PASS (reference integrity via P-7; retirement via P-9/P-10). Pattern text for ratification in FM-D10 (H-1..H-8, R-1..R-5).
