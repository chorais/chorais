# SCD-D10 — Service Realisation Recommendation

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-CONTRACT-DESIGN-01 (with binding Addendum A1) · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-CONTRACT-DESIGN-01-DISPOSITION-01)

## 1. Question of record

What does this commission recommend regarding future P5-R service realisation — sequencing, readiness, and gating?

## 2. Family sequencing determination (AC-SCD-11)

### First service family — Registry Read (Resolve, Query, Enumerate)

Justification (S-1/S-2): the family wraps the realised, deterministic, replay-proven read plane (RR-PD-1..PD-6); it is Trust Independent at payload level; it is the highest-value cross-runtime surface for Chorais (resolution and current-truth retrieval are exactly what a content runtime needs from a knowledge runtime); and it structurally cannot carry Discovery Influence (RR-PD-4 preserved).

### Second service family — Diagnostic Disclosure (Explain, Trace)

Justification: read-only, non-authoritative disclosure (TR-1); mandatory-`missing` completeness gives wire consumers machine-checkable provenance; low trust surface; wraps realised Synaptic surfaces.

### Deferred families (with their gates)

| Family | Gate |
|--------|------|
| `Discover` | CF-PFR-2 reopening conditions FR-1..FR-4 only; Discovery Influence NOT ESTABLISHED remains binding |
| `Formulate` | Synthesis wire semantics stabilisation (S-5 posture); premature contract would constrain later implementation |
| Write family (register/define/retire/tombstone) | Governance Stewardship realisation (WS-S); SP-3 governed write plane is authority-sensitive |
| Exchange-over-network | Trust fabric existence (WS-S); until then Exchange Plane remains file-based by doctrine |

### Rejected families (not deferred — rejected)

| Family | Ground |
|--------|--------|
| `AssessTension` | ADR-0160 absolute: Tension is advisory-only; a wire assessment contract creates a decision-input pathway. Rejected without exception. |
| Administrative contracts (lifecycle, governance routing) | WS-S scope; designing them now would pre-empt governance realisation. |
| Store-layer contracts | Internal store semantics are deliberately unexposed at SDK (RR-8 inheritance) and shall not surface at the wire. |

## 3. Recommendation (AC-SCD-12)

**P5-R READY (contract-side complete).**

The contract design is implementation-ready (SCD-D9 §3/§4). However, this recommendation is explicitly conditional: **P5-R realisation must not commence until WS-S delivers the trust fabric posture that discharges AG-4.** The recommended posture is not "begin realisation now"; it is "the contract side presents no obstacle to realisation, and realisation remains gated exactly where the Authority has placed it."

Gates that must be satisfied before any realisation commission executes (forward gate evidence, per the commission's Future Realisation Gates requirement):

1. WS-S trust fabric posture recorded, discharging AG-4.
2. Identity providers realised, replacing `RejectAllAuthenticator`.
3. Authorization enforcement realised, replacing `DenyAllAuthorizer`.
4. Audit wiring realised, replacing the empty `AuditSink`.
5. Transport instantiation authorised (first listeners/endpoints in programme history).
6. NR-2 determinism re-certification evidence (SCT-4/SCT-5/SCT-8).
7. Wire replay battery green with byte-frozen golden fixtures.

## 4. What should happen next in WS-G (recommended, non-authoritative)

The remaining Tranche-17 backlog (per the Tranche Boundary Disposition) is unaffected by this commission: P3 Operator Surface Completion, P4 Iceberg Preservation Package, Understanding Tension Derivation Surface, DP-1..DP-6 documentation obligations. This commission recommends no change to their priority; the SCD deliverables simply remove the contract-design unknown from P5-R's future critical path.

## 5. Doctrine preservation statement

Nothing in this recommendation alters:

- Discovery Influence: NOT ESTABLISHED (RR-PD-5, CF-PFR-2) — preserved.
- Tension advisory-only doctrine (ADR-0160) — preserved; `AssessTension` rejected.
- Governance Stewardship routing to WS-S — preserved; write/administrative contracts deferred there.
- AG-4 and all OSSD-PD determinations — preserved.

## Traceability

**Finding:** A clear realisation path exists: Registry Read first, Diagnostics second, four families gated for named reasons, three rejected absolutely — with the contract side ready and every realisation gate intact.

**Evidence:** SCD-D2/D3 family matrices (Trust Independent verdicts); RR-PD determinations; CF-PFR-2 closure conditions; ADR-0160; Tranche Boundary Disposition backlog; SCD-D9 readiness table.

**Determination:** Recommendation of record: **P5-R READY (contract-side complete)**, conditional on WS-S trust delivery and the seven forward gates in §3.

**Implication:** When WS-S completes, a realisation commission can be drafted directly against these deliverables with pre-specified acceptance evidence — no further design work is required, and no retrofit risk remains on the contract side.
