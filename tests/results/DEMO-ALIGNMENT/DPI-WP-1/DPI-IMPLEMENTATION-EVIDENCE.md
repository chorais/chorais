# DPI-WP-1 / W5 — Implementation & Verification Evidence

**Work Package:** DPI-WP-1 (Demonstration Provenance Integrity)
**Stream:** DPI-W5 — Implementation & Verification
**Authority Basis:** DPI-WP-1-COMMISSION-01
**Classification:** Implementation Evidence
**Date:** 2026-11-24

---

## 1. Implemented Estate

### 1.1 New module — `sutarti/web/governance.py`

The read-only visibility instrument:

- `GovernanceSurface` — allow-listed corpus view:
  - Fixed roots: `history`, `programmes`, `state`, named root reports
    (W1 §2 whitelist). `work/` and `future/` are NOT allow-listed.
  - Record ids: `<root>/<relative-path>`; structural rejects
    (absolute, `..`, backslash, NUL, unknown root, disallowed suffix)
    plus `Path.resolve()` + `is_relative_to` containment (symlink-escape
    safe).
  - Record classes: `authority` (`AUTHORITY-*.md`), `session-log`,
    `programme`, `state` (labelled *current governance state*, not
    history), `report`.
- Trace view: structural id validation, containment under
  `outputs/traces`, `.json` only; corpus parsed verbatim with recorded
  absent hashes rendered `Unavailable`.
- `EVIDENCE_CHAINS` + `evidence_map()`: the DPI-C chains as data, with
  governance legs resolved live and reported `unresolved` when absent.
- `SURFACE_METADATA` on every response:
  `surface_class: "visibility_only"`, `authority_actions: []`,
  truthfulness rules T-1..T-5 (DPI-AC-8).
- Read-only by construction: GET-only routes; the module opens files for
  reading only (asserted structurally by the test suite).

### 1.2 Wiring — `sutarti/web/api.py`

`create_sutarti_api(runtime, artifacts_dir=None, governance_dir=None)`;
routes mounted before the SPA static mount:

| Route | Permission |
|---|---|
| `GET /api/governance/index` | READ |
| `GET /api/governance/records` | READ |
| `GET /api/governance/records/{record_id:path}` | READ |
| `GET /api/governance/evidence-map` | READ |
| `GET /api/provenance/traces` | READ |
| `GET /api/provenance/traces/{trace_id}` | READ |

Not-found bodies are raised as structured HTTP 404
(`record_not_found` / `trace_not_found` / `trace_unparsable`) — truthful
absence, never fabricated success.

### 1.3 Authorisation map — `sutarti/web/authorisation.py`

All six routes added to `ROUTE_PERMISSIONS` as READ; automatically
published at `GET /api/security/policy` (P6-AC-2 inheritance). The
no-unclassified-operator-route invariant remains green.

### 1.4 DPI-D narrative alignment — `presence/src/routes/personas/+page.svelte`

Tagline aligned to evidence (AD-DEMO-AL2-CLOSURE-01 §3: align wording to
evidence; never inflate capability):

```text
Before: "...every answer carries its governance evidence and trace hash."
After:  "...every answer carries its trace hash; governance evidence is
         shown when the run carries it."
```

Grounding: the result panel renders governance outcomes only when the run
carries them (plain persona path carries `{}` per the ratified delegation
contract); the trace hash is the always-present determinism evidence.
Capability was not inflated to match the prior wording.

Presence build regenerated into `chorais/web/static/` (by-design build
refresh, E-4 precedent, disclosed): stale hashed bundles replaced, new
bundle carries the corrected wording (old string absent, verified by
corpus grep).

---

## 2. Verification Evidence

### 2.1 New suite — `tests/unit/test_sutarti_dpi_provenance_surface_dpiwp1.py` (30 tests)

All DPI-AC names asserted by name so the suite is directly citable.

| Class | Proves |
|---|---|
| `TestGovernanceSurface` | AC-1: index/records/detail; class counts; state-vs-history labelling; verbatim content; programme filter; truthful unknown-class report. |
| `TestProvenanceSurface` | AC-2: trace index/detail verbatim; missing corpus reported (`available: false`), not fabricated. |
| `TestTruthfulAbsence` | AC-4: structured 404s; empty engine hash → `Unavailable`; `verified: null` rendered verbatim with no added interpretation. |
| `TestReadOnlyAndTraversal` | AC-5: no mutating DPI routes; no write capability declared in the module; 401 unauthenticated; deny-by-default at login; least-privilege viewer read; traversal/absolute/backslash/tilde/future-root rejected at the resolver boundary; symlink escape rejected; trace-id traversal rejected (asserted directly against the resolver — TestClient/httpx normalises `..` client-side, so the resolver is exercised without masking). |
| `TestHistoricalIntegrity` | AC-6: corpus byte digests unchanged across all served endpoints. |
| `TestAuthorityBoundary` | AC-8: every DPI response declares `visibility_only` + empty `authority_actions`; all routes classified READ in map + published policy. |
| `TestEvidenceChains` | AC-3/AC-9 (against the real repository corpus): ≥5 chains; every authority leg `resolved`; first chain navigable end-to-end; reviewer path (index → authority record → chain) completes. |

Runner evidence: `DPI-test-output.txt` — 30/30 passed, 0 failed
(`chord-test-all --pattern "*test_sutarti_dpi*.py"`).

### 2.2 Inherited invariants (WS-1/WS-3/P6 estates)

`test_sutarti_operator_authorisation_x146.py` +
`test_sutarti_p6_surface_truthfulness_x146.py`: **35 passed** (recorded in
`DPI-inherited-invariants-output.txt`). Notably:

- `test_no_unclassified_operator_route` — DPI routes classified.
- `test_declared_requirements_match_the_published_map` — declared
  requirements == published map (now includes the six DPI routes).

Note: `chord-test-all` applies a 30s per-file timeout; the inherited
invariant file takes ~42s, so its evidence is recorded via pytest direct
invocation. The DPI suite passes under both runners.

### 2.3 Live-corpus verification (development session)

- Real corpus served: `history/DEMO-ALIGNMENT/AUTHORITY-DEMO-AL-1-WS3-CLOSURE-01.md`
  returned verbatim through the mounted route.
- Real trace corpus: 129/129 records indexed; schema per W2 inventory.
- Evidence map over the real corpus: all six chains, all authority legs
  `resolved`.

---

## 3. Immutability Statement (AC-6)

Repository survey post-implementation: no pre-existing file under
`.fugue/history/**` was modified or deleted. The only additions to the
governance estate are this work package's own append-only records
(`.fugue/history/DEMO-ALIGNMENT/DPI-WP-1/`). Evidence: git status
(recorded in the completion package).

---

**END OF W5 IMPLEMENTATION EVIDENCE**
