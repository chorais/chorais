# P6 Evidence Package — Burn-In Consolidation and Truthful Surface Completion (CAND-0146 P6)

**Programme:** DEMO-ALIGNMENT
**Tranche:** DEMO-AL:1 Surface Alignment
**Work Package:** P6 Burn-In Consolidation
**Governing Authority:** DEMO-AL:1-P6-OPEN-01 (verbatim at session-log §21; execution commenced §22, completed §23)
**Governing Principles:** DA-P1 Demonstrations Must Be True; AP-1; Truthful 404 Principle; D-1..D-4; P6-AC-1..AC-6 (determination set SUPERSEDES the proposal set)
**Date:** 2026-11-24

---

## 1. Evidence Categories (per WS-1-pattern authority guidance)

| Category | Artefacts |
|---|---|
| **Runtime evidence** | `P6-BURN-IN.json` / `P6-BURN-IN.log` (19/19 live-origin checks, real uvicorn origins, real execution + trace hash); origin 404 observations for absent capabilities; live plugin-catalogue response (`source=registry`, zero synthetic fields) |
| **Configuration evidence** | `ROUTE_PERMISSIONS` entry for `GET /api/runtime/plugins` published as data at `GET /api/security/policy` (BI6-2-POLICY-PUBLISHED); deny-by-default role-store posture (BI6-5-ROLE-STORE); `SUTARTI_ROLES_FILE` test-role configuration in burn-in harness |
| **Operator evidence** | Session-log §22–§23 execution records; `P6-BURN-IN.md` objective-by-objective record; manual UI walkthrough outstanding (P6-AC-6 — operational confidence evidence) |
| **Governance evidence** | This package; `P6-MIGRATION-INVENTORY-RERUN.md` (P6-AC-4); `P6-CLOSURE-DETERMINATION-DRAFT.md`; CAND-0146-D1 remains DRAFT, promotion DEFERRED |

## 2. Acceptance Criteria → Runtime → Test Mapping

| Criterion | Requirement (DEMO-AL:1-P6-OPEN-01 D-3) | Runtime evidence | Test evidence | Status |
|---|---|---|---|---|
| **P6-AC-1** | Every mounted value resolves to Runtime / Governance / Evidence / Unknown — and nothing else | Catalogue = registry projection only (BI6-2-REGISTRY-STATE-ONLY); absent capabilities = honest 404 detail, never a payload (BI6-3); real execution identity + trace hash (BI6-4) | `test_catalogue_emits_registry_projection_only`, `test_catalogue_entries_match_registry_provenance_fields`, `test_absent_capabilities_return_error_detail_not_payload`, forbidden-synthetic-key assertion set | **MET** |
| **P6-AC-2** | Every newly exposed route satisfies ROUTE_PERMISSIONS and security-policy visibility simultaneously | `published['GET /api/runtime/plugins']='read'` (BI6-2-POLICY-PUBLISHED) | `test_route_is_classified_in_the_canonical_map`, `test_route_is_published_by_the_policy_surface` | **MET** |
| **P6-AC-3** | Unknown rendering visually distinct from error / unavailable / loading / fabricated | `SurfaceUnknown.svelte` (dashed steel, mono UNKNOWN badge) vs red error / amber unavailable / spinner / muted empty; applied across background, plugins, plugin detail, mesh, chaos ×6, performance ×3, mesh/[node], stability ×6 | UI walkthrough (outstanding manual item); component + convention unit-adjacent coverage via suite compile + build | **MET** (walkthrough = operational confidence) |
| **P6-AC-4** | Migration inventory re-run completed | `P6-MIGRATION-INVENTORY-RERUN.md` (Category 2 +1; Category 3 9→6; records 11→13; P7 inputs) | Static route introspection cross-check (33 origin paths enumerated) | **MET** |
| **P6-AC-5** | No truthfulness violation introduced | Zero synthetic fields on catalogue (BI6-2); 404 ≠ payload (BI6-3); empty catalogue reported truthfully as `count=0` | `FORBIDDEN_SYNTHETIC_KEYS` assertions; negative-field tests | **MET** |
| **P6-AC-6** | Operator walkthrough succeeds entirely through the consolidated path | Manual walkthrough pending (background/plugins/mesh/plugin-detail/chaos/performance/stability UNKNOWN states + dashboard/data paths) | — | **OPEN — operational confidence evidence; failure reopens P6 only on material contradiction** |

## 3. Decisions as Executed

| Decision | Authority ruling | Implementation |
|---|---|---|
| **D-1 Background jobs** | Unknown rendering; no new runtime surface (creation = scope expansion) | No backend route (404 verified); `BackgroundJobsPanel` renders `<SurfaceUnknown>` |
| **D-2 Plugins** | Registry-derived catalogue authorised; no simulation / synthetic status / assumed health | `GET /api/runtime/plugins` (READ, registry `plugins` namespace projection only); detail surface declined (Truthful 404 → loader registers catalogue-only metadata, plugin page renders `<SurfaceUnknown>`); zero `enabled/health/ui/hot_reload` fields |
| **D-4 DEMO-AL:4 surfaces** | Truthful Unknown only — zero wiring, zero façade | Mesh / chaos / performance / certification / stability pages render `<SurfaceUnknown>` on 404; adapters throw `SurfaceHttpError(status)`; no endpoint was mounted, no data invented |
| **Truthful 404** | 404 is valid truthful state; "should this exist?" precedes "how fast to port?" | Origin emits `{"detail":"Not Found"}`; client maps 404 → `unknown` state; inventory explicitly declines background surface creation |

## 4. Test Record

- `tests/unit/test_sutarti_p6_surface_truthfulness_x146.py` — **13 passed**
  (hermetic: tmp credential/policy/roles estate; registry-loader stubbed at
  `chorais.cli.registry_loader` — the module `plugin_catalogue` imports at
  call time; namespace-derivation and projection-exclusivity asserted).
- Combined run with WS-3 authorisation + WS-1 security suites —
  **62 passed** → `P6-test-output.txt`.
- Full unit suite — **9997 passed, 1 skipped** (no regressions).
- Burn-in — **19/19** → `P6-BURN-IN.{json,log,md}`.

## 5. Observations Recorded (no action taken)

1. **Truthful empty catalogue** — the dev workspace registry exposes zero
   `plugins`-namespace entries; `count=0` is truthful Registry State, not a
   defect (DA-P1). Route serves real entries unchanged when registered.
2. **`routes/darkmode/runtime`** subscribes to non-existent
   `WS /api/chaos/events` — visible connection error is truthful; convention
   wiring optional, dispositioned to DEMO-AL:4.
3. **`GET /api/registry/local`** returns an honest-but-hollow body
   (`families: {}` with unimplemented-population comments) — pre-existing;
   candidate for P6/P7 Unknown-rendering alignment; not modified in this
   work package (recorded for the next truthfulness pass).
4. **Pre-existing type noise** in untouched files (e.g. `lib/stability/adapter.ts`,
   web-layer Python strict-mode findings) — not introduced by P6; unit and
   build pipelines green.

## 6. Chorais Web Impact (DA-R2 compliance)

Nothing deleted, nothing rewritten. Chorais web's transitional surface is
unchanged (verified: `web/routes/runtime.py` still mounts `/background` and
`/plugins`). Presence's wire dependencies on the transitional surface
reduced further: plugin catalogue, plugin detail, background jobs, mesh,
chaos, performance and stability fetches now resolve entirely against the
origin (200s or truthful 404s). Retirement inputs forwarded to P7.
