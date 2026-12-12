# IPD-D3 — Archival Policy Model

> Commission: AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-DESIGN-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-DESIGN-01-DISPOSITION-01)

## 1. Question of record

What enters Iceberg (IPD-3), what remains active, what remains reconstructable — and what archival policy levels govern all preservation classes?

## 2. Policy levels

Iceberg defines four preservation policy levels. Every preserved artefact holds exactly one level, determined by the effective trigger (IPD-D2) acting on its class (IPD-D1):

| Level | Name | Meaning |
|---|---|---|
| **PL-0** | Not Preserved | Class F outputs after traceability window expiry, with Class E inputs retained. The artefact is regenerable from preserved inputs; its absence is not a preservation failure. |
| **PL-1** | Active Operational | The artefact is live runtime state (active registry tips, live relationships, current accepted Engrams). Lattice persists it; Iceberg tracks its preservation class and obligations. |
| **PL-2** | Archived | The artefact has left operational service (retired, superseded, closed, expired) but remains fully present: stored, catalogued, addressable by resolution, rehydratable on demand. |
| **PL-3** | Dark Tier | Archived material under restricted access — governance-held evidence, protected historical chains, or (post-WS-S) encrypted protected archival. Present, catalogued, **not freely readable**; access requires the governing instruction's conditions and, after WS-S, trust-fabric authorisation through the TS-1..TS-4 seams. |

The Dark Tier level exists in the accepted Iceberg vocabulary of record (service-nomenclature: Snapshots, Archives, Backups, Recovery, Rehydration, Retention, **Dark Tier**, Preservation Catalogues). Pre-WS-S, Dark Tier denotes access restriction by governance instruction; enforcement hardening is WS-S scope (IPD-D10).

## 3. What enters Iceberg

| Class | Entry posture |
|---|---|
| A — Authority Acts | Enter Iceberg at **issue** (PL-2 at closure of the instrument's active life; catalogue entry immediate). |
| B/C — ADRs, Determinations | Enter Iceberg at **acceptance**; superseded revisions move PL-1→PL-2 by T4. |
| D — Runtime Records | Enter Iceberg's catalogue at **admission** (tracked from the moment Lattice admits them, PL-1); transitions to PL-2 by T3/T4/T5. |
| E — Evidence | Enter at **generation** under the governing instruction (PL-2 or PL-3 while the obligation is live); PL-2 archival-reference after obligation expiry; PL-0 lawful only if the instruction says so. |
| F — Derived Artefacts | Enter at **generation** as PL-1 temporary; PL-0 on window expiry; PL-2 only by T1/T2 override. |

**Nothing is deleted.** Iceberg's postures are movement between levels, not destruction; PL-0 means "no longer held as an artefact" while its inputs remain (Class E/F split, IPD-D1 §4).

## 4. What remains active

- Current registry tips (the resolved present — RegistryHub Phase-1 truth).
- Live relationships and their current classification/confidence state.
- Currently accepted Engrams and the current understanding estate.
- Open (unresolved) tension artefacts in their advisory posture.
- Instruments currently governing (the active ADR set, active commissions).

These remain PL-1 and remain **Lattice-persisted operational state**. Iceberg does not duplicate active state; it *catalogues* it and governs its transitions (persistence is Lattice's, preservation is Iceberg's — accepted posture, e.g. TD-SYN-5/ENG-4-5 in the realised synthesis surface).

## 5. What remains reconstructable

Reconstructable ≠ stored. Three reconstructability postures:

1. **Stored and rehydratable (PL-2/PL-3):** full artefact present; rehydration restores or replays it (IPD-D4).
2. **Deterministically reconstructable from preserved inputs (Class F from Class E):** the artefact is absent but every preserved input, provenance carriage and replay metadata needed to reproduce it survives (replay identity survives persistence — accepted understandingevent doctrine, AC-B2-6; corruption fails explicitly, RAT-B2-F-1).
3. **Disclosable from chain history (Class D interior records):** superseded and retired records remain resolvable through the spine — current tip, historical revision, derived-from chain are disclosed by Registry Resolve (RR-D3); preservation therefore *never* needs to reconstruct what resolution already discloses deterministically (RR-PD-2/PD-3).

The commission determines: **posture 3 is the authoritative pattern** — Iceberg archives closed chains; historical truth remains chain-disclosed. Iceberg does not fork a second history mechanism beside the spine.

## 6. Preservation catalogues

Iceberg maintains a Preservation Catalogue of record: per artefact — class, effective trigger, policy level, custody transition history (PL transitions with timestamps and trigger references), rehydration entitlement (which RH classes apply), and (post-WS-S) protection requirements. The catalogue is itself a Class A-equivalent preservation artefact: **Preserve Forever**. Loss of the catalogue is loss of the preservation model's own memory and is treated as an estate inconsistency (fail closed).

## 7. Determination

The archival policy model is **DEFINED**: four levels (PL-0..PL-3), per-class entry and transition postures, an explicit active/reconstructable distinction built on chain-disclosure rather than duplication, and a permanent Preservation Catalogue. IPT-1 cross-satisfied; AC-IPD-3 satisfied.
