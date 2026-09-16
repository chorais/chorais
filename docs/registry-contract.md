# Chorais Registry & Standard Library Contract

**Status:** Authoritative  
**Scope:** Identity, namespaces, protection, precedence, resolution, Chord integration, and CLI reference grammar for personas and clusters.

---

## 1. Identity model

### 1.1 Canonical identity

All runtime artifacts (personas, clusters, providers, etc.) are identified by a **canonical identity**:

\[
\texttt{category:name@version}
\]

Where:

- **category** ∈ {`persona`, `cluster`, `provider`, `memory`, `pipe`, …}  
- **name** is a namespaced identifier (see below)  
- **version** is a semantic version string

Examples:

- `persona:analyst@1.0`  
- `persona:core/analyst@1.0.0`  
- `cluster:debate@1.0`  
- `provider:azure@1.0`

### 1.2 Namespaced names

The **name** component may be:

- **Short name:**  
  - `analyst`  
- **Namespaced name:**  
  - `core/analyst`  
  - `guard/operator_guard`

Namespaces are derived from the filesystem layout of the Standard Library and other sources (see §2).

### 1.3 Version rules

- Explicit versions:
  - `@1.0.0` → exact version  
  - `@1.0` → major/minor, patch inferred by registry rules  
- If version is omitted at parse time, it is normalised to `@1.0` by identity utilities.
- Version comparison and “latest” resolution are handled by the registry; callers must not re‑implement version logic.

---

## 2. Namespace model

### 2.1 Standard Library layout

The Standard Library is laid out as:

- Personas:  
  `standard_library/personas/<namespace>/<name>/<version>/<name>.chord`
- Clusters:  
  `standard_library/clusters/<namespace>/<name>/<version>/<name>.chord`

Examples:

- `standard_library/personas/core/analyst/1.0.0/analyst.chord`  
  → `persona:core/analyst@1.0.0`
- `standard_library/personas/guard/operator_guard/1.0.0/operator_guard.chord`  
  → `persona:guard/operator_guard@1.0.0`
- `standard_library/clusters/debate/debatecluster/1.0.0/debatecluster.chord`  
  → `cluster:debate/debatecluster@1.0.0`

The **namespace** is the path segment(s) between `personas/` or `clusters/` and the `<name>/<version>` pair.

### 2.2 Workspace and plugin namespaces

- **Workspace** artifacts live under a workspace root (e.g. `workspace/personas/...`) and are registered into a **workspace** layer.
- **Plugin** artifacts live under plugin roots and are registered into a **plugin** layer.
- These layers share the same identity model but have **lower precedence** than the Standard Library for protected identities (see §3).

---

## 3. Protection & precedence

### 3.1 Stdlib namespace impersonation

- No non‑stdlib source may register artifacts under the `stdlib` namespace or any reserved stdlib namespace.
- Attempts to do so must be rejected by the registry with a specific error (e.g. `NamespaceImpersonationError`).

### 3.2 Protected core artifacts

Some stdlib artifacts are marked as **protected core**:

- They cannot be overwritten by workspace or plugin artifacts.
- They cannot be replaced by a different version with the same base name.
- They cannot be shadowed by artifacts with the same canonical identity from non‑stdlib sources.

### 3.3 Version gazumping prevention

- For protected core artifacts, attempts to register a different version of the same base name (e.g. `analyst@1.1.0`) that would effectively “gazump” the stdlib version must be rejected.
- Version evolution for protected core artifacts is controlled by the stdlib only.

### 3.4 Layering & precedence

Resolution precedence (for unschemed references) is:

1. **Runtime registry hub** (already‑registered artifacts)  
2. **Workspace overlay**  
3. **Plugin layer**  
4. **Standard Library**  

Stdlib protection rules apply at registration and resolution time; workspace and plugin layers cannot override protected stdlib identities.

---

## 4. Reference grammar & resolution

This section defines the **canonical reference grammar** for user‑facing flags such as `--persona` and `--cluster`.

### 4.1 Reference forms

A **reference** is a string in one of the following forms:

1. **Short form:**  
   - `name@version`  
   - e.g. `analyst@1.0`
2. **Namespaced form:**  
   - `namespace/name@version`  
   - e.g. `core/analyst@1.0.0`
3. **Workspace form:**  
   - `workspace:name@version`  
   - e.g. `workspace:team_analyst@0.1`
4. **Plugin form:**  
   - `plugin:name@version`
5. **Stdlib explicit form:**  
   - `stdlib:namespace/name@version`  
   - e.g. `stdlib:core/analyst@1.0.0`
6. **Path form:**  
   - `path:relative/or/absolute/file.chord`  
   - e.g. `path:standard_library/personas/core/analyst/1.0.0/analyst.chord`

### 4.2 Resolution rules

Given a reference string:

1. **If it starts with `path:`**  
   - Treat the remainder as a filesystem path.  
   - If extension is `.chord`, compile via the Chord pipeline (see §5).  
   - If extension is `.json`, load via the appropriate manifest adapter.  
   - Register or materialise the resulting artifact into the runtime as needed.

2. **If it starts with `workspace:`**  
   - Resolve from the workspace registry layer only.  
   - Do not fall back to stdlib or plugins.

3. **If it starts with `plugin:`**  
   - Resolve from the plugin registry layer only.

4. **If it starts with `stdlib:`**  
   - Resolve from the Standard Library layer only.  
   - Enforce stdlib protection and identity matching.

5. **If it is unschemed (`name@version` or `namespace/name@version`):**  
   - Resolve using the precedence order:
     1. runtime hub  
     2. workspace  
     3. plugin  
     4. stdlib  
   - Enforce all protection rules during resolution.

6. **If multiple candidates exist:**  
   - The registry’s precedence and identity rules decide; callers must not implement their own tie‑breaking.

### 4.3 Error behaviour

- Invalid references (missing version, malformed syntax, unknown scheme) must produce clear, typed errors.
- Missing artifacts must produce a “not found” error that includes the attempted reference and resolution scope.
- Namespace impersonation and protected core violations must produce specific protection errors.

---

## 5. Chord integration

### 5.1 Chord compilation pipeline

Chord artifacts (`.chord`) must be compiled via the existing Chord pipeline:

1. `parse_chord_text`  
2. `IRBuilder.build_file_ir`  
3. `EffectiveIRBuilder.build_scena_effective_ir`  
4. `ScenaAST.from_effective_ir`  
5. `validate_scena`  
6. `expand_scena`  
7. `canonicalise`  
8. Projection into **Effective IR** suitable for runtime use.

### 5.2 Persona & cluster materialisation

From Effective IR:

- Personas are materialised into `PersonaDefinition` (or equivalent runtime persona model).
- Clusters are materialised into `ClusterDefinition` (or equivalent runtime cluster model).

The Cognition Engine must receive **fully realised Effective IR models** (persona/cluster definitions), not raw Chord, not raw JSON.

### 5.3 No re‑implementation

- No new Chord parsers, IR builders, or Effective IR pipelines may be implemented in cognition.  
- All compilation must go through the existing Chord bootstrap/pipeline APIs.

---

## 6. CLI contract (cognition)

This section binds the registry contract to the cognition CLI.

### 6.1 Persona flag

The cognition CLI **must** accept the reference grammar from §4 for `--persona`:

- `--persona analyst@1.0`  
- `--persona core/analyst@1.0.0`  
- `--persona workspace:team_analyst@0.1`  
- `--persona stdlib:core/analyst@1.0.0`  
- `--persona path:standard_library/personas/core/analyst/1.0.0/analyst.chord`

The CLI must **not** treat `--persona` as a raw JSON file path by default.

### 6.2 Cluster flag

Similarly for `--cluster`:

- `--cluster debate@1.0`  
- `--cluster debate/debatecluster@1.0.0`  
- `--cluster workspace:my_cluster@0.1`  
- `--cluster path:standard_library/clusters/debate/debatecluster/1.0.0/debatecluster.chord`

### 6.3 Resolution path

For both persona and cluster flags, the CLI must:

1. Parse the reference according to §4.  
2. Delegate resolution to the **runtime registry / hub** and/or stdlib loader.  
3. For `.chord` artifacts, invoke the Chord compilation pipeline (§5).  
4. Materialise `PersonaDefinition` / `ClusterDefinition`.  
5. Pass these models into the Cognition Engine runtime.

The CLI must **not**:

- call `json.loads()` on persona/cluster arguments  
- bypass the registry  
- bypass the stdlib loader  
- bypass the Chord compiler

---

## 7. Forbidden behaviours

Any new code in cognition or related layers **must not**:

1. Re‑implement identity parsing, canonicalisation, or version logic.  
2. Re‑implement namespace impersonation or protection logic.  
3. Re‑implement precedence or layering rules.  
4. Load personas/clusters by directly JSON‑parsing user‑supplied paths.  
5. Parse `.chord` files directly without going through the Chord compiler.  
6. Introduce a parallel registry, resolver, or stdlib loader.  
7. Allow workspace or plugins to override protected stdlib artifacts.  

All such behaviours must be considered **contract violations**.

---

## 8. Testing & verification expectations

Any tranche that touches registry, stdlib, or CLI resolution must:

- Add **golden tests** for canonical references (e.g. `analyst@1.0`, `core/analyst@1.0.0`, `workspace:foo@0.1`, `path:...`)  
- Add **dark tests** for:
  - invalid references  
  - namespace impersonation attempts  
  - protected core override attempts  
- Add **fastlane tests** for minimal persona/cluster resolution via local provider.  
- Assert that stdlib protection and precedence rules are preserved.

---

This contract is the **governance anchor** for all future work involving:

- registry integration  
- stdlib loading  
- Chord compilation  
- persona/cluster resolution  
- cognition CLI behaviour.