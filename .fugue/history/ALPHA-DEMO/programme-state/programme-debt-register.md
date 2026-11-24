# ALPHA-DEMO — Programme Debt Register

**Programme:** ALPHA-DEMO · OPEN
**Source:** discovery artefact `.fugue/state/ALPHA-DEMO/programme-inputs.md` (2026-11-22); Authority Charter Act §2/§6/§7.

## Disposition Rule

This register catalogues; it dispositions nothing. Every row carries its recorded source. Rows are dispositioned only by recorded authority acts (charter evaluation, tranche-opening rulings, or explicit authority determinations). No row is silently absorbed into tranche scope.

## §A — ALPHA-DEMO-Visible Inherited Items (adjacent; not yet dispositioned)

| # | Item | Source (recorded) | Owner at open | Relevance | Disposition requirement |
|---|---|---|---|---|---|
| A1 | **Lattice Tranche 7:1 work uncommitted and unpushed** — `internal/assessment/`, `cmd/lattice/main.go` diff, `README.md` untracked on HEAD `8f65060` (unpushed vs `origin/main` `8cbf76a`) | Repository signal: `lattice/` git status (verified 2026-11-22); execution record `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-7-Knowledge-Execution-Determinations/ECOS-F-7-1-execution-record.md` | Orphaned by ECOS dormancy (ECOS-F:7 closed by `ECOS-F-7-tranche-closure-determination.md`, 2026-11-22) | Lattice demonstrations and fabric visualisation (charter §5) build on this code | Authority disposition: commit under ALPHA-DEMO demonstration hygiene (AP-6 baseline additive) or route to ECOS reactivation. **DISPOSITIONED 2026-11-22 by Directive ALPHA-D1** — "Confirm Lattice 7:1 Commit and Push" (hygiene only): ECOS-F:7 work found committed at `bd32d97` (in sync with origin); README tracked + build binaries gitignored in hygiene commit `a48b2e4` (pushed); working tree clean. Evidence: `.fugue/history/ALPHA-DEMO/DIRECTIVE-ALPHA-D1.md` §Execution Evidence. CLOSED |
| A2 | **Sutarti cross-node networking stubs** — `join_mesh` makes no HTTP call (`sutarti/runtime/core.py:346-357`, "For now, just record the peer"); `/api/registry/merge` returns canned response (`sutarti/web/api.py:226-236`); propagation/merge algorithms exist unwired (`sutarti/mesh/clustering.py:229`; `sutarti/registry/distributed.py:225`) | Repository evidence (verified 2026-11-22); related visibility `ECOS programme-debt-register.md` §B8 | Sutarti internals assessment — future-activation territory (B8 destination unchanged) | Charter §5 "Sutarti — cluster execution, runtime topology demonstrations": cross-node topology demos impossible without §6-controlled implementation | AP-1 truthful scoping at ALPHA-DEMO:1 gap assessment; any wiring is §6 Runtime Enhancements work with its own commissioning. **DISPOSITIONED 2026-11-22 (ALPHA-01 assessment §6):** split into (i) wiring items — join handshake, `from_dict`, export/merge wiring, snapshot exchange (Wiring S–M, no new algorithms — real merge + conflict policies exist in `DistributedRegistryTier`); (ii) §6 Controlled Implementation if commissioned in :2; (iii) **correction recorded:** `MeshPropagation.merge_peer_snapshot` is itself a stub — the prior "algorithm exists unwired" claim held only for `DistributedRegistryTier.merge_snapshot`. Destination: ALPHA-DEMO:2 candidate pool (cluster demo scope, AP-1-honest framing) |
| A3 | **Suite-green concern** — 18,929 collected tests not green at HITL-3 exit; R2 residual (Batch-M legacy timeouts) and R3 residual (`tests/verification/test_fastlane_cli.py` intermittent) ratified as recorded drift, owners unchanged | `ECOS programme-debt-register.md` §A5/§B1/§B2; `.fugue/project-roadmap.md` §5 | Batch-M legacy deferred items (R2); verification-suite owning authority (R3) — **not ALPHA-DEMO** | ALPHA-DEMO must pin its demo build at a known-good commit (AP-1); does not absorb suite-green ownership | Owners unchanged; ALPHA-DEMO carries the concern for demo baseline selection only. **DISPOSITIONED 2026-11-22 (ALPHA-01 assessment §6):** owners unchanged; ALPHA-DEMO pins its demo build at the known-good baseline and does not absorb ownership; the intermittent `test_fastlane_cli.py` is not on any demo path. Carried in register |
| A4 | **XM8 hash reconciliation (E3)** — six drifted files + later-tranche accumulation; remediation deferred to a programme-closure concern | `ECOS programme-debt-register.md` §E3 | Recorded destination: ECOS programme closure — destination now ambiguous under dormancy | Any demo change to pinned files breaks pins loudly (C5 discipline) | Authority re-route decision if/when triggered; no action at open. **DISPOSITIONED 2026-11-22 (ALPHA-01 assessment §6):** no action in :1; all recommended :2 items avoid pinned surfaces; re-freeze remains an Expected Freeze Event at ECOS programme closure; authority re-route only if a demo need touches a pinned file. Destination unchanged (ECOS closure) |

## §B — Constraints In Force (binding on all ALPHA-DEMO work)

| # | Constraint | Source |
|---|---|---|
| B1 | **ADR-RX-01 standing pause** — no ADR-RX-01 implementation; lift is its own recorded authority decision | `ECOS programme-debt-register.md` §C1; charter §2 |
| B2 | **Post-closure cluster execution/activation + unfencing** requires separate recorded authority | `ECOS programme-debt-register.md` §C2 |
| B3 | **O-R10 consensus-before-arbitration** — binding on any arbitration work, including any consensus-into-arbitration wiring | `ECOS programme-debt-register.md` §C4 |
| B4 | **DP-7 provider-validation claim boundary** — bounded to recorded target (remote Ollama, `gemma4:12b`); narrowing/expansion requires recorded claim-boundary decision with real-wired-tests discipline; governs AD-SC-3 | `ECOS programme-debt-register.md` §A2 |
| B5 | **XM8 freeze discipline** — digest `72586f2b…a328c6`; pinned changes break loudly; authority-owned re-freeze | `ECOS programme-debt-register.md` §C5 |
| B6 | **HITL-3 reference corpus sentinels** — 5 parse/IR regression sentinels (P-R9); breakage is a loud intended signal | `ECOS programme-debt-register.md` §C6 |
| B7 | **Protected areas** — `docs/adr/`, `docs/design/`, `docs/architecture/` approval-required; `archive/` always protected | `.fugue/fugue-config.yaml` `protected:` |
| B8 | **Thirteen ECOS-F standing pauses** — carried unlifted, preserved by charter §2; each lift is its own authority act; Lattice DF-B (membership) / DF-C (placement) uncommissioned (ADR-0142 AD-05) | ECOS-F tranche records; `lattice/README.md` L18-22; charter §2 |
| B9 | **AP-6 demonstration baseline** — the committed pre-ALPHA-DEMO repository state is authoritative; work is additive, traceable, demonstration-justified | Charter amendment AD-A1 |

## §C — Resolved-for-Traceability

| # | Item | Resolution | Evidence |
|---|---|---|---|
| C1 | CLI Mode B transport wiring + operator-facing installed-CLI provider invocation (ex-ECOS §A1) | Adopted as ECOS-D:5; executed under `AD-ECOS-D-5-CS-01`; accepted by authority 2026-10-22 | `ECOS programme-debt-register.md` §A1, register note 7 |
| C2 | CT-1 registry/state contradiction | RESOLVED — closure position upheld; projections reconciled | `CT-1-RECONCILIATION-DETERMINATION` (recorded verbatim in `programme-charter.md`) |

## §D — Forward Expectations Consumed by Reference

- XM8 re-freeze remains an Expected Freeze Event at (ECOS) programme closure — `ECOS programme-debt-register.md` §E3/FC-E3.
- Artifact-set-wide SHA pinning remains routed to RC — `ECOS programme-debt-register.md` §B14.
- Recorded lineage ECOS → HITL-4 → GOV → RC retained by AD-1; ALPHA-DEMO closure determination interacts with this lineage per charter §10 — `.fugue/project-roadmap.md` §7.

*End of register. This register catalogues; it dispositions nothing.*
