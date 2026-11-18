# ECOS-E:14 Findings Report — Trust Audit Remediation & Provider Alignment

**Work Unit:** ECOS-E:14
**Date:** 2026-11-06
**Status:** Executed — awaiting authority disposition

## Executive summary

ECOS-E:14 re-executed the ECOS-E:10 capability trust audit against the
current implementation state and remediated every remediable standing
finding. The outcome: **no misadvertisement remains in the declared
provider corpus**; delete capability is now declared on every provider
that exposes delete mechanics; the registry's type-level acceptance now
matches its runtime acceptance; and the wrong-key read hazard is closed.
Replay-Survivability is reassessed per provider and is demonstrable within
declared continuity conditions. Implementation reality and declared
capability reality are materially aligned across the Memory subsystem.

The tranche is corrective and evidential. No architecture, topology,
lifecycle, capability-model, governance or GOV change was made; no ADR
action is required.

## Acceptance matrix

### Trust Audit (TA)

| ID | Requirement | Evidence |
|---|---|---|
| TA-1 | Audit rerun | Full six-provider re-census with explicit E:10→E:14 delta (Trust Audit Reassessment Report) |
| TA-2 | All providers assessed | SQLite, InMemory, Faiss, FilePersistent, Redis (lazy), Qdrant (lazy) — all censused (E-T) |
| TA-3 | Capability delta recorded | Delta table per claim: Misadvertised 1→0; delete absent→declared ×4; persistence claims reaffirmed Unverified (E-T) |
| TA-4 | Evidence attached | Every delta carries its evidence class (E-S/E-T; E-D/E-O absence recorded) |
| TA-5 | Audit report produced | `ECOS-E-14-TRUST-AUDIT-REASSESSMENT-REPORT.md` |

### Alignment (AL)

| ID | Requirement | Evidence |
|---|---|---|
| AL-1 | Provider alignment assessed | Five-stage chain (declared→projected→negotiated→consumed→mechanics) per provider (E-T) |
| AL-2 | Declaration drift assessed | Projection equals raw `capabilities()` per provider; no E12-CP-001 anywhere |
| AL-3 | Capability drift assessed | Dead-declaration / unconsumed-declaration sweep: none; Qdrant surface mismatch dispositioned |
| AL-4 | Alignment diagnostics produced | INV-9-5 unclassified-key warnings enumerated exactly per provider; never dropped |
| AL-5 | Alignment report produced | `ECOS-E-14-PROVIDER-ALIGNMENT-REPORT.md` |

### Misadvertisements (MA)

| ID | Requirement | Evidence |
|---|---|---|
| MA-1 | Standing findings reviewed | INV-9-6, INV-9-7(adj), INV-9-8(decl), INV-E13-5, derived-advertisement sweep |
| MA-2 | Disposition recorded | Remediate/Reaffirm/Accept per finding (Misadvertisement Remediation Report) |
| MA-3 | Remediations validated | INV-9-6 and INV-E13-5 remediated and machine-validated (E-S + E-T) |
| MA-4 | Evidence attached | Source assertions + parametrised census tests |
| MA-5 | Report produced | `ECOS-E-14-MISADVERTISEMENT-REMEDIATION-REPORT.md` |

### Replay (RP)

| ID | Requirement | Evidence |
|---|---|---|
| RP-1 | Replay reassessed | Per-provider posture: Conditionally Satisfied / Unmet / Condition-Dependent (Replay Survivability Reassessment Report) |
| RP-2 | Provider replay posture assessed | Continuity declarations censused; no provider declares replay survivability (Class D discipline) |
| RP-3 | Identity continuity validated | E:11 sequence re-executed under capability-aware runtime (E-T) |
| RP-4 | Recovery continuity validated | recover 2/0-rejected from persisted state only (E-T) |
| RP-5 | Replay report produced | `ECOS-E-14-REPLAY-SURVIVABILITY-REASSESSMENT-REPORT.md` |

### Findings (FIN)

| ID | Requirement | Evidence |
|---|---|---|
| FIN-1 | Outstanding findings reviewed | INV-E13-7, INV-9-8, INV-E13-3, INV-E13-5, INV-9-10/9-12, routed observations (Runtime Alignment Findings Report) |
| FIN-2 | Resolution status determined | Remediated ×3; Accepted ×1; Reaffirmed ×1; Verified-holding ×2; Routed ×2 |
| FIN-3 | Routing updated | Filter coverage asymmetry + continuity declaration gaps routed to implementation inventory |
| FIN-4 | Evidence attached | Runtime tests for each remediation (E-T) |
| FIN-5 | Findings report produced | This report + `ECOS-E-14-RUNTIME-ALIGNMENT-FINDINGS-REPORT.md` |

### ADR Protection (ADR)

| ID | Requirement | Evidence |
|---|---|---|
| ADR-1 | ADR-0093 preserved | No layer/authority change; facts-not-verdicts separation exercised (E-T) |
| ADR-2 | ADR-0110 preserved | Boundary-owned persistence semantics verified through runtime path (E-T) |
| ADR-3 | ADR-0111 preserved | Identity continuity re-verified end to end (E-T) |
| ADR-4 | ADR-0113 preserved | Lifecycle persist/recover/replay verified (E-T) |
| ADR-5 | ADR-0114 preserved | Class B/C-only remediations; vocabulary untouched (E-S + E-T) |

**Acceptance matrix: 30/30 executed**, per the deliverables listed below.

## Deliverables

1. `ECOS-E-14-TRUST-AUDIT-REASSESSMENT-REPORT.md`
2. `ECOS-E-14-PROVIDER-ALIGNMENT-REPORT.md`
3. `ECOS-E-14-MISADVERTISEMENT-REMEDIATION-REPORT.md`
4. `ECOS-E-14-PROVIDER-CAPABILITY-CENSUS-REPORT.md`
5. `ECOS-E-14-REPLAY-SURVIVABILITY-REASSESSMENT-REPORT.md`
6. `ECOS-E-14-RUNTIME-ALIGNMENT-FINDINGS-REPORT.md`
7. `ECOS-E-14-EVIDENCE-BASELINE-REFRESH-REPORT.md`
8. `ECOS-E-14-ADR-IMPACT-ASSESSMENT.md`
9. This findings report.

## Code remediations (E-S)

1. `chorais/memory/backends/faiss_vector_memory.py` — `index` corrected to
   `in-process-brute-force-cosine`; `supports_delete: True`;
   `continuity_class: "execution-only"` added (INV-9-6).
2. `chorais/memory/backends/sqlite_memory.py`,
   `chorais/memory/backends/in_memory.py`,
   `tests/memory/file_persistent_memory_provider.py` —
   `supports_delete: True` added (mechanics-without-declaration
   eliminated; INV-E13-5).
3. `chorais/memory/memory_runtime.py` — `read_json` fallback uses a
   retrieved candidate only when its identity matches the requested
   namespace/key; otherwise not-found (INV-9-8).
4. `chorais/memory/registry.py` — `MemoryAdapterLike = Union[MemoryAdapter,
   MemoryBackend]` widening; register/get/select/entry-build parameters
   aligned (INV-E13-7); four `# type: ignore[arg-type]` removed from
   `tests/memory/test_capability_runtime.py`; E:13 loud-absence tests
   repointed to a dedicated `DeleteMechanicsWithoutDeclarationBackend` stub.
5. `tests/memory/test_trust_audit_alignment.py` — new 50-test E:14
   alignment suite (TA/AL/MA/RP/FIN/ADR coverage).

## Test evidence (E-T)

- `tests/memory/test_trust_audit_alignment.py` — **50 passed** (new).
- `tests/memory` full suite — **158 passed** (108 baseline + 50 new).
- `tests/unit -k memory` — **699 passed** (baseline held).
- Golden/faiss suites (`tests/mvp/memory`, `tests/fastlane/x1011`) —
  **18 passed** (baselines held).
- Diagnostics clean on all touched files.

## Findings of record

- **INV-E14-1** — The declared provider corpus now contains **zero
  misadvertisements**: INV-9-6 (Faiss `index`) remediated and validated;
  the derived-advertisement sweep is clean across all six providers.
- **INV-E14-2** — Mechanics-without-declaration is eliminated:
  `supports_delete` is declared on exactly the four providers exposing
  `delete_json`; the census rule (declared ⇔ mechanics) is machine-verified.
- **INV-E14-3** — Redis/Qdrant persistence claims (`"configurable"` /
  `"durable"`) are reaffirmed Unverified: they are honest Class C facts
  whose remediation path is evidential (E-D/E-O), not declarative.
- **INV-E14-4** — Qdrant's vector-search declaration/mechanics surface
  mismatch is a consumption-mapping scope matter, not a misadvertisement;
  the declaration is truthful and a declared, loud generic consumption
  route exists. Routed.
- **INV-E14-5** — Filter-key coverage asymmetry (SQLite/Redis/Qdrant
  `source`-centric; Faiss `namespace`; InMemory/File all three) is a real
  vocabulary-expressiveness limit of the single boolean
  `supports_filters`. Routed to future capability-evolution consideration.
- **INV-E14-6** — INV-E13-7 remediation (registry type-level acceptance
  widened to runtime reality) required no consumer changes: capability
  runtime, governance surface and hub consumers were already
  union-compatible by construction.
- **INV-E14-7** — The E:13 test suite's INV-E13-5 pins (loud delete
  absence against the file provider) were intentionally invalidated by the
  remediation and repointed to a dedicated stub; the pinning intent is
  preserved. Recorded as a remediation-ripple of record.
- **INV-E14-8** — SQLite/Redis/Qdrant/InMemory declare no
  `continuity_class` despite substrate characteristics. Continuity facts
  are provider-authoritative (Class C); E:14 does not invent provider
  facts. Routed to implementation inventory (declaration refinement).
- **INV-E14-9** — Replay-Survivability is per-provider: Conditionally
  Satisfied (FilePersistent, within declared continuity conditions), Unmet
  (Faiss execution-only; InMemory ephemeral), Condition-Dependent
  (Redis/Qdrant, environment-routed). The E:10 blanket "UNMET" no longer
  holds; maturity elevation remains unperformed (E:10 framework / GOV).
- **INV-E14-10** — No provider holds L4 (Verified) or L5 (Operational)
  evidence status after E:14; no trust, maturity, compliance or
  certification assignment was performed.

## Scope discipline

- No new memory architecture; no topology, lifecycle or capability-model
  change; no ADR creation, amendment or extension.
- No GOV implementation; no GC-01..GC-07 execution; no trust/verification/
  maturity/compliance/certification/admissibility assignment.
- No protocol change beyond provider-side declarations of existing
  mechanics; no provider-protocol expansion.
- No commits made; no other tranches' records touched.
- Explicit non-scope respected throughout (commission §Explicit Non-Scope).

## Exit criteria

- The E:10 trust audit has been rerun and produces a refreshed,
  evidence-backed position for every provider and capability under review.
- Every outstanding trust-audit and provider-alignment finding has been
  Resolved (remediated), Reclassified (accepted/reaffirmed/verified), or
  Explicitly Routed.

**Status: Executed — awaiting authority disposition.**
