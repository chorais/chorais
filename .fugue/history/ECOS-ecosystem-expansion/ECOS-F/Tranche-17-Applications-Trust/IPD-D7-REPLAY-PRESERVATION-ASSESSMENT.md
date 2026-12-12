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
