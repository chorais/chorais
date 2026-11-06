# ECOS-HELLO Gap Report

Programme: ECOS-HELLO
Date: 2026-11-05

Every location where the consumer flow required manual composition,
undocumented knowledge, internal structures, implicit contracts or
caller-mediated wiring — discovered by actually performing the flow, not
inferred.

Classification axes:

- Severity: **BLOCKING** (prevents completion) / **NON-BLOCKING**
- Routing: **ECOS-E Item** / **DX Item** / **Platform Item**

---

## GAP-01 — No manifest-from-YAML loader

- Location: `tests/ecos_hello/test_ecos_hello_consumer.py` L159–L175
  (`_load_manifest`); contract: `chorais/execution/plugin_manifest_contract.py`
  L73 (`PluginManifest`).
- Experience: the consumer must parse `plugin.yaml` and hand-construct the
  public `PluginManifest` dataclass, including converting `registrations`
  from list to tuple.
- Classification: **NON-BLOCKING · DX Item**
- Notes: the loader belongs in the public plugin surface; every future
  consumer will need it.

## GAP-02 — Capability vocabulary registration is undiscoverable

- Location: `chorais/execution/capability_contract.py` L227
  (`register_extensible_capability`) vs L242–L256 (`validate_capability_name`).
- Experience: declaring `hello-world` without prior registration raises
  `CapabilityVocabularyError` naming §7.2, but not the remedy. The consumer
  needed source knowledge to find the registration API.
- Classification: **NON-BLOCKING · DX Item**
- Notes: error message could point at `register_extensible_capability`.
  The mechanism itself is correct per ADR-0102 §7.2.

## GAP-03 — Scena↔plugin linkage is convention-level, not validated

- Location: `tests/ecos_hello/scena/hello_world.scena` metadata block;
  lowered artifacts preserve it
  (`chord/pipeline/scena_adapter.py` → `chord/pipeline/ir_adapter.py` path).
- Experience: `metadata: {plugin: ..., capability: ...}` values survive
  lowering with `provenance: "authored"`, but the chord pipeline never
  validates them against an admitted plugin registry. A scena referencing a
  nonexistent plugin lowers identically.
- Classification: **NON-BLOCKING · Platform Item / ECOS-E Item**
- Notes: cross-checking scena metadata against a plugin registry is natural
  work once a runtime binds tool invocations to admitted capabilities. Until
  then the linkage is a convention the consumer must honour.

## GAP-04 — Caller-mediated candidate production (bridges B2/B3)

- Location: `tests/ecos_hello/test_ecos_hello_consumer.py` L287–L329
  (`_candidate_production`).
- Experience: matching produces possibilities; resources must be paired with
  them (B2) and survivors mapped field-for-field into `Candidate` objects
  before `realise_candidate_set` (B3). The platform does not orchestrate
  these transitions.
- Classification: **NON-BLOCKING · ECOS-E Item**
- Notes: this is the known ECOS-CORE G-1 posture, validated in D6/D7
  (`tests/results/ECOS/ECOS-CORE/END-TO-END-CONTINUITY-REPORT.md` and
  `SEAM-VALIDATION-MATRIX.md`). Confirmed from the consumer side. The
  composition is fully achievable with public APIs; nothing is hidden.

## GAP-05 — Trust-evidence composition into admission concerns

- Location: `tests/ecos_hello/test_ecos_hello_consumer.py` L370–L401
  (`_select_resolve_admit`).
- Experience: admission's `trust` concern expects externally supplied trust
  evidence; the consumer composes declaration-as-evidence → `evaluate_trust`
  → frozen inputs → admission-time carrier. Public APIs throughout, but
  multi-step and undocumented.
- Classification: **NON-BLOCKING · ECOS-E Item**
- Notes: consistent with ADR-0105 posture (trust evidence is caller-supplied
  at admission time). A convenience composition helper is a DX nicety, not a
  platform requirement.

## GAP-06 — No CLI inspection surface for the plugin registry

- Location: plugin admission API `chorais/execution/plugin_admission.py`
  L323 (`admit_plugin`), sink L220 (`InMemoryPluginRegistrySink`).
- Experience: after admission, registry entries are inspectable only through
  the Python API; no `chord`/`chorais registry` command lists admitted
  plugins or their composed addresses.
- Classification: **NON-BLOCKING · DX Item**
- Notes: the commission's preferred `chorais registry` surface does not
  exist yet; do not add plugin install/deploy/package commands (future DX
  work) — a read-only `registry` inspection command would be the right first
  addition.

## GAP-07 — ANSI-wrapped `[diag]` banner before JSON output

- Location: `chord` CLI stdout under `--output-format json`; observed live:
  `\x1b[1m\x1b[36m[diag] inspect ir\x1b[0m` precedes the JSON payload.
  Consumer workaround: `tests/ecos_hello/test_ecos_hello_consumer.py`
  L127–L144 (ANSI strip + `[`-prefix filter).
- Experience: machine consumers cannot assume stdout is pure JSON; the
  banner is colour-wrapped, so a naive `startswith("[")` filter fails.
- Classification: **NON-BLOCKING · DX Item**
- Notes: when stdout is not a TTY, colour codes should be suppressed for
  `--output-format json`.

## GAP-08 — Undocumented artifact-shape transitions

- Location: IR `metadata.values.*` vs effective-IR `metadata.*` (live
  artifacts); stage-id slugification (`Greet` → `greet__0`, `Done` →
  `done__1`).
- Experience: consumers asserting against lowered artifacts must discover
  these shapes empirically.
- Classification: **NON-BLOCKING · DX Item**
- Notes: shapes are deterministic and internally consistent; they just need
  a reference document.

## Positive Finding (not a gap)

- The scena `registry {}` overlay's strict unknown-target rejection
  (`SCENA_OVERLAY_UNKNOWN_TARGET`) is exactly the failure behaviour the
  platform should exhibit: deterministic, typed, no fabrication. The
  metadata block is the correct surviving reference surface.

---

## Summary

| Gap | Severity | Routing |
|---|---|---|
| GAP-01 manifest loader | NON-BLOCKING | DX Item |
| GAP-02 vocabulary discoverability | NON-BLOCKING | DX Item |
| GAP-03 scena↔plugin linkage validation | NON-BLOCKING | Platform / ECOS-E |
| GAP-04 caller-mediated candidate production | NON-BLOCKING | ECOS-E Item |
| GAP-05 trust-evidence composition | NON-BLOCKING | ECOS-E Item |
| GAP-06 plugin-registry CLI inspection | NON-BLOCKING | DX Item |
| GAP-07 ANSI banner before JSON | NON-BLOCKING | DX Item |
| GAP-08 artifact-shape documentation | NON-BLOCKING | DX Item |

**No BLOCKING gaps.** The ECOS-HELLO flow completed using only the public
ECOS-CORE surface; every gap above is an improvement candidate, not a
boundary violation.

## Gate

**ECOS-HELLO-GAP-REPORT: PASS** — all gaps identified, classified and routed;
none blocking.