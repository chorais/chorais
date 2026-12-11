# PFR2-D2 — Experimental Design

> Commission: AUTHORITY-ECOS-F-17-WS-G-CF-PFR-2-INVESTIGATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-CF-PFR-2-DISPOSITION-01)

## 1. Design principle

Evidence-led, positive-only. The null hypothesis (Pathfinder influences nothing) is retained unless an executed differential meets a commission pass condition. Every claim in PFR2-D4..D8 traces to an executed leg captured verbatim. No production code was modified; the battery is script-only (`scripts-pfr2/build-estate.sh`, `scripts-pfr2/exercise.sh`) over the realised Pathfinder binary of record.

## 2. Fixture substitution justification (mandatory disclosure)

The commission mandates reuse of EX-CONF, EX-EXCH, EX-LENS-101, EX-SUN and FX-A..FX-F where possible, and requires justification for substitutes. The design reuses the **EX-SUN heritage fixtures** as the sole content basis: every estate record is built from the certified positive-conformance fixture set through the certified `lattice persist` mechanism (the estate-creation mechanism of record; no `seed` command exists in the runtime). No fixture was regenerated, recreated or substituted in content. The estates themselves are fresh `/tmp`-volatile copies rebuilt per run from those fixtures — a build-time operation, not a fixture substitution — because the differential harness requires pristine estate copies per leg (declared discovery-record identity collisions fail closed, PF-E109 discipline). EX-CONF, EX-EXCH, EX-LENS-101 and FX-A..FX-F exercise surfaces (registry, exchange, lens, mutation, conditioning) outside the discovery-understanding chain under test; they are not executable substitutes for a discovery estate and were not invoked.

## 3. Estate conditions (built by `scripts-pfr2/build-estate.sh`)

| Estate | Composition (post-build count) | Variable vs base |
|---|---|---|
| `/tmp/pfr2-estate` (base) | FA-ASSERTION 4 · FA-LENS 1 · FA-PERSPECTIVE 1 · FA-RELATIONSHIP 1 (Accepted Supports heat↔orbit) | — (control) |
| `/tmp/pfr2-estate-reduced` | FA-ASSERTION 3 · FA-LENS 1 · FA-PERSPECTIVE 1 · FA-RELATIONSHIP 1 | minus asrt-flow-001 (corpus membership) |
| `/tmp/pfr2-estate-tension` | FA-ASSERTION 4 · FA-LENS 1 · FA-PERSPECTIVE 1 · FA-RELATIONSHIP 7 · FB-GOVERNANCE-RECORDS 1 | Synaptic-derived artefacts only: trusted Causes 0.90 (AutoAccept), trusted Does-Not-Cause (EscalationRequired), 1 logical contradiction entity; **zero FA-ASSERTION change** |
| `/tmp/pfr2-estate-denial` | FA-ASSERTION 5 · FA-LENS 1 · FA-PERSPECTIVE 1 · FA-RELATIONSHIP 1 | plus asrt-mesh-001, `Visibility Classification: Mesh` ⇒ fail-closed B-7 denial at access (ADR-0136 D-5) |

## 4. Arms and instrument

The sanctioned Pathfinder differential harness is the instrument of record (AC-PFR-9/13 provenance):

| Arm | Kind | Posture |
|---|---|---|
| PF-DI1 | discovery (blind) | scoped enumeration + visibility evaluation (B-7) over FA-ASSERTION; discovery behaviour never consulted |
| PF-DI2 | discovery (enabled) | governed DM-1 chain (governance filter → visibility gate → collection → discovery → designation → resolution) over FA-ASSERTION; discovery record persisted |
| PF-RI1 | relationship (blind) | same enumeration, relationship behaviour never consulted |
| PF-RI2 | relationship (aware) | blind set widened by exactly one hop over admissible FA-RELATIONSHIP records, every expansion/rejection disclosed |

Candidate digest discipline: SHA-256 over canonical Class/ID candidate lines in canonical sorted order. Declared discovery identities (`pfr2-di-001`, `pfr2-ri-001`) — never defaulted — for replay byte-identity.

## 5. Leg plan (all legs captured verbatim into `/tmp/pfr2-ev/`)

| Leg | Purpose | Commission evidence leg |
|---|---|---|
| 01 | Discovery differential, base estate (PF-DI1 vs PF-DI2), understanding formed per arm | E1 |
| 02 | Relationship differential, base estate (PF-RI1 vs PF-RI2), expansion-additions disclosed | E1 (mechanism probe, PFR2-I5) |
| 03 | Same discovery differential over the tension estate (identical declared inputs) | E5 (dynamic), E1 |
| 04, 05 | Replay executions over pristine copies, byte-identical declared inputs | E4 |
| 06 | Understand, base, 4-id evidence (sensitivity anchor) | E2 control |
| 06b | Understand, base, 3-id evidence (corpus-isolation anchor) | E2 control |
| 07 | Understand, reduced estate, identical 3-id evidence | E2 control |
| 08, 09 | Synthesis over tension estate, default vs `-tension` disclosure | E5 (disclosure invariance) |
| 10 | Estate-write accounting around the differential and understand executions | AC-CFPFR2-1 support |
| 11 | Static grep over `internal/discovery`, `internal/addressing`, `internal/pathfinder` for the tension token, with positive and negative pattern self-tests | E5 (structural) |
| 12 | Discovery differential over the denial estate (Mesh-reserved assertion; fail-closed B-7) | E1 boundary condition |
| 13 | Attribution probe: materialised request render, base vs tension estate, identical declared evidence | E3 |

## 6. Validity discipline

- **Within-run comparisons only.** Estate builds are not byte-deterministic across builds (`persist` embeds timestamps; relationship content digests differ between build runs). All differential, replay and attribution comparisons in this commission are within-run. Cross-run digest comparison is invalid and was not relied upon.
- **Capture headers stripped before content diffing.** The `=== name ===` first line always differs between legs; all harness verdicts strip it before diffing.
- **Fresh estate copies per leg.** Discovery-record identity collisions fail closed; no leg re-runs an enabled arm against an estate already holding that record identity.
- **Grep pattern self-tested.** The tension-token pattern `(^|[^a-zA-Z])tension([^a-zA-Z]|$)` carries a positive control (fires on standalone `tension`/`TENSION`) and a negative control (does not fire on `extension`, `tensionful`, `tensionless`, `detensioned`).
- **No `/tmp` persistence claims.** Evidence is embedded verbatim into the deliverable set of record; `/tmp` is volatile.

## 7. Instrument verification

`go build ./...` green over the realised runtime of record; the binary executed is `/tmp/pfr2-lattice`, built from the unmodified working tree containing the realised Synaptic, Tension and Synthesis packages (I05/TI-era state). The commission authorises no production-code changes; none were made.
