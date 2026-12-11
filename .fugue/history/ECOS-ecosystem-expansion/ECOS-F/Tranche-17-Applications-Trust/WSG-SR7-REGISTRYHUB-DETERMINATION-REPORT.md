# WSG-SR7 — RegistryHub Determination Report

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-01 (§13 WSG-SR7; §14 acceptance criteria; §16 authority intent)
> Workstream: T17-W1 WS-G · Programme: ECOS-F:17 · Date: 2026-12-10 · Status: EXECUTED — ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-01-DISPOSITION-01)
> Consolidates: WSG-SR1 (inventory) · WSG-SR2 (command model) · WSG-SR3 (surface matrix) · WSG-SR4 (scaling) · WSG-SR5 (storage) · WSG-SR6 (authority boundary).
> Evidence discipline: Fact = verified; Inference = derived; confidence HIGH (~87%).

## 1. Determination of record

**RegistryHub is definable as the first fully-defined stewardship service
implementation pattern — a stateless, read-plane service over the authoritative
registry estate, with governance-coupled writes remaining at the steward surface
and dissemination flowing one-way with disclosed register revision.**

- Phase-1 scope was definition-only (commission §3); **no code was changed** and
  no service was implemented. The determination defines the pattern a subsequent
  implementation commission realises.
- The registry read plane already exists on CLI and SDK surfaces (Fact); Phase 1
  contributes the *service pattern*, not new capability — except one defined
  new semantic: `registry resolve` (ADR-0153-conformant, fail-closed,
  single-classification).

## 2. The Phase-1 core question answered

**How does an operational runtime consume registry functionality without
coupling itself to registry implementation?**

Through the service pattern of record:

1. **Consume through declared operation surfaces, not implementation.** Consumers
   use the registry operation set (list/inspect/query/resolve/families/validate)
   over the certified provider contract — never registry internals. The gating
   discipline is repository-layer Registry Mode, provider-portable by
   construction (WSG-SR5 §1), so consumers are decoupled from store engine,
   estate layout and admission internals alike.
2. **Consume revision-consistent meaning.** Every read is conformed to
   RegisterRevision 18 (RM-1, sourced never invented); every disseminated copy
   discloses its revision; staleness refuses rather than silently serves
   (RC-05 posture). Consumers couple to *revision-stamped meaning*, not to
   estate state.
3. **Consume through stewardship ownership.** The service surface is the
   RegistryHub stewardship domain's declared duty (Family Review, Registry
   Inspection; WSG-D3/D5), so consumer coupling is to a stewardship
   responsibility, which is precisely the commission §2 principle.

## 3. Acceptance criteria (commission §14)

| AC | Criterion | Verdict | Evidence |
|---|---|---|---|
| AC-WSG-SR1 | Registry capabilities mapped | **SATISFIED** | 10-capability inventory with doctrine bases (WSG-SR1 §2) |
| AC-WSG-SR2 | Command surfaces defined | **SATISFIED** | six-command model with semantics + surface verdicts (WSG-SR2 §2), Makefile posture explicit (WSG-SR2 §1, §4) |
| AC-WSG-SR3 | Authority boundaries explicit | **SATISFIED** | role table + steward placement (WSG-SR6 §2–§3) |
| AC-WSG-SR4 | Scaling characteristics documented | **SATISFIED** | SR-1..SR-4 answered with verdicts (WSG-SR4 §2–§6) |
| AC-WSG-SR5 | Storage suitability documented | **SATISFIED** | fs/sqlite/postgres verdicts + AR-1..AR-3 (WSG-SR5 §1–§4) |
| AC-WSG-SR6 | Authority vs dissemination split explained | **SATISFIED** | one-directional flow + independent role classification (WSG-SR6 §1–§4) |
| AC-WSG-SR7 | Independent reviewer can explain why RegistryHub exists | **SATISFIED** | §2 of this report: consume registry capability without coupling to registry implementation, under stewardship ownership |
| AC-WSG-SR8 | Independent reviewer can explain how RegistryHub differs from the Registry | **SATISFIED** | steward vs authority; stateless service plane vs authoritative estate; gatekeeping vs authorship; four structural preventions of the §15 failure mode (WSG-SR6 §3–§4) |

## 4. Commission questions ledger

| Question | Answer of record | Where |
|---|---|---|
| SR-1 readers without coordination | Yes — stateless read plane, revision-consistent | WSG-SR4 §2 |
| SR-2 write governance coupling | Yes — mandatory (RM-1/RM-2) | WSG-SR4 §3 |
| SR-3 reads from disseminated copies | Yes, conditionally — revision-disclosed | WSG-SR4 §4 |
| SR-4 caches without authority | Yes, conditionally — governed promotion only | WSG-SR4 §5 |
| AR-1 filesystem operation | Yes — operational today (default provider) | WSG-SR5 §2 |
| AR-2 SQLite insufficiency point | Concurrent writers / networked fan-in / definition fan-in growth | WSG-SR5 §3 |
| AR-3 Postgres-preferred functions | Concurrent definition writes; multi-service fan-in; operational-scale reconcile/audit; future write APIs | WSG-SR5 §4 |
| AR-4 dissemination location | Exchange/locality boundary, never the authoritative store | WSG-SR5 §5 |
| AR-5 authority | The Registry (ADR-0151..0159 + estates); RegistryHub is steward | WSG-SR5 §6, WSG-SR6 §5 |
| Command surfaces CLI/SDK/API/Hybrid | Hybrid — CLI + SDK; Service API deferred (OUTCOME-C) | WSG-SR2 §1 |

## 5. The service pattern of record (commission §16 — reference model for successor services)

The RegistryHub pattern, generalised for Pathfinder, Synthesis, Governance,
Iceberg and future service realisation:

```
STEWARDSHIP DOMAIN (responsibility of record — WSG-D3/D5)
   ↓ derives (never invents) the service boundary
SERVICE PLANE
   ├─ read plane: stateless resolution against primary truth (SI-1 posture)
   ├─ write plane: governance-gated at the single authoritative boundary
   │   (steward surface in early phases; service APIs only by later,
   │    explicitly gated commission)
   └─ dissemination: one-way, revision-disclosed, subordinate copies
AUTHORITY remains doctrine + estate; the service never accumulates it
FAILURE posture: fail-closed everywhere; staleness refuses; no silent fallback
STORAGE: chosen per scale posture (responsibility-property, WSG-D2), never
   per convenience; governance portability is structural
COMMANDS: operator grammar (CLI) + developer facade (SDK) + deferred service
   API — hybrid, per maturity, never everything-public
```

**Inference:** the pattern's transferable invariants are (1) stewardship
derivation, (2) stateless read plane, (3) governance-gated write plane,
(4) revision-disclosed one-way dissemination, (5) fail-closed posture, and
(6) hybrid surface maturity. Each successor service must disposition these six
explicitly — they are the proposed standing constraints on Phases 2–6.

## 6. Carry-forward and next steps of record

- **New work item defined:** `registry resolve` (CLI subcommand + SDK facade)
  per ADR-0153 — the only Phase-1 item requiring new implementation; additive;
  no runtime-behaviour change to existing operations; Makefile unchanged
  (`lattice` already in `CMDS`; subcommands are not binaries — standing
  instruction honoured).
- **Naming decisions deferred to implementation under CF-WSG-4:** whether
  `list`/`inspect` land as new verbs or as operator aliases over
  `enumerate`/`search`/`query`/`audit` (WSG-SR2 §2).
- **Phases 2–6 queue:** Pathfinder → Synthesis → Governance → Iceberg →
  Cross-Service Integration Assessment, each consuming the §5 pattern.
- **Standing constraints proposed of record:** SDK-C1..C6 heritage applies to
  any SDK-side service facade; AG-4/WS-S gates all service write APIs and trust
  claims; CF-WSS-1/2 remain WS-S-scope.
- **Not done here (by scope):** no service implementation, no Service API, no
  registry write API, no federation/trust realisation, no `lrv` change, no
  commit, no registry mutation.

## 7. Authority observation echoed

The most important outcome of Phase 1 is clarity, and the clarity achieved is
this: **RegistryHub exists to serve the Registry, and everything about the
defined pattern — statelessness, one-way dissemination, revision disclosure,
governance-gated writes — is arranged so that it can never quietly become the
Registry.** The pattern is ready to be the reference model for the operational
service layer of Lattice.

**Posture:** EXECUTED — ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-
SERVICE-REALISATION-01-DISPOSITION-01) · ALL PHASE-1 ACCEPTANCE CRITERIA
SATISFIED · UNCOMMITTED (G-11/G-12). SP-1..SP-6 elevated to programme
guidance by the disposition (§9); Phases 2–6 shall disposition them
explicitly before implementation (disposition §11).
