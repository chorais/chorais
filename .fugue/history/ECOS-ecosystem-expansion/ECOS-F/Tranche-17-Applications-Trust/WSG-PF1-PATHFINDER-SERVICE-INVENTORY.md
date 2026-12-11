# WSG-PF1 — Pathfinder Service Inventory

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-02 (§3 stewardship definition, §4 responsibilities, §10 WSG-PF1) · ADDENDUM-01 (§2 PF-P1 responsibility mapping)
> Workstream: T17-W1 WS-G · Date: 2026-12-10 · Status: EXECUTED — COMPLETE · AWAITING AUTHORITY DISPOSITION
> Evidence discipline: **Fact** = verified in code / executed command / programme record; **Inference** = derived; **Assumption** = unverified posture. Overall confidence: HIGH (~88%).

## 1. Stewardship boundary of record

Per commission §3, Pathfinder is responsible for:

- **Discovery** — identifying candidate knowledge relevant to a goal.
- **Navigation** — orientation within the knowledge fabric.
- **Traversal** — movement through relationship-connected knowledge.
- **Path Finding** — producing explainable paths through that structure.
- **Collection Exploration** — using collections as discovery boundaries.
- **Knowledge Location** — resolving where knowledge lives and how it was found.

Per commission §3, Pathfinder is **not** responsible for:

- **Understanding Formation** — owned by Synthesis (WSG-S4).
- **Governance Decisions** — owned by the Governance Framework (WSG-S7).
- **Registry Stewardship** — owned by RegistryHub (WSG-S6) and, above it, the Registry authority estate (ADR-0151..0159).

**Fact (naming model of record):** "Pathfinder finds knowledge… does not create knowledge"
(`AUTHORITY-ECOS-F-16-GOVERNANCE-REALIGNMENT-01-ADDENDUM-02.md`, §5). No Pathfinder surface may
create, modify or interpret meaning; it may only locate, order, constrain and explain.

## 2. Distinctness determinations (AC-WSG-PF8/9/10 groundwork)

| Against | Distinction of record | Evidence |
|---|---|---|
| RegistryHub | RegistryHub stewards **meaning lookup** (registry families, resolution, validation); Pathfinder stewards **knowledge discovery** (candidates, traversal, explanation). RegistryHub resolves *what a thing is*; Pathfinder finds *what exists and why it was found*. | Phase-1 determination of record; commission §13. |
| Synthesis | Synthesis forms understanding (perspective conditioning, lens execution, composition); Pathfinder supplies candidates to that formation but never forms it. The designation handoff (DM-1 stage 5) is the boundary: Pathfinder renders provenance, Synthesis consumes. | WSG-D1 row 3; DM-1 chain stage `DESIGNATION-HANDOFF` (exercised, WSG-PF3 §1). |
| Governance | Governance decides (review/challenge/approval); Pathfinder consults governance (authority consultation per scope class, B-7 visibility) and reports denials content-free, but never decides. | Exercised chain trace: `authority consulted: class FA-ASSERTION (mode class, revision 18, regime RG-1)`. |

## 3. Responsibility realisation inventory

Six minimum responsibilities (commission §4) against the realised runtime:

| # | Responsibility | Status | Realised surface (Fact) |
|---|---|---|---|
| R1 | Discovery Sessions | **REALISED (structural)** | `lattice discovery` — B-8 executor (`internal/discovery`, dispatch `cmd/lattice/main.go` L129); persisted FD-DISCOVERY-RESULT-RECORDS with request identity, SHA-256, ordering digest, round-trip verification. `lattice discover` — DM-1 chain (`internal/addressing/chain.go`) with session identity default `discover-<UTC timestamp>`. SDK: `Session.Discover` (`sdk/executors.go` L144), byte-identical rendered trace. |
| R2 | Path Traversal | **NOT REALISED — proposed** | No traversal walk exists in `cmd/`, `internal/`, or `sdk/` (verified absence; traversal exists today only as lens vocabulary, e.g. `lens-pathfinder` terms in `cmd/lrv/main.go:1642`). Model of record defined in WSG-PF3 §2. |
| R3 | Collection Traversal | **PARTIAL** | Class-level: DM-8 collection accelerator narrows scope classes, fail-closed (exercised refusal recorded in WSG-PF3 §6). Membership-level constraint (records *inside* Collection Y): not realised. Collection behaviour B-4 (membership/parent/split/merge) is realised internally; no `lattice collection` lifecycle subcommand exists (verified absence). |
| R4 | Relationship Traversal | **NOT REALISED — proposed** | FA-RELATIONSHIP contract and acceptance ladder are realised (`internal/contract/gen/latticecontracts_gen.go` L1072-1082; `internal/behaviour/relationship.go`); the aggregate carries Incoming/Outgoing Relationship References, but no code walks them. |
| R5 | Discovery Queries | **REALISED (class-scope)** | B-8 request document (`request` / `scope.classes` / `materialisation` — closed key set, fail-closed); DM-1 flags (`-class` repeatable, `-collection` accelerator, `-id`); B-9 IA-04 query (`lattice query`) with register-declared WHERE fields. Goal-oriented discovery and filter dimensions beyond class scope: proposed (WSG-PF2 §4-5). |
| R6 | Discovery Explanations | **PARTIAL** | DM-1 `ChainTrace.Render()` renders a full per-stage execution-plan trace (exercised; WSG-PF3 §8); SDK `DiscoverResult.Rendered` is byte-identical. `lattice explain` exists but is an **address-resolution** explanation (`operatorAddressCommand`, `cmd/lattice/main.go` L77), not a discovery explanation. A dedicated discovery-explanation surface (Q-5 `pathfinder explain`): proposed. |

**Alignment with WSG-D3 status of record:** Discovery REALISED · Navigation PARTIAL · Path Analysis
PROPOSED · Collection Traversal PROPOSED — consistent with the inventory above; no accepted finding
reopened.

## 4. Existing surface inventory (facts)

- **CLI (`cmd/lattice`):** `discovery` (B-8 executor dispatch), `discover` (DM-1 chain operator), `query` (B-9 IA-04), `explain` (address resolution only).
- **SDK (`sdk/`):** `Session.Discover` (mirrors CLI; `DefaultDiscoveryScope` = FA-ASSERTION, FA-COLLECTION, FA-ENGRAM, FA-RELATIONSHIP), `Session.Dispatch`/`Session.Query` (raw B-8/B-9), `Session.Explain` (resolution trace).
- **Internal:** `internal/discovery` (B-8), `internal/addressing` (DM-1 chain, monotonic-narrowing property), `internal/query` (IA-04), `internal/behaviour` (B-4 collection, B-3 relationship), `internal/registryseam` (authority consultation, `RegisterRevision = 18`).
- **Corpus:** `internal/discovery/corpus_test.go` — ECOS-F:6:4 conformance gate over `tests/fixtures/discovery/` (28 fixtures), executed through the real B-8 executor on filesystem, SQLite and PostgreSQL with byte-determinism and non-mutation checks. **Fact:** all three suites pass at session time (`go test -count=1 ./internal/discovery/ ./internal/query/ ./sdk/` → ok).

## 5. Boundary assertion

**Fact:** no identifier named `pathfinder` exists in lattice code (only the lens-vocabulary string
`lens-pathfinder`, which is vocabulary data, not a surface). Pathfinder is therefore a **service
definition of record** in this package; every realised surface cited above already exists under its
stewardship responsibility, and every proposed surface is named in WSG-PF2 without inventing
stewardship.

**Assumption:** relationship-type vocabulary beyond the strategy vocabulary (`Supports`,
`Contradicts`) and lens vocabulary (`supports, contradicts, corroborates, challenges, derived-from`)
is not ratified as a closed register enum; WSG-PF3 §4 treats participation vocabulary as a
realisation requirement, not an assumption of record.
