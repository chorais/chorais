# WSG-PRES-D1 — Three-Repository Preservation Evidence Record

> Instrument: AUTHORITY-ECOS-F-17-WS-G-POST-BASELINE-PRESERVATION-01 (G-11/G-12 explicit override) ·
> Discharges: WSG-CLOSE-P1 (CLOSURE-ASSESSMENT-01-DISPOSITION-01 §8) ·
> Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G ·
> Executed: 2026-12-12 · Session-log §67 ·
> Prior anchor: `ecos-f17-foundation-preservation-baseline` (lattice 9528d12; chorais d20827f4; website had no tag)

## Preservation summary

| Field | Lattice (PS-1) | Chorais (PS-2) | Lattice Website (PS-3) |
|---|---|---|---|
| Repository | `/dev/lattice` (Go runtime) | `/dev/chorais` (programme record) | `/dev/website` (end-user docs) |
| Branch | `main` | `main` | `main` |
| Remote (verified) | `git@github.com-fig:chorais/lattice.git` | `git@github.com-fig:chorais/chorais.git` | `git@github.com-fig:chorais/website.git` |
| Baseline reference | tag `ecos-f17-foundation-preservation-baseline` → 9528d12 | tag `ecos-f17-foundation-preservation-baseline` → d20827f4 | HEAD 14ff9d7 (in sync; no prior tag) |
| Preservation commit | `d50c2f8dbe7d3ee4223169419e139dd0e8be8c75` | `48e16ba016502d0870dd4fbcb97e70fe5d7dfd66` | `583d458796e8708f45d0a17cbaa330e56c572741` |
| Commit subject | `preserve(ecos-f17): accepted WS-G runtime baseline` | `preserve(ecos-f17): accepted WS-G programme record` | `docs(ecos-f17): publish accepted Lattice documentation` |
| Annotated tag | `ecos-f17-wsg-accepted-preservation-baseline` | same | same |
| Tag object ID | `902c1dff1305fe92f43ea10642c8994d14f010f0` → d50c2f8 | `a6c79c129b7df54bd382c66441dbbab9b883a15f` → 48e16ba0 | `3cdc877ac1ecbbbd91af029a9a3ad6e437f1c372` → 583d458 |
| Push result | SUCCESS `1374f10..d50c2f8 main` + `[new tag]`; remote refs verified via `git ls-remote` (head = d50c2f8; tag = 902c1dff; peeled = d50c2f8) | SUCCESS `8548864b..48e16ba0 main` + `[new tag]`; remote refs verified via `git ls-remote` (head = 48e16ba0; tag = a6c79c12; peeled = 48e16ba0) | SUCCESS `14ff9d7..583d458 main` + `[new tag]`; remote refs verified (head = 583d458; tag = 3cdc877; peeled = 583d458) |
| Staged files | 31 | 116 | 3,021 (12 custom + 3,009 generated) |
| Verification | PASS (below) | PASS (below) | PASS (below) |
| Publication status | N/A | N/A | **DEPLOYED AND VERIFIED** (below) |

The Chorais row was completed in the §67 evidence addendum (second evidence-record commit, per the §46(b) "Record preservation baseline SHAs" precedent) because the record itself is contained in the commit whose SHA it records; the addendum records commit `48e16ba016502d0870dd4fbcb97e70fe5d7dfd66` and tag object `a6c79c129b7df54bd382c66441dbbab9b883a15f`. The Chorais push carried the previously unpushed baseline commit d20827f4 (tagged accepted work) — expected and disclosed. All SHAs above are final.

## P-1 Inventory and P-2 Verification (per repository)

### Lattice (PS-1)

- Pre-commit verification battery (all PASS): `go build ./...`; `go vet ./...`; `go test ./internal/... ./sdk/... ./cmd/lattice/...` — 40 packages `ok`; `go run ./cmd/registergen -verify` — REGENERATION GATE: PASS (empty diff).
- Staged (31): 13 modified (`cmd/lattice/main.go`, `cmd/lattice/synthesis.go`, `cmd/lattice/synthesis_test.go`, `internal/tension/contracts.go`, `internal/tension/derive.go`, `docs/contracts/implementation-register.md`, `design-concerns/generated/discovered-concepts.json`, `design-concerns/generated/discovered-reference-surfaces.json`, 3 × `design-concerns/generated/docs-discover-07/*.json`, `design-concerns/generated/docs-v1/concept-map.json`, `design-concerns/generated/docs-v1/content-graph.json.gz`) + 12 untracked `internal/iceberg/*` (incl. tests) + `internal/synthesis/tension.go` + `tension_test.go` + `sdk/pathfinder.go` + `pathfinder_test.go` + `sdk/synaptic.go` + `synaptic_test.go`.
- Accepted-scope provenance: Iceberg Preservation Stewardship realisation (IPD-01/IR-01); Synthesis tension integration and Understanding Tension (UT-01); P3 SDK parity (P3-D6/P3-D8); Exchange Plane register reconciliation (AD-DP-4); AD-DP-2/AD-DP-3 canonical source corrections and regenerated projections (§65).
- Excluded (disclosed, not staged): `design-concerns/additional-assets/`, `design-concerns/candidates/interview-sessions/*` (14 scratch files), `design-concerns/candidates/tension-preparation/`, `design-concerns/{chorais-design-sheet,chorais-logo,lattice-app-icon}.png`, root scratch dirs `scripts-d04/ scripts-pfr/ scripts-pfr2/ scripts-rr/ scripts-syn/ scripts-synaptic/`. `go.mod`/`go.sum` unchanged. Exchange implementation already in baseline 9528d12 (verified via ls-tree).
- Diff stat: 31 files, +6,281/−60.

### Chorais (PS-2)

- Verification (PASS): `scripts/regen-wsgcl01-aggregate.py` — 12 deliverables byte-verified in order; WSG-CL01 sha256 `d037fe87ecd8afbd16f410ccdee9f7a51abaf1597a378efd4cbeed0d8c21bc23` (64,642 bytes, matches §66 record). `scripts/regen-dp01-aggregate.py` — 12/12 OK; WSG-DP01 sha256 `430ea7d97eac5bbef60fb4aee1177a6b2cf91be7136dfd3d688ff83c16a761fa` (94,008 bytes, matches §63/§65 record). Session-log continuity §63 → §66 intact; §67 appended with this preservation record.
- Accepted-scope provenance: DP-D1..D12 (session-log §63); IPD-D1..D11, IR-D1..D11, OSSD-D1..D11, OSSD-RA-D1..D6, P3-D1..D10, SCD-D1..D10, UT-D1..D9, WSG-SYN sets (previously accepted, untracked); WSG-C1..C12 + WSG-CL01 (§66); evidence-tooling scripts `scripts/regen-{dp01,ipd01,ir01,ossd01,ossdra01,p3real01,pfr201,rr01,scd01,ut01,wsgcl01}-aggregate.py`; Fugue future-concern registers `FUTURE-DOC-wsg-documentation-concerns.md` (DP-7/8/9 → CLOSED, sha `c9e49d5c55e63c86b1cf52db33e77684ef85c652a80ca3f409016399a69b16a4`) and `FUTURE-IPD-iceberg-concerns.md`; `session-log.md` (§64–§67).
- Excluded (disclosed, not staged): `.fugue/work/tranche-candidates/**`, `.playwright-mcp/`, `audit/`, all root `*.png` screenshots, `website/.nojekyll` stray file.
- Historical records preserved: no accepted instrument or deliverable body rewritten; the WS-I traceability annotation is recorded in session-log §67 (not inserted into historical SCD records), per DISPOSITION-01 §7.

### Lattice Website (PS-3)

- Verification (PASS): `./docs.sh test` — 5 pass / 0 fail; `./docs.sh regenerate` deterministic — two consecutive runs produced identical working-tree status (md5 `63257378cc0b94d1220282cb7f29642e` both; "Generated 2997 pages, 58 concepts, 36630 source uncertainty units; AT-01–AT-17 Pass; 124 unavailable referenced paths retained; no content invented").
- Regeneration delta diagnosis (recorded because it changed the working-tree status count 3010 → 3023 between the §65-era regen and this preservation's rerun): the +13 entries are the generated evidence pages for the 13 Chorais sources created after the §65 regen — `WSG-C1..C12` and `WSG-CL01-ALL_DELIVERABLES.md` (uncertainty units 36525 → 36630, +105). All 13 are sanctioned pipeline output attributable to the accepted Closure Assessment; confirmed untracked-new and folded into the allowlist. Page count reconciliation: 2984 (§65) + 13 = 2997.
- §8 publication-integrity greps (all PASS): `generated/concepts/trust.html` — "Federated trust realisation (WS-S Trust Fabric) not implemented; ISR-1..ISR-5 PRESERVED · ROUTED · NOT REALISED (WS-S, ECOS-F:18). The Layer-A gate is an admission check — it is not federation trust realisation" (AD-DP-2 present, no overclaim); `generated/concepts/structural-absence.html` — "The realised governed Exchange Plane (OUV-4) — manifest-based, agreement-scoped, governance-evaluated transfer — is not federation, autonomous cross-system invocation or mesh and sits within the bounds of these exclusions" with MD-1/LD-3.1 citations (AD-DP-3 present, exclusions preserved); `custom/what-lattice-cannot-do.html` — "restoration is a governed act … retired chains cannot be restored to operational use, and corrupted material is reported as unrecoverable" (AD-DP-1 present); `custom/developers/command-reference.html` — "The governed exchange command" with `-mode export` / `-mode import` (Exchange Plane command reference present).
- Staged (3,021): 12 modified `lattice/custom/*` pages (capability-map, cognitive-tension, conflict-and-dissonance, determinism-and-replay, developers/command-reference, emerging-understanding, evolving-knowledge, lens-scenarios, perspectives-and-lenses, recovery, understanding-engine, what-lattice-cannot-do) + 3,009 `lattice/generated/**` (2,675 modified tracked + 334 new evidence pages).
- Exclusions (disclosed, not staged): `lattice/site.css` (diff = 2 blank lines, unattributable to accepted scope per §5) and `lattice/generated/assets/site.css` (its only delta mirrors the excluded source edit byte-for-byte — the generated copy is currently identical to the excluded source; excluded to keep exclusion integrity; cosmetic only, no rendering effect).
- Diff stat: 3,021 files, +337,474/−65,349.

### Publication verification (PS-3, instrument §8)

- Established workflow: `.github/workflows/pages.yml` (Deploy to GitHub Pages, `on: push: branches: [main]`) — publication authorised through an existing authorised workflow, as required.
- Workflow evidence: run `48914943997` "Deploy to GitHub Pages" for commit 583d458 — **completed / success** (36 s); run `48914942326` "pages build and deployment" — **completed / success** (38 s). URL: `https://github.com/chorais/website/actions/runs/48914943997`.
- Live-content verification (curl against `https://chorais.dev`, CNAME): `lattice/generated/concepts/trust.html` serves the corrected no-overclaim classification; `lattice/custom/what-lattice-cannot-do.html` serves the corrected recovery distinction ("retired chains cannot be restored"). Publication status: **DEPLOYED AND VERIFIED** — not left PENDING VERIFICATION.

## Preservation Acceptance Gates (PRES-G1..G10)

| Gate | Requirement | Determination | Evidence |
|---|---|---|---|
| PRES-G1 Scope Integrity | Every committed file belongs to accepted scope | PASS (all three) | Per-repo staging allowlists above; every file attributed to an accepted commission/disposition/§ |
| PRES-G2 Repository Verification | Required verification succeeds in all three repositories | PASS | Lattice build/vet/test 40 pkgs + registergen PASS; Chorais aggregates byte-verified; Website docs.sh test 5/0 + deterministic regen |
| PRES-G3 Commit Integrity | Three preservation commits exist with recorded SHAs | PASS | Table above |
| PRES-G4 Tag Integrity | Three annotated tags exist and resolve to intended commits | PASS | Tag object IDs and peeled refs above |
| PRES-G5 Push Integrity | Commits and tags present on verified canonical remotes | PASS | Push outputs + ls-remote above |
| PRES-G6 Website Documentation Integrity | Accepted corrections present in pushed Website commit | PASS | §8 greps + live chorais.dev verification |
| PRES-G7 Exclusion Integrity | No excluded or unrelated file committed | PASS (all three) | Exclusion manifests above; staged sets enumerated exactly |
| PRES-G8 Programme Traceability | Evidence record identifies accepted instruments per commit | PASS | Provenance below |
| PRES-G9 G-11/G-12 Compliance | No action exceeds the specific authority granted | PASS | Only PS-1/PS-2/PS-3 scoped commits, tags, pushes; no force push, no history rewrite, no unrelated branch push, no tag moves |
| PRES-G10 Closure Readiness | Evidence sufficient to discharge WSG-CLOSE-P1 | **PASS — WSG-CLOSE-P1 DISCHARGED** | All ten gates PASS; three-repository preservation complete, pushed and verified; submission for final WS-G closure adjudication follows |

## Provenance (PRES-G8)

- **Lattice d50c2f8**: AUTHORITY-ECOS-F-17-WS-G-POST-BASELINE-PRESERVATION-01 (PS-1); Iceberg realisation dispositions (IR-01), UT-01, P3-D6/P3-D8, AD-DP-2/3/4 (§65), DOCUMENTATION-PRESERVATION-01-DISPOSITION-01.
- **Chorais (pending)**: same authority (PS-2); §63 DP-01 execution, §64 disposition receipt, §65 corrective execution, §66 Closure Assessment, §67 preservation + receipt of CLOSURE-ASSESSMENT-01-DISPOSITION-01.
- **Website 583d458**: same authority (PS-3); DP-1..DP-6 documentation updates, AD-DP-1/2/3 corrections, sanctioned corpus regeneration.
- Tag `ecos-f17-wsg-accepted-preservation-baseline`: annotated on all three repositories at their preservation commits; existing tags unmoved; name collision checked (none pre-existed).

## Residual items and exceptions

- ~~Chorais commit SHA, tag object and push result recorded in the §67 evidence addendum~~ **Resolved:** commit `48e16ba016502d0870dd4fbcb97e70fe5d7dfd66`, tag object `a6c79c129b7df54bd382c66441dbbab9b883a15f`, push SUCCESS and remote-verified; addendum recorded in session-log §67.
- `lattice/site.css` and `lattice/generated/assets/site.css` whitespace delta excluded and disclosed (unattributable; no rendering effect). May be resolved by any future FUTURE-DOC-DP-4 regeneration pass.
- The 13 newly generated evidence pages are attributable to the accepted Closure Assessment and were intentionally included; they widen the generated corpus as the pipeline requires (recorded under FUTURE-DOC-DP-4 regen evidence).
- Publication fully verified (workflow success + live content) — no PENDING VERIFICATION residue.
- This act does not close WS-G. Final closure remains a separate Authority act, to be adjudicated on this evidence.
