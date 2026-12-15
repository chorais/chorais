# D2-D5: Transfer Execution Plan

Commission: AUTHORITY-CHORAIS-MVP-ER-01-FUGUE-D-ACT-2-CROSS-PROGRAMME-DISPOSITION-01
Deliverable: D2-D5 (§7)
Status: PLAN ONLY — EXECUTION HELD PENDING OWNER APPROVAL (D2-G2)

## 1. Preconditions (all must PASS before any transfer)

1. Receiving-programme approval recorded (D2-G2) per population — see D2-D4.
2. Owning programme re-verified (D2-G1) at execution time; no programme state changed since this assessment.
3. Destination authorised by the receiving programme (D2-G3) — including tranche-level placement within ECOS-F history.
4. Source digests recomputed and matched to WR-D2 (D2-G4); any drift reported to the Authority before proceeding.
5. Reference-migration plan confirmed current (D2-G5; D2-D3).
6. Verification that the transfer does not reopen a closed programme (D2-G8), disrupt an active tranche (D2-G7), or bypass ADR/FCQR/XM8 lifecycles (D2-G9).
7. Git HEAD and working-tree state recorded.

## 2. Execution pattern (D-ACT-1 precedent: Preserve → Verify → Map → Assess → Retire only when eligible)

Per population, per file:

1. **Preserve**: byte-faithful copy to the owner-approved destination; preserve original filename; recompute destination digest; compare to source.
2. **Verify**: confirm source/destination digest equality; confirm no unrelated destination record modified.
3. **Map**: append additive source-to-history mapping row (original path, destination, digests, programme, authority reference, citations) per D2-D3.
4. **Attribution**: transfer execution recorded as a separately attributable record (D2-G10) in the receiving programme's governance.
5. **Working copies**: D-ACT-2 does **not** authorise retirement of any working copy. Any later removal of the transferred working copies requires a separate Authority act with its own dependency checks.

## 3. Sequencing

1. Wave A — REGISTRY-ARCHITECTURE/ (highest citation exposure, 195; closed programme — fullest mapping treatment).
2. Wave B — adr-extraction/ (30 citations).
3. Wave C — ECOS-F-15/ and ECOS-F-16/ (closed tranches).
4. Wave D — semantic-matrix-capture.txt (reproducibility evidence; digest + citation preservation critical).

Each wave completes its own verification and mapping before the next wave begins. Any failure stops that wave and returns the discrepancy to the Authority; no scope expansion.

## 4. Explicitly out of scope

- `tranche-candidates/ECOS-F-17/` — RETAIN IN WORK (active ECOS-F tranche).
- `DEMO-AL-MINI-1` — held for owner confirmation; no destination exists to transfer to.
- Working-copy retirement of any transferred population.
- Any modification to historical or state records beyond additive, attributable approvals and mapping records.
