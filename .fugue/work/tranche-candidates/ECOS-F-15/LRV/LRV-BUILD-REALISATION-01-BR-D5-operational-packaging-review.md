# LRV-BUILD-REALISATION-01 BR-D5 — Operational Packaging Review

**Programme:** ECOS-F:15 LRV · **Act:** AUTHORITY-ECOS-F-15-LRV-BUILD-REALISATION-01
**Status:** CANDIDATE — executor deliverable, awaiting Authority disposition

## 1. BR-1 determination — LRV as product

**`lrv` is a first-class build output.** Evidence:

- `make lrv` and `make build` (via `bin/lrv`) both produce it as a named,
  documented binary.
- `cmd/lrv` carries a complete flag surface, typed refusals, governance
  disclosures and its own test suites (`main_test.go`, `recovery_test.go`,
  `transport_config_test.go`).
- `docs/developer-build-guide.md` documents it as the validation harness of
  record with run, configuration and replay posture.

It is not a test-only artefact: it is the executor surface through which
every accepted LRV corpus estate (S5→S12 lineage) was produced.

## 2. Observations and dispositions

| Observation | Disposition |
|---|---|
| Pre-built binaries (`lattice`, `lrv`, `restartcheck`) sat at the repository root with no declared build path | `make tools` / `make build` now canonicalise binary production; `make clean` removes built binaries. Root binaries remain compatible outputs of `make tools`. |
| Live endpoint default was an operator LAN IP embedded in source | Promoted to declared configuration (BR-D2) and **disclosed** in the developer guide §5 — a default of record, not a secret. |
| Recovery bound was a hard-coded const | Promoted to a governed, tightenable configuration value rendered truthfully in the journal disclosure (byte-identical at 3). |
| No third-party onboarding material existed | BR-D4 guide added under `docs/`. |

## 3. Runtime boundary and scope discipline

- No new architecture, no contract change, no governance model change: the
  act adds configuration surfaces and a build entry point only.
- The closed model set and PR-5 bound are recorded as **governance of
  record**, deliberately outside configuration authority.
- Realisation claims remain within the Single Application / Self Hosted /
  Clean Room boundary.

## 4. Relationship to the traceability matrix

RTM-1..RTM-6 answer *where is capability X proven*; this act answers *how
does somebody actually run capability X*. The developer guide is the
demonstration-path companion for the harness surface and can be referenced
by the User Journey Matrix (RTM-6) as the entry point for any capability
demonstrated through `lrv`.

## 5. Items deliberately left out of scope

- Packaging formats beyond source + Makefile (Homebrew, containers, release
  pipelines) — not commissioned; would be LRV2 / future-work items if
  wanted.
- CI pipeline definition — not commissioned.
- Version-pinning / vendoring changes — dependency set unchanged.
