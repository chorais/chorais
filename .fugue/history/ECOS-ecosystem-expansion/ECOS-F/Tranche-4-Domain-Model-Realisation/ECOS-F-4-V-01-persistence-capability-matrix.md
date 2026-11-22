# ECOS-F:4:V-01 — D-4 Persistence Capability Matrix

## Status

Submitted for Authority Disposition Review (ECOS-F:4:V-01 Independent Validation Review). Not self-accepted.

## 1. Objective and Method (AC-11, AC-12, AC-13, AC-14, AC-15)

Determine actual persistence capability for **every** realised class on **every** certified provider. Provider support shall not be assumed from family-level evidence; per-class capability was verified.

Method: `restartcheck verify` executed per provider against the complete fixture corpus — 42 positive fixtures (persist → retrieve → compare byte-identical, SHA-256 verified, contract-validated) and 359 negative fixtures (rejection verification) per provider, plus 3 stability probes per provider and a separate-process restart validation. Sources:

- Filesystem: `/tmp/ecos-f-4-6-cp1/verify-fs.log` (ECOS-F:4:6 execution, non-mutating verify)
- SQLite: `/tmp/ecos-f-4-6-cp1/verify-sq.log` (ECOS-F:4:6 execution)
- PostgreSQL: `/tmp/ecos-f-4-v01/verify-pg.log` (this review, fresh run; Postgres instance started and stopped within the session)
- Postgres SD-1 restart report: `/tmp/ecos-f-4-v01/restart-pg/report.yaml`; three-way comparison: `/tmp/ecos-f-4-v01/restart-compare3.yaml`

## 2. Per-Class Persistence Capability Matrix (AC-14)

Legend — FS = Filesystem, SQ = SQLite, PG = PostgreSQL. "Persistable / Retrievable / Restart Stable / Validation Stable / Reference Stable" verified per class: persist/retrieve byte-identical with SHA-256 verification, contract-valid, restart-stable across separate processes.

| Class | FS | SQLite | PostgreSQL | Notes |
|---|---|---|---|---|
| FA-ASSERTION | PASS | PASS | PASS | Persist/retrieve byte-identical, SHA-256 verified, contract-valid; restart-stable |
| FA-COLLECTION | PASS | PASS | PASS | Persist/retrieve byte-identical, SHA-256 verified, contract-valid; restart-stable |
| FA-ENGRAM | PASS | PASS | PASS | Persist/retrieve byte-identical, SHA-256 verified, contract-valid; restart-stable |
| FA-LENS | PASS | PASS | PASS | Persist/retrieve byte-identical, SHA-256 verified, contract-valid; restart-stable |
| FA-PERSPECTIVE | PASS | PASS | PASS | Persist/retrieve byte-identical, SHA-256 verified, contract-valid; restart-stable |
| FA-RELATIONSHIP | PASS | PASS | PASS | Persist/retrieve byte-identical, SHA-256 verified, contract-valid; restart-stable |
| FA-RELATIONSHIP-AGGREGATE | PASS | PASS | PASS | Persist/retrieve byte-identical, SHA-256 verified, contract-valid; restart-stable |
| FA-UNDERSTANDING-EVENT | PASS | PASS | PASS | Persist/retrieve byte-identical, SHA-256 verified, contract-valid; restart-stable |
| FABRIC-FF-B | PASS | PASS | PASS | Persist/retrieve byte-identical, SHA-256 verified, contract-valid; restart-stable |
| FABRIC-FF-C | PASS | PASS | PASS | Persist/retrieve byte-identical, SHA-256 verified, contract-valid; restart-stable |
| FB-ALIGNMENT-RECORD | PASS | PASS | PASS | Persist/retrieve byte-identical, SHA-256 verified, contract-valid; restart-stable |
| FB-BRIDGE-GOVERNANCE-AND-LIFECYCLE-RECORDS | PASS | PASS | PASS | Persist/retrieve byte-identical, SHA-256 verified, contract-valid; restart-stable |
| FB-BRIDGE-LATTICE-AGREEMENT | PASS | PASS | PASS | Persist/retrieve byte-identical, SHA-256 verified, contract-valid; restart-stable |
| FB-BRIDGE-PER-LEG-POSTURE-RECORDS | PASS | PASS | PASS | Persist/retrieve byte-identical, SHA-256 verified, contract-valid; restart-stable |
| FB-GOVERNANCE-RECORDS | PASS | PASS | PASS | Persist/retrieve byte-identical, SHA-256 verified, contract-valid; restart-stable |
| FB-TRUST-EVENT-RECORDS | PASS | PASS | PASS | Persist/retrieve byte-identical, SHA-256 verified, contract-valid; restart-stable |
| FB-TRUST-POSTURE-RECORD | PASS | PASS | PASS | Persist/retrieve byte-identical, SHA-256 verified, contract-valid; restart-stable |
| FC-DARK-TIER-DELETION-RECORDS | PASS | PASS | PASS | Persist/retrieve byte-identical, SHA-256 verified, contract-valid; restart-stable |
| FC-DRIFT-OBSERVATION-RECORDS | PASS | PASS | PASS | Persist/retrieve byte-identical, SHA-256 verified, contract-valid; restart-stable |
| FC-LIFECYCLE-STATE-RECORDS | PASS | PASS | PASS | Persist/retrieve byte-identical, SHA-256 verified, contract-valid; restart-stable |
| FC-RECOVERY-OUTCOME-RECORDS | PASS | PASS | PASS | Persist/retrieve byte-identical, SHA-256 verified, contract-valid; restart-stable |
| FC-REHYDRATION-RECORDS | PASS | PASS | PASS | Persist/retrieve byte-identical, SHA-256 verified, contract-valid; restart-stable |
| FC-RETENTION-ENFORCEMENT-RECORDS | PASS | PASS | PASS | Persist/retrieve byte-identical, SHA-256 verified, contract-valid; restart-stable |
| FC-SNAPSHOT-LAYER-RECORDS | PASS | PASS | PASS | Persist/retrieve byte-identical, SHA-256 verified, contract-valid; restart-stable |
| FC-SNAPSHOT-MANIFEST | PASS | PASS | PASS | Persist/retrieve byte-identical, SHA-256 verified, contract-valid; restart-stable |
| FC-VERIFICATION-GATE-RECORDS | PASS | PASS | PASS | Persist/retrieve byte-identical, SHA-256 verified, contract-valid; restart-stable |
| FD-DISCOVERY-CONTEXT-RECORDS | PASS | PASS | PASS | Persist/retrieve byte-identical, SHA-256 verified, contract-valid; restart-stable |
| FD-DISCOVERY-RESULT-RECORDS | PASS | PASS | PASS | Persist/retrieve byte-identical, SHA-256 verified, contract-valid; restart-stable |
| FD-DISTRIBUTED-DISCOVERY-RECORDS | PASS | PASS | PASS | Persist/retrieve byte-identical, SHA-256 verified, contract-valid; restart-stable |
| FD-EXCHANGE-RECORDS | PASS | PASS | PASS | Persist/retrieve byte-identical, SHA-256 verified, contract-valid; restart-stable |
| FD-RANKING-SELECTION-RECORDS | PASS | PASS | PASS | Persist/retrieve byte-identical, SHA-256 verified, contract-valid; restart-stable |
| FD-RE-EVALUATION-TRIGGER-AND-OUTCOME-RECORDS | PASS | PASS | PASS | Persist/retrieve byte-identical, SHA-256 verified, contract-valid; restart-stable |
| FE-AGGREGATE-OBSERVATION-RECORDS | PASS | PASS | PASS | Persist/retrieve byte-identical, SHA-256 verified, contract-valid; restart-stable |
| FE-ANALYTICS-OBSERVATION-RECORDS | PASS | PASS | PASS | Persist/retrieve byte-identical, SHA-256 verified, contract-valid; restart-stable |
| FE-HEALTH-RECORDS | PASS | PASS | PASS | Persist/retrieve byte-identical, SHA-256 verified, contract-valid; restart-stable |
| FF-DISSONANCE-CANDIDATE | PASS | PASS | PASS | Persist/retrieve byte-identical, SHA-256 verified, contract-valid; restart-stable |
| FF-DISSONANCE-EVIDENCE | PASS | PASS | PASS | Persist/retrieve byte-identical, SHA-256 verified, contract-valid; restart-stable |
| FF-EVOLUTION-CANDIDATE | PASS | PASS | PASS | Persist/retrieve byte-identical, SHA-256 verified, contract-valid; restart-stable |
| FF-EVOLUTION-EVIDENCE | PASS | PASS | PASS | Persist/retrieve byte-identical, SHA-256 verified, contract-valid; restart-stable |
| FF-EVOLUTION-STATE | PASS | PASS | PASS | Persist/retrieve byte-identical, SHA-256 verified, contract-valid; restart-stable |
| FF-MATURITY-CANDIDATE | PASS | PASS | PASS | Persist/retrieve byte-identical, SHA-256 verified, contract-valid; restart-stable |
| FF-MATURITY-EVIDENCE | PASS | PASS | PASS | Persist/retrieve byte-identical, SHA-256 verified, contract-valid; restart-stable |

FABRIC-FF-A: not applicable — determined-no-derivation, no generated type, no persistence surface; absence verified in D-1 §2 and D-3 §5.

## 3. Aggregate Verification Results (AC-15)

Per provider, over the full corpus:

```
Positives:  42/42 PASS   (persist, retrieve, SHA-256 byte-identical, contract-valid)
Negatives: 359/359 rejected, 0 FAIL, 0 mismatches
Probes:      3/3 PASS
RESTART VALIDATION: PASS (separate process)
```

PostgreSQL SD-1 restart validation (`/tmp/ecos-f-4-v01/restart-pg/report.yaml`) passed, and the three-way restart comparison (Filesystem / SQLite / PostgreSQL, `/tmp/ecos-f-4-v01/restart-compare3.yaml`) returned **all pairs AGREE — RESTART EQUIVALENCE: PASS**.

## 4. Findings

- 42/42 realised classes are Persistable, Retrievable, Restart Stable, Validation Stable and Reference Stable on all three providers.
- 0 provider gaps. 0 class-level capability asymmetries.
- PostgreSQL capability — previously established at provider level and partly assumed from family-level evidence in earlier units — has now been **verified at per-class level** for the complete population.

## 5. Acceptance Criteria Dispositions

| AC | Requirement | Disposition |
|---|---|---|
| AC-11 | Filesystem assessment complete | PASS — 42/42 per-class verified |
| AC-12 | SQLite assessment complete | PASS — 42/42 per-class verified |
| AC-13 | PostgreSQL assessment complete | PASS — 42/42 per-class verified (fresh run this review) |
| AC-14 | Per-class persistence matrix produced | PASS — §2 |
| AC-15 | Restart stability assessed | PASS — separate-process restart PASS ×3 providers; 3-way equivalence PASS |

## 6. Completion-Statement Contribution

Persistence capability is established at the realised-model level for every class on every certified provider, closing the family-level-assumption gap the commission specifically targeted. This assessment feeds D-8.
