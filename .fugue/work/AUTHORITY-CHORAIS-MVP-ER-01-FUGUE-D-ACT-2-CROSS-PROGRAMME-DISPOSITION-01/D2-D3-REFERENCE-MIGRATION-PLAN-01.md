# D2-D3: Reference Migration Plan

Commission: AUTHORITY-CHORAIS-MVP-ER-01-FUGUE-D-ACT-2-CROSS-PROGRAMME-DISPOSITION-01
Deliverable: D2-D3 (§7)
Status: PLAN ONLY — no migration executed; execution requires owner approval (D2-G2)

## 1. Governing principles

- Disposition §4: each authorised transfer preserves original path, destination path, original and resulting SHA-256 digests, ownership, attribution, citations, reproducibility evidence and ADR/FCQR/XM8 protections.
- Disposition §4: historical records remain unchanged; reference corrections use **additive mapping records** only — no rewriting.
- WR-D8 supplies citation counts; WR-D8 §3 flags REGISTRY-ARCHITECTURE as the highest-citation move in the estate (195 citations) requiring the fullest reference-mapping treatment.

## 2. Citation exposure per population (from WR-D7/WR-D8)

| Population | Citations | Migration treatment |
|---|---|---|
| REGISTRY-ARCHITECTURE/ | 195 | Full additive mapping: per-file original→history mapping with digests; citation index published; no citing historical record rewritten |
| adr-extraction/ | 30 | Additive mapping, per-file |
| tranche-candidates/ECOS-F-15/ | low | Additive mapping, per-directory with per-file digests |
| tranche-candidates/ECOS-F-16/ | low | Additive mapping, per-directory with per-file digests |
| semantic-matrix-capture.txt | medium (reproducibility evidence, ECOS-F:5:1 rev 11) | Additive mapping with digest preserved; reproducibility citation must remain resolvable |
| DEMO-AL-MINI-1 | — | HELD; no mapping until ownership clarified |

## 3. Migration method (per D-ACT-1 precedent)

For every transferred file:

1. Record original path and source SHA-256 (from recomputed pre-transfer state, cross-checked against WR-D2).
2. Copy byte-faithfully to destination; verify destination digest equals source digest.
3. Append a mapping row to an additive source-to-history map (machine-readable JSON + human-readable MD) in the receiving programme's records, fields: original path, destination path, original digest, preserved digest, owning programme, commission/authority reference, preservation status.
4. Publish/extend an index entry in the receiving programme's records so historical citations resolve via the map rather than via rewritten paths.
5. Never modify a citing historical document; where a citation would otherwise break, resolution flows through the map.

## 4. Reference-integrity gates at execution

- No citing historical record modified (additive only).
- Every transferred file's map row present and digest-matched before any working copy is retired (retirement is out of scope for D-ACT-2 and would need its own authority).
- Reproducibility dependencies (semantic-matrix-capture.txt) verified as resolvable post-mapping.
- ADR/FCQR/XM8 records untouched.

**Status: plan prepared; execution HELD pending receiving-programme approvals.**
