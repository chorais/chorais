# ECOS-E:9 — Continuity Capability Assessment

Work Unit: ECOS-E:9
Status: Executed — awaiting authority disposition

Origin: ADR-0113 Principle 9 · E9-6 · INV-9-4 · NEG-4

## Model

`continuity_class` is a **Class C declarative capability**: a provider-declared
fact, not a behaviour. It maps the provider onto the ADR-0113 continuity
lattice:

```
execution-only  <  restart-survivable  <  deployment-survivable  <  permanent
```

Two rules govern the declaration:

1. **`replay_survivable` is never provider-declared.** Per ADR-0113,
   replay-survivability is an orthogonal identity-carriage property =
   carriage (Boundary, ADR-0111) + deterministic selection (Boundary) +
   persistence (Provider `continuity_class`). It is **derived and computed by
   the Boundary**. This was already rejected as a provider capability in the
   Taxonomy Report (Class D); restated here because it is the single most
   tempting capability for a provider to wrongly advertise.
2. **A continuity claim may carry `durability_conditions`.** Where survival
   depends on deployment environment, the claim is only honest with its
   conditions attached. An unconditioned claim is treated as unconditional
   and evaluated accordingly.

## Current state — honest continuity declarations

| Provider | Today's declaration | Honest `continuity_class` | Required `durability_conditions` |
|---|---|---|---|
| SQLite | `storage: sqlite` | `restart-survivable` | file-backed persistence; deployment survival requires persistent volume |
| Redis | `persistence: "configurable"` | `deployment-survivable` (conditional) | server-side RDB/AOF configuration; "configurable" is honest precisely because the condition exists — it must be stated, not implied |
| Qdrant | `persistence: "durable"` | `deployment-survivable` (claimed) | **"durable" is self-declared and unverified** (INV-9-7); conditions required: server deployment, storage backend, snapshot policy |
| InMemory | no storage key | `execution-only` | none — process-local by construction |
| Faiss | `"index": "faiss-compatible"` | `execution-only` | none — pure in-process dicts, ephemeral (INV-9-6); the current declaration actively misadvertises |

Two findings shape the required declarations:

- **Redis's `"configurable"` is the model citizen** — it honestly signals
  that survival is conditional. The capability model converts that signal
  into a structured `durability_conditions` fact.
- **Qdrant's `"durable"` and Faiss's `"faiss-compatible"` are the cautionary
  cases** — declarations that outrun evidence. The declaration model
  (Declaration Report) routes misadvertisement to X7A admission diagnostics;
  continuity claims are the highest-value target of that check.

## Negotiation behaviour (NEG-4)

Continuity facts negotiate like any Class C fact (Negotiation Report §"Continuity
negotiation"):

- A consumer **requiring** `restart-survivable` rejects resolution against a
  candidate declaring `execution-only` — loud, typed, diagnostic-coded.
- A consumer **preferring** `deployment-survivable` resolves against a
  `restart-survivable` candidate with a recorded shortfall.
- Conditions are part of the match: a claim with `durability_conditions` is
  only creditable when the deployment context satisfies those conditions;
  otherwise the effective class degrades to the next-lower surviving state
  (e.g. Redis without RDB/AOF configured degrades toward `execution-only`
  across process boundaries) and the shortfall is recorded.
- Replay-survivability is never negotiated here. The Boundary computes it
  post-carriage-population (E:8E roadmap Phase 1 identity carriage).

## Continuity vs the negotiation matrix

Continuity verdicts feed the Capability Negotiation Matrix rows
(Restart Survivable, Deployment Survivable, Persistence). The matrix is the
evidence-backed instantiation of these declarations; this report is the
declaratory model that makes those rows negotiable rather than merely
descriptive.

## Constraint compliance

- **C-1:** continuity classes describe durability facts; they do not define
  lifecycle meaning (retention, expiry, deletion semantics remain
  Boundary-owned per PF-MEM-003).
- **C-2:** continuity is an execution-blind, provider-side fact about the
  provider itself.
- **C-3:** declaration is additive over `capabilities()`; no protocol change.
- **C-4:** `execution-only` is a legitimate, expressible class — InMemory and
  Faiss are valid providers within their class.
