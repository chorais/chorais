# WSG-C4 — Replay and Lineage Preservation Review

> Commission: AUTHORITY-ECOS-F-17-WS-G-CLOSURE-ASSESSMENT-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-12 · Status: EXECUTED — AWAITING AUTHORITY DISPOSITION

## 1. Purpose

This review verifies that every accepted WS-G replay, provenance and historical-reconstruction guarantee remains intact after the full capability and documentation programme. It covers Registry, Synthesis, Synaptic, Tension (both axes) and Iceberg.

## 2. Replay Guarantee Review

| Plane | Accepted guarantee | Evidence | Current status |
|-------|--------------------|----------|----------------|
| Registry | Registry resolve and spine resolution replayable with recorded provenance | RR-D5 replay assessment; §44–§45 Registry Resolve REALISED (RR-PD-1..10); RegistryHub Phase-1 COMPLETE | INTACT |
| Understanding | Two-Tier Replay (R1 recorded verification, R2 optional witness disclosure); replay metadata and rehydration | DESIGN-04 / IMPLEMENTATION-04 (§27–§29); FX-B canonical; EX-SUN dual-leg EQUIVALENT STRUCTURAL; UT disposition §6 reuses Understanding Replay Metadata and Iceberg replay obligations | INTACT |
| Tension — Relationship | `tension.Replay` / `tension.Witness`; revision-pinned derivation `tension-derivation-r1`; TIT-1..23 23/23 PASS; TDI-D5 determinism | §39–§40; TI-D3/TI-D4 | INTACT — unchanged by Understanding Tension work (UT disposition §4: existing derivation remains unchanged) |
| Tension — Understanding | Equivalent inputs + equivalent derivation revision = equivalent assessment; variance NONE; deterministic assessment identity; stable contributor ordering; corruption refusal; replay disclosure before presentation | §61–§62; UTT-3/UTT-4/UTT-10 PASS; UT-D4, UT-D5 | INTACT |
| Iceberg | RP-1..4: Registry Replay and Understanding Replay PERPETUAL; Tension Replay PRESERVED; RH-1..5 obligations | §58 design receipt; §59–§60 realisation REALISED · ACCEPTED, IRT-1..32 PASS | INTACT |
| Cross-estate | Cross-estate reproducibility accepted for both tension axes | TDI acceptance §38; UT disposition §6 | INTACT |

No accepted replay guarantee has been weakened, superseded or silently narrowed during WS-G execution. The Understanding Tension commission explicitly reused rather than duplicated the accepted replay primitives (`tension.Replay`, `tension.Witness`, Understanding Replay Metadata, Iceberg replay obligations), which preserves a single derivation-identity model.

## 3. Lineage Guarantee Review

| Element | Accepted position | Evidence | Current status |
|---------|-------------------|----------|----------------|
| Relationship lifecycle | Relationship Assertion = Transient Governance Object / Permanent Lineage Artefact (F3-FC1) | SYN-I05 corpus; §32–§36 | INTACT — 1,198 duplicates reconciled without lineage loss |
| Understanding lineage | Derived From → explanation; lineage is explanatory only, never a tension derivation driver | UT-PD-4; UT-D5; UT disposition §7 | INTACT |
| Supersession | Superseded understandings do not compete as current understandings; historical material remains disclosable | UT-PD-3; UTT-N5 PASS; IPD-PD-10 (Historical Truth PRESERVED, Current Truth SERVED) | INTACT |
| Revision lineage | Revision and supersession obligations traceable in the knowledge-evolution model | DP-3 corpus (DP-D3, DP3-AC4 PASS) | INTACT |
| Historical reconstruction | Reconstruction derives historical state; restoration is governed; retired chains cannot be restored | IR-D4/IR-D5; DP-5 corpus (DP5-AC1..AC5 PASS); AD-DP-1-AC2 | INTACT |
| Provenance | Provenance model across Synaptic relationships (SYN-I05-D6) and formation provenance (DP-2 corpus, DP2-AC1 PASS) | §32–§33; §63 | INTACT |

## 4. Negative Verification

- **No lineage fabrication:** missing or unresolved lineage is reported, not invented (UT disposition §7).
- **No historical rewriting:** historical submissions remain retained with status (DPT-4 PASS); `docs-discover-03..06` retained as HISTORICAL during AD-DP-3 rather than rewritten.
- **No replay-metadata corruption tolerance:** UTT-N1 (corrupt replay metadata) and the Iceberg corruption-refusal behaviour fail closed.

## 5. Determination

**WSG-G4 (Replay and Lineage): PASS.** Registry, Synthesis, Synaptic, Tension and Iceberg replay and lineage guarantees are preserved in full. No accepted replay or lineage guarantee has been lost during WS-G execution.
