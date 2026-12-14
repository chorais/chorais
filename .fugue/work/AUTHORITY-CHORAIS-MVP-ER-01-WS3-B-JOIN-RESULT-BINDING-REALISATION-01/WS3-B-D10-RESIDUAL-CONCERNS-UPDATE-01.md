# WS3-B D10 — Residual Concerns Update

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-B-JOIN-RESULT-BINDING-REALISATION-01
Date: 2026-12-14
Companion instrument: MVP-RESIDUAL-CONCERNS-REGISTER-01 (reporting instrument
only; Fugue future-concern process remains authoritative).

## Concern dispositions proposed by WS3-B (Authority decides closure)

### RC-WS3A-1 — Stage identity ergonomics

Status: **SUBSTANTIALLY RESOLVED WITHIN WS3-B SCOPE; residual ergonomics open.**
Implemented: authored join identity recovered from plan ids via the
`stage_` prefix; authored→plan and plan→authored mapping tests green; unmapped
ids fail loudly; provenance records both forms. Residual: lowered consumer
stage ids (e.g. `greetb__1`) remain plan-form in IR; a stable *authored*
consumer-stage reference ergonomics is a language-surface concern. Proposed
destination: remaining ergonomics to the future declared-binding ergonomics
phase (AD-17 territory); no further WS3-B work required.

### RC-WS3A-2 — Binding-root permission authoring

Status: **OPEN — unchanged destination.** Enforcement consumed as-is
(`binding_root_permissions` via the existing governance channel, both green
directions tested). The authoring contract remains undefined and routed to
MVP-GOV1-01 under CHORAIS-MVP-ER-01 ownership. WS3-B introduced no permission
syntax.

### C-8b — Participant and join-result contract

Status: **IMPLEMENTED — closure recommended for Authority determination**
(D11). WS3-B does not self-close.

### MVP-GOV1-01 — Binding-level governance and admission

Status: consumed per the GOV-1 ruling (existing resolution locus + existing
governance; no competing mechanism; reserved keys protected; fail-closed on
missing authority). No new enforcement invented. Concern remains open under its
own governance ownership; the binding-source eligibility behaviour now has
executable conformance evidence (GOV1-style tests present in the WS3-A/WS3-B
suites).

## New residual observations (additive, non-blocking)

| Observation | Destination |
|---|---|
| Ledger Row 13's defect shows WS-4 parallel-only compositions exercised the tool registry vacuously; a mixed-composition conformance fixture now exists (fb corpus + SP-B suite) | Recorded; no action |
| `chord-test-all` timeout/timeout-artifact behaviour makes it unsuitable as a gate instrument (pre-existing) | Tooling concern, outside WS3-B |
| `freezegun` needed manual installation into the venv; reinstall if venv is rebuilt | Tooling note |
| WS3-C interpolator consumption will operate on values that may now arrive from `joins.`; type carriage through filters must respect the same D5 identity/type contracts | WS3-C dependency note |

## Register hygiene

All updates above are additive and attributable; no Fugue future-concern
ownership overwritten; no identifier invented; no concern closed by this
report (closure authority remains the Authority).
