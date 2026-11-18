# ECOS-F Authority Reconciliation Act

## Registry Ownership, Reference Semantics And Resolution Doctrine

### Deliverable 4 — URI Expansion / Version Expansion Analysis

Status: Authority-Directed Reconciliation Review. Feasibility observation only — no URI scheme is proposed as doctrine, no standard selected.

---

# Question

Can existing registry structures support forms similar to:

```text
engram://a/x/uuid
perspective://finance
personas://archivist
personas://core/archivist@1.0.0
```

without proposing them as doctrine?

---

# What Already Exists

## Hierarchical scheme grammar (abyss://)

```text
abyss://<namespace>/<folder path...>/<type>/<name>@v<N>
  parse_abyss_ref (natos/abyss.py L418-470); build_abyss_ref L473-499
  Namespace: exec, user, system, or custom (L58)
  Folder path: arbitrary depth (L59) — this is the existing
    hierarchical-ownership mechanism, directly analogous to the
    "a/x/" nesting in lattice://a/x/perspective/finance
  Version suffix @vN; no wildcard support anywhere in the grammar
```

The abyss grammar already demonstrates: scheme + ownership namespace
+ hierarchical path + type + name + version, as a working parser with
inverse builder.

## Identity and composed addressing (plugin contract)

```text
Identity:            name@version (§6.2)
Fully qualified:     identity with namespace prefix (§6.2)
Composed address:    namespace.plugin-name.registration-name@version
                     (§7.1, composed_registry_object_address L151-169)
Shorthand:           name / name@latest — resolve-before-execution (§6.6)
```

This demonstrates: scheme-less identity references, namespace-prefixed
qualified forms, multi-component composed addresses, and shorthand
expansion — all enforced in code with loud failure.

## Resolver schemes

```text
path: / workspace: / plugin: / stdlib: prefixes
(cognition/registry/resolve.py L44-73) — colon-scheme grammar
dispatching to different resolution sources, i.e. the codebase
already routes by reference class/scheme.
```

## Federation source URIs (metadata only)

```text
chorais://registry/local — synthetic federation source URI in
registry federation readiness metadata
(execution/registry_federation_readiness_contract.py L178-187)
stdlib://manifest — scena ingestion source_uri (discovery.py L1084)
```

These are metadata values, not runtime resolvers — but they evidence
the naming pattern for family-scoped registry surfaces (and notably
use `chorais://`, the family-prefixed form ED-29 contemplates).

## Registry extensibility

```text
RegistryProvider plugin-injected categories: arbitrary new categories
enter the hub via chorus.registry_providers entry points, gated by X.9
(discovery.py L683-843, L731). Hub categories() includes
plugin-injected ones (hub.py L2439-2442).
```

This is the existing expansion point through which new registry
families/categories could be introduced without hub modification.

---

# Mapping Assessment

| Candidate form | Existing analogue | Gap |
|---|---|---|
| `engram://a/x/uuid` | abyss:// ns/folder/type/name@vN (hierarchical) | No Engram registry exists; no uuid-keyed object identity class ratified for Engrams in implementation |
| `perspective://finance` | Registry artefacts are persisted records (PSU-006.6); perspectives are RegistryHub-stewarded (ADR-0115 D-3) | No perspective registry surface in implementation; no scheme |
| `personas://archivist` | PersonaRegistry keys `Name@Version` (registry.py L257-260); resolver shorthand `name` (resolve.py) | Family-prefixed form exists only as federation metadata; shorthand→identity expansion exists but is not scheme-addressed |
| `personas://core/archivist@1.0.0` | Composed form namespace.plugin.registration@version (§7.1); abyss hierarchical folders | Ownership-prefixed persona addressing is constructible from existing parts; nothing implements it |

```text
Verdict: every candidate form decomposes into mechanisms that
ALREADY EXIST (scheme routing, ownership-prefixed hierarchy,
type taxonomy, name@version identity, shorthand expansion,
plugin-injected registry categories). No form requires a new
kind of mechanism — only composition of existing ones.
```

---

# Metadata Availability

```text
Already available:
  namespace / ownership prefix   (abyss namespace; plugin namespace)
  hierarchical path              (abyss folder_path, arbitrary depth)
  type taxonomy                  (abyss type segment; hub categories)
  object name                    (all registries)
  version                        (@vN / @version forms)
  admission/freeze facts         (FrozenPluginIdentityFacts §8.1)
  registry category              (hub _registries; plugin-injected)

Missing:
  uuid-form object identity for Engrams/Understanding in implementation
  wildcard / discovery-expression grammar (none anywhere)
  cross-family reference semantics (ED-30 RIA-07)
  identity issuance for fabric/node ids (explicitly deferred:
  ADR-0142 L686-690 routes issuance mechanics to F10-OQ1/F10-FC8
  RegistryHub-ownership territory)
```

---

# Existing Expansion Points

```text
E-1  RegistryProvider categories — new registry families enter the
     hub without hub changes (discovery.py L683-843).
E-2  parse_abyss_ref grammar — hierarchical paths already accepted;
     deeper namespaces require no structural change.
E-3  composed_registry_object_address — multi-component addressing
     already rendered and validated (L151-169).
E-4  Resolver scheme dispatch — new prefixes are an additive
     parser change (resolve.py L44-73).
E-5  Federation source-URI metadata — family-prefixed naming
     already present in metadata (registry_federation_readiness_contract.py).
```

---

# Constraints Honoured

```text
No URI scheme is proposed or endorsed.
No standard is selected.
The observation is that existing structures are composition-ready;
whether scheme-style addressing should exist at all remains
ED-30 non-scope territory ("does not define: URI Formats, URI
Schemes, Address Specifications" — ED-30 L517-531), and federation
topology remains ED-29 territory.
```

---

# Recommendation

```text
Classification: Open Question (feeds ED-30 / ED-29 inputs)

Record as evidence: hierarchical, ownership-prefixed, versioned,
scheme-routed addressing is composition-ready from existing
mechanisms; the missing pieces are (a) identity issuance doctrine
(deferred F10-OQ1/F10-FC8), (b) discovery-expression grammar
(ED-30 RIA-07), and (c) cross-family semantics (ED-29 FFM-06/.07,
ED-30 RIA-06/.07). These concerns are already registered and
correctly scoped; no new concern is required.
```
