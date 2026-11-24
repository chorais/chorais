# DPI-WP-1 / W4 — Evidence Map

**Work Package:** DPI-WP-1 (Demonstration Provenance Integrity)
**Stream:** DPI-W4 — Evidence Mapping
**Authority Basis:** DPI-WP-1-COMMISSION-01 (DPI-C)
**Classification:** Evidence Mapping (all legs verified against existing recorded artefacts, 2026-11-24)
**Date:** 2026-11-24

---

## 1. Purpose

Record the representative Claim → Evidence → Artefact → Authority chains
that satisfy DPI-AC-3 (at least five navigable chains) and DPI-AC-9. These
chains are served as data at `GET /api/governance/evidence-map`
(`EVIDENCE_CHAINS` in `sutarti/web/governance.py`); every governance leg is
resolved against the live corpus at request time and reported `unresolved`
rather than asserted if it cannot be found (T-4).

## 2. Chain Model

```text
Claim          — the demonstrated assertion
Evidence       — recorded test/verification evidence
Artefact       — runtime artefact or recorded output
Authority      — authority determination record (.fugue history)
```

## 3. Recorded Chains

### DPI-C-01 — Deny-by-default authorisation (WS-3)

| Leg | Reference |
|---|---|
| Claim | Unauthenticated requests are denied (401); authenticated requests without the required permission are denied (403) carrying named required/granted permissions. |
| Evidence | `tests/results/DEMO-ALIGNMENT/DEMO-AL-1/WS3-EVIDENCE.md`; `tests/unit/test_sutarti_operator_authorisation_x146.py` |
| Artefact | `sutarti/web/authorisation.py` `ROUTE_PERMISSIONS` + `require_permission` (published at `GET /api/security/policy`) |
| Authority | `history/DEMO-ALIGNMENT/AUTHORITY-DEMO-AL-1-WS3-CLOSURE-01.md` |

### DPI-C-02 — Unauthenticated origin posture (WS-1)

| Leg | Reference |
|---|---|
| Claim | The operator origin is not authoritative when unauthenticated; destructive endpoints are reachable only through the governed path. |
| Evidence | `tests/results/DEMO-ALIGNMENT/DEMO-AL-1/WS1-EVIDENCE.md` |
| Artefact | `sutarti/web/security.py` `OperatorAuthMiddleware` (session gate over `/api/*`) |
| Authority | `history/DEMO-ALIGNMENT/AUTHORITY-DEMO-AL-1-WS1-CLOSURE-01.md` |

### DPI-C-03 — Truthful unimplemented registry surface (P7 D-D)

| Leg | Reference |
|---|---|
| Claim | `/api/registry/local` reports a structured 501 not-implemented signal rather than a fabricated payload. |
| Evidence | `tests/unit/test_sutarti_p6_surface_truthfulness_x146.py`; `tests/results/DEMO-ALIGNMENT/DEMO-AL-1/P7-PHASE1-3-EVIDENCE.md` |
| Artefact | `sutarti/web/api.py` `get_local_registry` (501 `not_implemented` signal) |
| Authority | `history/DEMO-ALIGNMENT/AUTHORITY-DEMO-AL-1-P7-REVIEW-01.md` (ruling D-D) |

### DPI-C-04 — P6 burn-in 19/19

| Leg | Reference |
|---|---|
| Claim | P6 burn-in concluded with 19 recorded passes from 19 executed evaluations. |
| Evidence | `tests/results/DEMO-ALIGNMENT/DEMO-AL-1/P6-BURN-IN.json`; `P6-BURN-IN.md` |
| Artefact | `tests/results/DEMO-ALIGNMENT/DEMO-AL-1/P6-BURN-IN.log` (recorded output) |
| Authority | `history/DEMO-ALIGNMENT/AUTHORITY-DEMO-AL-1-P6-CLOSURE-01.md` |

### DPI-C-05 — Visualiser plan-as-default (E-3A)

| Leg | Reference |
|---|---|
| Claim | `chord visualise` renders the canonical execution plan for `.chord` inputs; a zero-node successful render is impossible. |
| Evidence | `tests/unit/test_chord_visualise_execution_plan_e3a.py`; `tests/fixtures/breakthrough/sky_blue.visualise-plan.golden.mmd`; `tests/results/DEMO-ALIGNMENT/DEMO-AL-2/DEMO-AL2-E3A-COMPLETION.md` |
| Artefact | `chord/cli_helpers/visualiser.py` (plan-construction consumer) |
| Authority | `history/DEMO-ALIGNMENT/DEMO-AL-2/closure-authority-record.md` (records AD-DEMO-AL2-COMPOSITE-01-A1) |

### DPI-C-06 — Personas narrative F-1 relabelling (E-4)

| Leg | Reference |
|---|---|
| Claim | The `/personas` narrative was relabelled (F-1) so wording matches demonstrable capability without inflating capability to match wording. |
| Evidence | `tests/results/DEMO-ALIGNMENT/DEMO-AL-2/DEMO-AL2-E4-COMPLETION.md` |
| Artefact | `presence/src/routes/personas/+page.svelte` (F-1 relabelled fields; tagline aligned under DPI-D) |
| Authority | `history/DEMO-ALIGNMENT/AUTHORITY-DEMO-AL2-CLOSURE-01.md` (§3) |

## 4. Verification

- `tests/unit/test_sutarti_dpi_provenance_surface_dpiwp1.py::TestEvidenceChains`
  asserts: ≥5 chains; **every authority leg resolves against the live
  corpus** (`link_status: resolved`); the first chain is navigable
  end-to-end via `GET /api/governance/records/{record_id}`; and the
  reviewer path (index → authority record → chain) completes with
  truthful content.
- Chain-leg existence verified by directory survey on 2026-11-24 (this
  document and the served map were produced from the same verified
  references).

## 5. Trace-Side Linkage (DPI-B ↔ DPI-C)

The trace corpus (`outputs/traces/`, 129 `cognition_run_trace` records)
provides runtime-side evidence:

- `execution_id` ↔ `response_envelope.id` + `trace_hashes` (execution
  identity).
- `chain.*.mechanism` names the producing code path (e.g.
  `cognition/trace/engine.py DeterministicTraceEngine.finalize`).
- `exec-s{N}-golden-*.json` golden records are the pinned evaluation
  artefacts behind the burn-in evidence cited in DPI-C-04.

No trace carries an explicit governance-record reference; the surface
renders such linkage as `Unknown` where a chain would require it and none
exists. No linkage in this map is inferred (T-4).

---

**END OF W4 EVIDENCE MAP**
