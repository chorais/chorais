**Status: CANDIDATE — COMPLETE · ACCEPTED is the Authority's determination and is not self-recorded.**

# LRV-RISK-01 Determination A — Realisation Evidence (R-1 · Confidence-Family Journal Visibility)

Determination A (`AUTHORITY-ECOS-F-15-LRV-RISK-01-RESOLUTION-01`): **RESOLVE DURING LRV** — the Journal is the trust surface of the LRV programme, so Confidence Families must become visible within **J-4 Input Artefacts** rather than only within supporting artefacts; the R-1 recommendation is adopted.

## Realisation (additive, mechanical — rollback-permitted infrastructure per ADDENDUM-02 RB-PC-1)

- `internal/journal/journal.go` — `InputArtefact` gains an optional `Confidence Family` field (`omitempty`). Records with no declared family omit the field entirely, so journals of runs without declared families remain byte-identical to their recorded digest lineage (unconditioned/CLI-flag posture preserved).
- `cmd/lrv/main.go` — the declared-family map is now built for **every descriptor-driven run** (conditioned or not; family carriage is a descriptor property, not a conditioning property), validated against the vocabulary of record at binding time (unknown family → CONFIDENCE FAILURE refusal, RAT-PCX-F3 — now enforced uniformly rather than only on conditioned runs), and stamped onto the J-4 input artefacts of descriptor-declared evidence records.
- `cmd/lrv/main_test.go` — new `TestGJ4ConfidenceFamilyVisible`: declared family visible at J-4 on the conditioned run; **no family materialises** for an undeclared record; family carriage present on the unconditioned run of the same descriptor; field absent everywhere for a family-less descriptor (byte-identical posture).

Validation: `go build ./...` clean; **`go test ./...` all packages ok (47 packages)**; `go vet ./cmd/... ./internal/journal/` clean.

## Fresh-path execution evidence

- Descriptor of record unchanged: **EX-P5** `f75d66f99c80f187a1a672c934618d21053f2010ae93b0405284a22bb5194afe`.
- Echo multi-perspective matrix (30 runs, DIS-P1..P6 × 5 questions) to fresh write-once paths: `journal-exp5-pcr-a*.yaml` + `journal-exp5-pcr-a-perspectives.yaml` (31 artefacts) under `lattice/tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/LRV-H1/`.
- Demonstrated carriage (all 30 journals): each descriptor-declared evidence record's J-4 entry now carries its declared family at the input surface — e.g. humoral-theory q1: O1→Observed · O2→Measured · B1→Historical-Belief · B2→Historical-Interpretation · K1→Scientific-Consensus · K2→Scientific-Model · I1→Modelled · C1/C2→Disputed; comparative report all five surfaces Different (divergence posture unchanged).
- **Disclosed process note:** the first demonstration attempt used base `journal-exp5-famvis` with a shared `-root`; the second run of the matrix refused fail-closed on a perspective-record collision (`record already exists`), leaving one complete journal at the consumed base. Per write-once discipline the partial base was not reused; a fresh base (`journal-exp5-pcr-a`) with per-run temp roots executed the full matrix. The consumed base stands as-is, unmodified.

## Scope statement

Determination A's surface is J-4 exactly as determined — families visible at the input artefact surface of the trust surface. Estate-surface family enrichment beyond J-4 (proposal/candidate sections) remains outside this realisation and is not claimed. The historical estates (EX-K1, EX-SUN, EX-P5 deterministic and live) stand preserved unmodified; all new outputs went to fresh write-once paths.
