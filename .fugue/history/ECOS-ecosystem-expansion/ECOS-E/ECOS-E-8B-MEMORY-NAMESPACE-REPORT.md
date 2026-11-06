# ECOS-E-8B — Memory Namespace Report

**Work Unit:** ECOS-E:8B — Memory Scope & Segmentation
**Assessment Area:** B-5 Namespace Model
**Tranche:** ECOS-E
**Classification:** Assessment — evidence only
**Authority:** figurativelycthulhu (closure reserved)

---

## Candidate Structure Under Evaluation

The commission offered the candidate hierarchy:

```
Global → Shared → Scena → Execution
```

with the instruction to evaluate alternatives discovered during assessment.
The assessment found that the platform already contains **two namespace
families** that do not match the candidate hierarchy — one
configuration-borne, one scope-vocabulary-borne.

## Discovered Namespace Family 1 — Declaration-Configuration Namespaces

De-facto namespace boundaries observed on the validated substrates, all
consumed through the accepted FC-003B configuration pathway:

| Substrate | Namespace boundary | Boundary type |
|---|---|---|
| Redis | `prefix` (e.g. `chorais-e8b-exec-a`) | Hard key-prefix partition |
| Qdrant | `collection` (e.g. `chorais-e8b-col-a`) | Hard collection partition |
| SQLite | db file path; in-file KV `namespace` + `metadata.namespace` | Hard file partition + soft in-file KV |

Probe-evidenced (`TestPB3DeclarationNamespacePartitioning`):

- Two executions with **different** declaration configs are fully isolated
  (prefix A cannot see prefix B; collection A cannot see collection B;
  separate db files are disjoint).
- Two executions with **identical** declaration configs are fully shared.

Isolation therefore exists today **only at the level of deployment
configuration**. The namespace granularity is *per-declaration*, and the
namespaces are named by operators in configuration values — not declared,
not discovered, not observed as memory spaces.

**How are collisions prevented?** Only by configuration discipline. Within
one namespace, entry ids are the collision surface: deterministic ids from
different executions collide and overwrite (P-B2). No platform mechanism
prevents it.

**How are spaces named / discovered / observed?**

- *Named:* implicitly, by substrate configuration values.
- *Discovered:* at registry level (`hub.memory.list_backends`,
  `configuration_requirements`/`configuration_admission` on entries) — but
  there is no discovery of *spaces within* a backend.
- *Observed:* admission/provenance surfaces on registry entries (FC-003B);
  runtime observation via retrieval; **no** cross-execution or cross-space
  observation surface exists.

## Discovered Namespace Family 2 — Stage-Executor Scope Vocabulary

`chorais/runtime/memory_adapter.py` implements a fixed, declared scope
vocabulary:

```
short_term | long_term | persona | session
```

with scope-keyed storage and strict isolation (cross-scope reads raise
`KeyError` — probe-evidenced, `TestPB4StageExecutorScopeIsolation`), bound
via `capability_profile.memory_scopes` → `_bind_memory_scopes` (unknown
scope → binding error), enforced per-scope by the governance enforcer
(allowlist/denylist, operation permissions, retention flags, rate limits
from `governanceMetadata`).

**Critical structural finding:** this vocabulary is **purpose/retention-
scoped** (how long, for whom), not **hierarchy-scoped** (where it sits in a
Global→Shared→Scena→Execution tree). Execution identity is explicitly not
a scope (`supports_scope("execution-42")` → false, probe-evidenced).

## Evaluation Against the Candidate Hierarchy

| Candidate level | Exists today? | Where |
|---|---|---|
| Global | Partially — undistinguished | Shared declaration substrates (implicit); stage `long_term`/`persona` scopes (lifetime semantics) |
| Shared | Implicitly — undeclared | Same substrate + same declaration config (P-B5) |
| Scena | No | `scena_context` exists but never reaches memory identity (INV-8B-1) |
| Execution | No | `request_id` exists but never reaches memory identity; stage surface explicitly refuses execution scopes |

The candidate hierarchy is *expressible* on the accepted baseline — every
level maps to an existing or trivially-derivable mechanism (declaration
config for Global/Shared; entry metadata for Scena/Execution) — but **none
of the levels is currently declared, named, discovered, or observed as a
memory space**. The hierarchy would be a governance/model adoption, not an
architecture change.

## Recommendation (advisory)

1. **Do not conflate the two namespace families.** The configuration-
   partition family (prefix/collection/db-file) and the purpose-scope
   family (short_term/long_term/persona/session) are orthogonal: the first
   isolates *deployments/tenants*, the second isolates *lifetimes*. A
   unified namespace model should compose them, e.g. substrate-namespace ×
   scope — rather than replacing either.
2. **The candidate hierarchy remains assessable and maps cleanly onto
   accepted mechanisms**, but its adoption is a model decision for the
   Authority (with E:8C composition work as the natural consumer).
3. **Entry `metadata` is the lowest-risk carrier** for any Scena/Execution
   namespace level (INV-8B-1): it requires no backend signature change and
   is already carried by every validated provider.
4. **Collision prevention is currently an operator burden.** If the
   hierarchy is adopted, namespace-scoped ids become a platform
   expectation; until then, deterministic-id collisions across executions
   remain a documented risk (P-B2).

## Acceptance Matrix Coverage (Namespace)

| ID | Requirement | Status |
|---|---|---|
| NS-1 | Namespace model documented | ✅ Two families documented (config-borne + scope-vocabulary) |
| NS-2 | Collision model assessed | ✅ Config-level only; entry-id collisions real (P-B2) |
| NS-3 | Discovery model assessed | ✅ Registry-level only; no in-backend space discovery |
| NS-4 | Observation model assessed | ✅ Admission/provenance at registry; no space observation |
| NS-5 | Namespace recommendations produced | ✅ Four advisory recommendations above |

## Evidence

- Probe suite: `tests/unit/test_ecose8b_memory_scope_probes.py` — 12/12 pass
- Static evidence: `chorais/runtime/memory_adapter.py` (scope vocabulary,
  `_bind_memory_scopes`), `chorais/runtime/memory_governance.py` (per-scope
  enforcement), `chorais/memory/backends/*` (config namespaces)

**Contract state unchanged:** no implementation authority exercised; closure
and disposition remain authority acts awaiting the Authority.
