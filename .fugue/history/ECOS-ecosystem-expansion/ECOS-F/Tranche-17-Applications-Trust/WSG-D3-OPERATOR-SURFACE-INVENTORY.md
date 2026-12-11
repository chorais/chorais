# WSG-D3 — Operator Surface Inventory

> Commission: AUTHORITY-ECOS-F-17-WS-G-COMMISSION-01 (§4, §5; AC-WSG-2, AC-WSG-3)
> Workstream: T17-W1 WS-G — Proof Of Usability
> Deliverable class: WS-G execution-package record (Tranche-17, mutable while ECOS-F:17 is open)
> Date: 2026-12-10 · Status: EXECUTED — DELIVERED

## 0. Realised-Surface Evidence Base

Operator surfaces of record (direct repository observation, `lattice/cmd/`):

- **`cmd/lattice`** — the INV-1 entry point of the Scoped Runtime Invocation
  Surface (ECOS-F:6). Subcommands of record: `discovery, assess, propose,
  determine, foundation, query, enumerate, registry, topology, address, node,
  persist, provider, understand, assertion, perspective, lens, engram,
  discover, lookup, trace, verify, inspect, explain, validate, audit,
  diagnostics, doctor, status, export, import, fabric, capabilities`
  (`cmd/lattice/main.go` L46–96). Fail-closed contract: unrealised
  behaviours print `NOT REALISED`; unknown usage exits 2 (L41–44).
- **`cmd/lattice-exchange`** — Model-1 knowledge-exchange fabric CLI
  (LRV2 P2 realisation of WSF-D7-OD1): participant export through the
  Layer-A authority-trust gate into a write-once exchange point; participant
  import with receiver-side gate evaluation, provenance extension and
  governance recording (`cmd/lattice-exchange/main.go` L1–31).
- **`cmd/lifecycle`** — ECOS-F:9:5 governed-lifecycle demonstration CLI
  (trigger → schedule → stimulus → review → projection → progression audit →
  replay; zero-grant paths, REQ-9-05) (`cmd/lifecycle/main.go` L1–17).
- **`cmd/understanding`** — ECOS-F:8:9 Understanding-Artefact lifecycle
  demonstration CLI (create → persist/admit → inspect → resolve →
  trust-consume → replay → use) (`cmd/understanding/main.go` L1–15).
- **`lrv`** — Reference Runtime (Protected Programme Asset, R-17-3). It is
  *not* an operator surface; per R-17-5 documentation distinguishes
  Reference → Operational → Application runtimes.

## 1. Inventory — WSG-S1..S7 Minimum Surfaces

Status vocabulary: **REALISED** (command of record executes the surface) ·
**PARTIAL** (adjacent realised capability; dedicated operator surface
incomplete) · **PROPOSED** (no operator surface of record; plan item in
WSG-D5). A stewardship domain is presented as a domain, never as a runtime
service (CF-WSG-4).

### WSG-S1 Lattice Stewardship (Knowledge Artefacts: assertions / relationships / engrams at base storage level — commission §4)

| Minimum surface | Status | Surface of record |
|---|---|---|
| Knowledge Artefact Import | **REALISED** | `lattice import`; exchange-side import via `lattice-exchange -mode import` |
| Knowledge Artefact Export | **REALISED** | `lattice export`; `lattice-exchange -mode export` (governed, write-once exchange point) |
| Knowledge Artefact Inspection | **REALISED** | `lattice inspect / trace / explain / verify`; `lattice enumerate`; `lattice capabilities` |
| Knowledge Artefact Query | **REALISED** | `lattice query` (B-9 executor + object-query fast path, AC-CLI-14) |
| Knowledge Artefact Lifecycle | **PARTIAL** | `lattice assertion / perspective / lens / engram` lifecycle subcommands; `lifecycle` demonstration CLI (F:9 corpus); full operator lifecycle workflow surfaces remain WSG-D5 work |

### WSG-S2 Synaptic Stewardship

| Minimum surface | Status | Surface of record |
|---|---|---|
| Relationship Inspection | **PARTIAL** | relationship content reachable via `lattice query / inspect / enumerate` at base-storage level; no relationship-dedicated inspection surface |
| Relationship Traversal | **PROPOSED** | internal traversal machinery of record; no operator traversal surface |
| Contradiction Exploration | **PROPOSED** | re-evaluation machinery (`internal/reeval`, F:10 §6 contradiction relationship model); no operator exploration surface |
| Relationship Stewardship | **PROPOSED** | formation/decay/confidence ownership defined (naming model §4); operator surface not realised |

### WSG-S3 Pathfinder Stewardship

| Minimum surface | Status | Surface of record |
|---|---|---|
| Discovery | **REALISED** | `lattice discovery` (B-8 executor); `lattice discover` |
| Navigation | **PARTIAL** | `lattice lookup` + addressable object-query fast path; navigation-as-workflow not yet a surface |
| Path Analysis | **PROPOSED** | F:10/F:12 placement and locality models exist; no operator path-analysis surface |
| Collection Traversal | **PROPOSED** | collection model of record (F:5 `collection-model.md`); no operator traversal surface |

### WSG-S4 Synthesis Stewardship

| Minimum surface | Status | Surface of record |
|---|---|---|
| Understanding Generation | **REALISED** | `lattice understand`; `understanding` demonstration CLI (full Understanding-Artefact lifecycle) |
| Perspective Execution | **PARTIAL** | `lattice perspective` lifecycle subcommand; multi-perspective execution path is invocation-guidance-bound (CF-WSG-5) |
| Lens Execution | **PARTIAL** | `lattice lens` lifecycle subcommand; lens-conditioning invocation guidance must be documented (CF-WSG-5, source LV-02) |
| Composition Review | **PROPOSED** | no operator composition-review surface |

### WSG-S5 Iceberg Stewardship

| Minimum surface | Status | Surface of record |
|---|---|---|
| Snapshot | **PROPOSED** | F:12 §6 snapshot model of record (layered snapshots + manifest); no operator snapshot surface |
| Archive | **PROPOSED** | F:12 §7 archive model of record; no operator archive surface |
| Recovery | **PROPOSED** | F:12 §9 ordered-restoration model of record; `restartcheck` exists as restart verification instrument, not operator recovery |
| Rehydration | **PROPOSED** | F:10 §13 / F:12 §7 rehydration model of record; no operator surface |

### WSG-S6 RegistryHub Stewardship

| Minimum surface | Status | Surface of record |
|---|---|---|
| Family Review | **PARTIAL** | registry family model of record (ADR-0158/ADR-0159 lineage); `registergen` instrument; no family-review operator surface |
| Registry Inspection | **REALISED** | `lattice registry` |
| Registry Administration | **PARTIAL** | registry lifecycle machinery realised; administration surface incomplete |
| Registry Change History | **PROPOSED** | change-history model present in registry records; no operator surface |

### WSG-S7 Governance Framework

| Minimum surface | Status | Surface of record |
|---|---|---|
| Review | **PARTIAL** | governance records route as descriptive data through the certified governance path (REQ-9-05 zero grant paths); operator review surface incomplete |
| Challenge | **PROPOSED** | contradiction/challenge model of record (F:10 §6; F:12 §13); no operator challenge surface |
| Approval | **PROPOSED** | governance decision model of record; no operator approval surface |
| Decision | **PARTIAL** | `internal/determination` machinery of record (`cmd/lattice` imports); operator decision surface incomplete |
| Audit | **REALISED** | `lattice audit`; `lattice validate`; evidence-package outputs across demonstration CLIs |

## 2. Operator Workflows (AC-WSG-3)

Workflows a real operator can execute today, without knowledge of RTM/CEM
or validation harnesses (commission §1):

1. **Knowledge intake:** `lattice import` → `lattice inspect` →
   `lattice query` → `lattice explain` (traceability without tooling knowledge).
2. **Governed exchange:** participant A `lattice-exchange -mode export` →
   participant B `-mode import` (authority-trust gate, provenance extension,
   governance recording) → `lattice inspect` of imported artefacts.
3. **Operational posture:** `lattice status / doctor / diagnostics / audit /
   validate` (health and integrity posture).
4. **Understanding:** `lattice understand` → `understanding` lifecycle
   demonstration → replay (Understand → Replay posture of record).
5. **Runtime selection:** `lattice provider / capabilities / persist` across
   the fs/sqlite/postgres store classes (WSG-D2 §1).

Proposed workflows (Iceberg recovery, Synaptic contradiction exploration,
governance review/approval) are sequenced in WSG-D5 §2 — none is claimed
as usable today.

## 3. Surface Classes Applied (commission §5)

Realised classes: **CLI** (`lattice`, `lattice-exchange`, demonstration
instruments) and **Operator Surface** (status/doctor/diagnostics/audit
family). API / Service Interface / Developer SDK / Administrative Surface
are addressed in WSG-D4–D5; no class is realised merely because it *can* be
created — every realised surface corresponds to an accepted stewardship
responsibility (commission §3).

## 4. Naming And Runtime Discipline (binding)

- All surfaces above are **Operational Runtime instruments**; `lrv` remains
  the Reference Runtime (R-17-2/R-17-5). Future operator documentation must
  carry the three-runtime distinction (ADDENDUM-01 §12).
- Stewardship domains are never described as deployed services (CF-WSG-4);
  "REALISED" above means *an operator command exists*, nothing more
  (Presence ≠ Influence, DISPOSITION-02 §11).

## 5. Classification Discipline

- **Facts:** command inventory and behaviour contracts cited from
  `lattice/cmd/*/main.go` locators; model locators for proposed-surface
  baselines.
- **Inferences:** PARTIAL classifications (adjacent-capability reasoning);
  workflow "usable today" claims rest on documented command contracts, not
  user trials — a usage assessment remains WSG-D6/D5 work.
- **Assumptions:** none beyond inherited foundations (R-17-1).

**Confidence Score: 86 · Level: HIGH** — every status cell is anchored to a
cited command or model locator; no contradictions surfaced; residual
uncertainty is the PARTIAL/PROPOSED boundary judgement, which is stated
with its reasoning per row.
