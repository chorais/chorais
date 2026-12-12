# IPD-D1 — Preservation Taxonomy

> Commission: AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-DESIGN-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-DESIGN-01-DISPOSITION-01)

## 1. Question of record

What preservation classes exist in the ECOS-F runtime (IPD-1), and for each class, what is its preservation status — Preserve Forever, Preserve Conditioned, Preserve Temporarily, or Not Preserved?

## 2. Stewardship position of record

Iceberg is Preservation Stewardship in the accepted stewardship chain (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-03-DISPOSITION-01 §5; DESIGN-05-DISPOSITION-01 §7):

```
RegistryHub (Meaning Definition) → Pathfinder (Discovery) → Synaptic (Meaning Between)
→ Synthesis (Understanding) → Governance Framework (Decision)
→ Lattice (Persistence) → Iceberg (Preservation)
```

Iceberg owns Retention, Archival, Snapshots, Archives, Recovery, Rehydration, Dark Tier and Preservation Catalogues (accepted service-nomenclature record). Iceberg does not own knowledge semantics, trust, encryption, keys, authentication, authorisation or federation. Lattice owns persistence and storage; Iceberg governs what persists **through time** — what is retained, what is archived, what is rehydrated, and what obligations survive state transitions.

## 3. Preservation classes

| Class | Contents of record | Preservation status |
|---|---|---|
| **A — Authority Acts** | Commission instruments, dispositions, ratifications, tranche-boundary acts, preservation acts themselves | **Preserve Forever** |
| **B — ADRs** | Accepted architecture decision records and their supersession chains | **Preserve Forever** |
| **C — Accepted Determinations** | Programme determinations of record (RR-PD-*, SCD-PD-*, P3-PD-*, OSSD-PD-*), accepted doctrine statements, DISPOSITION-derived determinations | **Preserve Forever** |
| **D — Runtime Records** | Registry records and revision chains (registered, superseded, retired, tombstoned), relationships (formed, decayed, contradicted, retired), accepted Engrams and understanding events, tension artefacts (advisory) | **Preserve Conditioned** — active records preserve as active; retired chains preserve forever as closed history (identity bound by tombstone, DEL-4; retirement terminal, DEL-3); superseded interior records preserve forever as lineage |
| **E — Evidence Artefacts** | Evidence corpora (P3-D9-class), replay provenance, audit outputs, certification records, gate evidence | **Preserve Conditioned** — preserved under governance hold or audit window; released to archival-reference-only when the governing instruction expires |
| **F — Derived Artefacts** | Candidate generations, synthesis outputs, formed understandings pre-acceptance, rendered reports, enumerations, query results | **Preserve Temporarily** — retained for replay and traceability windows; regenerable; the **inputs** to a formation act (replay metadata, provenance carriage) preserve forever as Class E, the **outputs** do not |

## 4. Classification rationale

- **A/B/C preserve forever** because they *are* governance: an Authority act, ADR or determination cannot be re-derived from anything else, and the programme's replayability and audit doctrine (SP-5 fail closed; RR-PD-1..PD-6) depends on the permanence of the decisions that created it. The preservation of the preservation model itself (this commission's record) is Class A.
- **Class D is conditioned on lifecycle posture.** The runtime already implements the binding condition: retirement is terminal and tombstones bind chain identity (DEL-3/DEL-4), retired chains are located by resolution rather than listed, and superseded interior records are disclosed via the spine (Superseded with current tip; Registry Resolve disposition RR-D3). Preservation therefore inherits lifecycle semantics rather than duplicating them: a record never leaves the chain; it changes *status* within preservation. Nothing in Class D is ever destroyed — the conditioning determines which preservation tier holds it (IPD-D3).
- **Class E is conditioned on governance instruction.** Evidence exists to support determinations (AC batteries, gate evidence, replay provenance). Its retention lifetime follows the lifetime of the obligation it supports; unconditioned permanent retention of all evidence would violate the proportionality this taxonomy owes the operator.
- **Class F is temporary by nature.** Derived artefacts are reconstructable from preserved inputs — this is the accepted understandingevent doctrine: replay identity survives persistence (replay metadata, attribution, determinism profile), and replay after corruption fails explicitly rather than reconstructing silently (RAT-B2-F-1). Outputs are cheap; inputs are sacred.

## 5. Preservation readiness matrix (A1 requirement)

| Preservation Class | Preserve | Archive | Rehydrate | Replay |
|-----------|-----------|-----------|-----------|-----------|
| Authority Acts | Forever | Yes (closed acts) | RH-4 (evidence) / RH-5 (lineage) | Determination-level, not runtime |
| ADRs | Forever | Yes (superseded) | RH-4 / RH-5 | Determination-level |
| Determinations | Forever | Yes (superseded) | RH-4 / RH-5 | Determination-level |
| Registry Records | Conditioned | Yes (retired chains, superseded revisions) | RH-1 / RH-2 / RH-3 / RH-5 | **Mandatory** (RR-PD-2/PD-3) |
| Relationships | Conditioned | Yes (retired/contradicted) | RH-1 / RH-2 / RH-3 / RH-5 | **Mandatory** (provenance + lineage disclosure) |
| Understandings | Conditioned | Yes (superseded formations) | RH-1 / RH-2 / RH-3 / RH-5 | **Mandatory** (replay metadata is non-empty carriage) |
| Tension Artefacts | Conditioned | Yes (resolved/retired advisory state) | RH-1 / RH-2 / RH-5 | Mandatory within advisory-only doctrine |
| Evidence | Conditioned | Yes (post-obligation) | RH-4 (primary class) / RH-5 | Provenance-level |

## 6. Determination

The preservation taxonomy is **DEFINED**: six classes (A–F), four preservation statuses, per-class Archive/Rehydrate/Replay posture tabulated above (IPT-1 satisfied — every identified class classified). Class D conditioning is inherited from realised lifecycle doctrine (DEL-3, DEL-4, spine disclosure) and does not amend RegistryHub, Synaptic, Tension or Discovery semantics (architectural constraints respected).
