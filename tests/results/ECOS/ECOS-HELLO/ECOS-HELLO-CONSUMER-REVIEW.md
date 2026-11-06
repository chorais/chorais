# ECOS-HELLO Consumer Review

Programme: ECOS-HELLO
Reviewer posture: a competent developer with **no knowledge of ECOS-CORE
implementation** — the answers below are what the public surface actually
required, as experienced while building the fixture.

---

## 1. How would a developer create a plugin?

1. Create a plugin directory with a declarative `plugin.yaml` manifest:
   identity (`name`, `version`, `namespace`), capability declarations under
   `declarations.capabilities`, and registry-object `registrations`.
2. Write the behaviour module (`hello_world.py`) exposing callable actions
   (a `greet(name)` action in this fixture).

Experience: **mostly straightforward**. The manifest fields map cleanly to
the public `PluginManifest` contract. Two friction points:

- Vocabulary first (see §3): a custom capability name must be registered
  into the extensible vocabulary *before* anything consumes the manifest.
- No manifest-from-YAML loader exists yet — the consumer hand-builds the
  `PluginManifest` dataclass from parsed YAML
  (`tests/ecos_hello/test_ecos_hello_consumer.py` L159–L175).

## 2. How would a developer create a scena?

1. Author a `.scena` file in the chord grammar: profile, assembly, chorus,
   scena block with stages.
2. Reference the capability through a `tool <capability>(...)` invocation and
   carry the plugin/capability linkage in the `metadata` block.
3. Lower with `chord inspect ir` / `chord inspect effective-ir`; run the
   pipeline with `chord test`.

Experience: **straightforward once the grammar is known**, but the scena↔
plugin linkage is *convention-level*: putting
`plugin: demo.hello_world@1.0.0` into scena metadata is not validated by the
pipeline against an admitted plugin registry. Nothing breaks if the metadata
names a plugin that does not exist. This is recorded as a gap.

One trap worth documenting for future consumers: the `registry {}` scena
overlay rejects unknown targets (`SCENA_OVERLAY_UNKNOWN_TARGET`), so plugin
references cannot travel there — the metadata block is the surviving
reference surface.

## 3. How would a developer reference a capability?

1. Declare the capability in the manifest under
   `declarations.capabilities` with its traits (e.g. `greeting`).
2. If the name is not in the core vocabulary, register it first via the
   public `register_extensible_capability("hello-world")`
   (`chorais/execution/capability_contract.py` L227). This is the designed
   ADR-0102 §7.2 extension mechanism, but nothing tells the consumer about it
   until `CapabilityVocabularyError` fires.
3. Match against it with `CapabilityRequirement(capability=..., required_traits=...)`.

## 4. How many manual composition steps exist?

Five, all using public APIs (also in the gap report):

| # | Step | Where |
|---|---|---|
| 1 | Register non-core capability name into extensible vocabulary | consumer setup, `test_ecos_hello_consumer.py` L113 |
| 2 | Parse `plugin.yaml` → build `PluginManifest` dataclass | `_load_manifest`, L159–L175 |
| 3 | Bridge matched possibilities + observed resources → `ResourceFilter` input shape | `_candidate_production`, L287–L311 |
| 4 | Map surviving possibilities → `Candidate` objects → `realise_candidate_set` | `_candidate_production`, L313–L329 |
| 5 | Compose trust evidence (declaration → trust → frozen inputs) into the admission concern set | `_select_resolve_admit`, L370–L401 |

Steps 3–5 are caller-mediated compositions consistent with ECOS-CORE's known
G-1 posture (D7/D6 evidence): the platform stages are public and correct, but
the platform does not yet orchestrate them itself.

## 5. What was confusing?

- **Vocabulary error message quality is good** —
  `CapabilityVocabularyError` names the rule (§7.2) — but the *remedy*
  (registration API) is undiscoverable from the error alone.
- **Artifact shapes change between stages**: IR nests scena metadata under
  `metadata.values.*`; effective-IR flattens it to `metadata.*`. A consumer
  inspecting both needs to know this; nothing documents it.
- **Stage-id slugification** (`Greet` → `greet__0`) is deterministic but
  undocumented; consumers writing assertions against lowered artifacts must
  discover it empirically.
- **ANSI-wrapped `[diag]` banner** precedes `chord`'s JSON output even under
  `--output-format json`; machine consumers must strip colour codes. This is
  a small but real DX defect.

## 6. What required knowledge of internals?

- Knowing which `chorais.execution.*` modules are the public stage surfaces
  (admission, capability, matching, resource, candidate-set, selection,
  resolution, trust, admission-stage) — discoverable, but only by reading
  source.
- Knowing the exact input shapes expected by `ResourceFilter` and
  `CapabilityMatchingEngine` (field names like `registry_object_identity`,
  `candidate_identity`).
- Knowing `CAPABILITY_METADATA_KEY = "capabilities"` is the hydration key on
  registry-object metadata.

None of this required reading implementation *logic* — only contracts and
signatures — which is consistent with the consumer boundary. But better
reference documentation would remove the need entirely.

## 7. Overall Verdict

A consumer can complete the full flow — plugin → admission → discovery →
candidates → selection → resolution → admission → scena → lowering → replay —
using only public APIs and CLI surfaces, in a single afternoon, without
patching anything. The composition steps are the main cost; none of them
required bypassing a boundary.

**Consumer experience: acceptable, with the recorded composition gaps routed
per the gap report.**