# ECOS-F:4:V-01 — D-5 Provider Equivalence Assessment

## Status

Submitted for Authority Disposition Review (ECOS-F:4:V-01 Independent Validation Review). Not self-accepted.

## 1. Objective

Determine whether provider equivalence genuinely exists **at the realised data-model level**: do the certified providers agree on admission, retrieval, restart, validation and reference outcomes for all realised classes and representative compositions?

## 2. Fresh Conformance Evidence (this review)

Full conformance battery executed fresh during this review against the complete 401-fixture corpus, per provider:

| Provider | Result | Accepted | Rejected | Failures | Evidence |
|---|---|---|---|---|---|
| Filesystem | PASS | 42 | 359 | 0 | `/tmp/ecos-f-4-v01/conf-fs.log` |
| SQLite | PASS | 42 | 359 | 0 | `/tmp/ecos-f-4-v01/conf-sq.log` |
| PostgreSQL | PASS | 42 | 359 | 0 | `/tmp/ecos-f-4-v01/conf-pg.log`; machine report `/tmp/ecos-f-4-v01/conf-pg.yaml` |

The negative population includes all reference-outcome fixtures (ref-untyped, ref-wrong-type, ref-embedding, ref-null, min-count) and all six uniform rejection families, so **validation outcomes** and **reference outcomes** are exercised per class, per provider.

## 3. Equivalence Verification

Pairwise conformance equivalence (tool-enforced comparison of per-fixture outcomes):

| Comparison | Result | Evidence |
|---|---|---|
| PostgreSQL against Filesystem | PASS | `/tmp/ecos-f-4-v01/conf-pg-equiv.log` |
| PostgreSQL against SQLite | PASS | `/tmp/ecos-f-4-v01/conf-pg-equiv.log` |
| SQLite against Filesystem | PASS | `/tmp/ecos-f-4-v01/conf-sq-equiv.log` |

Restart equivalence (separate-process, three-way):

- `/tmp/ecos-f-4-v01/restart-compare3.yaml` — all pairs **AGREE**; `RESTART EQUIVALENCE: PASS` across Filesystem, SQLite and PostgreSQL.

## 4. Equivalence Dimensions Assessed

| Dimension | Basis | Outcome |
|---|---|---|
| Admission outcomes agree | Identical accepted/rejected disposition for all 401 fixtures on all providers (pairwise tool comparison PASS) | AGREE |
| Validation outcomes agree | Same corpus, same per-fixture verdicts (conformance equivalence) | AGREE |
| Reference outcomes agree | Reference-fixture negatives (60 ref negatives + 18 ref-null/min-count) rejected identically on all providers | AGREE |
| Retrieval outcomes agree | `restartcheck verify` per provider: persist → retrieve byte-identical, SHA-256 verified, 42/42 per class per provider (D-4) | AGREE |
| Restart outcomes agree | Three-way separate-process restart comparison, all pairs AGREE | AGREE |

## 5. Findings

- Provider equivalence is **genuine at the realised-model level**: 42/42 classes agree on every assessed dimension across all three providers; 0 divergent outcomes found.
- Equivalence is evidenced by tool-enforced outcome comparison, not by assumption from provider-level documentation.
- The equivalence estate now covers the complete realised population including the FABRIC and FF families realised in ECOS-F:4:3 and 4:5, extending the equivalence evidence of ECOS-F:4:6 (which covered the same boundary at tranche certification).

## 6. Acceptance Criteria Relationship

V-05 contributes directly to AC-15 (restart stability assessed) and corroborates AC-11..AC-14; it carries no dedicated ACs in the commission boundary and feeds D-8.

## 7. Completion-Statement Contribution

Provider equivalence is established by direct tool-enforced comparison across the complete corpus and a three-way restart-equivalence gate, with zero divergence. This assessment feeds D-8.
