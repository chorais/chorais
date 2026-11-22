# ECOS-F:5:V-01 D-1 — M-3 Validation Report

Work unit ECOS-F:5:V-01 (Independent Validation Review; authority mode
Adversarial Review). Deliverable D-1: independent challenge to the
assertion M-3 Semantics Executable ACHIEVED (VV-1; AC-1). Status:
Submitted for Authority Acceptance Determination (no self-acceptance).

## Method

Independent re-execution and independent tooling — deliberately not
confined to the evidence path used by ECOS-F:5:5:

- full fresh battery re-run (`go build ./...`, `go vet ./...`,
  `go test -count=1 ./...`) — 13 packages ok, exit 0;
- the invariant population challenged through
  `cmd/semantic-matrix` — a different tool from the engine test used in
  5:5 — producing its own classification of the corpus;
- CP-1, register and corpus gates re-executed fresh.

## Independent Results

**M3-1 (layer-2 engine over 259 invariants at Revision 11).** The
independent semantic-matrix run reports: `Register revision: 11 ·
classes: 43 · invariants: 259` with kind census identity=36,
references-never-embed=7, epistemic-key=4, minimum-refs=2,
corpus-unique=1 (50 direct-kind), doctrine-bound=209. This independently
reproduces the 259 classification asserted by the engine tests in 5:5.
M3-1 — DEFENSIBLE.

**M3-2 (family behaviours execute).** `internal/behaviour` ok in the
fresh battery; executable runtime code verified per behaviour in D-2.
M3-2 — DEFENSIBLE.

**M3-3 (routed obligations execute).** OBS-4:3-C/OBS-4:4-C merged
surface and TemporalInstant enforcement present in
`internal/semantic` (`evaluateTemporalInstants`); negative tests PASS in
the fresh battery; the semantic-matrix output independently shows the
routed obligations classified within the 259. M3-3 — DEFENSIBLE.

**M3-4 (negative/fail-closed suites pass).** Full battery 0 FAIL fresh;
behaviour battery 116/116; corpus gate 0 orphans. M3-4 — DEFENSIBLE.

**M3-5 (CP-1 floor preserved, layer-1 unregressed).** Fresh
`certify` → `CERTIFICATION: PASS`; `registergen -verify` → empty diff;
`internal/contract/gen` and `internal/store` unmodified (0 files touched
during the validation window). M3-5 — DEFENSIBLE.

## Determination

M-3 Semantics Executable — independently re-validated; the ACHIEVED
determination of the ECOS-F:5:5 Disposition Review **remains
defensible** under adversarial re-examination.
