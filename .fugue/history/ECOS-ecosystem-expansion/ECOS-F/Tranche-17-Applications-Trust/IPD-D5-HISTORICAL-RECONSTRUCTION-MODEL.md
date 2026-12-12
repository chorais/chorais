# IPD-D5 — Historical Reconstruction Model

> Commission: AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-DESIGN-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-DESIGN-01-DISPOSITION-01)

## 1. Question of record

How may past Registry, Relationship, Understanding and Governance state be reconstructed (IPD-5), and what replay obligations bind each?

## 2. Reconstruction principle of record

The Registry Resolve disposition established that resolution is **identifier classification of registry truth** through a deterministic, replayable spine (RR-PD-1..PD-4), and that Revision Disclosure is **operationally realised** through Registry Resolution (RR-PD-6). Historical Reconstruction therefore builds on chain disclosure, not beside it:

```
Past state = chain state at a recorded point
           = f(spine, revisions, tombstones, provenance carriages)
```

Iceberg's role is custody of the chains and of the reconstruction obligations; Lattice's realised machinery (spine resolution, revision disclosure, replay metadata, event chains) is the reconstruction engine. Iceberg adds no second history mechanism (IPD-D3 §5 pattern).

## 3. Per-domain reconstruction models

### 3.1 Past Registry State

- **Material of record:** revision chains per identifier; tombstones binding chain identity (DEL-4); retired chains located by resolution rather than listing; superseded interior records disclosed via Superseded-with-current-tip (realised `internal/registry` spine and `ResolveRevision` / `ResolveLineage` surfaces).
- **Reconstruction:** RH-2 point-in-time estate = the set of chain states as of revision N / timestamp T. Deterministic by RR-PD-2 (DETERMINISTIC) and RR-PD-3 (REPLAYABLE).
- **Replay obligation:** **mandatory forever.** Registry resolution history must remain deterministically reconstructable for the life of the programme; no trigger may reduce this (IPD-D1 Class D floor).

### 3.2 Past Relationship State

- **Material:** relationship formation/lifecycle events with provenance carriages; classification and confidence evolution; contradiction records; retirement events.
- **Reconstruction:** RH-2/RH-5 — point-in-time relationship estate and lineage chains (supports/contradicts/corroborates/derived-from) rehydrated from the event chains and provenance the realised Synaptic surface discloses.
- **Replay obligation:** **mandatory** — relationship stewardship visibility is COMPLETE of record (P3-PD-4); historical reconstruction must not degrade it. Decay is disclosed as recorded history, never recomputed backward.

### 3.3 Past Understanding State

- **Material:** understanding events with the six attribution surfaces, replay metadata (non-empty carriage), determinism profile, provider identity; the realised `understandingevent` replay machinery (ReplayLoad / Reconstruct, chain-order verification).
- **Reconstruction:** RH-3 — replay rehydration of recorded formation acts; AC-B2-6 equivalence (identity survives persistence and replay; attribution divergence is an explicit failure).
- **Replay obligation:** **mandatory forever** — this is the strongest obligation in the model: understanding formation must remain deterministically replayable because it is the programme's core epistemic claim. Corruption fails explicitly (RAT-B2-F-1); reconstruction from unverifiable material is prohibited.

### 3.4 Past Governance State

- **Material:** Authority acts, dispositions, determinations, gate records, admission decisions, governance handoffs (Classes A/B/C plus governance Class E evidence).
- **Reconstruction:** RH-4/RH-5 — evidence and lineage rehydration. Past governance state is reconstructed by **disclosure and citation**, not by re-execution: an Authority act is never "re-run"; its recorded determination is re-read. Determination-level replay only (IPD-D1 §5).
- **Replay obligation:** permanence of record; no computational replay obligation. The reconstruction question for governance is *"what was decided, by what authority, on what evidence"* — served by RH-4/RH-5.

## 4. Cross-domain obligations

- **Uniform equivalence doctrine:** for any reconstructed domain state, Equivalent preserved inputs → Equivalent reconstructed state, with acceptable variance NONE — the Registry Resolve replay finding (RR-PD-3) generalises to the full reconstruction model.
- **Uniform failure doctrine:** any reconstruction that cannot be verified fails explicitly as UNRECOVERABLE or INVALID; silent reconstruction is prohibited everywhere (SP-5).
- **Uniform disclosure doctrine:** reconstruction discloses its basis (which revisions, which events, which carriages) — provenance completeness of the Diagnostic Disclosure Family (CF-2) posture applies to rehydration output.

## 5. Determination

The Historical Reconstruction Model is **DEFINED**: chain-disclosure-based reconstruction per domain, with replay obligations mandatory forever for Registry, Relationship and Understanding state, and disclosure-level permanence for Governance state. AC-IPD-6 satisfied; RegistryHub, Relationship Stewardship and Tension doctrines unamended.
