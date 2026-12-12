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
