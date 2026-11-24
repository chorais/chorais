# AL3-WP-3 — Capability Completion

**Programme:** DEMO-ALIGNMENT
**Tranche:** DEMO-AL:3 Runtime Alignment
**Work Package:** AL3-WP-3 Capability Completion
**Commission:** AL3-WP-3-COMMISSION-01 (AD-AL3-SCCD-01)
**Controls:** DA-P1 Truthfulness; AL3-P1..P14; WS-3 unchanged
**Status:** COMPLETE — all four commissioned streams dispositioned

---

## 1. Commission Summary

AL3-WP-3-COMMISSION-01 §6 commissioned four execution streams. All four
are formally dispositioned:

| Stream | Objective | Disposition | Deliverable |
|---|---|---|---|
| A | Governed Token Mechanism | IMPLEMENTED | `AL3-WP3-TOKEN-MECHANISM.md` |
| B | Chord Evidence Parity | IMPLEMENTED | `AL3-WP3-CHORD-EVIDENCE-PARITY.md` |
| C | AL4 Presentation Consumers | IMPLEMENTED | `AL3-WP3-PRESENTATION-CONSUMERS.md` |
| D | MeshPropagation Disposition | RETAINED | `AL3-WP3-MESHPROPAGATION-DISPOSITION.md` |

---

## 2. Stream Outcomes

### Stream A — Governed Token Mechanism (IMPLEMENTED)

Sutarti CLI operations authenticate through an approved authority pathway:
`POST /auth/token` / `POST /auth/token/revoke` exchange operator
credentials for governed API tokens; the middleware resolves bearer
tokens to session-shaped authority objects with role snapshots taken at
issuance. No credential bypasses, no WS-3 exceptions, no RBAC weakening.
17 dedicated tests; CLI `sutarti login`/`logout` wired; documentation
corrected so narrative matches the now-implemented capability rather than
qualifying around a gap.

### Stream B — Chord Evidence Parity (IMPLEMENTED)

`chord run` now persists a DPI-aligned evidence artefact
(`chord/test_runner/evidence.py`, default-on, silent side-channel) so the
execution path produces evidence consistent with the Chord story. The
artefact is visible through the DPI provenance surface. No fabricated
evidence; the stdout determinism contract is preserved (7 fastlane tests
pass). Ghost CLI flags removed from documentation as part of the same
parity stream.

### Stream C — AL4 Presentation Consumers (IMPLEMENTED)

Two operator-facing consumers delivered against existing READ-governed
AL4 surfaces, with no new runtime capability:

- **Telemetry** — new `/telemetry` SPA page consuming
  `/api/telemetry/summary`; engine telemetry rendered as truthful UNKNOWN
  with the origin's recorded reason and authority.
- **Performance** — `/performance` page re-wired from the dead
  `/api/mesh/performance/dashboard` endpoint to the runtime-evidence
  endpoint `/api/performance/summary`; the unavailable-metric register is
  rendered visibly rather than hidden. Dead write-capability adapter
  methods (zero callers, non-existent endpoint) removed under the
  AL3-P8 preservation test — platform capability unchanged.

### Stream D — MeshPropagation Disposition (RETAINED)

`sutarti/mesh/clustering.py::MeshPropagation` estate retained in place
(`RETAIN`). No wiring, no archive, no deletion — consistent with
AL3-P6/AL3-P12/AL3-P14. The live `MeshPropagationTracker` estate is a
separate component and was not the subject of this disposition.

---

## 3. Acceptance and Completion

- Acceptance criteria AC-1..AC-10 (commission §9): recorded in
  `AL3-WP3-ACCEPTANCE.md` — all PASS.
- Capability ledger (AL3-P12): recorded in
  `AL3-WP3-CAPABILITY-LEDGER.md` — 3 IMPROVED, 1 UNCHANGED, 0 REDUCED.
- Completion conditions (commission §10): recorded in
  `AL3-WP3-COMPLETION.md`.

No exception trigger fired. No capability ledger entry records REDUCED.
Delegated completion authority (commission §11) therefore remains intact;
tranche closure remains an Authority event.

---

## 4. Validation Summary

| Suite | Result |
|---|---|
| `tests/unit/test_sutarti_cli_token_mechanism_al3wp3.py` (Stream A) | PASS (17) |
| `tests/unit/test_chord_run_evidence_al3wp3.py` (Stream B) | PASS (10) |
| Guard invariants: x146 authorisation parity, x146 security, RBAC x27, DPI-WP-1 provenance, AL4-WP-4 fabric, AL4-WP-1 telemetry, AL4-WP-5 performance, P6 truthfulness | PASS (200 combined run with the above) |
| `tests/fastlane/cli_unification/test_cli_unification_fastlane.py` (Stream B stdout contract) | PASS (7) |
| Presence `npm run build` (Stream C) | PASS — committed static bundle regenerated |
| Editor diagnostics on touched presence files | PASS — clean |

---

## 5. Provenance

- Commission: `AD-AL3-SCCD-01` / `AL3-WP-3-COMMISSION-01`
- Prior rulings executed: AD-AL3-WP1-REVIEW-01 Q2, Q3, Q7; AD-AL3-WP2-REVIEW-01 Finding E, CC-5
- Session record: `.fugue/history/DEMO-ALIGNMENT/DEMO-AL-3/session-log.md`
