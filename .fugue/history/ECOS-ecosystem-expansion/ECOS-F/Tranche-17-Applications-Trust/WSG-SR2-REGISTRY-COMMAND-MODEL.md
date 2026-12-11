# WSG-SR2 — Registry Command Model

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-01 (§7 command model; §13 WSG-SR2)
> Workstream: T17-W1 WS-G · Date: 2026-12-10 · Status: EXECUTED — ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-01-DISPOSITION-01)
> Evidence discipline: Fact = verified; Inference = derived; confidence HIGH (~87%).

## 1. Determination of record

**The six Phase-1 registry commands are realised through a Hybrid surface: CLI
for operators, SDK for developers, Service API deferred (OUTCOME-C).**

- The registry read plane **already exists** on both surfaces today: CLI
  `lattice registry …` (F14-1-D5) and the SDK registry facade (SDK-P5,
  realised and accepted under SDK-REALISATION-01).
- No new command binary is required: registry commands are subcommands of the
  existing `lattice` binary. **Makefile consequence (standing instruction):**
  adding registry *subcommands* changes nothing in the Makefile `CMDS` list —
  `CMDS` enumerates binaries, and `lattice` is already listed. Any Phase-1
  implementation commission adds `case "list" | "inspect" | "resolve"` under
  `cmd/lattice/registry.go`, not a new `cmd/` directory.
- No Service API is authorised by this commission (§6 explicit exclusions;
  OUTCOME-C behind AG-4/WS-S).

## 2. The six commands — semantics of record

| Command | Determined semantic | Current surface | Surface verdict | Notes |
|---|---|---|---|---|
| `registry list` | Enumerate declared records for one class (or search across classes with pattern/state selectors), disclosing ACTIVE / RETIRED / TOMBSTONE posture per entry | CLI `registry enumerate` + `registry search`; SDK `Enumerate` + `Search` | **Hybrid (CLI + SDK)** — `list` is the operator-facing composition; whether it becomes a new verb or stays as `enumerate`/`search` aliases is an implementation-naming decision under CF-WSG-4 (stewardship naming guidance) | No new capability; deterministic, stateless |
| `registry inspect` | One-record deep view (state, tip, retired-by, tombstone-for, document size/content) composed with estate posture (audit: register revision, registry mode, counts) | CLI `registry query` (record) + `registry audit` (estate); SDK `Query` + `Audit` | **Hybrid** — `inspect` = query-of-record + posture disclosure; presentation-layer composition over existing capabilities | No new capability; RM-11 posture discipline preserved |
| `registry query` | Exact-reference lookup returning state/tip/lineage pointers and (if visible) the document | CLI `registry query`; SDK `Registry.Query` | **Hybrid — already realised both surfaces** | Fail-closed; silent fallback eliminated (ADR-0153 RC-05) |
| `registry resolve` | **New semantic defined by Phase 1:** resolve one registry identity (`{namespace, name, version}` per ADR-0151) through the ADR-0153 canonical regimes (RG-1..RG-5) to a single record reference with a single failure classification — earliest-applicable-layer precedence (ADR-0153 D-6), silent fallback ELIMINATED (RC-05), fail-closed on non-resolution | CLI: **not yet present**; SDK: addressing-level `Session.Resolve` exists, registry-level resolve does not | **CLI + SDK** — the only Phase-1 command requiring *new* surface implementation (a thin, deterministic composition over `Query` tip-resolution + family/class scoping per ADR-0153 D-3) | Requires Authority disposition of this model before implementation (lrv protection doctrine does not apply — this is operational-plane, not reference-runtime behaviour; no `lrv` change contemplated) |
| `registry families` | Disclose the five declared families and their mechanically sourced class scopes (REG-17); `-family F` narrows to one family's scope | CLI `registry families`; SDK `Families()` / `FamilyClasses()` / `Registry(f).Scope()` | **Hybrid — already realised both surfaces** | Scope refusals are typed (F14-1-FAMILY / F14-1-SCOPE) |
| `registry validate` | Validate a document against generated-contract validation + registry conditions; conditions-never-records — nothing is admitted or persisted | CLI `registry validate`; SDK `Registry.Validate` | **Hybrid — already realised both surfaces** | Read-only by definition (RM-10) |

## 3. Command-model rules of record

1. **Fail-closed everywhere.** Every command refuses rather than degrades;
   non-conformant reports exit non-zero; no synthesised success
   (`cmd/lattice/registry.go:3–7` — existing posture, preserved).
2. **Family scoping constrains classes, never the operation set** (REG-6/7) —
   all six commands accept the `-family` flag without semantic change.
3. **Provider selection at capability level** (`-provider filesystem|sqlite|postgres`)
   — command model never exposes driver internals (SDK-C6 heritage).
4. **No new vocabulary.** Command names are operator grammar over declared
   registry operations; class/family/state vocabularies remain registry-driven
   (SDK-C3 heritage; CF-WSG-5 invocation guidance respected).
5. **Write commands remain outside the service model.** `create`/`update`/
   `remove` stay CLI steward acts through Registry Mode admission; they are
   **not** service commands in Phase 1 (commission §6 exclusions; SDK-M1 #7
   facade-bound posture).

## 4. Implementation-posture statement (Fact)

Phase 1 of this commission is definition-only (§3: define boundaries, contracts,
commands, runtime responsibilities, scaling characteristics **before** broader
service implementation occurs). No code was changed by this commission. The
command model above is the Phase-1 specification of record for a subsequent
implementation commission; the only genuinely new work item it defines is the
`registry resolve` surface (a deterministic read-plane composition), with
`list`/`inspect` as naming compositions over realised capabilities.

**Inference:** an implementation commission realising this model would touch
`cmd/lattice/registry.go` (subcommand cases) and `sdk/registry.go` (resolve
facade) only — additive, no runtime-behaviour change to existing operations,
Makefile unchanged (`lattice` already in `CMDS`).
