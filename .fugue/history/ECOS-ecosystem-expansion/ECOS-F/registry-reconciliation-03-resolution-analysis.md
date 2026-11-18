# ECOS-F Authority Reconciliation Act

## Registry Ownership, Reference Semantics And Resolution Doctrine

### Deliverable 3 — Current Registry Resolution Analysis

Status: Authority-Directed Reconciliation Review. Documents observed behaviour only, from code and doctrine. No behaviour is proposed or endorsed.

---

# Observed Resolution Surfaces

The implementation contains **five distinct resolution regimes**, not
one. Each is documented below with citations.

## R1 — Runtime hub lookup (exact key)

```text
chorais/execution/hub.py
  get_entry(category, name) L388-404: delegates to the category
  registry's own get_entry — the name is the registry key verbatim
  (e.g. "Analyst@1.0"; personas are registered under f"{name}@{version}"
  keys, persona/registry.py L257-260).
  No version expansion, no hierarchy, no wildcards at hub level.
  Immutable after construction (L314-318).
  Missing entry: fail-closed — RegistryEntrySynthesisForbiddenError;
  synthesis forbidden per ADR-0104 §11.5 (L406-415).
```

## R2 — Cognition resolver (expansion + ordering)

```text
chorais/cognition/registry/resolve.py — "the single resolver path (R5)"
  parse_reference L44-73: schemes path:, workspace:, plugin:, stdlib:;
  requires name@version (L68-71).
  Key-candidate expansion L76-111: namespace-casing variants
  (Namespace.Pascal@v / Namespace.snake@v / Pascal@v / snake@v) per
  version candidate; version candidates include full x.y.z and
  prefix x.y (_version_candidates L76-84).
  Resolution order L297-325:
    path:        → file/manifest lookup
    workspace:   → always ArtifactNotFoundError (loud, L310-317)
    plugin:      → always ArtifactNotFoundError (loud, L310-317)
    stdlib:      → stdlib scope only
    otherwise    → hub-first, then stdlib-scope fallback (L321-325);
                   final miss raises ArtifactNotFoundError (L154-156)
```

## R3 — Plugin identity shorthand resolution

```text
chorais/execution/plugin_identity_contract.py (ADR-0101 contract)
  Identity form: name@version (§6.2). Version is part of identity,
  not metadata (§6.3).
  Shorthand forms: "name" and "name@latest" (§6.6, is_shorthand_reference
  L172-176). Shorthands are "never identities" and resolve to a
  concrete identity BEFORE execution via injected lookup
  (resolve_shorthand L179-205).
  Failure posture: LOUD — ShorthandResolutionError, "shorthands never
  reach execution unresolved. No silent default is produced"
  (L79-84, L194-198).
  Composed address form (§7.1): namespace.plugin-name.registration-name@version
  (composed_registry_object_address L151-169).
  Post-resolution freeze: identity facts become frozen execution
  facts for replay (§8.1/§8.2, L208-293).
```

## R4 — Abyss object reference resolution

```text
chorais/natos/abyss.py + chorais/execution/versioning.py
  Grammar: abyss://<namespace>/<folder path...>/<type>/<name>@v<N>
  (parse_abyss_ref L418-470; arbitrary-depth folders; no wildcard
  support; version optional).
  Unversioned reference → registry.get_latest_version(...) — the
  registered maximum, DEFAULTING TO 1 for never-registered objects
  (VersionRegistry L536-545). This is a silent default.
  Version supplied → used as-is, no availability validation
  (versioning.py L188-195).
  Negotiation (VersionRegistry.negotiate_version L547-587):
    both specified    → min(producer, consumer) "for compatibility"
    producer only     → producer version
    consumer only     → consumer version
    neither           → latest (registered max or 1)
    Negotiated values are not validated against availability.
```

## R5 — Envelope and schema version resolution

```text
chorais/distributed/schema/envelope_versioning.py
  Grammar: name@vN (regex ^(.+)@v(\d+)$ L159). No @latest string form.
  resolve_version L165-204:
    requested + available     → returned
    requested + unavailable   → SILENT fallback to default (L196)
    no request                → default; if default unavailable →
                                max(available) (L203-204)
  Negotiation L248-269: min-based, with fall-back to highest
  available ≤ min; neither-specified case returns the default
  without an availability check.

chorais/distributed/schema/versioning.py (semver regime)
  get_latest_version: max registered semver, or None (L94-97).
  Compatibility = same major (L104).
  negotiate_versions L135-150: differing majors FAIL; same majors →
  MAX of the two ("newer is preferred") — opposite polarity to the
  min-based abyss/envelope regimes.
```

---

# The directive's example pattern

```text
archivist → archivist@latest → archivist@1.0.0
```

Observed status:

```text
Plugin identities:  YES — "archivist" and "archivist@latest" are
                    shorthand references; resolve_shorthand maps
                    them to archivist@<concrete-version> via an
                    injected lookup, loudly failing if unresolvable.
Abyss objects:      PARTIAL — the unversioned form resolves to the
                    registered latest (defaulting to 1); the string
                    "@latest" is not an accepted form anywhere in
                    the abyss or envelope grammars.
Envelopes/schemas:  NO @latest form; default-version and
                    max(available) fallbacks instead.
```

---

# Cross-Cutting Observations (observed, not judged)

```text
O-1  Five regimes, three different "latest" semantics:
     plugin (lookup-resolved shorthand), abyss (registered max,
     default 1), envelope (default → max available), schema
     (max or None), cognition resolver (version-candidate
     expansion).

O-2  Two different negotiation polarities coexist: min-based
     (abyss, envelope) and max-based (distributed schema semver).

O-3  Two different failure postures coexist: loud-fail
     (plugin shorthand — "no silent default") vs silent fallback
     (abyss unversioned → 1; envelope unavailable → default;
     execution-version lowering → v1 "for safety").

O-4  Hub-level lookup performs no expansion; ALL expansion lives
     in resolver-side code paths (cognition resolver, shorthand
     resolution, version registries).

O-5  Doctrine alignment: O-3's mixed postures are in tension with
     ADR-0144 AF-09's "degrade-or-suspend, never silent truncation"
     posture for traversal budgets, and with the plugin contract's
     loud-failure posture. Whether the abyss/envelope silent
     fallbacks are acceptable under ratified degradation doctrine
     is not determined by any current ADR.
```

---

# Recommendation

```text
Classification: Open Question

The mixed failure postures (O-3) and mixed negotiation polarities
(O-2) are implementation-facing consistency questions that no
current ADR, PSU or SU governs. They should be recorded as an open
question (implementation-consistency class) for resolution during
Part Two implementation planning — not as a defect, since each
regime is internally defensible.

No doctrine change recommended; the divergence is recorded as
evidence for the resolution-unification question ED-30 RIA-08
(where resolution responsibility belongs) will eventually consume.
```
