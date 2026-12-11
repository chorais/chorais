# SDK-D4 — Developer Experience Analysis

> Commission: AUTHORITY-ECOS-F-17-WS-G-SDK-SEAM-01 (§2 SDK-1/SDK-2, §5 SA-4) · ADDENDUM-01 (§5 runtime review)
> Workstream: T17-W1 WS-G · Date: 2026-12-10 · Status: EXECUTED — ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SDK-SEAM-01-DISPOSITION-01)

## 1. SDK-1 — What does a developer actually need to build against Lattice?

Derived from the accepted developer-surface evidence (WSG-D4) and the canonical examples (WSG-C1..C3), a developer building against Lattice needs five capabilities, in descending frequency of need:

1. **Deterministic query and inspection** — ask the store structured questions and get stable, evidence-carrying answers (query dual form; show/list/enumerate/lookup/trace/verify/inspect/explain). *Fact:* 17 of 25 singleton `cmd/lattice` surfaces are reads (`SDK-D1 §2`).
2. **Governed ingestion** — import knowledge artefacts (record + family import) with admission semantics intact, and materialise exports. *Fact:* import/export/persist are admission-wrapped (`SDK-D1 §2` rows 15–17; `internal/store/admission`).
3. **Deterministic execution of understanding** — run lens chains and perspective sets and get replay-stable results (WSG-C3 §5–§7 digests stable).
4. **Executor flows** — discovery/assessment/determination/foundation as invocable steps with structured outputs (ECOS-F:6:2, 7:1–7:3).
5. **A stable public vocabulary** — confidence families (closed 50-family registry), generated contract types, addressing resolution — so tools speak the same language as the runtime without hand-parsing CLI text.

What a developer does *not* need: journal/stimulus machinery, lens conditioning internals, governance gates as callables, driver types, or demonstration-binary behaviour (SDK-D2 §2).

## 2. SDK-2 — Which capabilities are currently only available through CLI invocation?

- Fact: the CLI is the current integration surface; no public SDK exists (WSG-D4 accepted finding; act §1).
- Fact: `internal/` is not importable outside the module (Go internal-package semantics; `SDK-D2` header constraint).

Therefore **every capability listed in SDK-D1 §2–§4 — all 96 surfaces — is CLI-only today.** The ones with genuine developer-only reach (no operator equivalent) are narrow: the dual-form query executor, the discovery/assessment/determination/foundation executor flows, `understand` formation execution, and exchange export/import. Everything else (diagnostics, stewardship writes, demonstration binaries) is legitimately operator-facing and should remain so.

## 3. SA-4 — Preferred developer experience per stewardship responsibility

| Stewardship responsibility | Preferred surface | Reasoning |
|---|---|---|
| Knowledge query / inspection / export | **SDK** | Deterministic, reusable, structured results; CLI coupling is the only obstacle (M1 #1/#2/#4) |
| Knowledge import / persist | **SDK via admission facade** | Deterministic primitive, but raw write exposure would bypass admission (SDK-X6; M1 #7 facade-bound) |
| Understanding execution (lens chains, perspective sets) | **SDK** | Verified determinism (WSG-C3); CF-WSG-5 triangle preserved in the seam (M1 #5) |
| Executor flows (discovery → determination) | **SDK** | Executor pattern via Runtime seam (M1 #6) |
| Exchange export | **SDK** | Write-once semantics in code (`internal/exchange/exchange.go:168`; M1 #8) |
| Exchange import | **SDK now → API later** | Cross-fabric multi-consumer orientation (M1 #9) |
| Stewardship writes (family create/update/retire; registry writes) | **CLI** | Human-attributed acts; declared requested/executed/reviewed/approved-by provenance (M1 #11/#12) |
| Diagnostics & health (doctor/status/diagnostics/audit/validate/capabilities) | **CLI** | Procedural operator workflows (M1 #14) |
| Visualisation (topology, fabric) | **CLI** | Human-facing derived inspection (M1 #13) |
| Node test surface | **CLI** | Authority-boundary refusals are evidence, not API (M1 #16) |
| Provider configuration | **CLI** (machine config via SDK facade later) | Local operator estate (M1 #15; SDK-D2 §3) |
| Demonstration instruments (cmd/lifecycle, cmd/understanding) | **CLI, internal classification** | Teach, do not contract (M1 #17/#18) |
| Replay & evidence investigation | **lrv / CLI** | Reference instrument, protected (ADDENDUM-01 §6; DECOR R-17-2/3) |
| Multi-consumer services (registry writes, exchange import at scale, future Synthesis service) | **HTTP/API (future)** | OUTCOME-C posture behind AG-4/P5 (M1 §2) |

## 4. Verdict: Hybrid — deliberately

**SA-4 verdict: Hybrid.** The developer experience should be a deliberate hybrid, not a migration:

- **SDK** for deterministic read/query/import/export/execute — the 56 OUTCOME-B surfaces of SDK-D1 §6, reached through facades (`invocation.Runtime` seam, admission-wrapped writes, driver-free store seam).
- **CLI** for stewardship acts with human attribution, diagnostics, and visualisation — the 38 OUTCOME-A surfaces.
- **Future HTTP/API** for multi-consumer exchange/registry/synthesis postures — OUTCOME-C, deferred behind AG-4/P5, not assumed by this commission.
- **lrv stays untouched** — replay and evidence investigation remain with the Reference Runtime (ADDENDUM-01 §6, §10).

This satisfies SDK-4's precondition analysis at the posture level: the hybrid keeps governance and replay mechanisms out of any public seam while giving developers the deterministic half they actually need (SDK-D4 §1).

**Confidence Score: 86 · Level: HIGH** — every assignment traces to an SDK-M1 row and a verified surface classification in SDK-D1; no surface is assigned to more than one boundary class.
