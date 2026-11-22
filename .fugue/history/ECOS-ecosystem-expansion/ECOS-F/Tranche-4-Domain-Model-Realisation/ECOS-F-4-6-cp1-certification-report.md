# ECOS-F:4:6 — D-1 CP-1 Certification Report

## Status

Submitted for Authority Acceptance Review.

## 1. Purpose

Execute the tranche-wide CP-1 acceptance boundary against the complete realised population at Register Revision 11. Certification executed without `-report` (no fixture mutation). No implementation work was performed; every gate is a verification of existing repository truth.

## 2. CP-1 Element Results (fresh execution, 2026-11-19)

| CP-1 Element | Result | Primary Evidence |
|---|---|---|
| C-1 Realisation Completeness | **PASS** | D-2: 42/42 implemented verified; register-to-gen set identity exact; FF-A absent |
| C-2 Byte-Stability | **PASS** | D-3: empty-diff gate + two-run byte-identical determinism |
| C-3 Revision Envelope Integrity | **PASS** | D-3 §4: envelope [1..11]; 42/42 out-of-envelope negatives rejected |
| C-4 Conformance Corpus Expansion | **PASS** | D-1 §3: 401/401 fixtures, per-family reconciliation complete |
| C-5 Provider Equivalence | **PASS** | D-4 §3: RESTART EQUIVALENCE: PASS |
| C-6 SD-1 Restart Validation | **PASS** | D-4 §2: both providers 42/42 + 359/359 + probes, failed: 0 |
| C-7 Final Gate Battery | **PASS** | D-1 §3: build/vet/test/certify all PASS |

## 3. Final Gate Battery (C-7)

| Gate | Command | Result |
|---|---|---|
| Build | `go build ./...` | PASS (exit 0) |
| Vet | `go vet ./...` | PASS (exit 0) |
| Tests | `go test ./...` | PASS (exit 0, all packages) |
| Certification | `go run ./cmd/certify` (no `-report`) | **PASS** |

Certify gate detail (fresh run):

```
REGISTER: revision 11, classes [...43 classes listed...]
REGISTER LINKAGE: PASS — revision 11, class FA-ASSERTION declared in Register
INDEX: 401 entries — PASS — 401 entries complete, no orphans
REGENERATION: PASS — regenerated artefacts diff empty against the repository
ERROR TAXONOMY: PASS — ET-1 fail closed and ET-2 explicit degradation are
                 type-distinguishable across absent, invalid, duplicate and corrupt probes
PATH: PASS — admission, retrieval, supersession and preservation certified
DRIFT: PASS — no information outside the Register: regeneration empty,
       provider verdicts match validator verdicts, index rules contracted
FIXTURES: 401 lines, 401 PASS, 0 non-PASS
CERTIFICATION: PASS
```

No certification step was abbreviated, sampled or substituted.

## 4. Fixture Verdict Summary (C-4)

| Class family | Accepted | Rejected | Rule correctness |
|---|---|---|---|
| FA-ASSERTION | 1 | 10 | All expected rules matched |
| FA cohort (CCR-STAGE-1..7) | 7 | **63** | All expected rules matched |
| FB cohort (CCR-STAGE-8..14) | 7 | 54 | All expected rules matched |
| FC cohort (CCR-STAGE-15..23) | 9 | 67 | All expected rules matched |
| FABRIC (FF-B, FF-C) | 2 | 15 | All expected rules matched |
| FD cohort (CCR-STAGE-24..29) | 6 | 59 | All expected rules matched |
| FE cohort (CCR-STAGE-30..32) | 3 | 30 | All expected rules matched |
| FF cohort (CCR-STAGE-33..39) | 7 | 61 | All expected rules matched |
| **Total** | **42** | **359** | **401/401 PASS** |

> **OBS-4:6-A (reconciliation finding).** The FA-cohort rejected count in this table is **63**, verified directly from the fixture corpus (70 FA-cohort fixtures − 7 positives). The rollup tables in the ECOS-F:4:2..4:5 certification reports recorded **66** for this row — a +3 transcription error introduced at the 4:2 cohort rollup (the 4:1 per-class rows sum to 63) and carried forward verbatim. The authoritative totals (42/359, 401/401) are correct in every record; the per-class rows in 4:1 are correct. Per the OBS-4:3-E discipline, historical records are superseded through later findings rather than rewritten. Routed to Derivation Authority Review.

Per-class negative rule identity corpus-wide: 0 expected-rule mismatches across all 359 negatives.

## 5. Revision-Envelope Evidence (C-3)

- Register: `supported_revisions: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]`; generated `supportedRevisions` identical.
- Out-of-envelope rejection: **42 version-violation negatives** — exactly one per implemented class, each at revision 99 (outside [1..11]) — all rejected with the expected version rule, 42/42 PASS in the battery.
- Accepted revisions remain conformant: all positives and other negatives carry in-envelope revisions and behave as contracted.

## 6. Certification Posture Statement

The complete realised population (42 classes + 1 verified-absent determined class) is certified at Register Revision 11: build, vet, full test suite, regeneration (empty diff), determinism (byte-identical reruns), error taxonomy, path certification, drift, index integrity, fixture conformance, provider equivalence and SD-1 restart validation all PASS. The certified posture evidences contract conformance of generated artefacts and provider behaviour only; no evolution, maturity-evaluation, dissonance-processing or semantic-execution capability exists or is evidenced (charter scope, FF-G-4, standing pauses).

## 7. CP-1 Disposition

**CP-1 = ACHIEVED.** All seven elements PASS with no abbreviation.
