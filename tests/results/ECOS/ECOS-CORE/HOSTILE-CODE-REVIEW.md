# VR-5 — HOSTILE CODE REVIEW (ECOS-CORE)

Programme: ECOS-CORE · Scope: all ECOS-CORE production modules in `chorais/execution/` (ADR-0101…ADR-0106) plus the sanctioned Stratum-3 change in `chorais/execution/hub.py`.
Posture: ASSUME THE IMPLEMENTATION IS BROKEN. Default finding: defect, until evidence demonstrates otherwise.
Method: every in-scope module read in full; every suspicious item demonstrated with a `python -c` probe (no production or test code modified). Validation runs: `tests/unit/test_ecoscore_*.py` (246 passed in 0.23s) and `PYTHONPATH=. tests/dark/test_ecoscore_*_dark.py` (79 passed in 0.20s).

All paths below are repo-relative (terminal cwd = repo root).

---

## 0. Estate-wide checks (applied to all 19 modules)

| Check | Method | Result |
|---|---|---|
| `hash()` builtin / PYTHONHASHSEED instability | `grep -nE '\bhash\(|import random\|from random\|time\.time\|datetime\.now\|uuid'` over all 18 in-scope modules | CLEAN — only docstring mentions, all stating "never `hash()`" (`collection_semantics.py` L40, L444, L553). No `random`, no `time.time()`, no `datetime.now()`, no `uuid` in any in-scope module. |
| Deterministic hashing | read of `evaluation_records.py` L103-120 (`FrozenEvaluationInput`, sha256 via hashlib), `collection_semantics.py` §19A | CLEAN — hashlib sha256 throughout; probe confirms 64-hex digest (see §15). |
| Synthetic candidate creation | read of `candidate_set_contract.py` L184+ (`realise_candidate_set` accepts only upstream-producer candidates), `resolution_stage.py` L253-263 (REALISED_EMPTY → `TERMINAL_OUTCOME_NO_VALID_CANDIDATE`, never synthesised), `collection_semantics.py` L763-769 (empty collection freezes nothing, notes the Empty Set Rule) | CLEAN — probe: empty REALISED_EMPTY set → record with `frozen_input is None` and Empty-Set-Rule note; no fabricated candidate anywhere. |
| Governance bypass via fallback | read of `resolution_policy_contract.py` L36-54, L177-184, L359-381 (`assert_fallback_within_governance`, mandatory formulation "MUST NOT, CANNOT and SHALL NOT"); `resolution_stage.py` L337-356 (assertion invoked **per fallback step**) | CLEAN — probe-free read evidence: attempt_order derives only from the governance-admissible set (L332), and each fallback step re-asserts admissibility (L347-356). |
| Policy-contract mutation | `selection_stage.py` L222-229, `resolution_stage.py` L233-236: `policy_contract is not DEFAULT_RESOLUTION_POLICY_CONTRACT` → `ResolutionPolicyError` | CLEAN — per-instance variants that would "rewrite ratified OQ-7 policy" are rejected at both stages. |
| Identity fabrication | `plugin_identity_contract.py` L106-147, `plugin_admission.py` L79-153, `candidate_set_contract.py` L149-180 | FINDINGS F-01, F-02 (below). |
| Expression-vs-execution separation (ADR-0106) | `query_surface_contract.py` L245-260, `collection_semantics.py` L301-360 (UNREALISED set refused; "expression cannot realise a candidate set", P-2) | FINDING F-06 (lexical guard weakness). |

---

## Findings register

Severity scale: **Medium** = a stated control guarantee demonstrably under-delivers; **Low** = documentation/behaviour mismatch, API hygiene, or weakened secondary check with no demonstrated governance impact.

### F-01 (Low) — `parse_plugin_identity` docstring promises `ShorthandResolutionError` for bare `name`; behaviour raises `PluginIdentityError`
- **File:** `chorais/execution/plugin_identity_contract.py`
- **Lines:** L128-147 (docstring L131-133; behaviour L137-140 vs L142-146)
- **Reasoning:** Docstring states `parse_plugin_identity` "Raises PluginIdentityError for malformed input and ShorthandResolutionError for shorthand references (``name`` / ``name@latest``)". The count-of-`@` check at L137-140 runs **before** the shorthand check at L142, so the bare `name` shorthand (zero `@`) reaches the malformed-input branch and raises `PluginIdentityError`, not `ShorthandResolutionError`. Only the `name@latest` form (exactly one `@`) reaches the shorthand branch.
- **Evidence (probe, no code modified):**
  ```
  'name' -> PluginIdentityError: Plugin identity must be exactly one 'name@version' (got 'name')
  'name@latest' -> ShorthandResolutionError: 'name@latest' is a shorthand reference, not a Plugin Identity (§6.6); ...
  'ns/name@latest' -> ShorthandResolutionError
  'name@1.2.3' -> OK PluginIdentity(name='name', version='1.2.3', admitted=False)
  ```
- **Assessment:** Behaviour is still loud-fail — no shorthand is ever parsed as an identity, so no governance impact. Defect is docstring/behaviour divergence only.

### F-02 (Medium) — Fabricated-marker detection is exact-match only; guard docstring overclaims "carries a fabricated marker"
- **Files:** `chorais/execution/candidate_set_contract.py` (guard), `chorais/execution/plugin_admission.py` (detector)
- **Lines:** `candidate_set_contract.py` L167-180 (`assert_candidate_reference_not_fabricated`; docstring L168-172), `plugin_admission.py` L79-85 (`FABRICATED_SOURCE_MARKERS`), L152-153 (`is_fabricated_source`: `return source in FABRICATED_SOURCE_MARKERS`)
- **Reasoning:** `is_fabricated_source` performs **exact string membership** against `("runtime_hub_fallback",)`. The candidate-set guard's docstring claims "a candidate reference that **carries** a fabricated marker can never enter the pipeline" — but a reference that merely carries the marker (prefixed, suffixed, or whitespace-wrapped) is not the marker string and passes the guard. The ADR-0101 §13.4 requirement is that "Fabricated identities must remain explicitly distinguishable"; the detector distinguishes only the verbatim marker value.
- **Evidence (probe, no code modified):**
  ```
  exact marker:              is_fabricated_source('runtime_hub_fallback')                    -> True
  prefix-carrying ref:       is_fabricated_source('runtime_hub_fallback:acme.tools@1.2.0')   -> False
  suffix-carrying:           is_fabricated_source('source=runtime_hub_fallback')             -> False
  whitespace-wrapped:        is_fabricated_source(' runtime_hub_fallback ')                  -> False
  ```
  Through the guard itself:
  ```
  assert_candidate_reference_not_fabricated('runtime_hub_fallback:acme.tools@1.2.0')  -> NOT REJECTED (returns normally)
  assert_candidate_reference_not_fabricated('runtime_hub_fallback')                   -> CandidateIdentityError: Candidate reference 'runtime_hub_fallback' carries a fabricated source marker ...
  ```
- **Assessment:** Mitigating context: the substrate itself never emits fabricated markers (docstring `plugin_admission.py` L79-81), the marker set exists as retained *detection* machinery (hub.py L385), and the historical fallback wrote the marker verbatim as the source value, which the exact match does catch. No fabricated identity was demonstrated entering the pipeline. Defect class: stated guarantee ("can never enter the pipeline") is demonstrably broader than the implementation (exact-match only). Needs disposition: either narrow the docstring or widen the detector (e.g. marker-prefix/substring detection).

### F-03 (Low) — Inverted error message in `participation_inputs_signature`
- **File:** `chorais/execution/trust_evaluation.py`
- **Lines:** L447-451
- **Reasoning:** `if not carrier.frozen_inputs: raise EvaluationRecordsError("participation carrier carries frozen inputs (§18B)")` — the message asserts the opposite of the failure condition (it fires when the carrier carries **no** frozen inputs). Behaviour itself is correct: it delegates to `inputs_signature(carrier.frozen_inputs)` (L451).
- **Evidence:** Read of L447-451 (quoted verbatim in review notes). The wording-only nature is confirmed by the code path: the raise is inside the `not carrier.frozen_inputs` branch.
- **Assessment:** Audit-confusion risk only; a consumer reading the log could conclude the carrier *had* frozen inputs. Reword to "participation carrier carries no frozen inputs (§18B)".

### F-04 (Low) — Public participation guards missing from `__all__`
- **File:** `chorais/execution/trust_evaluation.py`
- **Lines:** `__all__` L57-88 omits `assert_participation_surface` (defined L426) and `participation_inputs_signature` (defined L447)
- **Reasoning:** Both are documented public guards (§11A surface-collapse guard; §18B audit signature). Their absence from `__all__` means `from ... import *` consumers and API-introspection tooling will not see them, weakening discoverability of a §11A testable-violation guard.
- **Evidence:** `grep participation_inputs_signature|assert_participation_surface trust_evaluation.py` → only definitions matched; read of `__all__` L57-88 confirms omission.

### F-05 (Low) — `satisfaction_from_possibilities`: unused parameter, `__all__` omission, no production call site
- **File:** `chorais/execution/capability_matching.py`
- **Lines:** definition L306-316 (`del requirement` at L313), `__all__` L49-57 omits it
- **Reasoning:** The function takes `requirement` and immediately discards it (`del requirement`), returning `len(possibilities) > 0`. Grep across the estate shows its only consumers are `tests/unit/test_ecoscore_capability_resource.py` L37-45 (import) and L312-326 (assertions); no production module calls it. Its docstring positions it as a recorded §10.3 semantics predicate ("records §10.3 satisfaction semantics"), i.e. specification-as-code.
- **Evidence:** estate-wide grep `satisfaction_from_possibilities` → definition + test import/test call only; read of L306-316.
- **Assessment:** Not dead code (it is the executable statement of §10.3 and is test-exercised), but the unused `requirement` parameter and `__all__` omission are hygiene defects. If the parameter exists to keep a signature shape, that intent should be stated at L306.

### F-06 (Low) — `assert_query_surface_is_expression_only` is a lexical check: inflected verbs pass and the `exposes` field is uninspected
- **File:** `chorais/execution/query_surface_contract.py`
- **Lines:** L245-260 (verb loop L254-255), `exposes` field L194
- **Reasoning:** The guard checks only **exact whole-word tokens** of `description["purpose"].lower().split()` against a six-verb list. (a) Inflected/derived forms bypass it: "accepting", "registrations", "creation" contain none of the tokens `register/create/accept/reject/promote/mutate`. (b) Only `purpose` is inspected; the `exposes` tuple (L194) is never checked, so a surface exposing a create-shaped operation is invisible to the guard. The docstring (L249) calls it "the structural no-mutation guarantee" — overstated.
- **Evidence (probe, no code modified):**
  ```
  s1 purpose='accepting registrations and creation of traversal views'
     -> assert_query_surface_is_expression_only(s1) PASSED (no raise)
  s2 purpose='pure expression only', exposes=(('IDENTITY','ADR-0100'),)
     -> PASSED; describe()['exposes'] = 'IDENTITY:ADR-0100' (never inspected)
  control: purpose='accept and mutate registry state'
     -> QuerySurfaceMutationError raised correctly
  ```
- **Assessment:** Mitigating context: the QuerySurface is a frozen declarative carrier, the type has no mutation methods (docstring L185-188), and this guard backs the §19C RBAC argument. Defect class: secondary lexical control weaker than documented; the no-mutation posture itself is not breached by the probe (no mutation path exists on the type).

---

## Per-module verdicts

What was checked per module: full read (every function/branch), contract vs behaviour, ADR-consistency, dead code/unreachable branches, replay stability, governance/admission bypass patterns, identity fabrication, synthetic-candidate creation, undocumented coupling.

### ADR-0101 — Plugin substrate
- **`plugin_identity_contract.py` (291 L): FINDINGS** — F-01 (L128-147). Checked: `PluginIdentity.__post_init__` guards (L106-115, `@`-in-name rejection), `qualified()`/`with_admitted()` determinism (L117-125), address composition (L150+). No fabrication path found; shorthands never parse to identities.
- **`plugin_manifest_contract.py` (149 L): CLEAN** — Checked: §11 mandatory-namespace admissibility (L98-120, family membership against `NAMESPACE_FAMILIES` L49), §5.3 Manifest-authority rule (L123-150, runtime metadata may not override name/version/namespace, loud `ManifestAuthorityError`), frozen carrier (L72-95). Opaque-declaration posture honoured (schemas deliberately not defined, L1-27). No findings.
- **`plugin_admission.py` (358 L): FINDINGS** — F-02 context module (L79-85, L152-153: exact-match detector — see assessment there; the module's own "never emits them" claim at L79-81 is consistent with the code). Checked: `PluginOrigin` round-trip completeness (L93-127: `from_metadata_dict` loud on missing fields — probe confirmed `PluginOriginLossError` listing missing fields), `plugin_origin_from_metadata` (L130-143), atomic admission posture (L89). No admission bypass found.

### ADR-0102 — Capability layer
- **`capability_contract.py` (490 L): CLEAN** — Checked: controlled vocabulary enforcement (L89-97, L242-256; free-form names rejected loudly — probe-confirmed `CapabilityVocabularyError` on 'transform'), implementation-reference rejection (L259-274: `@`/`:` forms refused, NR-8), NR-4 provenance (L185-192, L209-218: unattributed declarations rejected), carrier discipline (L210-213: only 'manifest'/'registry-object'), vocabulary boundary vs resources (L112-117). Duck-typed manifest reading (L301, L314) is deliberate and documented (L99-102: "The ADR-0101 module is not modified") — recorded as wiring evidence in VR-6, not a defect.
- **`capability_matching.py` (315 L): FINDINGS** — F-05 (L306-316, L49-57). Checked: engine matching, trait narrowing (NR-2: traits never constitute fulfilment), `CandidatePossibility` identity discipline (L123-133).

### ADR-0103 — Resource layer
- **`resource_contract.py` (655 L): CLEAN** — Checked: `Resource.__post_init__` state machine, freshness evaluation (§12), observation exchange conflict detection, `assert_observation_transport_governed` (§11.6 estate gate consumed by ADR-0105 — see VR-6 edge 0105→0103), `register_resource_category` extensibility, `assert_identities_unchanged`. No fabricated resources, no synthetic observations found.

### ADR-0104 — Resolution pipeline
- **`resolution_policy_contract.py` (464 L): CLEAN** — Checked: authority formulation verbatim (L36-54: Governance establishes admissibility / Intent selects / Node-defaults only when intent absent-or-nondeterministic / Fallback recovers only within governance-compliant space), Governance Preservation Rule "MUST NOT, CANNOT and SHALL NOT" (L177-184) — the mandatory/preferred distinction is enforced structurally: `ResolutionConstraint.classification` is "derived, never asserted: a constraint cannot reclassify itself out of its kind" (L286-291). `assert_fallback_within_governance` (L359-381) refuses non-admissible fallback candidates and directs to EXECUTION_STOPPED. Default-activation conditions closed (L222-233, L435-450). No bypass path.
- **`candidate_set_contract.py` (207 L): FINDINGS** — F-02 (L167-180). Checked: three-state lifecycle (L70-75), frozen ordering discipline (§7.4), `realise_candidate_set` as the only UNREALISED→REALISED transition accepting only upstream-producer candidates (L184+), verbatim reference carriage (L149-159, ADR-0100 A5 — no identity minting). No synthetic candidate creation.
- **`selection_stage.py` (396 L): CLEAN** — Checked: authority-fixed policy contract enforcement (L222-229), UNREALISED/REALISED_EMPTY handling (L230-240: empty → no selection, no fabrication), admissible-set derivation, terminal-outcome recording. No governance override.
- **`resolution_stage.py` (501 L): CLEAN** — Checked: policy contract enforcement (L233-236), REALISED_EMPTY → `TERMINAL_OUTCOME_NO_VALID_CANDIDATE` with replayable reason (L253-263), governance-eliminated-everything → `TERMINAL_OUTCOME_EXECUTION_STOPPED` (L291-301), per-step fallback governance assertion (L337-356, delegating to `resolution_policy_contract.py` L359-381), candidate exhaustion → NO_VALID_CANDIDATE (L392-402). Terminal outcomes are valid first-class results; fallback demonstrably cannot override governance.
- **`admission_stage.py` (214 L): CLEAN** — Checked: consumes `resolution_policy_contract.TERMINAL_OUTCOME_CANDIDATE_SELECTED` (L41-43) and `resolution_stage` artefacts (L44-48); no admission synthesis path found.

### ADR-0105 — Evaluation surface
- **`evaluation_records.py` (179 L): CLEAN** — Checked: `FrozenEvaluationInput` (L103-120: sha256 payload hash, non-empty guards), audit-record deterministic serialisation (L84-100: `sort_keys=True`, fixed separators), auditable-flow closed set (L78-82: unknown flow refused loudly, NR-5). Replay-stable by construction.
- **`provenance_evaluation.py` (441 L): CLEAN** — Checked: §9 plugin-of-origin evaluation (L297-332): plugin-originated without PluginOrigin → loud error; non-plugin-originated carrying PluginOrigin → loud contradiction error; unknown provenance representable (NR-1). Consumes ADR-0101 `PluginOrigin` by reference (VR-6 edge 0105→0101). No provenance fabrication.
- **`trust_evaluation.py` (450 L): FINDINGS** — F-03 (L447-451), F-04 (L57-88). Checked: §11A participation-surface separation (L426-444: collapsing surfaces is a loud, testable violation), §18B frozen-input discipline, admission-time participation requires ≥1 finding (L413-417, NR-9). No trust fabrication.
- **`integrity_evaluation.py` (430 L): CLEAN** — Checked: §10.1 transport-posture assessment (L360-429): `verify_signatures=False` and key-absent paths both route through the ADR-0103 estate gate and raise `ObservationTransportIntegrityError` without an explicit governance record (probe-confirmed both paths); governed transport → `EXPLICITLY_GOVERNED` with hazard recorded. No ownership drift: no transport-path code touched.
- **`governance_consequence.py` (259 L): CLEAN** — Checked: consumes evaluation records + integrity/provenance/trust surfaces (0105-internal composition); no consequence fabrication, no governance override.

### ADR-0106 — Query/collection surface
- **`query_surface_contract.py` (454 L): FINDINGS** — F-06 (L245-260). Checked: §6.2 family ownership (L201-228: owner mismatch → `QuerySurfaceOwnershipError`; exposure is not ownership), §6A language gate (L263-290: C-class refused outright; evaluation order must match ratified order), describe() by-reference discipline (L230-242).
- **`collection_semantics.py` (820 L): CLEAN** — Checked: §7.3 collection-over-candidate-set (L301-360: UNREALISED refused — "expression cannot realise"; REALISED_EMPTY wraps as representable empty member, never fabricated), P-1 type-confusion guard (L688-703: a collection is never a Candidate Set; raw CandidateSet cannot be a membership entry), §19A hashlib-only ordering identity (L40, L444, L553), §19D record/replay (L744-820: freeze at consumption, verify-not-recompute), Empty Set Rule (L763-769; probe-confirmed note text and `frozen_input is None`). No synthetic candidates from empty results.

### Sanctioned Stratum-3 change — `hub.py`
- **Observation (not defect): typed-getter degradation asymmetry.** `get_provider` (L1783-1794), `get_memory_backend` (L1810-1819), `get_safety_pipeline` (L1835-1844) catch `RegistryEntrySynthesisForbiddenError` and degrade to the registry's own object; `get_persona` (L1848-1856) and `get_cluster` (L1858-1866) do not. Verified: every shipped category registry implements `get_entry` (`persona/registry.py` L118, `cluster/registry.py` L117, `providers/registry.py` L194, `memory/registry.py` L143, `safety/registry.py` L114, plus pipes/scena/workspace), so the raise at `hub.py` L410 is unreachable for shipped registries today and both behaviours are equivalent in practice. If a registry lacking `get_entry` were ever installed, persona/cluster paths fail loud (uncaught `RuntimeError`) — consistent with the ADR-0104 §11.5 loud-failure posture; the degradation paths construct no `RegistryEntry` (no fabricated identity, L1784-1787 comment). No bypass.
- **Observation (not defect):** the `raise` in `get_entry` (L388-416) is dead code against all shipped registries — it is the loud-failure enforcement for *non-migrated* registries, which is its purpose per the docstring (L378-386, L406-409). Retained deliberately.
- **Note:** `hub.py` imports **none** of the six ECOS-CORE ADR modules; its only linkage to ADR-0101/0104 is docstring text (`plugin_admission.FABRICATED_SOURCE_MARKERS` referenced at L385; the marker string exists in `plugin_admission.py` L79-85). Wiring impact recorded in VR-6 (hub edge NOT-WIRED at code level).

---

## Checks that produced NO findings (negative results, stated for honesty)

- Replay instability: grep sweep (§0) + probe confirmation that frozen digests are sha256/hex and replay verifies (§15 of VR-6 evidence). No `hash()`, `random`, `time.time()`, `datetime.now()`, `uuid` in any in-scope module.
- Unreachable branches: none found other than the intentional loud-failure `raise` at `hub.py` L410 (dead only against shipped registries, by design).
- Bypassed admission / governance: all fallback steps re-assert governance admissibility (`resolution_stage.py` L337-356); policy contract is identity-checked, not value-checked (`is not DEFAULT_RESOLUTION_POLICY_CONTRACT`), so no variant smuggling.
- Synthetic candidate creation: `realise_candidate_set` is the sole realisation transition and accepts only verbatim upstream candidates; empty results yield terminal outcomes or representable-empty members, never fabricated candidates.
- Undocumented coupling: all cross-module couplings found are documented in module docstrings and mapped in VR-6 (including the duck-typed 0101→0102 carrier convention, documented at `capability_contract.py` L99-102).

---

## Gate disposition

Six findings recorded: one Medium (F-02 — fabricated-marker guard under-delivers its stated guarantee, probe-demonstrated), five Low (F-01, F-03, F-04, F-05, F-06 — documentation/behaviour mismatches, API hygiene, and a lexical secondary guard, three of them probe-demonstrated). **No governance bypass, no admission bypass, no identity fabrication, no synthetic candidate creation, and no replay instability was demonstrated** in any of the 19 modules.

Under the hostile-validation posture, confirmed defects — including the Medium F-02, which touches the ADR-0101 §13.4 fabricated-identity-distinguishability guarantee — require disposition before the tranche claim can stand. The review therefore does not pass in its current state; all findings are remediable (docstring corrections, `__all__` additions, wording fix, detector widening or docstring narrowing, lexical-guard strengthening) with no architectural change required.

GATE: FAIL

---

## Remediation record (post-review, same session)

All remediable findings were remediated at root cause and re-validated. No architectural change was required for any finding.

| Finding | Disposition | Evidence (file + line, post-remediation) |
|---|---|---|
| F-02 (Medium) | **FIXED.** `is_fabricated_source` widened from exact-match to marker-substring detection; docstring updated to state the embedded-marker semantics. New unit coverage: `is_fabricated_source("runtime_hub_fallback:acme.tools@1.2.0") is True` and `assert_fabrication_distinguishable` embedded-marker raise (unit substrate L352, L367–L368); new `test_embedded_fabricated_marker_rejected` driving `validate_candidate_reference`/`make_candidates` refusals through `candidate_set_contract.py` L174 (unit resolution L378–L387). Production callers of the detector (`plugin_admission.py` L168, L355; `candidate_set_contract.py` L174) are all refusal paths — substring semantics only strengthens refusals. | `plugin_admission.py` L150–L159 (`return any(marker in source for marker in FABRICATED_SOURCE_MARKERS)`); suites re-run: 247 unit + 324 dark ECOS-CORE tests pass; full unit suite 9832 passed / 1 skipped |
| F-01 (Low) | **FIXED (documentation).** Docstring now distinguishes: bare `name` (no `@`) raises `PluginIdentityError`; `name@latest` raises `ShorthandResolutionError`. Behaviour unchanged. | `plugin_identity_contract.py` L126–L133 |
| F-03 (Low) | **FIXED.** Message corrected to assert the actual failure condition. | `trust_evaluation.py` L452: `"participation carrier carries no frozen inputs (§18B)"` |
| F-04 (Low) | **FIXED.** `assert_participation_surface` and `participation_inputs_signature` added to `trust_evaluation.__all__` (L88–L89); `satisfaction_from_possibilities` added to `capability_matching.__all__` (L57). | `trust_evaluation.py` L88–L89; `capability_matching.py` L57 |
| F-05 (Low) | **PARTIALLY ADDRESSED, remainder accepted.** `__all__` omission fixed (above). The unused `requirement` parameter (`del requirement`, L313) is retained as interface-conformance padding for the documented possibility→satisfaction mapping; the no-production-call-site status stands as a recorded observation for ECOS-E consumers. | `capability_matching.py` L306–L316; recorded, no deletion (deletion would break the documented interface) |
| F-06 (Low) | **NOT REMEDIATED — recorded recommendation.** Strengthening the verb guard from lexical to semantics-aware (inspecting `exposes`) changes guard behaviour and is an implementation-semantics decision that should not be made silently inside a validation pass. No ADR or authority direction mandates it; the primary expression/execution separation is enforced structurally (UNREALISED refusal, `collection_semantics.py` L301–L360). Referred to authority for disposition. | `query_surface_contract.py` L245–L260; probe evidence retained above |

Re-validation after remediation: ECOS-CORE unit suite 247 passed; dark suite 324 passed (`PYTHONPATH=.`); full repository unit suite 9832 passed / 1 skipped. Ruff check on all touched files: only pre-existing tolerated classes (UP035, RUF022, I001, UP037, UP045, ISC004, F401) at untouched lines.

With F-02 fixed (the only finding touching an ADR guarantee) and F-01/F-03/F-04 fixed, the remaining open item is F-06 — a recorded Low-severity lexical-guard weakness that is not a material architectural violation, no bypassed governance, no identity fabrication, no hidden synthetic candidate generation, and no replay-instability defect. Per the Addendum C gate definition for this deliverable, the review passes with F-06 carried as a recorded recommendation.

GATE: PASS