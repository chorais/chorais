# INTERIM-XM8-DRIFT-LEDGER-WS5A-PERSONA-DISPATCH-01

Interim XM8 preservation ledger established under §7.1 of
AUTHORITY-CHORAIS-MVP-ER-01-WS5A-CERTIFIED-SURFACE-AND-DREQ1-DISPOSITION-01
(recorded verbatim at
`.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS5A-CERTIFIED-SURFACE-AND-DREQ1-DISPOSITION-01.md`).

Date: 2026-12-15. Executor: Zed. Programme: Chorais MVP Execution Realisation.
Tranche: CHORAIS-MVP-ER-01. Phase: WS5-A Single-Persona Realisation.

## Ledger authority and status semantics

- The narrow persona-dispatch certified-surface exception is AUTHORISED (disposition D-2, §3).
  Permitted implementation purposes are those enumerated in §3.2; the surface schedule is §3.3.
- WS5-A behavioural implementation is AUTHORISED within the approved surfaces (disposition D-7, §8).
- The XM8 manifest (`tests/fixtures/mvp/lockdown_manifest.json`) SHALL NOT be modified during
  WS5-A (disposition D-9, §7.3). No manifest membership change and no automatic re-pin is authorised.
- A digest mismatch against the manifest is classified **AUTHORISED, PENDING CONSOLIDATED WS5-A RE-FREEZE**
  only when an exact row exists in this ledger citing the authorising provision (§7.1).
- A mismatch without a row in this ledger is **unexplained drift** and a blocking integrity failure
  (§7.2): the Executor stops and returns to the Authority.
- This ledger is an evidence label, not a new canonical XM8 state. The accepted WS-3 consolidated
  re-freeze remains the preservation baseline.
- Precedent: `INTERIM-XM8-DRIFT-LEDGER-WS3-TRANSITION-01.md` (same format and status semantics).

## Frozen manifest reference

- Manifest: `tests/fixtures/mvp/lockdown_manifest.json`
- Manifest digest (WS5-A baseline, unchanged): `0cb171421964b80d88c3ca043218858f27bbf5d412144cebe098bb8b1c5c9a3c`
- Membership: **398 entries** (verified this session; D-REQ-1 closure record cross-check)
- Zero-drift lockdown result verified at D-REQ-1 closure recording (2026-12-15).

## Pre-modification baseline of permitted pinned surfaces (§3.3 schedule)

Digests independently recomputed via `shasum -a 256` on 2026-12-15 and cross-checked against the
manifest: all three pinned permitted surfaces currently MATCH the manifest (pre-edit drift = none).

| File | Pinned (manifest) digest | Current digest | Will drift on edit |
|---|---|---|---|
| `chord/ir/effective_builder.py` | `54cf3c6999a05187a3244e9f040a9338e515ddee4c7d656f96a8d81a770d6855` | MATCH | YES |
| `chorais/runtime/stage_executor.py` | `86f6dd2a61ad63df51146f7fad37031fb2a157798ea3a3e062a62f979e025594` | MATCH | YES |
| `chorais/runtime/persona_executor.py` | `f0588c9193326b9155fc6c532bd86e4524574c215e3109fc61609bb666562b66` | MATCH | YES |

Unpinned permitted surfaces (no manifest row; edits do not produce lockdown drift):

- `chorais/runtime/scena_executor.py`
- `chorais/runtime/scena_persona_builder.py`
- `chorais/execution/admission_runtime.py` (existing admission carrier — invocation only)

## Planned drift rows (populated as modifications occur)

Drift rows are appended below at the moment each pinned file is modified, recording the exact
intended modification and the authorising provision. Post-edit current digests are recorded in the
gate-level reconciliation reports (A-D11) and re-verified at each XM8 lockdown gate run.

<!-- Rows appended below during WS5-A implementation. -->

## Drift row 1 — chord/ir/effective_builder.py (Phase P1, carriage D1)

- **File**: `chord/ir/effective_builder.py`
- **Original (pre-edit) digest**: `54cf3c6999a05187a3244e9f040a9338e515ddee4c7d656f96a8d81a770d6855` (matches manifest)
- **Authorising provision**: certified-surface disposition §3.3 surface schedule row "`chord/ir/effective_builder.py` — Authored persona carriage"; disposition D-7 (WS5-A behavioural implementation authorised within approved surfaces); parent commission §5 (authored persona carriage) and supplementary commission §11 Phase P1
- **Exact intended modification**: additive carriage of authored persona identity into persona-kind stage invocation rows during lowering — a new module-level reserved key `__ws5a_authored_persona__` attached as a `MapIR` entry in `InvocationIR.arguments` (name + version copied verbatim from the unique matching authored `PersonaIR` in `file_ir.personas`); exactly-one name match enforced with loud `PersonaCarriageError` (new additive `EffectiveIRBuilderError` subclass) on zero or multiple matches or on reserved-key collision; `stage.parallel_actions` rows untouched (PA-21 parallel boundary); no other behaviour changed
- **Status**: AUTHORISED, PENDING CONSOLIDATED WS5-A RE-FREEZE
- **Recorded**: 2026-12-15, before modification
- **Post-edit digest (verified)**: `a9db83a3384bc97c3ef1e2c6aa09ea0fbc76379fe01deebaff726609d76be365` — XM8 lockdown re-run after the D1 carriage edit and after sanity 141/141, lowering unit suites 82/82, golden+dark 650+14 subtests green, full unit 10,541/12/0 (baseline-exact): 1 subfailure = THIS row only (`chord/ir/effective_builder.py`); 403 other subtests MATCH; no unexplained drift (§7.2 reconciliation clean)
