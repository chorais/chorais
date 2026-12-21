# WS-7 W7-M5 Entry Verification Report — M5-ENTRY01..ENTRY12

Instrument: AUTHORITY-CHORAIS-MVP-ER-01-WS7-M5-PROVIDER-MODEL-AND-SOURCE-PROVENANCE-IMPLEMENTATION-COMMISSION-01
Executor: Zed (FM-M7 Fugue-Fast)
Date: 2026-12-21
Purpose: 12/12 entry-gate verification required before any behavioural implementation under W7-M5.

## Gate matrix

| Gate | Requirement | Result | Evidence |
|------|-------------|--------|----------|
| ENTRY01 | W7-M4 acceptance recorded | PASS | `WS7-M4-IMPLEMENTATION-REPORT-01.md` GREEN delivered (session-log L1597–1608); W7-M4 records commit `27de19ee`; the Authority-issued MVP-R1 commission lists "WS-7 W7-M1 through W7-M4 acceptance instruments" as governing authority; the W7-M5 commission itself cites W7-M1..M4 Authority Acceptance as controlling |
| ENTRY02 | AD-5 synthesis ratification recorded | PASS | `AD5-PRODUCTION-ARCHITECTURE-SYNTHESIS-REPORT-01.md` delivered; MVP-PROD Authority Checkpoint §6/D-9 accepts the corrected assembly determination and confirms "The modified AD-5 architecture remains unchanged" (E-S production stage execution, E-N production Scena DAG, E-A test-only, E-G dormant); W7-M5 commission governing authority cites the AD-5 Production Architecture Synthesis Determination |
| ENTRY03 | MVP-R1 accepted | PASS | `AUTHORITY-CHORAIS-MVP-ER-01-MVP-R1-AUTHORITY-MILESTONE-CHECKPOINT-DISPOSITION-01.md` — D-1 MVP-R1 ACCEPTED AS GREEN; R1-CON01..CON12 12/12, R1-AC01..AC24 24/24, 41/41 fixtures |
| ENTRY04 | PB-2 S2 disposition recorded | PASS | `AUTHORITY-CHORAIS-MVP-ER-01-MVP-R2-FM-M9-AUTHORITY-CHECKPOINT-DISPOSITION-01.md` — D-3 S2 RATIFIED (preserve runtime, correct examples); D-4 S1 NOT AUTHORISED; D-5 anchored tool-stage execution production-reachable |
| ENTRY05 | PB-2/M5 implementation independence confirmed | PASS | Same disposition M5-R03: PASS, independent; PB-2 remediation is a docs/examples/CLI-conformance commission (Instrument 2 of the dual commission) whose prohibited surfaces (`chord/ir/builder.py`, `chorais/runtime/stage_executor.py`, `chorais/runtime/tool_invoker.py`, `chord/bootstrap/run_chord.py`, transports, registry, grammar, EMR/replay) are disjoint from W7-M5 candidate surfaces except that stage_executor is W5-only: sequencing rule = no interleaved edits, W7-M5 committed before MVP-R2 begins |
| ENTRY06 | Current HEAD and working tree attributed | PASS | HEAD = `7fb76131` (commissions recorded verbatim); `git status` clean; prior commission-recording commit `7fb76131` on `main` |
| ENTRY07 | XM8 manifest independently verified | PASS | `tests/fixtures/mvp/lockdown_manifest.json` SHA-256 = `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b`; top-level keys `files/locked_surfaces/status/version/rebaseline`; `files` dict with **405 entries**; version `X.M.8`, status `locked` |
| ENTRY08 | Fourteen existing WS-7 discrepancies reconciled | PASS | Interim drift ledger: 14 = 6 × M1 + 4 × M2 + 4 × M3, attributed in `WS7-M1-IMPLEMENTATION-REPORT-01.md`, `WS7-M2-IMPLEMENTATION-REPORT-01.md`, `WS7-M3-IMPLEMENTATION-REPORT-01.md`, carried unchanged through MVP-R1 (`MVP-R1-IMPLEMENTATION-REPORT-01.md`: "XM8 lockdown 397 pass / 14 pre-attributed subfailures = exactly 6 M1 + 4 M2 + 4 M3, ZERO new drift"); W7-M4 interim ledger accepted (`AUTHORITY-…-WS7-AD5-ERROR-ROUTING-ARCHITECTURE-AND-ADAPTER-FEASIBILITY-INVESTIGATION-01.md` L332) |
| ENTRY09 | Exact M5 certified surfaces identified | PASS | Seven candidate surfaces from commission §5.1, current SHA-256 and XM8/M7 posture below |
| ENTRY10 | Pause #6 applicability determined | PASS-WITH-BOUNDARY | Standing-pause inventory (`AUTHORITY-CHORAIS-MVP-ER-01-STANDING-PAUSES-REVIEW-01/P-D1-STANDING-PAUSE-INVENTORY-01.md` L77–86): Pause #6 = "Provider-path/transport implementation work proceeds only through a certified-surface authority event", IN FORCE; the W7-M5 commission grants **no** exception (§5.2). Determination: provider-path/transport-internal edits (notably inside `DefaultProviderAdapter.invoke`/`bind_target` transport behaviour in `chorais/runtime/provider_adapter.py`) are BLOCKED absent a separately granted exception; attribution evidence SHALL be captured on the orchestration/identity surfaces (persona_executor, stage_executor, runtime_classes, journal, provenance, CLI) and, where a required field can only originate inside the provider path, Zed SHALL stop that portion and return the Pause #6 exception request per commission §5.2 |
| ENTRY11 | R-29 original acceptance requirement verified | PASS | `AUTHORITY-CHORAIS-MVP-ER-01-WS7-M5-RELEASE-CONDITIONS-AND-EXECUTION-SEQUENCE-01.md` defines R29-AC01..AC12 and R29-F01..F16; restated verbatim in W7-M5 commission §6/§7; R-29 remains OPEN (FCQR unchanged) pending separate Authority closure |
| ENTRY12 | No excluded surface modification required | PASS | Planned attribution edits are additive metadata carriage on the seven candidate surfaces only; no edit required to `chord/ir/builder.py`, `chord/bootstrap/run_chord.py`, parser/grammar, registry, transports, or EMR/replay implementation (excluded by commission §12 stop conditions). If implementation reveals a need, STOP and return |

**ENTRY01..ENTRY12: 12/12 PASS** — behavioural implementation is entered.

## Certified-surface register (ENTRY07/ENTRY09 evidence)

XM8 manifest digests read from `files` dict (path→sha256); "drift" = current SHA-256 ≠ manifest digest.

| Surface | Current SHA-256 | XM8 member | Manifest digest | Conformance | Edit implication |
|---------|-----------------|-----------|-----------------|-------------|------------------|
| `chorais/runtime/stage_executor.py` | `aaed255bf089ef44fcbd08a2a142386f0649afbe6c062a9119f20dfb45ada828` | yes | `a283bce4b10d…` | MISMATCH (pre-attributed WS-7 drift) | Additional drift family growth permitted; must be ledgered |
| `chorais/runtime/persona_executor.py` | `12490bbe2b26517602e197556e3032fcd964138551715b94de3e9205f74be5c7` | yes | `12490bbe2b26…` | MATCH | Edit creates NEW drift — ledger separately; no re-freeze |
| `chorais/runtime/provider_adapter.py` | `6a84cc8a92dd51189ff86bd21216d5a54f6d2f57421515966a387a7ab5997116` | yes | `db474001e6c6…` | MISMATCH (pre-attributed) | **Pause #6-sensitive**: transport-internal edits require separately granted exception; additive identity-adjacent fields only after per-edit determination |
| `chorais/runtime/runtime_classes.py` | `4b1be93bacc2b8a1146eb72af3f8ad7143e082b101d12e96bbf4e14ea24b8d0b` | yes | `a18713dec7e1…` | MISMATCH (pre-attributed) | Additive typed provenance classes; ledger |
| `chorais/runtime/accepted_output_journal.py` | `4fe24f5fb521a55e2494a78b79f968e5fc0362c027cf99a9ba73b97cbecff879` | yes | `0269b66be35c…` | MISMATCH (pre-attributed) | Additive integrity-protected attribution; ledger |
| `chorais/runtime/institutional_provenance.py` | `1a6f7c5412f39073ddd487f12fa9e49b9242ccd8328ec7d5d97dc27a0faac48c` | yes | `1a6f7c5412f3…` | MATCH | Edit creates NEW drift — ledger separately |
| `chorais/cli/main.py` | `e3ee67e1c5c63daad6d4f36eab6eb795c54dfe2594a4ce3eac68e1d61c543839` | **no** | — | not a member | Non-XM8, non-M7-pinned; free to edit (MVP-R1 precedent) |

Baseline live model: `gemma4:12b` (Ollama). LIVE-G0 safeguards binding for R29-F16.

## Determinations

- All twelve entry gates PASS. W7-M5 behavioural implementation is ENTERED.
- Pause #6 boundary recorded: no provider-path/transport exception exists; the effective wire-model evidence seam must be located during design; if it cannot be captured outside the provider path, that portion stops and returns with the exception request.
- No XM8 re-freeze, no M7 re-pin; any new drift from certified-surface edits will be separately attributed in the W7-M5 drift ledger.

STOP conditions acknowledged (commission §12).
