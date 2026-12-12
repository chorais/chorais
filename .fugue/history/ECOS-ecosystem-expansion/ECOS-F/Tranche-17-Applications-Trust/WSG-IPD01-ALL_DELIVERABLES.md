# WSG-IPD01 - Iceberg Preservation Stewardship Design, Retention and Rehydration Assessment - All Deliverables (Aggregate)

Commission: AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-DESIGN-01
Byte-faithful concatenation of IPD-D1..IPD-D11. Verification hash recorded in session-log, not here.

---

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

# IPD-D2 — Archival Trigger Assessment

> Commission: AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-DESIGN-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-DESIGN-01-DISPOSITION-01)

## 1. Question of record

When does archival occur (IPD-2)? What is the authoritative trigger set of record, and how are simultaneous triggers resolved (ATP-1..ATP-6 precedence, IPT-2, IPT-3)?

## 2. Authoritative trigger set

| Trigger | Maps to | Fires when | Acts upon |
|---|---|---|---|
| **T1 Manual Preservation Act** | ATP-1 (highest) | An Authority or Programme preservation act is issued | Any class; overrides all automatic conditions |
| **T2 Governance Preservation Instruction** | ATP-2 | Review Required, Preserve For Audit, Legal Hold, Evidence Retention instruction is recorded | Classes D/E primarily; any class by instruction |
| **T3 Retirement** | ATP-3 | A record chain is retired (terminal, DEL-3; tombstone binds chain identity, DEL-4) | Class D chains |
| **T4 Supersession** | ATP-4 | A successor revision replaces a record; a replacement determination or ADR supersedes its predecessor | Class D records; Class A/B/C instruments |
| **T5 Closure** | ATP-5 | Commission, workstream, tranche or programme closes | Class E evidence; Class A/B/C instruments entering history |
| **T6 Policy Retention** | ATP-6 (lowest) | Age threshold or retention window expiry under a defined policy | Class F primarily; Class E post-obligation |

**Trigger completeness (IPT-2):** every candidate trigger named by the commission (Supersession, Retirement, Closure, Replacement, Version Advancement, Governance Action) is assigned: Replacement and Version Advancement are *forms* of T4 Supersession (a successor revision is a version advancement; a replacement determination is a supersession at instrument level); Governance Action decomposes into T1/T2. No trigger is unassigned.

## 3. Precedence rule

Where multiple triggers apply to the same artefact, **higher precedence wins**:

```
T1 > T2 > T3 > T4 > T5 > T6
```

A single artefact holds exactly one effective preservation instruction at any moment — the highest-precedence active trigger's. Lower-precedence triggers do not accumulate as conflicting instructions; they are *recorded* in the preservation catalogue as history but do not govern.

## 4. Override rules

- **T1 overrides everything.** A preservation act may direct any artefact into any preservation posture, including Preserve Forever for a Class F artefact. The act itself becomes Class A and is itself preserved forever.
- **T2 overrides automatic triggers but not T1.** A governance hold suspends policy retention (T6) and prevents closure-driven archival (T5) for held artefacts.
- **T3/T4 are structural, not discretionary.** They arise from the realised lifecycle (retire/supersede) and cannot be *prevented* by T5/T6; conversely T3/T4 cannot override T1/T2 — a retired chain under governance hold archivally persists **and** remains under hold: the hold governs access, retirement governs lifecycle posture. These triggers compose rather than conflict (see §5).
- **T5 cannot act on an artefact under T2.** Closure archives what is free to be archived.
- **T6 never acts on Class A/B/C.** Policy retention cannot expire an Authority act, an ADR, or an accepted determination. This is the taxonomy's permanent floor.

## 5. Conflict handling

Triggers compose into a *deterministic resolution order* (IPT-3):

1. Compute the set of active triggers for the artefact.
2. Sort by precedence; the highest governs the preservation posture.
3. T1/T2 additionally govern **access** posture independently of the lifecycle triggers T3/T4 (a held retired chain is: lifecycle-archived, access-restricted).
4. Exactly one effective posture results. If the resolution cannot yield exactly one posture (an ill-formed instruction, e.g. a T1 act that contradicts its own terms), the system **fails closed**: no archival action is taken, the conflict is disclosed as an explicit preservation failure, and no silent fallback occurs (SP-5 posture carried into preservation).

## 6. Preservation escalation rules

- Any trigger may **escalate** preservation (temporarily → conditioned → forever) without restriction.
- De-escalation (reducing preservation) is only lawful via:
  - expiry of the governing T2 instruction, or
  - a new T1 act explicitly superseding the prior preservation instruction (which itself must be recorded and preserved as Class A).
- Retirement (T3) is terminal in lifecycle but does **not** cap preservation: a retired chain escalates to permanent closed-chain preservation; it can never be de-escalated to Not Preserved. Deletion is not a preservation posture of Iceberg.

## 7. Determination

The authoritative trigger set of record is **T1..T6 with precedence T1 > T2 > T3 > T4 > T5 > T6**; override, conflict (deterministic resolution with fail-closed on ill-formed resolution) and escalation rules are defined as above. IPT-2 and IPT-3 satisfied; AC-IPD-2 and AC-IPD-11 satisfied.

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

# IPD-D4 — Rehydration Model

> Commission: AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-DESIGN-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-DESIGN-01-DISPOSITION-01)

## 1. Question of record

How is rehydration defined as a first-class capability (IPD-4)? How do Reconstruct State, Restore State, Replay State and Reference State differ, and how are the RH-1..RH-5 rehydration classes evaluated?

## 2. Conceptual contract

```
Rehydrate(artefact, class, intent) → RehydrationOutcome
```

- **artefact** — a catalogued preservation entry (IPD-D3 §6).
- **class** — one of RH-1..RH-5 below.
- **intent** — the declared purpose (recovery, replay, audit, lineage disclosure).

**Fail-closed posture (SP-5 carried into preservation):** every rehydration either yields an explicit outcome or an explicit typed failure. Rehydration never silently substitutes a cheaper class for the requested one, never reconstructs from unverified material, and never resurrects terminal state. The realised runtime doctrine is the template: replay after corruption fails explicitly rather than reconstructing silently (RAT-B2-F-1); retired state discloses as RETIRED rather than serving content (DEL-3, VG-2 withholding).

**Outcome model (explicit, no silent fallback):**

| Outcome | Meaning |
|---|---|
| REHYDRATED | The requested class was served in full. |
| PARTIAL | Served with disclosed omissions (each omission listed; never silently elided). |
| DENIED | Access posture (PL-3 governance hold; post-WS-S trust denial at a TS seam) forbids the request. |
| UNRECOVERABLE | Material exists in the catalogue but fails integrity verification; preservation failure disclosed. |
| INVALID | Malformed request — a contract failure, not a resolution outcome (RR-D2 divergence posture carries). |

## 3. The four states distinguished

| State | Definition | Effect on operational estate |
|---|---|---|
| **Reconstruct State** | Compute a past or derived state deterministically from preserved inputs (replay machinery, spine disclosure, provenance carriages) | None — computation only; nothing persisted |
| **Restore State** | Make a preserved artefact operationally live again | Mutates the active estate; **requires a governing act** (T1/T2); a retired chain can never be restored (DEL-3 terminality) — restore of retired material is DENIED by doctrine, not merely by access |
| **Replay State** | Re-execute a recorded formation act from its preserved inputs to verify deterministic equivalence | None on the estate; produces replay evidence (Class E) |
| **Reference State** | Read archived material without any state change or re-execution | None; the default posture for PL-2/PL-3 reads |

The commission determines the precedence discipline: **Reference before Replay before Reconstruct before Restore.** Restoration is the rarest and most governed act; reference is the default. Every rehydration names its state class explicitly.

## 4. Rehydration classes (RH-1..RH-5, A1 requirement)

| Class | Definition | Primary material | Explicit boundary |
|---|---|---|---|
| **RH-1 Current State Rehydration** | Recover the latest authoritative state of an artefact chain (active tips, current revisions, live relationships) | Lattice operational store + Iceberg catalogue | Never serves superseded or retired content as current (SP-4; RR spine doctrine) |
| **RH-2 Historical State Rehydration** | Recover point-in-time state (estate as of a revision, a timestamp, or a recorded event) | Revision chains (spine), event chains, catalogue custody history | Read-only reconstruction; produces Reconstruct State; cannot Restore without T1/T2 |
| **RH-3 Replay Rehydration** | Recover sufficient state for deterministic replay of a recorded act (inputs, attribution, determinism profile, replay metadata) | Replay carriages, provenance, envelope-serialised inputs | Equivalence obligation: Equivalent Inputs → Equivalent Outputs (WBR-2 posture); corruption → explicit UNRECOVERABLE (RAT-B2-F-1) |
| **RH-4 Evidence Rehydration** | Recover supporting evidence without recovering operational state | Class E corpora, gate evidence, audit outputs | Yields Reference State only; never instantiates knowledge, relationships or understandings into the estate |
| **RH-5 Lineage Rehydration** | Recover causality chains (derived-from, supersession, relationship provenance, understanding lineage) | Spine lineage, derived-lineage disclosures, relationship provenance carriages | Discloses the chain; does not re-execute it |

**Coverage (IPT-6):** RH-1..RH-5 are each defined with primary material and boundary; the per-class entitlement matrix in IPD-D1 §5 binds every preservation class to its lawful RH classes.

## 5. Determination

Rehydration is **formally defined** as a first-class Iceberg capability: one conceptual contract, five explicit outcomes (fail-closed), four distinguished states with a Reference→Replay→Reconstruct→Restore precedence discipline, and five rehydration classes with per-class entitlements. AC-IPD-4 and AC-IPD-12 satisfied; no implementation authority exercised.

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

# IPD-D6 — Current vs Historical Truth Assessment

> Commission: AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-DESIGN-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-DESIGN-01-DISPOSITION-01)

## 1. Question of record

What is the relationship between Current Truth, Historical Truth, Superseded Truth and Retired Truth (IPD-6), building on the accepted Registry Resolve findings?

## 2. Findings inherited of record

- Resolution is **identifier classification of registry truth** (RR-PD-7): Resolve returns the classified posture of an identifier against registry truth — FOUND / NOT_FOUND / AMBIGUOUS — with revision disclosure of superseded and tombstoned states (RR-D3).
- Revision Disclosure is **operationally realised** through Registry Resolution (RR-PD-6): the consumer can identify the Resolved Target, Current Revision, Historical Revision and Derived-From chain (RR-3).
- RegistryHub Phase-1 is COMPLETE with Resolution DETERMINISTIC and REPLAYABLE (RR-PD-1..PD-3); Query and Resolve are distinct capability classes (RR-PD-8); Discovery and Resolve have independently validated semantics (RR-PD-9).

## 3. The truth model

| Truth kind | Definition | Served by | Preservation posture |
|---|---|---|---|
| **Current Truth** | The resolved present: active tips, current revisions, live chains — what resolution classifies as FOUND today | RegistryHub resolution (RH-1) | PL-1 Active Operational |
| **Historical Truth** | Everything the chains record about what truth *was* at any point: past revisions, past estates, past formations | Spine disclosure + Iceberg reconstruction (RH-2/RH-3/RH-5) | PL-2 Archived; chain-disclosed, never deleted |
| **Superseded Truth** | Truth displaced by a successor revision but still inside its chain: interior records disclosed with the current tip | Registry Resolve spine disclosure | PL-2; lineage-mandatory — a superseded record is never dereferenced from its chain |
| **Retired Truth** | Truth whose chain is closed: retirement is terminal (DEL-3), the tombstone binds chain identity (DEL-4) | Resolution (RETIRED disclosure) + Iceberg closed-chain custody | PL-2 closed-chain; permanent; identity-bearing forever |

## 4. Determinations

**PD-IPD-6a — Historical Truth is disclosed, not served.** Historical and superseded truth are always presented *as history*: disclosed with their posture (Superseded, Retired, Derived, Tombstoned), never merged into the current resolution answer, never served as current. This is the SP-4 revision-disclosed dissemination doctrine restated for preservation: **the past is addressable, not active.**

**PD-IPD-6b — Current Truth is unique per identifier; Historical Truth is complete.** At any resolution point exactly one current posture exists per identifier (the resolved present — the realised spine's found/tip semantics). Historical truth is a complete, append-only record: every revision, every tombstone, every derivation. Iceberg guarantees the completeness of the historical record; RegistryHub guarantees the uniqueness of the current one.

**PD-IPD-6c — Retired Truth is terminal but never absent.** DEL-3 terminality is a lifecycle fact, not a preservation one. Retired truth keeps its identity forever (tombstone binding) and remains resolvable-as-retired. The commission determines: **retirement deletes nothing; it closes.** This is the load-bearing statement for the whole preservation model.

**PD-IPD-6d — Truth kinds are distinguishable at every surface.** Any consumer (CLI, SDK, future P5-D contract) must be able to distinguish the four truth kinds explicitly. No surface may present historical truth with current-truth framing. This binds future wire contracts (CF-1 family) without amending them: the contracts already carry explicit outcomes; preservation adds the custody obligation that the disclosures remain reconstructable forever.

**PD-IPD-6e — Fail closed across truth kinds.** A request that conflates truth kinds (e.g. asking for current content of a retired chain) is a typed failure (DENIED per IPD-D4; DEL-3/VG-2 posture), never a silent answer.

## 5. Determination

Current versus historical truth is **reconciled**: four truth kinds defined, five determinations (PD-IPD-6a..6e) entered, all built strictly on the accepted Registry Resolve doctrine without amending it. IPT-4 and IPT-5 satisfied (current and historical truth behaviours defined); AC-IPD-7 satisfied.

# IPD-D7 — Replay Preservation Assessment

> Commission: AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-DESIGN-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-DESIGN-01-DISPOSITION-01)

## 1. Question of record

What must always remain replayable (IPD-7), what may become archival reference only, and how do Registry, Synthesis, Tension and future Mesh replay obligations compare?

## 2. The replay obligation ladder

| Tier | Obligation | Meaning |
|---|---|---|
| **RP-1 Perpetual Deterministic Replay** | Equivalent preserved inputs → equivalent reconstructed act/state, variance NONE, forever | The programme's epistemic core; no trigger may reduce it |
| **RP-2 Deterministic Replay (custody-window)** | Same equivalence, but the replayed artefact may eventually move to archival-reference-only after its operational purpose ends | Replay-capable for the life of the artefact's active governance |
| **RP-3 Archival Reference Only** | No re-execution entitlement; material is citable and disclosable (RH-4/RH-5) but not replayable | Derived and governance material |
| **RP-4 Not Replay Obligated** | Regenerable Class F material whose preserved inputs (Class E) carry the traceability duty | Temporary artefacts post-window |

## 3. Per-capability assessment

### Registry Replay — RP-1

Registry Resolve is DETERMINISTIC and REPLAYABLE of record (RR-PD-2/PD-3): Equivalent Registry State + Equivalent Identifier = Equivalent Resolution, variance NONE. Preservation must hold that equivalence **perpetually**: the spine, revision chains and tombstones are the substrate of registry truth classification, and any replay gap would break RR-PD-6 (Revision Disclosure operationally realised). Registry replay inputs (chains, carriages) are Class D preserve-conditioned-to-forever.

### Synthesis Replay — RP-1

Understanding formation is the realised replay core of the runtime: replay metadata is a non-empty mandatory carriage, identity and attribution survive persistence and replay unchanged (AC-B2-6), determinism profiles are recorded, and replay after corruption fails explicitly (RAT-B2-F-1). Formation acts must remain perpetually replayable — this is the accepted epistemic doctrine and the strongest preservation driver in the model. Formation **inputs** are preserved forever (Class E); formation **outputs** (the Engram content) are Class D conditioned state whose history is disclosed by chain, not re-executed.

### Tension Replay — RP-2

Tension is advisory-only (Tension Advisory Doctrine, P3-PD-5). Tension artefacts preserve the assessment record: what was assessed, on what inputs, with what disclosure. Because tension never becomes a decision pathway, its replay obligation is custody-window: the assessment must be replayable while its advisory record is live or under governance hold; thereafter it may become archival reference (RP-3) with the assessment lineage still disclosable (RH-5). No decision reconstruction ever depends on tension replay.

### Future Mesh Replay — RP-2 constrained (requirements only)

WS-I will define cross-system calls, cross-system replay and cross-system verification (ratified WS-I charter). This commission does not define mesh behaviour (IPD-9 boundary). It establishes the **preservation requirements** future mesh work must satisfy (IPD-D9), and the replay consequence: any cross-system act recorded across nodes must satisfy RP-1-class equivalence *per node* with the originating node authoritative. The requirement is entered now so mesh design inherits it: **mesh replay obligations may not be weaker than single-runtime replay obligations.**

## 4. What may become archival reference only

- Closed commissions' operational working artefacts (execution scaffolding superseded by their deliverables).
- Expired Class E evidence after obligation expiry (RP-2→RP-3 transition by T5/T6 with T2 override).
- Class F derived artefacts post-window (RP-4; inputs retained).
- Superseded contract designs whose replacement is accepted (the *record* of the old design stays forever as Class B/C; its *replay* entitlement does not).

**None of Classes A/B/C ever descends below RP-3**, and the determinations within them are disclosure-permanent.

## 5. Determination

Replay obligations are **defined** across four tiers: Registry and Synthesis carry RP-1 perpetual deterministic replay; Tension carries RP-2; Mesh inherits an RP-1-per-node floor as a requirement of record for WS-I. IPT-7 satisfied (replay obligations defined); AC-IPD-5 satisfied.

# IPD-D8 — Preservation Scope Matrix

> Commission: AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-DESIGN-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-DESIGN-01-DISPOSITION-01)

## 1. Question of record

Does preservation apply to Records, Decisions, Contracts, Evidence, Generated Outputs, Requests and Responses (IPD-8) — and under what conditions?

## 2. Scope matrix

| Artefact kind | Class | Preserved? | Conditions of record |
|---|---|---|---|
| **Records** (registry records, relationships, understandings, tension artefacts) | D | **Yes** | Chain-integral: admission→archive→closed-chain; never deleted (PD-IPD-6c). Active posture PL-1; lifecycle transitions PL-2 by T3/T4/T5. |
| **Decisions** (Authority acts, dispositions, determinations, admissions, admissibility outcomes) | A/C | **Yes — forever** | The decision record is the governance memory; preserve at issue/acceptance. The *deliberation* leading to a decision preserves only as far as recorded evidence requires (Class E conditioning). |
| **Contracts** (P5-D wire contracts, seam specifications, stewardship charters) | B | **Yes — forever** | Preserve all versions including superseded; supersession chains are lineage-mandatory. Contract *design* is doctrine; its history is Class B. |
| **Evidence** (corpora, gate batteries, replay provenance, audit outputs) | E | **Yes — conditioned** | Live under governing instruction (T2) or audit window; PL-2/PL-3 while held; archival-reference after expiry (T5/T6). |
| **Generated Outputs** (formation outputs, rendered reports, enumerations, candidates) | F | **Temporarily** | Traceability window: preserved while needed for trace/explain surfaces and their windows; PL-0 after expiry **provided** inputs remain (Class E retention is the traceability duty-bearer). |
| **Requests** (resolve/query/discover requests; future P5-D wire requests) | F (E when governance-relevant) | **Conditioned** | Preserved when they carry formation, governance or replay weight (e.g. a formation invocation's request is part of its replay carriage — already realised). Ordinary read-plane requests (resolve/query) are **not** preserved as artefacts; they are ephemeral unless inside an audited act. |
| **Responses** (resolution results, disclosures, future wire responses) | F (E when governance-relevant) | **Conditioned** | Same rule as requests. Exception: responses inside a replayed or audited act preserve with the act (the replay carriage includes disclosed outputs where the act's determinism requires them). |

## 3. The governing condition principle

The commission determines the scope rule as: **preservation follows consequence.**

- If an artefact *bears consequence* — it determines truth, governs behaviour, or evidences a determination — it is preserved at the weight of that consequence (forever for doctrine, conditioned for evidence, permanent-chain for records).
- If an artefact is *derivable or ephemeral* — outputs, ordinary read traffic — it is preserved only for its traceability window, and only its inputs are permanently owed.
- Read-plane traffic is **not** a preservation artefact by default (this keeps the stateless read plane stateless — SP-2 posture preserved: resolution performs identity and lineage determination without accumulating custody obligations per call).

## 4. Boundary integrity

- The matrix **does not alter** the stateless read plane: preservation scope applies to recorded acts and chain state, not to stateless reads (SP-2 unamended).
- The matrix **does not alter** Discovery doctrine: discovery requests/responses are ordinary ephemeral traffic; Discovery Influence remains NOT ESTABLISHED, unamended.
- The matrix **does not alter** Tension doctrine: tension artefacts remain advisory; preservation adds custody, never decision weight.

## 5. Determination

The Preservation Scope Matrix is **DEFINED** for all seven artefact kinds with explicit conditions, under the "preservation follows consequence" principle. IPT-1 cross-satisfied; AC-IPD-3 cross-satisfied; SP-2, Discovery and Tension doctrines preserved.

# IPD-D9 — Distributed Registry Preservation Requirements

> Commission: AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-DESIGN-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-DESIGN-01-DISPOSITION-01)

## 1. Question of record

What preservation requirements must future WS-I work (Distributed Registry, Cross-Node Resolution, Mesh Topology) satisfy (IPD-9) — without defining mesh behaviour?

## 2. Boundary of record

This deliverable defines **requirements on**, not **design of**, mesh behaviour. Mesh topology, federation semantics, node discovery, routing and cross-node addressability remain WS-I scope under the ratified charter (Lattice-first reference model; Chorais validation; RC Programme standardisation). This commission does not amend that ownership. What follows are the obligations Iceberg places on any future distributed preservation model.

## 3. Requirements of record

| ID | Requirement | Rationale of record |
|---|---|---|
| **DR-1** | **Node-authoritative custody.** Every node's Iceberg is authoritative for the chains admitted on that node; no cross-node model may create a second authoritative custody for the same chain identity. | Tombstones bind chain identity (DEL-4); a chain identity has exactly one custodian. |
| **DR-2** | **Chain-identity invariance across nodes.** Cross-node synchronisation or resolution must preserve chain identity and revision ordering bit-stably; federation may not re-chain, re-key or re-order history. | RR-PD-3 replayability is per-chain; re-chaining destroys equivalence. |
| **DR-3** | **Perpetual replay floor travels.** RP-1 obligations (Registry, Synthesis replay — IPD-D7) are per-node obligations that federation cannot dilute: each node's material must satisfy single-runtime replay equivalence before it participates in any cross-node model. | "Mesh replay obligations may not be weaker than single-runtime obligations." |
| **DR-4** | **Family-aware addressability must survive preservation.** Any future addressability scheme (e.g. `lattice://node/identifier` — preserved concept, UNDEFINED, not authorised for implementation) must address **archived** and **dark-tier** material as readily as active material; an address that cannot resolve to a tombstoned chain is not a valid address. | Resolution locates retired chains (realised doctrine); addressability inherits that duty. |
| **DR-5** | **Preservation catalogue portability.** The Preservation Catalogue (IPD-D3 §6) must be expressible at a wire-grade, language-neutral boundary so cross-node rehydration requests can be formed and verified without Go-runtime assumptions. | Cross-runtime integration is a first-class programme concern (SCD-PD-4); Chorais↔Lattice is the sanctioned channel pattern (OSSD-PD-2). |
| **DR-6** | **Truth-kind framing travels.** PD-IPD-6a (historical truth disclosed, not served) holds at every node and across every cross-node read: a federated read may not merge historical truth into current truth at any hop. | SP-4 and PD-IPD-6a are runtime-wide postures, not node-local conveniences. |
| **DR-7** | **Terminality is global.** DEL-3 terminality of a retired chain is recognised by every participating node; no federation mechanism may resurrect or re-admit a retired chain identity. | Terminality is a lifecycle invariant; distribution cannot soften it. |
| **DR-8** | **Fail closed across the boundary.** Cross-node rehydration/replay failures disclose as typed failures (UNRECOVERABLE / DENIED / INVALID) at the requesting node; partial cross-node results are disclosed as PARTIAL with per-node omission lists. | SP-5; IPD-D4 outcome model. |
| **DR-9** | **Trust seams at every preservation boundary.** Any future cross-node preservation access passes the TS-1..TS-4 fail-closed seams (Principal, Authentication, Authorisation, Audit) once WS-S realises them; pre-WS-S, cross-node preservation access is out of scope by AG-4, not merely unimplemented. | Trust seam inventory of record (SCD disposition); fail-closed-by-default guidance. |
| **DR-10** | **Cross-node replay equivalence is a WS-I acceptance gate input.** Whatever verification semantics WS-I defines for cross-system replay must consume the replay-equivalence doctrine defined here (variance NONE) rather than inventing a weaker one. | WS-I consumes P5-D contracts and accepted doctrine; it may not redefine semantics (ratified charter). |

## 4. What this commission does NOT determine

- No mesh topology, routing, or node-discovery semantics.
- No addressability syntax or scheme (concepts preserved, UNDEFINED).
- No federation protocol, replication model, or synchronisation policy.
- No cross-node trust model (WS-S owns trust; ECOS-I owns identity expansion).

## 5. Determination

Ten distributed-registry preservation requirements (DR-1..DR-10) are entered as the preservation floor for future WS-I work. IPT-8 satisfied (requirements available for future WS-I work); AC-IPD-8 and AC-IPD-13 satisfied; WS-I and Trust ownership unamended.

# IPD-D10 — Iceberg Security and WS-S Requirements

> Commission: AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-DESIGN-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-DESIGN-01-DISPOSITION-01)

## 1. Question of record

What Iceberg Security Requirements (IPD-10) must be produced for WS-S — assessed and reserved, referenced but not realised?

## 2. Ownership boundary of record

Encryption, key management, confidential storage and protected archival belong to WS-S Trust Fabric scope (tranche realignment of record: Trust Fabric, Identity, Authentication, Authorisation, RBAC, Secrets, Keys, Encryption, Federated Trust — PRESERVED · ROUTED · NOT CANCELLED). Iceberg does not own trust or encryption (IPD-D1 §2; DESIGN-03/05 dispositions). This deliverable therefore produces **requirements for WS-S**, and no implementation authority is exercised.

## 3. Iceberg Security Requirements (for WS-S handoff)

### ISR-1 Encryption Requirements

- **Protected archival at rest:** PL-3 Dark Tier material requires confidential storage under WS-S encryption; the requirement is *classified custody* — an adversary with raw storage access obtains nothing readable and nothing re-keyable to readable.
- **Class-differentiated protection:** Classes A/B/C and closed Class D chains require integrity-guaranteed encryption (tamper-evident); Class E under governance hold requires the confidentiality grade WS-S assigns to protected evidence. Class F carries no encryption requirement beyond the estate baseline.
- **Encryption is custody-preserving:** ciphertext must preserve the chain-order and revision-disclosure properties the reconstruction engine depends on; encryption may not restructure history.

### ISR-2 Key Requirements

- Key management is WS-S scope in full (generation, rotation, escrow posture, revocation).
- Iceberg requirement: **key availability must not exceed preservation lifetime.** Perpetual-preservation classes (A/B/C, closed D chains) require a key-lifecycle model that outlives any operational key-rotation window — WS-S must define how perpetual material remains decryptable/verifiable across key generations (including the acceptability posture for material whose keys are lost, which must be a *determined* posture, never a silent one).
- No key material lives in the preservation catalogue; the catalogue records protection *requirements*, never secrets.

### ISR-3 Protected Retention Requirements

- Governance holds (T2) must be enforceable at the storage layer: held material cannot be expired, relocated or downgraded by any retention engine without a lawful de-escalation (IPD-D2 §6).
- Legal-hold and evidence-retention postures require WS-S-verified immutability for their duration.
- Retention windows must be enforceable mechanically: a window's expiry is a recorded trigger (T6), not an operator memory.

### ISR-4 Historical Access Requirements

- Access to PL-2/PL-3 material must be expressible through the trust seams of record: TS-1 Principal (who), TS-2 Authentication (proof), TS-3 Authorisation (entitlement per preservation class/level), TS-4 Audit (every access recorded).
- Pre-WS-S posture: fail-closed reference implementations only (RejectAllAuthenticator / DenyAllAuthorizer); permissive or pass-through defaults are prohibited without exception (programme guidance: *a trust seam that cannot fail closed shall not exist*).
- Post-WS-S: Dark Tier access requires authorised principal + authenticated request + entitlement for the specific preservation level + audited outcome. Reference State (the default read posture) and Restore State (governed act) carry different entitlement grades — WS-S must differentiate them.

### ISR-5 Auditability Requirements

- Every preservation-state transition (PL movement, trigger application, rehydration outcome, denial) is itself a Class A-grade auditable record — preserve forever.
- Denials are audited with the same permanence as grants (fail-closed posture demands denial visibility).
- Rehydration outcomes (REHYDRATED / PARTIAL / DENIED / UNRECOVERABLE / INVALID) must be attributable to a principal once WS-S provides the TS-1 seam; pre-WS-S, outcomes are attributed to the governing act instead.

## 4. What is NOT authorised here

- No encryption implementation, key store, crypto envelope, secret handling, protected-volume realisation, or access-control enforcement.
- No amendment to WS-S ownership, AG-4 gating, or the fail-closed seam doctrine.

## 5. Determination

Five Iceberg Security Requirement families (ISR-1..ISR-5) are produced for the WS-S handoff: encryption, keys, protected retention, historical access and auditability — assessed and reserved, none realised. IPT-9 satisfied (encryption and key-management requirements identified); AC-IPD-9 and AC-IPD-14 satisfied.

# IPD-D11 — Implementation Readiness Assessment

> Commission: AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-DESIGN-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-DESIGN-01-DISPOSITION-01)

## 1. Question of record

Is the Iceberg Preservation Model implementation-ready (IPD-D11), are all acceptance criteria satisfied, and what gates govern the future realisation commission?

## 2. Deliverable checklist (A1 requirement)

| Deliverable | Status |
|---|---|
| IPD-D1 Preservation Taxonomy | PRODUCED |
| IPD-D2 Archival Trigger Assessment | PRODUCED |
| IPD-D3 Archival Policy Model | PRODUCED |
| IPD-D4 Rehydration Model | PRODUCED |
| IPD-D5 Historical Reconstruction Model | PRODUCED |
| IPD-D6 Current vs Historical Truth Assessment | PRODUCED |
| IPD-D7 Replay Preservation Assessment | PRODUCED |
| IPD-D8 Preservation Scope Matrix | PRODUCED |
| IPD-D9 Distributed Registry Preservation Requirements | PRODUCED |
| IPD-D10 Iceberg Security and WS-S Requirements | PRODUCED |
| IPD-D11 Implementation Readiness Assessment | PRODUCED (this document) |

No deliverable is missing; the aggregate `WSG-IPD01-ALL_DELIVERABLES.md` is byte-verified.

## 3. Measurable acceptance tests (IPT-1..IPT-10)

| Test | Pass condition | Evidence | Self-assessment |
|---|---|---|---|
| IPT-1 Preservation Classification Completeness | Every class classified | IPD-D1 §3/§5: six classes (A–F), all four statuses assigned, readiness matrix complete | **PASS** |
| IPT-2 Archival Trigger Completeness | Every trigger assigned precedence | IPD-D2 §2/§3: T1..T6 all mapped to ATP-1..6 with precedence; commission-named candidates (Replacement, Version Advancement, Governance Action) resolved into the set | **PASS** |
| IPT-3 Conflict Resolution Completeness | Multiple-trigger scenarios deterministically resolved | IPD-D2 §4–§6: override rules, deterministic resolution order, composition rules, fail-closed on ill-formed resolution, escalation rules | **PASS** |
| IPT-4 Current Truth Preservation | Current Truth behaviour defined | IPD-D6 §3/§4 (PD-IPD-6a/6b): unique current truth, PL-1 active, RH-1 service | **PASS** |
| IPT-5 Historical Truth Preservation | Historical Truth behaviour defined | IPD-D6 §3/§4 (PD-IPD-6a/6c/6d): complete append-only history, chain-disclosed, retirement closes but deletes nothing | **PASS** |
| IPT-6 Rehydration Coverage | RH-1..RH-5 evaluated | IPD-D4 §4: all five classes defined with material and boundary; entitlement matrix in IPD-D1 §5 | **PASS** |
| IPT-7 Replay Preservation Coverage | Replay obligations defined | IPD-D7 §2–§4: four-tier ladder (RP-1..RP-4); Registry/Synthesis RP-1, Tension RP-2, Mesh floor DR-3; archival-reference list explicit | **PASS** |
| IPT-8 Distributed Registry Readiness | Requirements available for WS-I | IPD-D9 §3: DR-1..DR-10 entered as the WS-I preservation floor | **PASS** |
| IPT-9 WS-S Security Readiness | Encryption/key requirements identified | IPD-D10 §3: ISR-1..ISR-5 produced for WS-S handoff, none realised | **PASS** |
| IPT-10 Implementation Readiness | Future Iceberg implementation gates defined | §4 below: IP-G1..G7 + gate evidence requirements | **PASS** |

## 4. Future realisation gates — AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-REALISATION-01

The commission defines the following acceptance gates for the future realisation act (A1 requirement; Retention, Archival, Rehydration, Replay, Preservation Verification, WS-S Encryption Integration):

| Gate | Gate condition | Required evidence |
|---|---|---|
| **IP-G1** | Preservation model accepted and realised | Retention engine governs classes A–F per IPD-D1/D3; preservation catalogue live and preserve-forever; no deletion posture anywhere |
| **IP-G2** | Archival model accepted and realised | T1..T6 triggers operational with ATP precedence; conflict resolution deterministic; fail-closed on ill-formed resolution |
| **IP-G3** | Rehydration model accepted and realised | Rehydrate() contract with RH-1..5 and the five-outcome fail-closed model; Reference→Replay→Reconstruct→Restore discipline enforced; DEL-3 restoration denial demonstrated |
| **IP-G4** | Replay model accepted and realised | RP-1 obligations verified for Registry and Synthesis (equivalence variance NONE); Tension RP-2 custody-window verified; RAT-B2-F-1 corruption posture carried into preservation replay |
| **IP-G5** | WS-S security requirements defined and wired | ISR-1..ISR-5 accepted by WS-S; TS-1..4 fail-closed seams integrated for Dark Tier access post-WS-S; no permissive/pass-through seam exists |
| **IP-G6** | Distributed registry constraints defined and consumable | DR-1..DR-10 available as WS-I inputs; catalogue portability at wire-grade boundary demonstrated or scheduled |
| **IP-G7** | Acceptance battery passing | Commission-specific acceptance tests covering retention, archival, rehydration, replay and preservation verification — all green with no silent fallbacks |

**WS-S Encryption Integration requirement:** IP-G5 may only fully discharge after WS-S Trust Fabric realisation; the realisation commission may provisionally discharge IP-G5 with the requirements handoff accepted and the fail-closed pre-WS-S posture demonstrated (RejectAll/DenyAll reference defaults), with full discharge deferred to post-WS-S verification. This mirrors the accepted P5-D→P5-R gating pattern (AG-4) without amending it.

## 5. Acceptance criteria of the commission (AC-IPD-1..15)

| Criterion | Satisfied by | Self-assessment |
|---|---|---|
| AC-IPD-1 Preservation classes defined | IPD-D1 §3 | **PASS** |
| AC-IPD-2 Archival triggers defined | IPD-D2 §2 | **PASS** |
| AC-IPD-3 Archival policies defined | IPD-D3 §2–§6 | **PASS** |
| AC-IPD-4 Rehydration formally defined | IPD-D4 §2–§4 | **PASS** |
| AC-IPD-5 Replay requirements defined | IPD-D7 | **PASS** |
| AC-IPD-6 Historical reconstruction defined | IPD-D5 | **PASS** |
| AC-IPD-7 Current vs historical truth reconciled | IPD-D6 | **PASS** |
| AC-IPD-8 WS-I preservation requirements identified | IPD-D9 | **PASS** |
| AC-IPD-9 WS-S security requirements identified | IPD-D10 | **PASS** |
| AC-IPD-10 Implementation recommendation produced | §6 below | **PASS** |
| AC-IPD-11 Archival precedence defined | IPD-D2 §3–§5 | **PASS** |
| AC-IPD-12 Rehydration classes defined | IPD-D4 §4 | **PASS** |
| AC-IPD-13 Distributed Registry constraints exist | IPD-D9 | **PASS** |
| AC-IPD-14 WS-S security handoff requirements exist | IPD-D10 | **PASS** |
| AC-IPD-15 Iceberg stewardship responsibilities explicitly bounded | IPD-D1 §2; IPD-D10 §2; D9 §4 | **PASS** |

## 6. Implementation recommendation

**ICEBERG IMPLEMENTATION-READY — recommend authorisation of the realisation commission** (AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-REALISATION-01) subject to the IP-G1..G7 gates of §4.

Readiness rationale:

1. **The substrate already exists and is accepted.** Chain identity binding, terminal retirement, spine revision disclosure, replay metadata carriages, deterministic replay with explicit corruption failure, and the store layers are realised runtime machinery — Iceberg realisation is a *stewardship layer over accepted mechanics*, not a new history mechanism (IPD-D3 §5; IPD-D5 §2).
2. **All semantics are defined before any implementation authority** — the commission's design-before-realisation posture is satisfied with zero implementation performed (no listeners, no storage layers, no retention engines created; explicit non-goals honoured).
3. **The sequencing doctrine holds:** first contracts (done, P5-D), then trust (WS-S), then services (P5-R); Iceberg realisation may proceed **in parallel with WS-S** for PL-0..PL-2 semantics, with IP-G5 (protected archival) as the defined WS-S dependency — the same door/lock separation the Authority accepted in the OSSD reanalysis, applied to preservation.
4. **Scope discipline:** realisation must remain single-runtime, single-node (SCD-PD-9 posture); distributed preservation is a WS-I consumer of DR-1..DR-10, not part of the realisation commission.

## 7. Determination

The Iceberg Preservation Model is **DEFINED, internally consistent, and IMPLEMENTATION-READY** subject to the gates defined in §4. IPT-1..IPT-10 PASS; AC-IPD-1..15 PASS. No implementation authority exercised by this commission; no accepted doctrine (Registry Resolve, Relationship Stewardship, Tension, Discovery, Trust Ownership, WS-I Ownership) amended.
