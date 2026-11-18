# ECOS-F Part 1

## Final Authority Review And Reconciliation Closure Act

### Deliverable 2 — RegistryHub Clarification Assessment

Status: Authority-Directed Review. Evaluates the proposed interpretation against evidence. Creates no doctrine, no registry model.

---

# Interpretation Under Evaluation

```text
RegistryHub
    owns canonical definitions and registry semantics

Registry Storage
    persists registry artefacts

Runtime RegistryHub
    projects, resolves and exposes registry records at runtime
```

and the further question — whether RegistryHub should be
interpreted as a:

```text
behavioural contract / surface contract /
resolution contract / registry access contract
```

rather than a storage implementation.

---

# Evidence: Storage Separation

```text
PSU-006.6 (L473-488): "Registry artefacts are persisted records.
Runtime registries are execution projections."
Pattern: Registry Record → Load → Runtime Projection → Execution.

Implementation:
  hub.py L2-9 — RuntimeRegistryHub is a "unified runtime registry
  facade" that "delegates to each category registry without owning
  any adapter logic itself".
  No persistence exists anywhere: zero hits for pickle/dill/marshal/
  save across the codebase (prior evidence sweep); snapshots are
  in-memory dicts (hub.py L288); the hub is immutable after
  construction (L314-318) and copies return self (L323-325).
```

Storage and hub semantics are correctly separated in both doctrine
and code. The hub never touches the record substrate.

---

# Evidence: Hydration Separation

```text
Build-time hydration (registry loading):
  RuntimeRegistryHubBuilder (discovery.py L851-2867) performs all
  registry assembly: with_workspace_overlays / with_workspace_assets,
  stdlib and workspace scena/pipe/chain manifests, plugin discovery
  via entry points. Precedence layers are recorded per source:
  stdlib_default, workspace_overlay, plugin_override, runtime_hub,
  distributed_overlay (discovery.py L3092-3098). Static
  registrations take precedence over auto-discovered ones (L25-26).
  Discovery errors are collected, not raised (L2060-2061,
  RegistryDiscoveryError L128-141).

Run-time hydration (instance materialisation):
  RuntimeHydrationLayer (runtime/hydration.py L925-982) resolves
  persona instances deterministically via canonical_entity_key
  (idempotent name@version, L129-139) then hub.get_persona(...);
  failures raise PersonaHydrationError loudly (L944-949).
  ExecutionEnvelopeHydrationLayer performs envelope hydration for
  new/replay modes (runtime_cli.py L378-399).
```

Hydration mechanisms live entirely OUTSIDE hub semantics — in the
builder (assembly) and hydration layers (materialisation). The hub
is a passive, immutable resolution target. This is precisely the
shape the proposed interpretation requires: different families could
hydrate differently while the hub contract (exact-key lookup,
fail-closed, no synthesis) is preserved.

---

# Evidence: Projection And Resolution

```text
Projection: the hub exposes category registries as execution
surfaces via a single narrow interface — get_entry(category, name)
(hub.py L388-404) with typed not-found errors per category
(L1855-1878, L2358-2373) and KeyError for unknown categories
(L2395-2401).

Resolution correctness posture:
  ADR-0104 §11.5 (hub.py L406-415): the hub never synthesises
  Registry Entries; the former runtime_hub_fallback synthesis path
  was removed in favour of loud failure
  (RegistryEntrySynthesisForbiddenError).
  Expansion lives in resolver-side paths, not the hub:
  cognition/registry/resolve.py L76-111 (key/version candidate
  expansion) and plugin_identity_contract.py resolve_shorthand
  (L179-205, loud failure, no silent default).
```

The hub is therefore already a **resolution/access contract**: exact
key in, entry or typed loud failure out, no fabrication, no storage,
no expansion semantics of its own.

---

# Evidence: Federation

```text
registry_federation_readiness_contract.py (X.6.8) expresses
federation entirely as metadata and policy, not storage:

  RegistrySourceMetadata (frozen dataclass): source_id,
  source_type (local/remote/tenant/federated/ephemeral),
  source_uri, trust level, precedence, provenance chain,
  security and version metadata.

  Default metadata: source_uri "chorais://registry/local" — a
  family-prefixed registry surface naming pattern already in use.

  Conflict policies: FAIL_CLOSED (default in the type),
  LOCAL_AUTHORITY_FIRST, TRUST_THEN_PRECEDENCE; precedence
  hierarchy (local → tenant → federated → remote → ephemeral);
  overlay semantics "deterministic_layered_overlay".

  Extension via Protocols: RegistryFederationGovernanceValidator
  and RegistryFederationTrustEvaluator are Protocol interfaces —
  behaviour contracts, swappable without touching storage.
```

Federation is thus already structured as a behavioural contract over
sources — directly supporting the contract interpretation and
ED-29's future family topology (families as independently owned
sources with metadata-declared trust and precedence).

---

# Language And Implementation Independence

```text
Evidence supporting multiple compliant implementations:
  E-1  The hub's obligation surface is narrow: delegate to
       category registries via get_entry, honour aliasing
       (hub.py L158-179), fail closed, never synthesise, remain
       immutable post-construction. All are behavioural
       properties, none language-bound.
  E-2  Extension is already interface-based: RegistryProvider
       entry points (chorus.registry_providers) supply arbitrary
       categories via create_registry() gated by X.9
       (discovery.py L683-843); federation validators/evaluators
       are Protocols. Nothing requires the Python runtime.
  E-3  ED-29's registered framing matches: RegistryHub evolving
       to a "Reusable Registry Entrypoint Implementation operating
       inside independently owned Registry Families… not
       necessarily exposed within federation topology"
       (ED-29 L198-208).

Does any existing doctrine contradict the interpretation?
  No. ADR-0115 D-4 grants RegistryHub definitional ownership — a
  role, not an implementation. ADR-0140 L315-328 reaffirms
  "RegistryHub owns canonical definitions" — again a semantics
  grant. PSU-006 describes the persistence category and the
  projection pattern without claiming implementation exclusivity.
  ADR-0104 §11.5 constrains behaviour (no synthesis) — behaviour,
  not storage. No ratified text names a storage mechanism,
  language, or runtime for RegistryHub.
```

---

# Assessment Against the Four Contract Readings

```text
Behavioural contract:   STRONGLY SUPPORTED — immutability,
                        fail-closed, no-synthesis, delegation,
                        precedence are behaviours; storage,
                        hydration and federation are already
                        external to the hub.
Surface contract:       SUPPORTED — single entrypoint over
                        category registries with a narrow typed
                        interface.
Resolution contract:    SUPPORTED — exact-key resolution with
                        expansion deliberately externalised to
                        resolver paths.
Registry access
contract:               SUPPORTED — typed not-found errors,
                        alias table, category dispatch.
Storage implementation: NOT SUPPORTED — no storage, no
                        persistence, no adapter logic, no
                        synthesis anywhere in the hub.
```

Per-family hydration variance (Lattice / Chorais / future families)
is already structurally provided for: family loading is builder-side
(workspace overlays, manifests, plugin categories) and instance
hydration is layer-side — both behind the same hub contract.

---

# Verdict

```text
The evidence supports RegistryHub as Shared Behaviour, not
Shared Storage. Multiple implementations in different languages
and runtimes can be RegistryHub-compliant by honouring the
behavioural surface (exact-key resolution, fail-closed,
no synthesis, precedence, canonical-definition consumption).
No existing doctrine contradicts this interpretation.

Classification of the interpretation: Clarify (record) — the
reading is evidence-complete but not yet recorded anywhere;
recording is recommended, not required for closure of any ADR.
```
