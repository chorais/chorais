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
