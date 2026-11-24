# AL3-WP-3 — Acceptance Record

**Programme:** DEMO-ALIGNMENT
**Tranche:** DEMO-AL:3 Runtime Alignment
**Work Package:** AL3-WP-3 Capability Completion
**Commission:** AL3-WP-3-COMMISSION-01 (AD-AL3-SCCD-01)
**Controls:** DA-P1 Truthfulness; AL3-P1..P14

Acceptance criteria are those of AL3-WP-3-COMMISSION-01 §9.

---

## AC-1 — All commissioned streams formally dispositioned

```text
PASS
```

A IMPLEMENTED; B IMPLEMENTED; C IMPLEMENTED; D RETAINED.
`AL3-WP3-CAPABILITY-COMPLETION.md` §2.

---

## AC-2 — Governed token mechanism implemented (or returned with rationale)

```text
PASS
```

Implemented: `/auth/token` and `/auth/token/revoke` with governed
issuance, hash-only storage, bearer enforcement through the existing WS-3
middleware, CLI `login`/`logout`. No credential bypasses, no WS-3
exceptions, no RBAC weakening. `AL3-WP3-TOKEN-MECHANISM.md`.

---

## AC-3 — Chord evidence parity materially improved or formally dispositioned

```text
PASS
```

Materially improved: `chord run` persists DPI-aligned evidence artefacts
by default, visible through the provenance surface; CLI documentation
corrected of ghost flags. `AL3-WP3-CHORD-EVIDENCE-PARITY.md`.

---

## AC-4 — At least one AL4 presentation consumer demonstrated

```text
PASS
```

Two delivered: the `/telemetry` page consuming `/api/telemetry/summary`
and the `/performance` page consuming `/api/performance/summary`. Both
READ-governed runtime surfaces. `AL3-WP3-PRESENTATION-CONSUMERS.md`.

---

## AC-5 — MeshPropagation disposition completed

```text
PASS
```

Dispositioned `RETAIN` with provenance; permitted outcomes only (wire /
archive / retain); prohibited outcome (delete) not exercised.
`AL3-WP3-MESHPROPAGATION-DISPOSITION.md`.

---

## AC-6 — No deletion authority breached

```text
PASS
```

No estate, route, source file, or historical record deleted. The only
source removal is two zero-caller presentation-adapter methods targeting
a non-existent endpoint, justified under the AL3-P8 preservation test and
recorded as UNCHANGED in the capability ledger (L-C2). File history
preserves the code; no archived estate was touched.

---

## AC-7 — All archive actions satisfy AL3-P7 and AL3-P13

```text
PASS (vacuously)
```

No archive actions were performed in AL3-WP-3: Stream D dispositioned
RETAIN in place, and no other stream moved an estate to
`archive/DEMO-ALIGNMENT/`. Requirements therefore apply to zero actions.

---

## AC-8 — No fabricated evidence introduced

```text
PASS
```

Every rendered value and persisted artefact traces to a named runtime
source (`telemetry.py:76-99`, `performance.py:218-232`, chord run
canonical digest). Unknown and unavailable states are declared, never
invented.

---

## AC-9 — No capability ledger entry records REDUCED without authority approval

```text
PASS
```

Ledger records 3 IMPROVED, 2 UNCHANGED, 0 REDUCED.
`AL3-WP3-CAPABILITY-LEDGER.md`.

---

## AC-10 — Platform remains at least as capable as at work-package open

```text
PASS
```

Post-WP3 Capability >= Pre-WP3 Capability, evidenced by the ledger and by
the passing invariant suites (x146 authorisation parity, x146 security,
RBAC x27, DPI-WP-1, AL4-WP-4 fabric, AL4-WP-1 telemetry, AL4-WP-5
performance, P6 truthfulness — 200 tests combined, plus 7 fastlane).

---

## Summary

```text
AC-1  PASS
AC-2  PASS
AC-3  PASS
AC-4  PASS
AC-5  PASS
AC-6  PASS
AC-7  PASS
AC-8  PASS
AC-9  PASS
AC-10 PASS
```

No variance recorded. No exception trigger fired.
