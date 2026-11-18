# ECOS-E:8E Findings Report — Memory Boundary Realisation and Lifecycle Implementation

Tranche: ECOS-E:8E
Date: 2026-11-06
Status: EXECUTED — AWAITING AUTHORITY CLOSURE
Normative authority consumed: APS-MEM-001; PF-MEM-001…004; ADR-0107…0113 (nothing reopened)

## 1. Final determination

The ratified memory model is implementable without ADR modification and
without any provider becoming execution-aware. A single new component (the
Memory Boundary) plus bounded protocol extension (capability-flagged delete)
and backend alignment closes every recorded memory defect and realises the
architecture, topology and lifecycle models end-to-end. All determinations
in this tranche are implementation dispositions — advisory until authority
closure.

## 2. Acceptance matrices

**Boundary** — BND-1 ✓ (assessed: no boundary exists; four uncoordinated
crossing paths found; boundary realisable with zero protocol change);
BND-2 ✓ (responsibilities mapped to `MemoryBoundary.promote/restore/
translate/persist`); BND-3 ✓ (translation ownership: boundary only);
BND-4 ✓ (restoration ownership: boundary, governance re-validation,
attribution required); BND-5 ✓ (promotion ownership: all four crossing
paths collapse onto `promote()`).

**Repair** — REP-1 ✓ (F-8A-1 repair determined: route through boundary;
protocol not widened; defect sites `memory/runtime.py` L146/L153 deleted);
REP-2 ✓ (payload divergence repair determined: `MemoryEntry` canonical,
boundary translation-in/out, legacy tolerated); REP-3 ✓ (Replay-Survivable
gap closes by composition: carriage + `restore(replay=True)` deterministic
selection); REP-4 ✓ (persistent queue dispositioned: SUPERSEDED AND RETIRED
— never drained anywhere, persistent mode becomes real persistence);
REP-5 ✓ (repair strategy produced across the five required findings).

**Persistence** — PER-1 ✓ (execution persistence adopted as runtime
facility persisting through provider memory); PER-2 ✓ (snapshot model:
scope stores + buffer + identity envelope + governance fingerprint;
non-memory state excluded); PER-3 ✓ (recovery path: snapshot namespace
authoritative for private state, boundary-owned restore, governance
re-validation, no silent failures); PER-4 ✓ (identity carriage: boundary
stamps `chorais.request_id`/`chorais.correlation_id`, single write site);
PER-5 ✓ (strategy produced).

**Lifecycle** — LIF-1 ✓ (deletion strategy: capability-flagged protocol
extension + five-backend alignment + SQLite divergence fix + boundary-owned
semantic gating); LIF-2 ✓ (retention enforcement: hint consumed as carrier,
owner-declared classes, X7G40/X7G41 reuse); LIF-3 ✓ (expiry mechanics per
backend, lazy boundary evaluation, TTL-as-mechanism); LIF-4 ✓ (provenance
strategy: four-fact tombstone ledger, permanent class, no content); LIF-5 ✓
(lifecycle implementation strategy produced).

**Roadmap** — RMP-1 ✓ (six phases defined); RMP-2 ✓ (dependency graph
defined); RMP-3 ✓ (ADR alignment verified — no action per impact
assessment); RMP-4 ✓ (migration plan produced: tolerant-in/strict-out,
capability gating, no data migration); RMP-5 ✓ (executable roadmap
delivered: `ECOS-E-8E-MEMORY-IMPLEMENTATION-ROADMAP.md`).

## 3. Formal repair dispositions (required findings)

| Finding | Disposition |
|---|---|
| F-8A-1 | REPAIR DETERMINED — boundary promotion route; providers untouched |
| Payload Shape Divergence | REPAIR DETERMINED — canonical `MemoryEntry`; boundary translation; legacy tolerated; `MemoryWriteEntry` dispositioned vestigial (retire) |
| Deletion Capability Gap | STRATEGY DETERMINED — capability-flagged protocol extension; silent no-op removed; divergence fixed |
| Replay-Survivable Gap | PATH DETERMINED — carriage + deterministic-selection restore; mechanism delivered, surface classification follows retention/continuity |
| Persistent Queue Stub | DISPOSITIONED — SUPERSEDED AND RETIRED (never drained; persistent mode becomes real persistence) |

## 4. New evidence findings of record

1. **A canonical, pipeline-gated provider path already exists and is
   bypassed.** `MemoryWritePipeline` ("sole caller of `MemoryBackend.write`",
   `write_pipeline.py` L5–6) and `MemoryRetrievalPipeline` are proto-boundary
   components; the legacy `memory_writeback`/`memory_retrieve` functions and
   the JSON surfaces bypass them (and each other's claims) via direct,
   duck-typed, fallback-tolerant backend calls. The repair formalises the
   pipelines as boundary-invoked provider mechanics.
2. **Two distinct `InMemory*` classes exist.** The Family A
   `InMemoryBackend` (`runtime/memory_adapter.py` L68 — four scopes, no
   delete/TTL) is wired by `run_chord.py` L661–672; the Family B
   `InMemoryMemoryBackend` (`memory/backends/in_memory.py` L15 — full JSON
   CRUD incl. `delete_json`) is **not used by the runtime wiring**. The two
   names are a standing confusion hazard; the boundary model makes their
   family membership explicit.
3. **Namespace filtering is silently ignored on SQLite/Redis/Qdrant
   retrieve** — the `read_json` fallback's namespace filter has no effect on
   three of five backends; L-2 enforcement requires backend repairs (namespace
   report §4).
4. **Default-deny lifecycle governance already exists**: scena
   `retention_policy {allow_archive, allow_purge}` extension with
   X7G40/X7G41 evaluator gates — reused by the retention strategy rather
   than replaced.
5. **`retention_hint` and `write_visibility` are validated then dropped**
   (L752–771 with no downstream consumer) — the Consume-As-Carrier
   trajectory is confirmed against the exact inert surface.
6. **`MemoryWriteEntry` is defined but consumed by nothing** — vestigial
   shape, recommended for retirement.

## 5. Honest findings

- **This is a planning tranche: nothing is implemented.** No code, protocol,
  provider, or ADR modification was made; all deliverables are
  implementation dispositions and an executable roadmap. No tests were run
  (no code changed).
- The roadmap's phase estimates are engineering judgement, not commitments;
  implementation work remains governed by successor commissions (per the
  Ratification Act: "Implementation work remains governed by successor
  commissions").
- The boundary's placement (`chorais/memory_boundary.py`) is a
  recommendation; the authority may direct a different location without
  ADR impact.
- Protocol extension (`delete`/`supports_delete`) touches the ratified
  provider contract's *surface*; it is authorised by the Ratification Act's
  clarification, but the concrete protocol change remains subject to
  authority review at implementation-commission time.
- Pre-existing test-suite failures (batch-M golden bridge, xm8 lockdown)
  are unrelated to this tranche and were not chased.

## 6. Successor inheritance

- **ECOS-E:9 (Capability Negotiation)** receives: `supports_delete` and
  continuity-class derivation as negotiable capability facts; the
  capability-flag convention.
- **ECOS-E:10 (Substrate Consumption & Versioning)** receives: the
  protocol-evolution convention (additive, capability-gated, context-free)
  and the namespace-filter repair pattern as substrate-consumption
  precedent.
- **Post-E:8E implementation programme** receives the roadmap
  (`ECOS-E-8E-MEMORY-IMPLEMENTATION-ROADMAP.md`) as the executable plan,
  plus the FC-004B documentation duties (reserved-key namespacing,
  delete-capability convention).
