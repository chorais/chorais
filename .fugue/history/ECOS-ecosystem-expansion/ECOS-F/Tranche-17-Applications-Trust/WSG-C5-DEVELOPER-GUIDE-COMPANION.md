# WSG-C5 — Developer Guide Companion

> Commission: AUTHORITY-ECOS-F-17-WS-G-CANONICAL-01 (§11 WSG-C5)
> Workstream: T17-W1 WS-G — Proof Of Usability
> Date: 2026-12-10 · Status: EXECUTED · ACCEPTED (CANONICAL-01-DISPOSITION-01 §1, 2026-12-10)
> Companion to WSG-C1/C2/C3. Written for developers and future agents; no programme-history knowledge required.

## 1. What this companion is

The developer's map of the canonical examples: which packages realise
each behaviour, what invariants the code enforces, and the binding
documentation obligations any future WS-G developer work inherits. All
locator citations were verified against the realised repository.

## 2. Surface map — where each canonical behaviour lives

| Behaviour | Realised in | Key locators |
|---|---|---|
| Confidence value (declared, decimal, fail-closed) | `cmd/lattice` lifecycle + understand | `cmd/lattice/lifecycle.go L112, L136–151`; `cmd/lattice/understand.go L137–149` |
| Confidence family (closed 50-vocabulary) | `internal/confidence` (module-private closed surface) | `internal/confidence/confidence.go L44–101` (vocabulary), `L131–150` (Profile), `L18–21` (orthogonality); bound by `confidence_test.go L106–150` |
| Family carriage on descriptor runs | `cmd/lrv` | `cmd/lrv/main.go L1003–1011` (validation), `L436–449` via `provider_llm.go` (wire contract); corpus vocabulary map `L1650–1690` |
| Query by canonical confidence | `internal/query` | `internal/query/request.go L77–81, L300–308` |
| Exchange (export/gate/write-once) | `internal/exchange` + `cmd/lattice-exchange` | `internal/exchange/exchange.go L163–288` (Export), `L314–327` (writeOnce, O_EXCL); `cmd/lattice-exchange/main.go L40–76` (flags, exit semantics) |
| Exchange (import/verify/extend/record) | `internal/exchange` | `internal/exchange/import.go L95–254` (pipeline), `L219–231` (provenance extension), `L329–375` (extendAuthority, refuses fabrication) |
| Lens conditioning (canonical projection) | `internal/lens` | `internal/lens/conditioning.go L1–38` |
| Lens conflict doctrine | `internal/lens` | `internal/lens/conflict.go L1–7` |
| Lens replay (drift refused) | `internal/lens` | `internal/lens/execute.go L252–262` |
| Replayable journal stages | `internal/journal` | `internal/journal/journal.go L33–43, L84–94` (weighted evaluation is replayable) |
| Multi-perspective execution (N runs) | `cmd/lrv` | `cmd/lrv/main.go L105, L190–204` (not combinable with `-perspective-set`) |

## 3. Invariants the code enforces (do not weaken them)

These are the behaviours the canonical examples *teach*, and each is
load-bearing:

1. **Fail-closed over silent repair** — out-of-range confidence, Draft
   perspectives, absent provenance mappings, digest mismatches: refused,
   never clamped/defaulted/fabricated.
2. **Write-once evidence surfaces** — exchange points, import reports,
   exchange records. `O_EXCL`, ET-1 on collision, exit 1. Evidence is
   never a mutable workspace.
3. **Provenance extend-never-replace** — `extendAuthority` preserves all
   pre-existing keys and refuses to act where provenance is not genuinely
   declared (KEM §10).
4. **Gate twice** — authority-trust evaluated at origin *and* at receiver
   on the artefact as received, before extension: "provenance may travel,
   trust remains local".
5. **Determinism with disclosed variance** — reruns are byte-identical
   except explicitly disclosed, never-digested fields (e.g. execution
   timestamp). Lens replay drift is an error.
6. **Conflict is visible, not decided** — visibility strategy attributes
   all matches; protected-lens conflicts resolve only by declared
   governance values.
7. **Governance gates interpretation instruments** — only Active
   perspectives/lenses execute (E-ENUM-MEMBERSHIP refusal).

## 4. Invocation guidance (CF-WSG-5 — binding)

Keep two deliberately distinct paths distinct in any code or docs you
write:

- **Lens conditioning — ONE formation:** `-lenses` on `lattice understand`
  conditions a single understanding (chain, vocabularies, conditioning
  carried on the event; ordering significant).
- **Multi-perspective — N independent runs:** `-multi-perspective` on
  `lrv` executes one independent run per declared perspective of a
  descriptor. Not combinable with `-perspective-set` (`cmd/lrv/main.go L190–204`).
- **Perspective sets condition one formation** — `-perspective-set` +
  `-conflict-strategy {priority|weighted|ordered|visibility|hybrid}` on
  `understand`.

Any future SDK/API work must preserve this triangle; collapsing them
would silently change understanding semantics.

## 5. The SDK gap (honest boundary)

`internal/` packages are module-private and not importable outside the
`lattice` module — the realised integration surface today is the CLI.
There is **no SDK yet**; scheduled P2-5 (WSG-D5 §1). Do not describe the
CLI as an SDK, and do not import `internal/...` from external code.

## 6. Runtime distinction for developers (R-17-5)

| Runtime | Entry points | Modification regime |
|---|---|---|
| Reference Runtime | `cmd/lrv` | Protected Programme Asset: behavioural change classes LC-1..LC-9 require an explicit Authority act; routine no-behavioural-change work (bug fix, refactor, docs, perf, build, ergonomics) proceeds freely |
| Operational Runtime | `cmd/lattice`, `cmd/lattice-exchange`, `cmd/lifecycle`, `cmd/understanding`, … | WS-G commissioning regime (serial commissions, R-17-4) |
| Application Runtime | none realised | Future (P5, deferred; AG-4) |

Canonical examples are teaching instruments built on the *operational*
runtime, with the reference runtime cited where it is the authoritative
evidence source (journal replay, corpus runs).

## 7. Documentation obligations inherited by this work (DP-1..DP-6, binding)

Every WS-G documentation artefact — including the three canonical
examples — must preserve explicitly:

| DP | Behaviour | Where preserved in this programme |
|---|---|---|
| DP-1 | Lens Behaviour | WSG-C3 in full |
| DP-2 | Perspective Conditioning | WSG-C3 §5–§6, §7 |
| DP-3 | Knowledge Evolution | WSG-C1 §2, §3 (evolution row), §7 |
| DP-4 | Governed Knowledge Transfer | WSG-C2 in full |
| DP-5 | Operational Recovery | Recovery surfaces not yet built (P3/P4). Preserved here as: the doctrine pointer (lens vocabulary `recovery, availability, restart, failure, observability` — WSG-C3 §5) and the honest open-work record in WSG-C4 §7. Not claimed realised. |
| DP-6 | Governed Runtime Behaviour | WSG-C1 §4 (fail-closed), WSG-C2 §6 (refusals), WSG-C3 §9 (governance gating); companions §4 |

## 8. Extension guidance for future agents

- **Adding a stewardship surface?** First name the stewardship
  responsibility it exercises (WSG-D5 §0); if you cannot, it is
  technical decomposition and does not belong (WSG-D3 §3).
- **Adding a lens?** New lens vocabulary beyond the harness map and the
  four estate lenses touches lens-corpus scope — currently future-LRV2
  territory (CF-LRV2-3 routed; DECOR Routed Items); do not extend in
  WS-G without an Authority act.
- **Adding a store provider?** Respect the storage spectrum findings
  (WSG-D2 §1): single-owner vs multi-connection is a service-by-service
  decision; no postgres-everywhere.
- **Testing:** the canonical walkthroughs double as integration-script
  material — every command in WSG-C1 §4–§6, WSG-C2 §4–§6, WSG-C3 §5–§7
  is verified-executable against throwaway directories.

**Confidence Score: 86 · Level: HIGH** — locators verified against the
realised repository; invariants stated as enforced behaviours observed in
execution, not aspirations.
