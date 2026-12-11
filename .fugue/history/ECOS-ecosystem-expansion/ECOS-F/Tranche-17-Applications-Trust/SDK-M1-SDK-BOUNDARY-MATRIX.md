# SDK-M1 — SDK Boundary Matrix

> Commission: AUTHORITY-ECOS-F-17-WS-G-SDK-SEAM-01 ADDENDUM-01 (§4 SDK-M1)
> Workstream: T17-W1 WS-G · Date: 2026-12-10 · Status: EXECUTED — ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SDK-SEAM-01-DISPOSITION-01)
> Required columns: Capability | Stewardship Domain | Current Surface | Proposed Surface | Decision | Justification
> Decision vocabulary: OUTCOME-A CLI Only · OUTCOME-B Public SDK Candidate · OUTCOME-C Service API Candidate · OUTCOME-D Internal Only (ADDENDUM-01 §3)
> Scope note: `lrv` is excluded from extraction analysis (ADDENDUM-01 §6; Protected Programme Asset). Outside-scope tooling binaries (certify, conformance, reeval, registergen, behaviourgen, restartcheck, absencecheck, fidelitycheck, semantic-matrix) are classified in SDK-D2 as build/validation tooling, not SDK candidates.

## 1. Master matrix

| # | Capability | Stewardship Domain | Current Surface | Proposed Surface | Decision | Justification |
|---|---|---|---|---|---|---|
| 1 | Knowledge query (B-9 executor + object query) | Lattice | `lattice query` (dual form) | SDK: query over `store.Store` | **OUTCOME-B** | Named OUTCOME-B example (ADDENDUM-01 §3); deterministic; repeated workflow; accepted evidence (`internal/query`; ECOS-F:6:3; WSG-C1 §4 verified) |
| 2 | Knowledge inspection (show/list/enumerate/lookup/trace/verify/inspect/explain) | Lattice | `lattice` family + address operators | SDK: inspection read-side | **OUTCOME-B** | Knowledge Inspection named example; read-only, deterministic, evidence-preserving; accepted evidence (IA-01/F14-2-D2) |
| 3 | Knowledge import (record + family import) | Lattice | `lattice import`, `lattice <family> import` | SDK: import via admission path | **OUTCOME-B** | Knowledge Import named example; certified-admission-wrapped; accepted evidence (ADDENDUM-05) |
| 4 | Knowledge export (record + family export) | Lattice | `lattice export`, `lattice <family> export` | SDK: export read-side | **OUTCOME-B** | Pairs with #3; deterministic record materialisation; accepted evidence |
| 5 | Understanding execution (lens chains, perspective sets, conflict strategies) | Synthesis | `lattice understand` | SDK: deterministic formation execution | **OUTCOME-B** | Verified deterministic (WSG-C3 §5–§7 digests stable); reusable; CF-WSG-5 invocation triangle must be preserved in any SDK shape |
| 6 | Discovery / assessment / determination / foundation executors (B-8/B-11/ECOS-F:7:3) | Pathfinder · Synthesis | `lattice discover/assess/propose/determine/foundation` | SDK: executor pattern | **OUTCOME-B** | Deterministic executor seam (`Runtime.Dispatch`); accepted evidence (ECOS-F:6:2, 7:1–7:3) |
| 7 | Record persist (validate + atomic persist) | Lattice | `lattice persist` | SDK: persist **only via certified admission facade** | **OUTCOME-B (facade-bound)** | Primitive is deterministic, but raw write exposure would bypass admission (SDK-X6) — facade required; accepted evidence (IA-01, `internal/store/admission`) |
| 8 | Exchange — export | Lattice | `lattice-exchange -mode export` | SDK: `exchange.Export` | **OUTCOME-B** | Named OUTCOME-B example; accepted OUV-4 evidence; write-once semantics preserved in code, not convention (`internal/exchange/exchange.go`) |
| 9 | Exchange — import | Lattice | `lattice-exchange -mode import` | SDK now; **Service API later** | **OUTCOME-B → OUTCOME-C** | Cross-fabric, multi-consumer orientation; governance gate + agreement must stay server-side trust decisions (WSG-C2 §6) |
| 10 | Registry read-side (enumerate/search/query/validate/export/families/audit) | RegistryHub | `lattice registry <op>` | SDK: registry inspection | **OUTCOME-B** | Deterministic reads over governed meaning-plane; accepted evidence (ECOS-F:14:1) |
| 11 | Registry write-side (create/update/remove/reconcile) | RegistryHub | `lattice registry <op>` | CLI now; Service API later | **OUTCOME-A → OUTCOME-C** | Steward acts with human attribution today; multi-consumer governance service is the P5 posture (AG-4) |
| 12 | Object lifecycle writes (create/update/retire — 4 families) | Lattice (per family) | `lattice <family> create/update/retire` | CLI Only | **OUTCOME-A** | Procedural stewardship acts carrying declared attribution (requested/executed/reviewed/approved-by); human-facing by design |
| 13 | Topology / fabric visualisation | Lattice | `lattice topology`, `lattice fabric` | CLI Only (package stays internal-adjacent) | **OUTCOME-A** | Human-facing derived inspection; low reuse as a contract; `topology.Derive` classified in SDK-D2 |
| 14 | Health & diagnostics (doctor/status/diagnostics/audit/validate) | Lattice | `lattice` operator commands | CLI Only | **OUTCOME-A** | Named OUTCOME-A examples (doctor/status/diagnostics/audit); operational, procedural |
| 15 | Provider configuration estate | Lattice | `lattice provider` | CLI Only | **OUTCOME-A** | Local operator configuration; machine config handled via facade in SDK (SDK-D2) |
| 16 | Node test surface (incl. authority-boundary refusals) | Lattice | `lattice node` | CLI Only | **OUTCOME-A** | Test/evaluation surface; its create/remove refusals are authority-boundary evidence, not an API |
| 17 | Lifecycle demonstration CLI (SEED…EVIDENCE phases) | Governance Framework | `cmd/lifecycle` | Internal Only (demonstration instrument) | **OUTCOME-D (CLI-published)** | ECOS-F:9:5 demonstration + evidence corpus instrument; not a reusable developer contract |
| 18 | Understanding demonstration CLI (CREATE…USE phases) | Synthesis | `cmd/understanding` | Internal Only (demonstration instrument) | **OUTCOME-D (CLI-published)** | ECOS-F:8:9 demonstration instrument; same reasoning as #17 |
| 19 | Certified admission pipeline | Governance Framework | `internal/store/admission` | Internal; exposed only via #3/#7 facades | **OUTCOME-D** | Governance mechanism (ADDENDUM-01 §3 OUTCOME-D criteria) |
| 20 | Authority-trust gate (Layer A) | Governance Framework | `internal/authoritytrust` | Internal Only | **OUTCOME-D** | Governance mechanism; never a library call for third parties — trust decisions are governance acts |
| 21 | Provenance chain resolution | Governance Framework | `internal/provenance` | Internal (read-resolution via facade later) | **OUTCOME-D** | Canonical governance metadata machinery |
| 22 | Evidence journal (LRV-H1) + stimulus/replay machinery | Iceberg (evidence preservation) | `internal/journal`, `internal/stimulus*` | Internal Only | **OUTCOME-D** | Replay mechanism internals (OUTCOME-D criteria); exposure would freeze mechanism evolution (ADDENDUM-01 §10 risk) |
| 23 | Lens conditioning projection + conflict resolution | Synthesis | `internal/lens` (conditioning/conflict) | Internal Only (chain execution via #5 facade) | **OUTCOME-D** | Conditioning mechanism; must remain free to evolve; invocation guidance CF-WSG-5 binds the public shape |
| 24 | Generation replay twins | Synthesis | `internal/generation` `Replay*` | Internal Only | **OUTCOME-D** | Replay mechanism; deterministic stability required, but not a developer contract |
| 25 | Contract vocabulary (generated types/validators) | Lattice | `internal/contract/gen` | Could Become Public (generated, never hand-edited) | **OUTCOME-B (generated facade)** | The shared vocabulary any SDK needs; generated from the Canonical Contract Register — publication must preserve generation gate (`registergen -verify`) |
| 26 | Confidence family taxonomy | Lattice | `internal/confidence` | Could Become Public (pure leaf) | **OUTCOME-B** | Closed 50-family surface, stable, replay-safe (accepted registry R2); exemplified in WSG-C1 |
| 27 | Addressing/resolution core | Lattice | `internal/addressing` | Could Become Public (via facade) | **OUTCOME-B** | Deterministic resolution; underpins inspection (#2) |
| 28 | Registry seam designation resolution | RegistryHub | `internal/registryseam` | Requires Facade | **OUTCOME-D → facade** | Seam between identity/addressability/admission/trust; expose resolution results, not seam mechanics |
| 29 | Operator session/config | Lattice | `internal/operator` | Requires Facade | **OUTCOME-D → facade** | SDK entry session shape exists (`operator.Open`), but config resolution is operator machinery |
| 30 | Store provider seam (`store.Store` + fs/sqlite/postgres) | Lattice | `internal/store/*` | Requires Facade | **OUTCOME-D → facade** | Driver types (pgx, modernc) must never leak; SDK exposes provider *names* + `Capabilities`, not drivers |
| 31 | Invocation hosting seam | Lattice | `internal/invocation` | Requires Facade | **OUTCOME-D → facade** | `Open/Register/Dispatch` is the natural SDK kernel but is a hosting mechanism today |
| 32 | Codegen & validation tooling (registergen, behaviourgen, harness, certify, fidelity, absence, restart, semantic, descriptor) | Governance Framework (programme tooling) | `cmd/*` + `internal/*` | Internal Only | **OUTCOME-D** | Programme build/validation instruments; outside the four in-scope binaries; never developer contracts |

## 2. Boundary summary (ADDENDUM-01 §11)

| Boundary | Contents |
|---|---|
| **Clear CLI Boundary** | #12, #13, #14, #15, #16, #11 (write-side) — stewardship acts, human attribution, diagnostics |
| **Clear SDK Boundary** (candidates, not yet realised) | #1–#10 read/inspect/import/export/execute; #7 facade-bound; #25–#27 facades |
| **Clear Service API Boundary** (future, P5 posture) | #9 import at scale, #11 registry services, future Synthesis service — behind AG-4 |
| **Clear Internal Boundary** | #17–#24, #28–#32 — mechanisms, gates, journals, tooling |

**Counts:** 32 capability rows · 10 OUTCOME-B · 3 OUTCOME-B→C transitions · 6 OUTCOME-A→C/adjacent · 13 OUTCOME-D · 0 unclassified (TD-SDK-3).

**Confidence Score: 86 · Level: HIGH** — every row cites realised surfaces and accepted evidence; no row promotes an internal-only capability without explicit reasoning (AC-SDK-10).
