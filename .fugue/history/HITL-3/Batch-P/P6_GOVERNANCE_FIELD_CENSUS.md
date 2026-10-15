# P6 — Legacy Governance-Field Census — Batch P (HITL-3)

**Status:** EXECUTED (read-only census; records findings only — dispositions nothing)
**Work unit:** P6 — Legacy Governance-Field Census (SHOULD; absorbed into Batch P scope per A3.5/P-S3)
**Acting authority:** P-R10 (Work Session 5 authority, received 2026-10-13; "Authorise P6."; verbatim `session-log.md` §13.1; DECOR.md P-R10 row) under the P-R10 governing set — the Batch P charter, DECOR-X.9.1, existing authority grants, standing constraints, and residual discipline.
**Charter basis:** charter §6 census row (absorbed SHOULD scope; authority "none new" per A3.5); `CHARTER_EVALUATION.md` §6 census row, §7 row 9 (**ADOPT (SHOULD)** — "P6 — SHOULD priority; if not executed, an explicit reconciliation disposition is required (never silent)"), §8 row P6 (exit evidence: "Census record"), activation-sequence step 6; §23 (P-R10 commencement disposition), §24 (P6 execution disposition).
**Date:** 2026-10-13. **Raw scan capture:** `tests/results/HITL-3/Batch-P/p6-governance-field-census-scan.txt` (scans A–G: commands, outputs, classification).
**Mode:** read-only static census + evidence-corroboration checks. No code, test, fixture, configuration, docs, or xm8-manifest surface touched.

---

## 1. Lineage of the census question

The census resolves a recorded UNKNOWN carried through three tranches (never silently resolved; cited by path + locator only):

1. **Batch N — N2 work unit** (`conversation_history/HITL-3/Batch-N/work-units/N2-work-unit.md`):
   - §7 Unknowns L215: "Whether any production surface still emits legacy governance fields — not established; outside N2 scope." The UNKNOWN was narrowed for the N2 path (the ingress writer's projection is canonical-only and the delegated-seam derivation chain cannot carry legacy fields to the gate) but remained UNKNOWN repo-wide.
   - §9 R3: "Legacy-field compatibility — surfaces still emitting legacy governance fields would fail loudly under canonical-only enforcement" — OPEN (narrowed for the N2 path), citing the legacy ban at `governance_metadata_family.py` L16+; "repo-wide census remains outside N2 scope".
   - Batch-N capability assessment §10 item 21: repo-wide legacy governance-field census — state UNKNOWN.
2. **Batch N routing** (`conversation_history/HITL-3/Batch-N/SUCCESSOR_INPUTS.md` routing row 2): the census was routed to the successor tranche as an entry-precondition / governance-census task.
3. **Batch O deferral** (`conversation_history/HITL-3/Batch-O/state/active-tranche.md` L103–107, verbatim): "Legacy governance-field census: DEFERRED to charter evaluation." — precondition row 3 resolved by decision, explicitly "NOT counted as MET".
4. **Batch P adoption** (A3.5; Batch P DECOR.md routed row L79 — "Adopted (absorbed) — per A3.5"; charter §7 row 9): adopted as Batch P **SHOULD** scope → P6, scheduled after P5 (`CHARTER_EVALUATION.md` §8).

## 2. Authoritative definition (no invention)

The census uses the in-repo authoritative legacy-field family — `LEGACY_GOVERNANCE_FIELDS` frozenset, `chorais/governance_metadata_family.py` L16–26:

| # | Legacy field name | Repo-wide exact-token hits | Production emission sites |
|---|---|---|---|
| 1 | `governance_metadata` | 1325 | **none** (see §4) |
| 2 | `governanceMetadataShadow` | 2 | **none** — ban definition only (family module + build mirror) |
| 3 | `governance_profile` | 428 | **none** (see §4) |
| 4 | `governanceProfile` | 2 | **none** — ban definition only |
| 5 | `governance_tranche` | 4 | **none** — ban definition + archived pre-X.144 log snapshot (`archive/pre_x144/non_slow_durations.txt` L48743/48748 — historic pre-ban emission evidence, archived) |
| 6 | `governanceTranche` | 2 | **none** — ban definition only |
| 7 | `governanceEnvelope` | 4 | **none** — ban definition + the scena detection tuple (`chorais/scena/execution_envelope.py` L1699) |

Canonical family (same module, L11–14): `governanceId`, `governance_schema_version`, `namespace`, `policySet` (the `GovernanceMetadata` TypedDict; `CANONICAL_GOVERNANCE_SCHEMA_VERSION = "chorais-governance:1.0.0"`). The X.9 context family additionally carries `governance_profile_id` / `posture_ref` / `provider_allowlist` — `governance_profile_id` is canonical and distinct from the legacy `governance_profile`/`governanceProfile` names.

## 3. Method

1. **Exact-token repo-wide scan** of all seven legacy names (both word boundaries; false-positive control against compound identifiers such as `governance_metadata_family`, `governance_profile_id`, `governance_profile_resolver`, `project_governance_metadata`). A first-pass loose scan (right boundary only) was used to make sure no exact-token site was missed; its inflated counts (compound identifiers) are recorded in the raw capture.
2. **Quoted-literal subset scan** over production trees — string-literal occurrences are the candidate payload-key emissions (scan C).
3. **Per-site inspection** of every production quoted-literal site and every production file with exact-token hits — each site classified by payload class and flow (scans C/D; findings §4).
4. **Enforcement-point mapping** — all production `ensure_canonical_governance_metadata` / `find_legacy_governance_fields` call sites plus layer-level deprecation detectors (scan E).
5. **Behavioural corroboration** — the recorded Batch P evidence corpus (`tests/results/HITL-3/Batch-P/`, P1–P5) contains zero legacy/deprecated-governance refusal lines (scan F): the loud gates ran clean across every recorded governed execution.
6. **Directory-level classification** of non-production trees (scan G).

**Method limits (recorded):** static, name-based. Dynamic key construction is not fully excludable statically; the authoritative mitigation is the runtime ban itself — every canonical gate raises on any legacy key it receives, and the recorded-run corroboration shows the gates running clean across the Batch P evidence corpus.

## 4. Production findings — classification of every exact-token site

### 4.1 No production emission of the legacy family

**No production surface writes any of the seven legacy names onto a governance-metadata-family payload.** Every quoted-literal production site falls into exactly one of the classes below; none is a governance-metadata payload emission. Five of the seven names have zero production emission sites of any kind (§2 table).

### 4.2 Name-collision inventory (distinct schemas/semantics — not legacy emissions)

These production surfaces use a legacy-family NAME for a different, documented schema concept. They never enter the canonical governance gates as governance-metadata payloads; recorded so future scans do not misread them as emissions:

| Surface | Name used | Distinct schema/semantics |
|---|---|---|
| `cognition/delegation/contracts.py` L167–330 | `governance_metadata` | The **DelegationRequest transport field name** (required key of the request envelope schema; `_REQUEST_KEYS`); the field's VALUE is the governance metadata mapping, validated downstream by the canonical gates. The governance metadata themselves flow inside the field, canonical-only. |
| `chorais/runtime/sealing_v2.py` L342, L432 | `governance_metadata` | Top-level key of the **runtime-loop-v2 sealed/distributed envelope** (schema `runtime-loop-v2-governance-provenance:1.0.0`); content is governance decision records + chain/governance hashes — a provenance envelope, not a governance-metadata payload. |
| `chorais/natos/envelope_converters.py` L421–423 | `governance_metadata` | NATOS output-envelope default **fragment kind** (fragment classification name; content: policy_version/auditor/check_time). |
| `scripts/regenerate_core_hashes.py` L169 | `governance_metadata` | Stable **core-hash identity payload** field name (schema `"1.0"`; parallel to `security_metadata`/`provenance_metadata`); the VALUE is `metadata_extensions["governance_contract"]` (canonical, ephemeral-stripped). Maintenance script. |
| `chorais/runtime/orchestration_surface_compatibility.py` (quoted sites L1246–18304) | `governance_profile` | The **C.6 chorus governance-profile config** key (profile NAME string, e.g. "chorus-default"; `ChorusGovernanceCanonical` canonical governance profile; chorus/cluster/persona profile resolution and validation). A profile-config surface, not a governance-metadata payload. |
| `cognition/prompt_builder/persona.py` L110 | `governance_profile` | Prompt `system` block annotation carrying the governance **profile ID** (`context.governance.profile_id`) — prompt-rendering surface. |
| `cognition/prompt_builder/verification.txt` L475 | `governance_profile` | Recorded verification snapshot text (not code). |
| `chorais/execution/registry_precedence_overlay_contract.py` L33 | `governance_metadata` | `RegistryOverlayKind.GOVERNANCE_METADATA` enum value — registry overlay category name. |
| `chorais/execution/registry_contract_test_matrix.py` L372, L447; `registry_contract_matrix_runner.py` L72 | `governance_metadata` | Coverage-surface name / contract-suite label (X.6.5) in the registry contract matrix. |
| `chorais/execution/hub.py` L213, L295, L2858–2860; `chorais/cli/governance_utils.py` L56–97 | `governance_metadata` | Internal Hub **attribute** holding per-key governance contracts; values are canonical (`governance_contract.canonical_payload()`). |
| `chorais/registry/base_registry.py` L108 | `governance_metadata` | Alias-map KEY in `_METADATA_KEY_ALIASES` (see §4.4). |
| Python identifiers throughout (runtime_classes, context, identity_governance, governance_profile_resolver, determinism_contract, virtual_abyss, stage_executor, runtime_loop, provider_runtime, output_conformance, integration, boundary adapters, loader, effective_builder, ir/types, chord_adapter, engine/runtime, etc.) | `governance_metadata` / `governance_profile` | Variables/parameters/attributes/TypedDict fields carrying **canonical** structures (e.g. `RuntimeGovernanceMetadata`, `GovernanceProfile`, `persona_ir.governance_metadata` — the authored ValueIR decoration field, N2-known; `self.governance_metadata` dicts holding `canonical_payload()` values in loader/effective_builder). Identifiers are not payload keys. |
| `sutarti/registry/distributed.py` L33–216 | `governance_metadata` | Sutarti distributed-registry dataclass field (values from `governance.to_dict()`); Sutarti internals sit under the existence-level ceiling (Batch P non-goal) — recorded, not assessed. |

### 4.3 Detection / refusal / normalisation surfaces (the ban's own machinery)

- **Ban definition:** `chorais/governance_metadata_family.py` L16–58 (frozenset; `find_legacy_governance_fields`; `ensure_canonical_governance_metadata` — raises on any legacy key, then requires the four canonical fields).
- **Canonical-gate enforcement lattice (10 production sites):** `runtime/canonicalization.py` L156/L193/L347; `runtime/output_conformance.py` L208; `runtime/context.py` L986; `scena/execution_envelope.py` L1762/L1781; `execution/runtime_evaluator_invocation.py` L1485/L1517/L1528; `execution/discovery.py` L3244/L3252; `execution/hub.py` L1073 (X88C1 — "does not auto-convert aliases"); `chord/bootstrap/run_chord.py` L208/L713; `chord/ir/effective_builder.py` L1172; bridge `execution/governance_metadata_bridge.py` (canonical-only projection).
- **Layer-level deprecation/refusal detectors** (scena/stage metadata key — distinct layer, same posture): `runtime/context_builder.py` L183–187 (ChordIRError); `runtime/assembly_executor.py` L191–195 (AssemblyExecutionError; G3-C1); `execution/orchestrator/runtime.py` L805–813, L1276–1285 (deprecated-field diagnostics / governance denial); `chord/bootstrap/run_chord.py` L146–152, L601.
- **Detection supersets (detection only — no ban-definition change):** `scena/execution_envelope.py` L1699 and `runtime_evaluator_invocation.py` L1486 additionally detect `governanceProfileEnvelope`, a name NOT in the authoritative frozenset. The family module was not modified; recorded as an observation.

### 4.4 Inbound tolerance/normalisation observations (recorded, non-emission)

1. **Registration-time alias (`chorais/registry/base_registry.py` L104–113, L366–372):** `_normalize_metadata_extensions` aliases the legacy side-channel key `governance_metadata` → canonical `governance_contract` (canonical-absent-only; "A+E remediation: preserve canonical governance domain when legacy side-channel metadata is provided by older registration paths"). This coexists with the hub's invocation-time refusal (X88C1, "does not auto-convert aliases") — a two-layer posture: normalise at registration, refuse at runtime extension assembly. Recorded for the owning authority; both surfaces are non-emitting.
2. **Unreachable fallback (`chorais/execution/runtime_evaluator_invocation.py` L1496):** the `governance_profile_id` fallback chain reads `metadata.get("governance_profile")`, but the L1485 legacy scan (whose frozenset includes `governance_profile`) raises `GovernanceValidationError` first — the legacy-named fallback is **unreachable dead code**; the `profile_id` fallback remains live (not a banned name). Recorded for the owning authority; no change made (the census is read-only).

### 4.5 Behavioural corroboration

Every canonical entry point raises loudly on the legacy family (§4.3). The recorded Batch P evidence corpus — P1 unfencing regression, P2 provider-backed cluster runs, P3 CLI persistence/retrieval, P4 installed runs, P4.5/P5 corpus and regression captures (`tests/results/HITL-3/Batch-P/`) — contains **zero** legacy/deprecated-governance refusal lines (scan F). If any production path fed legacy governance fields to the gates, the recorded governed executions would have failed visibly. They did not.

## 5. Verdict (the UNKNOWN resolved)

**Census question** (N2 §7 L215): "Whether any production surface still emits legacy governance fields."

**Answer: NO.** Repo-wide, no production surface emits legacy governance-metadata-family fields onto any payload that reaches the canonical-only gates. Specifically:

1. Five of the seven legacy names (`governanceMetadataShadow`, `governanceProfile`, `governance_tranche`, `governanceTranche`, `governanceEnvelope`) have **zero production emission sites** anywhere in the repository — presence limited to the ban definition, one detection tuple, one archived pre-X.144 log snapshot, and the build mirror.
2. The remaining two names (`governance_metadata`, `governance_profile`) appear in production exclusively as (a) exact-name collisions with **distinct, documented schemas** that never enter the governance-metadata gates as governance-metadata payloads (§4.2 inventory), or (b) the ban's own detection/refusal/normalisation machinery (§4.3).
3. The canonical-only enforcement lattice is present and loud at ten production gate sites plus four layer-level detectors, with two recorded inbound-tolerance observations (§4.4) and one detection-superset observation — none an emission.
4. Behavioural corroboration: zero legacy refusals across every recorded Batch P governed execution (§4.5).

**Disposition of the lineage:** the Batch-N UNKNOWN (N2 §7 L215; capability assessment §10 item 21) is **resolved by census evidence**. N2 §9 R3's risk premise ("surfaces still emitting legacy governance fields would fail loudly under canonical-only enforcement") is confirmed on its enforcement half and answered on its emission half: no emitting surfaces remain. This census **dispositions nothing**: the formal disposition of N2 §9 R3 and of the census SHOULD row remains a Batch P reconciliation act (charter §7 row 9 — executed, so the census record is the exit evidence; no explicit reconciliation disposition for non-execution is required).

## 6. not_touched

- Code, tests, fixtures, configuration — no source file, test file, fixture, or configuration file touched (the census is read-only; the §4.4 observations and the `governanceProfileEnvelope` detection superset are recorded here, not "fixed" — no behavioural change is authorised by the census and none was made).
- `spec/chord.ebnf`, `chord/grammar/`, `chord/parser/` — untouched.
- `docs/` — untouched (no design documentation was needed for the census; the record lives in `conversation_history/HITL-3/Batch-P/` as a programme record).
- xm8 lockdown manifest — untouched (P-S3 posture; P-R5: the review/correction/re-freeze is the late-stage provenance activity — P7 — awaiting its own commencement authority).
- Batch-O and all other tranches' records — untouched (cited by path + locator only).
- No git commits.

## 7. Writes

`P6_GOVERNANCE_FIELD_CENSUS.md` (this record); `tests/results/HITL-3/Batch-P/p6-governance-field-census-scan.txt` (raw scan capture); `session-log.md` §13.2; `CHARTER_EVALUATION.md` §24; session-log status line.

## 8. Residuals

- xm8 residual — unchanged by P6 (OPEN / TRACKED / OWNED / VISIBLE; no P6 activity touched any manifest-frozen file; the P6 census record is independent of the manifest posture).
- Full-suite residuals R1–R3 — unchanged.
- Census observations handed to the owning authority (§4.4 items 1–2 and the §4.3 detection-superset note) are recorded findings, not open work units; their disposition (if any) is a reconciliation/tech-lead matter.
- Standing items 2 (CS5 activation decisions) and 4 (standing-rule re-adoption P-S4–P-S8) remain open — untouched by P6.