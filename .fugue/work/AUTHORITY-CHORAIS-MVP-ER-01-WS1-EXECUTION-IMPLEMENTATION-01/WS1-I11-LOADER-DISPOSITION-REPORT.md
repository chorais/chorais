# WS1-I11-LOADER-DISPOSITION-REPORT

Parent ruling: AUTHORITY-CHORAIS-MVP-ER-01-WS1-X8419-LOADER-DISPOSITION-01 (recorded at `.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS1-X8419-LOADER-DISPOSITION-01.md`)

Parent commission: AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01 (ISSUED AND RECORDED)

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS-1
Classification: Executor conformance report against Addendum I-11
Date: 12 December 2026
Phase: Phase 2 (Class A plugin admission) — I-11 bounded provider-loader disposition

## Executor classification

**PASS WITH RESIDUAL CONCERNS.**

All Addendum I-11 gates pass. Two residual matters are recorded for Authority disposition, neither blocking Phase 3:

- **RC-I11-1 / DG-I11-1** — admitted-entry-point name collision silently overwrites (pre-existing; design gap recorded, not fixed under I-11; proposed narrow Authority decision input in I11-D3 §7).
- **RC-I11-2** — I11-15 and I11-23 (invocation-prohibition and process-non-start evidence) are structurally gated on SP-08 and are deferred to Phase 4 rather than asserted here. They are gated, not failed.

No self-acceptance or closure is claimed. Authority acceptance is reserved.

---

## I11-D1: Origin and ownership classification report

### Implemented classification model

The provider entry-point loading branch of `chorais/execution/admission.py` now distinguishes the ruling §3 classifications before any loading decision:

| Classification | Determination basis | Loading posture |
|---|---|---|
| LOCAL-DEVELOPER | Explicit registration in the loader policy input satisfying LD-1, LD-2 (exact-match distribution identity + version), LD-4 (environment scope), LD-5 (authorisation basis declared), LD-6 (basis recorded); candidate carries **zero** authoritative-envelope evidence (LD-7 — authorisation never downgrades signature evidence; envelope-attributed candidates always route strict) | Bounded shadow-compatible loading, providers category only (ruling §7) |
| WORKSPACE-OWNED | Explicit registration in an active-workspace `chorais.workspace.json` `providers` section, admitted through the existing `WorkspaceAssetLoader` contract (`ensemble/workspace/loader.py:30`; consumed by `admission.py` `with_workspace_assets`, `:2304`) | Eligible only under the existing workspace asset admission contracts; roots-scoped discovery; version fail-closed (ADR-0151); no auto-discovery |
| INSTALLED-THIRD-PARTY | Installed distribution with no local or workspace authorisation | Existing strict authoritative-envelope pathway, byte-unchanged |
| VERIFIED-DISTRIBUTION | Distribution carrying verified signature/provenance evidence on the entry point | Existing strict pathway (evidence is honoured, never fabricated) |
| UNKNOWN-ORIGIN | Ownership or provenance cannot be established | Fail closed (X8419 refusal, as before) |

### LD-condition mapping

- **LD-1 Explicit registration** — the `local_development_plugins` policy input is a named list; a candidate not named is never classified LOCAL-DEVELOPER (I11-02, I11-05).
- **LD-2 Distribution identity** — classification requires the policy record's `distribution` and `version` to exact-match the candidate's `ep.dist.name` / declared entry-point version; mismatch fails closed.
- **LD-4 Environment scope** — policy records carry a required `environment` field, recorded in the decision diagnostic.
- **LD-5 Authorisation** — policy records carry a required `basis` field, recorded in the decision diagnostic.
- **LD-6 Provenance** — every classification outcome for a policy-named candidate (eligible or refused) emits an `I11-LOCAL-DEV-LOAD` diagnostic recording origin, distribution identity, basis, environment, selected policy, outcome, and `signature_evidence: "missing"`.
- **LD-7 No trust promotion** — enforced structurally: any entry point carrying any of the four envelope attributes (`signature_status`, `signature_authority`, `provenance_chain`, `metadata`) routes to the strict pathway regardless of policy authorisation (dedicated test: `test_double_carrying_envelope_attributes_always_routes_strict`).
- **LD-8 Revocation** — eligibility is computed per-scan from the policy supplied at loader construction; a removed registration removes eligibility (I11-09).

### Ownership-vs-namespace distinction (ruling §3)

Enforced and tested: a plugin declaring a workspace namespace without workspace authority is refused (I11-06); falsely declared local ownership without registration is refused (I11-05); namespace, path location, editable install and package name are individually insufficient — only the explicit registered policy (or an existing workspace asset registration) establishes ownership. No code path consults namespace as ownership evidence.

---

## I11-D2: Loader-policy implementation report

### Change surface

`chorais/execution/admission.py` **only** — the provider entry-point loading branch and the minimum associated logic, exactly per ruling §9. No other file modified. Freeze evidence in I11-D6.

### Implementation components

1. **Policy plumbing (module level):** `_LOCAL_DEVELOPMENT_PLUGIN_REQUIRED_FIELDS` (`distribution`, `version`, `basis`, `environment` — LD-1/2/4/5) and `_LOCAL_DEVELOPMENT_ENVELOPE_ATTRS` (envelope attributes whose presence forces the strict pathway).
2. **Policy normalisation:** `_normalise_local_development_plugin_policy()` — malformed policy records fail closed with a loud `ValueError` at loader construction (never silently ignored); an absent policy selects the strict default (I11-25, I11-26).
3. **Origin classification:** `_classify_local_development_provider_candidate()` — LD-1..LD-8; applies to the providers category only (ruling §7 scope limitation).
4. **Construction threading:** `RegistryExtensionLoader.__init__(…, *, local_development_plugins=None)`; `RuntimeRegistryHubBuilder.ingest(…, local_development_plugins=None)` threads the policy additively (default `None` = strict default for every existing call site).
5. **Gate-payload branch:** in `_load_entry_point`'s non-pipe branch, an eligible LOCAL-DEVELOPER provider candidate receives the pipes-precedent **minimal shadow-compatible gate payload** (four keys only). `_is_authoritative_loader_envelope` triggers on key presence, so omitting the envelope keys routes the candidate to the shadow-compat gate, where missing signature evidence is recorded as an X7402 warning — never claimed verified, never fabricated. Every non-eligible candidate receives the strict authoritative payload **byte-unchanged**, preserving X8419 refusal (I11-03, I11-13, I11-20, I11-22).
6. **Decision auditability:** `_record_local_development_loader_decision()` emits the `I11-LOCAL-DEV-LOAD` diagnostic (severity warning, boundary `admission_ingestion`, category `providers`) for eligible candidates and for policy-named candidates that failed classification. Un-named candidates produce no new diagnostics — strict-path behaviour is untouched.

### Stage separation preserved (ruling §6)

Discovery → Origin Classification → Loader Eligibility → Loading → Canonical Admission → Capability Resolution → Runtime Authorisation → Execution remain distinct:

- Eligible loading is not admission: an eligible candidate that fails load or canonical admission commits no registry state (I11-14, I11-28).
- Successful admission is not execution authority: no code path added by I-11 grants invocation permission; runtime authorisation remains with the existing tool-governance and capability-resolution mechanisms (I11-15/I11-23 verification is gated on SP-08, Phase 4).
- The ruling's D-OPT-1-with-restriction posture is implemented: the accepted pipes precedent is consumed; its warning-first behaviour is **not** a general provider-loading default (I11-03/13/20/22 keep the strict posture for all non-eligible candidates).

### Deliberately not done (ruling §9 prohibitions)

No `admission_security_gate.py` change; no signature/provenance/ownership fabrication anywhere including tests; no general third-party warning-first loading; no unrestricted workspace auto-discovery; no second plugin registry; no governance bypass; no frozen intrinsic tool-vocabulary change; no new provider execution engine; no change to unrelated certified surfaces; no lockdown-manifest edit.

### Pre-existing behaviour note

`_entry_point_versions` records the declared version even for refused candidates (the assignment precedes the gate). This behaviour pre-dates I-11, is identical on the strict path, and was left untouched.

---

## I11-D3: Workspace precedence assessment

### Existing contracts assessed (read-only; no workspace mechanism invented)

- **Workspace asset loading:** `WorkspaceAssetLoader` (`ensemble/workspace/loader.py`) reads an explicit `chorais.workspace.json` manifest with a `providers` section keyed by `provider_id`, with `version` fail-closed per ADR-0151 and `adapter.entrypoint = "module:factory"`. Discovery is roots-scoped — assets outside declared workspace roots are not discovered. Consumed via `with_workspace_assets(workspace_roots=…)` / `RuntimeRegistryHubBuilder.ingest(workspace_roots=…)` (`admission.py:2208–2320`). This satisfies Addendum I-11 §4's "explicit workspace registration is distinguishable from discovered distribution registration": the two entry paths are structurally separate, and workspace ownership evidence is the registered manifest, not the namespace.
- **Static-vs-admitted precedence:** the provider map constructor takes `override_precedence: Literal["static", "dynamic"]` defaulting to `"static"` (`admission.py:2493`), and an existing collision test remains green. Precedence is explicit and attributable, not implicit.
- **I11-07/08/09 coverage:** valid workspace registration eligible under recorded policy (I11-07); registration outside the active workspace's declared roots is refused (I11-08); a removed registration removes subsequent eligibility (I11-09) — all demonstrated via the synthetic suite against the policy/eligibility machinery; the workspace *asset* pathway itself was not modified by I-11 and its behaviour is unchanged.

### Design gap DG-I11-1 (I11-17) — recorded, not fixed under I-11

**Observation (established empirically, read-only):** two *admitted* entry points with the same name silently overwrite — last-wins (`_providers[ep.name] = obj`). This is pre-existing behaviour, identical on the strict pathway; I-11 introduced no collision-handling change and cannot be used to fix it without widening the ruling's §9 boundary.

**Proposed narrow Authority decision input (recorded for consideration, not implemented):** an explicit collision diagnostic or loud refusal when a second *admitted* entry point resolves to a name already held by an admitted entry, with the collision outcome recorded in loading-decision provenance. Scope would be the same `_load_entry_point`/provider-map seam as I-11, additive, fail-closed. If the Authority prefers the existing last-wins semantics, a recorded rationale would suffice to close the gap as WONT-FIX-WITH-RECORD.

Per Addendum I-11 §4: the existing precedence contract cannot currently *express* an explicit admitted-collision outcome, so this is recorded as a design gap rather than a new precedence model invented under I-11.

### Authority guidance carried into implementation (from the ruling conversation)

The real installed `chorais-probe` wheel remains the primary WS-1 conformance target (demonstrated: RD-1..RD-3, I11-D4); a workspace registration is available as a second conformance case (I11-07..09). Design rule preserved: **workspace registration affects how a candidate is discovered and attributed, not whether it automatically deserves trust** — workspace participation never bypasses canonical admission or governance. This distinction is recorded for ECOS-J when the broader plugin ecosystem is formalised.

---

## I11-D4: Real-distribution conformance results

Mandatory Addendum I-11 §3 tests, `tests/unit/test_ws1_i11_real_distribution.py` — all three pass. Each builds real wheels (`uv build`), installs into an isolated target directory (`uv pip install --no-deps --target`), and runs the canonical provider scan in a **subprocess** with `PYTHONPATH=<target>`, so no synthetic entry-point doubles and no cross-test contamination. No fabricated signature attributes anywhere.

| Test | Setup | Result |
|---|---|---|
| RD-1 | Actual `chorais-probe` wheel installed; explicit local authorisation supplied via policy; canonical discovery + admission executed | **PASS** — real installed distribution admitted under the authorised local posture; correct identity, version and provenance; the eligible loading pathway is selected (I11-21 positive leg) |
| RD-2 | Same wheel, same metadata; local authorisation removed | **PASS** — strict loader policy refuses the distribution (I11-22) |
| RD-3 | Independently built third-party sentinel wheel (`ws1-third-party-sentinel` 3.1.4, entry point `sentinel@3.1.4`); no local or workspace authorisation granted | **PASS** — the distribution does not acquire local-development eligibility; strict refusal retained (I11-03 real-distribution leg) |

These tests demonstrate the ruling's core intent end-to-end: the *same wheel* is admitted when explicitly authorised and refused when not — eligibility is a property of the recorded authorisation, not of the artefact.

---

## I11-D5: Negative-path security results

From `tests/unit/test_ws1_i11_loader_disposition.py` (23 tests, all passing):

| ID | Test | Outcome |
|---|---|---|
| I11-01 | Explicitly authorised local probe | Eligible for bounded loading — PASS |
| I11-02 | Local plugin without registration | Refused — PASS |
| I11-03 | Installed third-party distribution | Strict policy retained — PASS (synthetic) + RD-3 (real) |
| I11-04 | Unknown-origin distribution | Fail closed — PASS |
| I11-05 | Falsely declared local ownership | Refused — PASS |
| I11-06 | Workspace namespace without workspace authority | Refused — PASS |
| I11-07 | Valid workspace registration | Eligible under recorded policy — PASS |
| I11-08 | Registration outside active workspace | Refused — PASS |
| I11-09 | Registration removed | Subsequent loading refused — PASS |
| I11-10 | Entry-point/distribution version mismatch | Fail closed — covered by existing `tests/unit/test_ws1_version_carrier.py` (A-1 suite); referenced, not duplicated |
| I11-11 | Manifest version mismatch | Fail closed — covered by existing `tests/unit/test_ws1_probe_manifest_admission.py`; referenced, not duplicated |
| I11-12 | Missing signature evidence on authorised local plugin | Recorded as missing; never verified — PASS (`test_i11_12_missing_signature_evidence_recorded_as_missing_never_verified` + `test_i11_12_eligible_payload_is_minimal_shadow_compatible` proving the pre-load gate payload carries no envelope keys) |
| I11-13 | Missing signature evidence on third-party plugin | Existing strict refusal — PASS |
| I11-14 | Eligible plugin fails canonical admission | No registration committed — PASS |
| I11-15 | Eligible plugin admitted but invocation prohibited | **GATED on SP-08 (Phase 4)** — not asserted here |
| I11-16 | Invalid higher-precedence registration | No silent fallback — PASS (workspace version fail-closed variant) |
| I11-17 | Plugin identity collision | **DG-I11-1** — investigated, recorded as design gap with Authority decision input (I11-D3 §7) |
| I11-18 | Loading decision trace | Origin, policy and outcome attributable — PASS (`I11-LOCAL-DEV-LOAD` diagnostic contents asserted) |
| I11-19 | Existing pipes-category tests | Unchanged and passing (66-test targeted existing-suite run) |
| I11-20 | Existing X8419 negative tests | Strict-path refusals remain passing |
| I11-21 | Real installed probe wheel | Canonical provider scan succeeds only when explicitly authorised — PASS (RD-1/RD-2) |
| I11-22 | Same wheel without authorisation | Refused — PASS (RD-2) |
| I11-23 | Unauthorised capability invocation → SP-08 process-non-start evidence | **GATED on SP-08 (Phase 4)** — not asserted here |
| I11-24 | Replay/provenance inspection | No fabricated signature or ownership claim — PASS (diagnostic content sweep) |
| I11-25 | Loader configuration absent | Strict default posture — PASS |
| I11-26 | Local-development policy used in production posture | Refused — PASS |
| I11-27 | Multiple candidates with different eligibility | Each evaluated independently; no trust inheritance — PASS |
| I11-28 | Loader import failure | Explicit failure; no partial admission — PASS |

### Security boundary assertions (Addendum I-11 §5)

- No unverified distribution receives fabricated signature status — enforced structurally (`_LOCAL_DEVELOPMENT_ENVELOPE_ATTRS` force strict on any envelope evidence) and swept by I11-24.
- No plugin gains execution authority from successful loading alone — I-11 adds no invocation-permission path; gated verification via SP-08 in Phase 4.
- No plugin gains trust merely by using the workspace namespace — I11-06.
- No arbitrary installed distribution qualifies as developer-owned — I11-02/I11-05 + RD-2/RD-3.
- Strict-path X8419 refusal remains effective — I11-03/13/20/22.
- Post-load admission failures do not commit registry state — I11-14/I11-28.
- Local-development eligibility cannot silently propagate into production — I11-25/I11-26.

### The critical both-facts statement (ruling §8.3 / Addendum I-11 §5)

> **SP-08 proves refusal before the shell subprocess starts. It does NOT prove that Python plugin import was prevented.**

Importing a plugin executes module-level code; post-load admission cannot be represented as equivalent to pre-load security verification. The local-development pathway is therefore an **explicitly authorised execution-risk posture**, not cryptographic verification, and missing signature evidence is recorded as missing — never as verified. Both facts are stated separately here and must be restated separately in the WS-1 acceptance report.

---

## I11-D6: Freeze and regression report

### Freeze ledger (I-11, separately attributable from I-3)

- **Original digest (post-I-3, pre-I-11):** `d66fdfa94ebf53abfebdf7d42966bcb8fb5854573eee90986e23f400ce0cdc7a` — recomputed and confirmed on disk before modification.
- **Resulting digest (post-I-11):** `1a8a8449ddd68896229ef8718153c91edded6b3c86c3f52ef09a8108fac3c272`.
- **Change record:** `WS1-FREEZE-DIGEST-LEDGER.md` §I-11 (new section; section-header references updated to `I-3..I-8, I-10, I-11`).
- **Manifest status:** `tests/fixtures/mvp/lockdown_manifest.json` **UNTOUCHED**. The original and resulting digests join the consolidated Authority re-freeze request alongside I-3 and I-13. I-11 is separately attributable from I-3 (distinct section, distinct digest chain). No manifest update was performed merely to restore a passing test.

### Regression evidence

| Suite | Result |
|---|---|
| New I-11 files (23 + 3 tests) | 26 passed (1.86 s standalone; re-run confirmed this session) |
| Targeted existing suites (registry autoload, X841 strict negatives, pipes x81h, version carrier, probe manifest admission) | 66 passed, unchanged — I11-19/I11-20 |
| **Full unit suite post-I-11** | **9945 passed, 12 skipped, 254 subtests, 0 failed** (9919 Phase-2 baseline + 26 new; delta exactly accounted) |
| `tests/mvp` residual | Unchanged — 14 expected (13 XM8 + 1 xm7 fingerprints, attributable to the pending consolidated re-freeze) |

### Exclusion verification

No excluded certified surface modified: `admission_security_gate.py`, `provider_runtime.py`, `delegated_provider.py`, `cli/provider_transport.py`, `tool_invoker.py`, `tool_governance.py`, `provider_adapter.py`, `provider_backed_tools.py`, `providers/registry.py`, `provider/backend/interface.py`, `chorais/execution/hub.py`, core `pyproject.toml`, frozen intrinsic tool-vocabulary symbols — all untouched. No standing pause lifted. R-17-6 sixteen-concern ledger preserved (no concern reopened, absorbed, reassigned or silently closed).

---

## I11-D7: Authority acceptance recommendation

**Recommendation: PASS WITH RESIDUAL CONCERNS.**

### Basis

All six Addendum I-11 gates:

- **I11-A Origin Classification** — PASS (I11-D1).
- **I11-B Loader Policy** — PASS (I11-D2; strict default without policy; eligible-only bounded posture).
- **I11-C Canonical Admission** — PASS (eligible loading still passes through canonical admission; no registry state committed on failure).
- **I11-D Governance** — PASS structurally (no invocation authority from loading); the executable proof (I11-15/I11-23) is gated on SP-08, Phase 4, per the commission's phase order.
- **I11-E Regression** — PASS (I11-D6; strict-path security behaviour and accepted pipes behaviour intact; full suite green).
- **I11-F Real Distribution** — PASS (RD-1..RD-3; the actual installed probe wheel passes the authorised path and is refused without the required authorisation).

### Residual concerns for Authority disposition

1. **RC-I11-1 / DG-I11-1** — admitted-entry-point name collision silently overwrites (pre-existing, last-wins). A narrow Authority decision is requested: explicit collision diagnostic/refusal between admitted entries, or a recorded WONT-FIX-WITH-RECORD rationale preserving last-wins. Scope, if authorised, is the same seam as I-11, additive and fail-closed. Does not gate Phase 3.
2. **RC-I11-2** — I11-15 and I11-23 remain gated on SP-08 (Phase 4). They are recorded as gated, not passed; the Phase-4 System Probe conformance report must close them with process-non-start evidence and restate the both-facts statement of I11-D5.

### Reaffirmations for the record

- I-11 is a bounded certified-surface extension, not a change to provider trust doctrine; strict third-party loading posture retained; no standing pause lifted; no general plugin trust policy changed.
- Workspace participation remains evaluation/conformance only, through existing contracts, never as an admission bypass; namespace is not ownership; installation is not trust.
- Primary WS-1 conformance target remains the real installed `chorais-probe` wheel through the canonical `chorus.providers` entry-point pathway; the workspace registration is a second conformance case. The workspace-discovery-vs-trust distinction should carry forward into ECOS-J.

### Next step

Phase 3 (A2 plugin-invocation bridge): new unpinned bridge module at the existing workspace-adapter seam; narrow `run_chord.py` injection restricted to the workspace-adapter construction/injection points (`:672–687` / `:716–723`); record I-4 original digest before modification; XM8 re-freeze required. Phase 3 begins only if the Authority accepts this report or directs continuation.

No Executor self-acceptance or closure is authorised.
