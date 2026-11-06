# ECOS-E:5 — Memory Provider Object Model v1

## 1. Identification

| Field | Value |
|---|---|
| Programme | ECOS (ECOS-ecosystem-expansion) |
| Tranche | ECOS-E — Provider Expansion: Cognition & Memory |
| Stream | B — Memory Provider Discovery & Delivery |
| Work Unit | ECOS-E:5 — Memory Provider Object Model Discovery |
| Deliverable | Memory Provider Object Model v1 (REQUIRED) |
| Consumer | ECOS-E:7 (Memory architecture consumption assessment) |
| Status | COMPLETE — PENDING RECONCILIATION |
| DECOR Anchor | DECOR-ECOS.6 |
| Date | 2026-11-05 |
| Authority | figurativelycthulhu (Programme Authority / Tech Lead) |
| Implementation Authority | NONE (per commission) |
| Architecture Authority | NONE (per commission) |

---

## 2. Consumed Inputs

### 2.1 ECOS-E:4 Outputs (all consumed; no finding silently discarded)

- `ECOS-E-4-MEMORY-PROVIDER-CLASSIFICATION-REPORT.md` — taxonomy (§6),
  six matrices (§5), deficiencies M-D1…M-D5 (§7.2), risk findings (§8),
  OQ-M-1…9 (§9), escalations AE-6/AE-7 (§10), CED-13…17 (§11).
- `ECOS-E-4-EVIDENCE-A.md` — platform memory surface (protocol + three
  backends); Redis; SQLite; cross-source observations.
- `ECOS-E-4-EVIDENCE-B.md` — PostgreSQL+pgvector; S3; Qdrant; mem0;
  identity ladder (§10); embedding postures (§11).
- `contract-evolution-delta-ledger.md` — CED-13…17 (all OPEN or ROUTED
  at commission time; dispositions updated in §13 of this document).

### 2.2 ECOS-I Concern Records

- `ECOS-I-CR-002-embedding-boundary.md` — mandatory input. Reviewed;
  memory-side representation recorded (§4.6, §11). **Ownership not
  resolved; disposition unchanged (ROUTED / Remain Open).**

### 2.3 Accepted Baseline (read-only consumption)

ADR-0093 (EBA-P), ADR-0101 (declaration manifests, §5.3 declaration-
content reservation, §7 identity), ADR-0102 (capabilities/traits),
ADR-0103 (observations, §5.4 declared-vs-observed, §7.3 unknown, §9
availability states). No ADR modification made or authorised.

### 2.4 AI Provider Object Model v1 (pattern source)

Consumed as the promoted official ECOS-E declaration baseline: its
constructs — registry-object identity, provider-owned declarations, the
three ownership scopes (environment / provider / model), condition
scopes (model / configuration / deployment), capability tokens, extensible
traits with attributes, and the §7.3 honesty states — are reused here
where memory evidence demands the same constructs. New slots are created
only where memory evidence demands them (§5 justifies every slot).

---

## 3. Method

The ECOS-E:2 method, applied to the ECOS-E:4 evidence base:

1. **For every observed memory-provider behaviour**, determine: what must
   be represented; where it is represented; which existing baseline
   construct owns it; what must remain routed.
2. **Prefer existing constructs** — AI Object Model v1 slots, ADR-0102
   capability/trait concepts, ADR-0103 observation/declaration
   distinction, the shared-understanding vocabularies.
3. **Create a slot only when evidence demands a home no existing
   construct provides** — each such creation is justified in §5 and
   mapped to its evidence in §7 (R1: no slot without observed demand).
4. **Unknown is a first-class honesty state** (ADR-0103 §7.3), used
   liberally in §8; nothing is silently omitted.
5. **Representation, not design** — no engine, runtime, or architecture
   content; no vocabulary standardisation (that belongs to validation);
   CR-002 untouched.

---

## 4. The Object Model

### 4.0 Overview

The smallest truthful memory model has **seven declaration slots** around
one registry identity, consuming ADR-0103 observations for the
deployment/runtime:

```text
MEMORY PROVIDER (Registry Object; ADR-0101 identity)
├── 1. Identity & Origin .................. governance metadata
├── 2. Storage Targets [0..n] ............. store-level declarations
│      (kind, address, persistence-configuration conditions)
├── 3. Spaces [0..n] ...................... space-level declarations
│      (namespace/collection/partition/bucket/user-scope; visibility;
│       tenancy posture; lifecycle policy home)
├── 4. Capabilities [0..n] ................ operations + retrieval mechanisms
│      + semantics attributes (overwrite, TTL interaction, ordering)
│      + reachability CONDITIONS [0..n]  (model|configuration|deployment)
│      + fidelity CONDITIONS [0..n]      (result-composition conditions)
├── 5. Traits [0..n] ...................... persistence trait (class, loss
│      bounds, recovery model) + topology/visibility/volatility traits
├── 6. Embedding Participation ............ posture A/B/C declaration
│      (representation recorded; ownership RESERVED — CR-002)
└── 7. Composition [0..n] ................. component provider references

ENVIRONMENT OBSERVATIONS .................. ADR-0103 observations
                                           (deployment/runtime-owned;
                                            referenced, never owned by
                                            the provider)
```

Two of these slots — Storage Targets and Spaces — are the memory
landscape's *declared ladder levels* (AE-6); one — Embedding
Participation — exists specifically to record CR-002 evidence without
resolving it; one — Composition — exists because mem0 demonstrates
memory providers composed of memory providers. Every slot is
evidence-demanded (§5, §7).

---

### 4.1 Memory Identity & the Ladder (DQ-MO-1; AE-6, M-D2)

**What identifies each level of the observed four-level ladder:**

| Ladder level | Observed names | Representation in the model | Basis |
|---|---|---|---|
| **L1 Provider** | the memory system itself | Registry Object identity = Plugin Identity + Registration Identity (ADR-0101 §7), e.g. `stdlib.memory.sqlite@1.0.0`. Version part of identity. | ADR-0101; identical to AI OM §4.1 |
| **L2 Store** | bucket, instance, deployment path (`/tmp/qdrant`, `~/.mem0/history.db`) | **Storage Target** — a provider-owned declaration (§4.2). *Not independently identified*; addressed provider-relative ("target `vectors` of provider X@v"). | mem0 composes **two** stores under one provider — repeatable store-level declaration demanded |
| **L3 Space** | namespace, collection, partition, key-prefix, user scope | **Space** — a provider-owned declaration (§4.3). *Not independently identified*; addressed target-relative. | namespaces (platform), collections (Qdrant), partitions (pgvector), user scopes (mem0) all declared |
| **L4 Content** | entry id, key, point, row | Provider-owned content identity (e.g. `MemoryEntry.id` in-repo; S3 key + version; Qdrant point). **Observation subject** per ADR-0103 §5.4 — externally reachable things are observed, not declared platform objects. | ADR-0103 §5.4 |

**Modelling position on AE-6 (M-D2):** the ladder is representable
**within the accepted baseline without creating new identity machinery**.
The evidence demands per-level *representation* (all four levels are
independently named and addressable in the wild — Evidence B §10) but
does not demand per-level *registry identity*: only the provider is a
registry object; Store and Space are provider-owned declarations (exactly
parallel to how the AI OM resolved CR-003 — surfaces are declarations
without independent identity); content is an observation subject.
Selection targets capabilities and spaces; governance targets the
provider; invocation targets (provider, target, space) tuples.

This mirrors the AI track's CR-003 resolution shape and, like it, **no
manifest-granularity change is required** — all four levels sit inside
ADR-0101 §5.3 declaration-content reservation. AE-6 disposition:
**Resolved Within Baseline — position recorded; retirement candidate
pending ECOS-E:7 validation** (§9, §13).

---

### 4.2 Storage Targets (store level)

**Position: a Storage Target is a provider-owned declaration describing
a concrete store the provider persists into.**

```text
Storage Target := {
  target-ref    : provider-relative name (provisional)
  kind          : descriptive store class (e.g. embedded-file, in-process,
                  remote-object-store, remote-vector-store, remote-cache)
  address       : declarative address or path (see FC-001 note below)
  conditions    : [ Condition ]   # persistence-configuration variability
  state         : verified | asserted | unknown
}
```

Evidence demand: mem0 declares **two** stores (local Qdrant at
`/tmp/qdrant`; SQLite history at `~/.mem0/history.db`) under one memory
provider; Redis's persistence class is a *store-level configuration*
condition (none / RDB / AOF / both); S3 distinguishes general-purpose,
vector, and table bucket types. A single undifferentiated provider-level
store description would be untruthful for these systems (R1 satisfied by
evidence, not speculation).

**Conditions on targets** carry persistence-configuration variability:
`{scope: configuration, expression: "AOF enabled → durable"}`,
`{scope: configuration, expression: "no persistence → ephemeral"}` — the
same condition machinery the AI OM uses for deployment-gated capabilities,
here gating *persistence posture* rather than capability reachability.

**FC-001 intersection (recorded, not reassigned):** the declarative
`address` field touches the Provider Configuration / Admissibility /
Configuration Ownership directive (`ECOS-E-FC-001`), whose named consumer
remains ECOS-E:6. This model records *that* store addresses are
declaration content; it makes **no configuration-ownership decision** —
FC-001's DQ-C1…C6 remain the governing discovery questions for where
configuration values come from and how admissibility validates them.

---

### 4.3 Spaces (DQ-MO-3; scope, visibility, tenancy, lifecycle policy)

**Position: a Space is a provider-owned declaration describing a
manageable memory scope within a Storage Target.** This is the L3 level
of the ladder — the level ECOS-E:4 found carrying scope, tenancy, and
lifecycle policy in every assessed family.

```text
Space := {
  space-ref       : target-relative name (provisional)
  space-kind      : namespace | collection | partition | bucket-prefix |
                    user-scope | table | (extensible, evidence-driven)
  visibility      : local | shared | mesh-available   # shared-understanding vocabulary
  tenancy-posture : descriptive (e.g. IAM-private-by-default, per-user keys,
                    partitioned-by-tenant)
  lifecycle-policy: descriptive (e.g. TTL-by-rule, retention, storage-class tiering)
  conditions      : [ Condition ]
  state           : verified | asserted | unknown
}
```

**The three-scope distinction is preserved, not merged:**

| Scope kind | Owner | Home in the model |
|---|---|---|
| **Provider scope** | the provider | `space-kind`, `visibility`, `tenancy-posture`, `lifecycle-policy` — declaration content |
| **Consumer scope** | the consumer (invocation, session, persona, workflow, system) | Remains the shared understanding's consumer-side Scope Traits. The provider declares *spaces*; consumers map their scope onto spaces at selection/binding time. **No consumer-scope declaration is invented here** — that mapping is selection logic, not provider metadata. |
| **Governance scope** | governance (origin, trust posture, access control) | Identity & Origin (§4.1 slot 1) + descriptive tenancy posture. **Trust implications remain reserved (BC-3 / CR-005 posture)** — IAM-private, per-user API keys etc. are recorded as descriptive tenancy evidence, not as trust-policy decisions. |

Evidence demand for the slot: namespaces (all three platform backends),
collections (Qdrant), tenant partitions (pgvector), bucket/prefix scoping
(S3), per-user scopes (mem0) — five independent families declaring the
same level (Evidence B §10, observation 2). Lifecycle policy lives here
because S3 documents lifecycle expiration as *rule-driven, space-level*
deletion policy (Evidence B §6) — the declared second home of lifecycle
metadata alongside item-level TTL (§4.4).

---

### 4.4 Capabilities & Conditions (DQ-MO-4, DQ-MO-5; retrieval, mutation)

**Position: a memory capability is a functional operation (shared-
understanding operation list) plus conditions and semantics attributes.**
The AI OM's capability-condition machinery is reused unchanged:

```text
Capability declaration := {
  capability      : capability token (provisional vocabulary)
  conditions      : [ Condition ]        # reachability — model|configuration|deployment
  fidelity        : [ Condition ]        # result-composition — see below
  bindings        : [ target-ref / space-ref ]   # where the operation applies
  semantics       : descriptive attributes   # overwrite, TTL interaction, ordering
  state           : verified | asserted | unknown
}
```

**Reachability conditions** reuse the AI OM's three scopes (`model` is
rare in memory; `configuration` and `deployment` dominate — Redis
persistence class, mem0 consolidation, platform FAISS `embedding_fn`
injection). Example:
`{scope: configuration, expression: "durable writes require AOF/RDB
persistence enabled"}` on `write`.

**Fidelity conditions — the AE-7 representation position.** ECOS-E:4
observed a phenomenon the AI landscape did not: operations that are
*unconditionally reachable* but whose **result composition is
state-dependent** — pgvector's "different results for queries after
adding an approximate index", filtering applied after index scan,
iterative scans, and shared-index tenant recall interference (Evidence
B §5). Cramming this into reachability conditions would misrepresent it
(the capability is not unreachable); ignoring it would be untruthful
(M-D5). The model therefore distinguishes **condition kinds**:

```text
Condition := {
  kind        : reachability | fidelity     # reachability = AI OM default
  scope       : model | configuration | deployment | state
  expression  : descriptive predicate
  state       : verified | asserted | unknown
}
```

`kind: fidelity` conditions declare *how results compose* (exact vs
ANN; index-state dependence; scan strategy; tenant interference), not
*whether the operation is available*. The `state` scope is new and
evidence-demanded: index build state and segment tiering are
provider-internal state whose effect is declared (Qdrant memmap
cached/cold tiers; appendable/non-appendable segments). This is
declaration content within ADR-0101 §5.3 — **no contract or protocol
redesign**; whether the platform's runtime protocol needs a fidelity
vocabulary for its determinism requirement is exactly the AE-7 question
held for ECOS-E:7 (§9).

**Provisional capability vocabulary (from evidence, not speculation).**
Shared-understanding operations plus observed mechanisms; standardisation
deferred to validation:

```text
read · write · append · delete · exists · list ·
update · replace · search · query · enumerate ·
retrieve-exact · retrieve-approximate · retrieve-hybrid · expire ·
subscribe (provisional — Redis key events, OQ-M-6)
```

Retrieval mechanisms are declared as capabilities (`retrieve-exact` /
`retrieve-approximate` / `retrieve-hybrid`) rather than attributes of a
single `search` because hybrid retrieval (pgvector vector+full-text) is a
genuinely distinct operation family over the same store, and because
fidelity conditions bind per mechanism (exact has none; approximate has
index-state conditions). Similarity metric is a capability attribute
(`metric: cosine | euclid | dot | …` — descriptive, matching the
memory-side configuration observation, Evidence B §11).

**Mutation semantics as capability attributes (DQ-MO-5).** The observed
mutation–persistence interactions are *semantics of ordinary operations*,
represented as descriptive attributes rather than a new construct:

| Observed behaviour (E:4 §5.5) | Representation |
|---|---|
| SET clears TTL while INCR/LPUSH/HSET preserve it (Redis) | `write` semantics attribute: `ttl-interaction: cleared-on-overwrite | preserved-on-overwrite` |
| RENAME transfers TTL (Redis) | `update` semantics attribute: `ttl-transfer: yes` |
| Expired-key DEL synthesised into AOF + replicas (Redis) | `expire` capability attribute: `expiry-propagation: replicated-delete` |
| Versioned overwrite; last-writer-wins; no cross-key atomicity (S3) | `write` semantics attributes: `overwrite-semantics: versioned`, `ordering: last-writer-wins`, `atomicity: per-key` |
| WAL version-ordered dedup (Qdrant) | `write` semantics attribute: `ordering: version-ordered-dedup` |
| LLM-derived content at write time (mem0) | `write` semantics attribute: `content-derivation: raw | llm-extracted` |
| Policy-driven expiration (S3 lifecycle) | **Space** `lifecycle-policy` (§4.3) — declared at space level |

CED-16 disposition: **position recorded — resolved within baseline**; no
new construct required (§13).

---

### 4.5 Traits — Persistence & Recovery (DQ-MO-2, DQ-MO-6)

**Position: persistence is a trait with attributes and conditions, not a
boolean and not a capability.** The shared-understanding persistence
trait vocabulary (ephemeral / restart-persistent / durable) is retained
as the *class* level; everything ECOS-E:4 observed beyond the class is
trait **attribute** or trait **condition** content:

```text
Trait: persistence := {
  class           : ephemeral | restart-persistent | durable | mixed
  loss-bound      : descriptive quantified guarantee
                    (e.g. "≤1s at AOF everysec", "power-failure safe",
                     "strong read-after-write, all regions")
  recovery-model  : log-replay | acid-journal | service-guarantee |
                    wal-replay | none-observed
  replay-posture  : descriptive (ordering guarantees, dedup semantics)
  conditions      : [ Condition ]   # configuration/deployment scope —
                                    # e.g. Redis class varies by config
  state           : verified | asserted | unknown
}
```

Evidence demand: Redis spans **ephemeral → durable by configuration**
(class requires conditions, not a fixed value); durability is
**quantified, not boolean** (M-D1 loss bounds); four independent systems
implement recovery as **log-ordered reconstruction** (Redis AOF, SQLite
ACID, PostgreSQL WAL/PITR, Qdrant WAL restore — the Replay Principle's
observed real-world form), two with version-ordered dedup making
mutation ordering part of the persistence contract (Qdrant; recorded
also as `write` semantics). `class: mixed` covers mem0 (ephemeral-by-
default Qdrant path + persistent SQLite history) and tiered systems.

**DQ-MO-6 replay-ownership split** (no replay architecture created) —
the three ownership scopes apply unchanged:

| Replay aspect | Owner | Home |
|---|---|---|
| Recovery model, ordering guarantees, dedup semantics | **Provider** (declared) | persistence trait attributes; `write` semantics attributes |
| Persistence configuration (fsync policy, persistence on/off, WAL mode) | **Deployment** (supplied) | trait/target **conditions** (`configuration` scope) |
| Runtime durability truth (is the guarantee actually holding?) | **Environment** (observed) | ADR-0103 observations; §5.4 declared-vs-observed: observation wins where divergence exists |

CED-13 disposition: **position recorded — resolved within baseline**
(loss bounds = trait attributes; class variability = conditions; no
vocabulary standardisation — that is validation-stage work) (§13).

Topology and volatility traits reuse the shared-understanding visibility
vocabulary (`local` / `shared` / `mesh-available`) and platform-observed
descriptors; no new trait machinery (ADR-0102 §5.2 extensible traits).

---

### 4.6 Embedding Participation (DQ-MO-7; CR-002 — representation only)

**Position: embedding participation is recorded as a dedicated
declaration slot that states the provider's posture without resolving
cross-family ownership.** A capability-token treatment (`embed` as a
memory capability) would *implicitly decide* that embedding production
belongs to the memory family — exactly the R4 resolution-leakage risk.
A slot that only records posture does not.

```text
Embedding Participation := {
  posture        : internal-deterministic (A) |
                   injected-configured  (B) |
                   external-supplied    (C) |
                   none-observed
  embedder-ref   : provider reference (B: injected dependency;
                   C: external provider, e.g. an AI provider)
  metric         : similarity metric in force (descriptive)
  dimensionality : declared or unknown
  determinism    : declared determinism posture of the embedding step
  state          : verified | asserted | unknown
}
```

The three postures are ECOS-E:4's direct observations (Evidence B §11):
**A** — `embed()` on the platform's `MemoryBackend` protocol, same text +
same model weights → same vector; **B** — FAISS backend's injectable
`embedding_fn`; **C** — mem0's external embedder (OpenAI
text-embedding-3-small) and pgvector's client-supplied vectors.

**CR-002 boundary discipline:** this slot records the *memory-side*
representation. The AI-side representation was recorded by ECOS-E:2
(Object Model v1 §4.3: `embed` capability + model-profile
dimensionality). The cross-family ownership question — whether embedding
production/consumption is an AI, Memory, or shared concern — **remains
reserved**: CR-002 stays ROUTED / Remain Open with unchanged authority,
consumers Stream B, ECOS-F, ECOS-I. §11 records the review outcome.

**First-party observation recorded (not decided):** the platform's
current memory protocol places `embed()` on the `MemoryBackend` itself —
a Posture A placement. The object model does not mandate that placement;
changing it would be a cross-family decision reserved to CR-002.

---

### 4.7 Composition (DQ-MO-8)

**Position: composition is a provider-owned declaration listing component
providers with roles — the Implementation Multiplicity Principle made
declarative.**

```text
Composition Entry := {
  role      : vector-store | history-store | embedder | consolidator | …
  component : provider reference (another registry object)
  target/space binding : which Storage Target / Space each component uses
  state     : verified | asserted | unknown
}
```

Evidence demand: mem0 is documented as a memory layer **composed of LLM +
embedder + vector store + history store**, with each component separately
configurable and addressable (two Storage Targets, one external embedder,
LLM-mediated derivation). The composition boundary is *visible and
declared* in the wild; representing it costs one repeatable declaration
and demands no orchestration architecture (R2 held — the model declares
*what a provider is composed of*, never *how composition executes*).

This slot is what makes mem0 truthfully representable **as one memory
provider** rather than as an unrepresentable special case.

---

### 4.8 Environment Observations (deployment/runtime-owned)

Unchanged from the AI OM posture: ADR-0103 observations own
runtime truth — node presence, service reachability, actual durability
behaviour, storage pressure, tier temperature *as observed*. Providers
reference; they never own. Declared-vs-observed divergence (§5.4,
ADR-0103) is resolved in favour of observation for availability, with
the divergence itself recorded. `unknown` is a first-class state (§7.3)
and is used liberally in §8.

---

## 5. Rationale (why this is the *smallest* truthful model)

| Slot | Why it cannot be removed | Why nothing smaller works |
|---|---|---|
| 1. Identity & Origin | governance targets the provider (all families) | AI OM construct, reused |
| 2. Storage Targets | mem0 declares two stores under one provider; Redis persistence is store-level configuration; S3 has distinct bucket classes | a single provider-level store description is untruthful for three of nine systems |
| 3. Spaces | the L3 ladder level carries scope/tenancy/lifecycle policy in every assessed family (AE-6, M-D2) | scope and lifecycle policy have no other declared home; omitting it would repeat the E:4 finding, not resolve it |
| 4. Capabilities & Conditions | operations and retrieval mechanisms are the family's functional surface; fidelity conditions are demanded by pgvector/Qdrant observations (M-D5) | fidelity cannot be folded into reachability without misrepresenting availability; mutation semantics need attributes |
| 5. Traits (persistence) | loss-bound durability and recovery models are selection-critical (M-D1); the class vocabulary already exists | booleans are falsified by Redis's config-spanning range and quantified guarantees |
| 6. Embedding Participation | three postures are observed; a capability treatment would silently resolve CR-002 (R4) | omitting it loses the strongest cross-family evidence base |
| 7. Composition | mem0 is unrepresentable without it | a "composite" special case would violate behaviour-primary classification (R3) |

What was deliberately **not** created: a replay-engine concept, a
consistency-model taxonomy, a schema/typed-content system, a query
language, a subscription framework, per-level registry identity, and any
consumer-scope declaration — see §6.

---

## 6. What the Model Does NOT Contain (deliberate omissions)

- **No replay architecture** — recovery models are descriptive trait
  attributes; execution semantics are unmodelled.
- **No consumer-scope declaration** — invocation/session/persona/
  workflow/system scopes remain consumer-domain traits; provider-declares-
  spaces / consumer-maps-scopes is a selection-time concern, not metadata.
- **No consistency-model vocabulary standardisation** — ordering and
  atomicity are descriptive semantics attributes (`last-writer-wins`,
  `version-ordered-dedup`, `per-key`); standardisation is validation-stage.
- **No trust/governance policy** — tenancy postures (IAM, per-user keys)
  are descriptive; BC-3 and CR-005 boundaries respected.
- **No storage-technology identity** — `kind` is descriptive; behaviour
  remains primary (R3).
- **No embedding-ownership decision** — posture is recorded; CR-002
  untouched.
- **No configuration-ownership decision** — store `address` touches
  FC-001 themes; FC-001's consumer (ECOS-E:6) and DQ-C1…C6 are
  unreassigned (§4.2).
- **No new condition-evaluation machinery** — `kind: reachability |
  fidelity` is declaration content; evaluation remains an engine/
  validation question (ECOS-E:7).

---

## 7. Classification Mapping (where observed data belongs)

Every axis from the ECOS-E:4 matrices, assigned to exactly one home:

| Observed axis (E:4 source) | Home in model | Slot/attribute |
|---|---|---|
| Identity ladder L1 Provider (E:4 §6) | Registry identity | slot 1 (ADR-0101 §7) |
| Ladder L2 Store: bucket/instance/path | **Storage Target** | slot 2 (target-ref, kind, address) |
| Ladder L3 Space: namespace/collection/partition/prefix/user-scope | **Space** | slot 3 |
| Ladder L4 Content: entry id / key / point | Observation subject | ADR-0103 §5.4 — not declared platform object |
| Persistence class (ephemeral/restart-persistent/durable) | **Trait** `persistence` class | slot 5 |
| Loss bounds ("≤1s", "power-failure safe", "strong read-after-write") | **Trait attribute** `loss-bound` | slot 5 |
| Recovery model (AOF replay, ACID journal, WAL/PITR, WAL restore) | **Trait attribute** `recovery-model` | slot 5 |
| Persistence-by-configuration (Redis none→durable) | **Trait/Target conditions** (`configuration` scope) | slots 2, 5 |
| Replay mutation ordering (Qdrant version dedup; Redis DEL synthesis) | **Capability semantics** + trait `replay-posture` | slots 4, 5 |
| Tiering / temperature (Qdrant memmap, S3 storage classes) | Space/target descriptive attributes + observations | slots 2, 3; ADR-0103 |
| Visibility (local/shared/mesh-available) | **Trait** + Space `visibility` | slots 3, 5 |
| Tenancy (partitions, IAM-private, per-user keys) | Space `tenancy-posture` (descriptive) | slot 3 |
| Lifecycle: item TTL (Redis EXPIRE) | Capability `expire` + `ttl-interaction` semantics | slot 4 |
| Lifecycle: policy expiration (S3 rules) | **Space** `lifecycle-policy` | slot 3 |
| Versioned overwrite / last-writer-wins / per-key atomicity (S3) | **Capability semantics** (`overwrite-semantics`, `ordering`, `atomicity`) | slot 4 |
| Exact / approximate / hybrid retrieval | **Capabilities** `retrieve-*` | slot 4 |
| Similarity metric | Capability attribute `metric` | slot 4 |
| Index-state dependence; post-scan filtering; iterative scans | **Fidelity conditions** (`kind: fidelity`, `scope: state`) | slot 4 |
| Shared-index tenant recall interference | **Fidelity condition** on shared spaces | slots 3, 4 |
| Embedding postures A / B / C | **Embedding Participation** `posture` | slot 6 |
| Dimensionality / determinism of embeddings | Slot 6 attributes | slot 6 |
| Composite stack (mem0: embedder + vector + history) | **Composition** entries | slot 7 |
| LLM-derived content | `write` semantics `content-derivation` | slot 4 |
| Subscription (Redis key events) | Provisional capability `subscribe` | slot 4 (OQ-M-6) |
| Runtime durability truth | **Environment observation** | ADR-0103 |
| Deployment configuration values (fsync, WAL mode, addresses) | **Deployment-owned conditions** | slots 2, 4, 5 (FC-001 governs supply/admissibility) |

---

## 8. Coverage Assessment (R2 — every observed provider representable)

All nine ECOS-E:4 systems, end-to-end. `unknown` is the ADR-0103 §7.3
honesty state, not a model gap.

| System | Identity | Targets | Spaces | Capabilities (+conditions / fidelity) | Persistence trait | Embedding | Composition |
|---|---|---|---|---|---|---|---|
| **Platform: in-memory** | `stdlib.memory.in-memory@v` | 1: in-process | namespaces | read, write, delete (`del query`), list, retrieve-exact (`metric: cosine`; declared `supports_vector_search: False` divergence recorded as declared-vs-observed note) | ephemeral; loss expected | A (internal) | none |
| **Platform: SQLite** | `stdlib.memory.sqlite@v` | 1: embedded-file (per-write commit observed) | namespaces | read, write (upsert semantics), exists | restart-persistent; recovery-model: acid-journal | none-observed | none |
| **Platform: FAISS** | `stdlib.memory.faiss@v` | 1: file-backed (mode **unknown** — UNVERIFIED-FROM-MEMORY) | namespaces (corruption state observed) | retrieve-approximate (fidelity: deterministic tie-break declared); write | restart-persistent | **B** (injected `embedding_fn`) | none |
| **Redis** | registry object | 1: remote-cache/datastore | key-prefix scopes; logical DBs **unknown** | read, write, delete, exists, list, **expire** (`ttl-interaction: cleared-on-overwrite`; `ttl-transfer` on rename; `expiry-propagation: replicated-delete`), **subscribe** (key events, provisional) | persistence trait with **conditions**: none / RDB / AOF / both → class varies; loss-bound "≤1s everysec"; recovery-model: log-replay | none-observed | none |
| **SQLite** | registry object | 1: embedded-file | schema/table scoping | full operation set via SQL; query | durable-class; recovery-model: acid-journal ("power failure safe"); `:memory:` variant **unknown** | none-observed | none |
| **PostgreSQL + pgvector** | registry object | 1: remote-database | schema/table/**partition** (tenancy declared) | read, write, query, retrieve-exact, retrieve-approximate (**fidelity**: "different results after adding an approximate index"; post-scan filtering; iterative scans), retrieve-hybrid (vector+full-text); **fidelity: shared-index tenant recall interference** | durable-class; recovery-model: wal-replay (PITR declared); isolation levels observed | C (client-supplied vectors) | none |
| **S3-class** | registry object | 1..n: object-store (general-purpose / **vector** / table bucket kinds) | buckets + key-prefix scopes; visibility: private-by-default (IAM descriptive) | write (`overwrite-semantics: versioned`; `ordering: last-writer-wins`; `atomicity: per-key`), delete, read, list | durable-class; recovery-model: service-guarantee (loss-bound: strong read-after-write, all regions); replication declared | none-observed (vector buckets = storage-side posture, recorded descriptively) | none |
| **Qdrant** | registry object | 1: remote-vector-store | **collections** | write (`ordering: version-ordered-dedup`), retrieve-approximate (**fidelity**: segment/tier state effects), delete | restart-persistent/durable (mode **unknown**); recovery-model: wal-replay; tiering declared (memmap cached/cold) | C (client-supplied vectors) | none |
| **mem0** | registry object | **2**: local Qdrant (`/tmp/qdrant`) + SQLite history (`~/.mem0/history.db`) | **user-scope** (per-user API keys); component-space bindings | write (`content-derivation: llm-extracted`), search (via components) | **mixed** (ephemeral-by-default Qdrant path convention + persistent history) | **C** (external embedder: OpenAI text-embedding-3-small) | **composed**: embedder (AI provider) + vector store + history store |

**Result: all nine systems representable, including the four hardest
cases** — Redis (class-varying persistence with quantified loss bounds and
metadata-mutating operations), mem0 (two targets, external embedder, LLM
derivation, per-user tenancy — unrepresentable without slots 2 and 7),
PostgreSQL+pgvector (fidelity conditions + tenant interference), and the
platform's own FAISS backend (Posture B with declared-vs-actual
capability divergence). **Coverage: PASS.**

---

## 9. Architecture Escalation Review

Mandatory review of AE-6 and AE-7. Outcomes restricted to the
commission's permitted set; **no concern record self-created**; escalation
remains an authority act.

**AE-6 — Memory-Space Identity Level**
Outcome: **Resolved Within Baseline — Position Recorded; retirement
candidate pending ECOS-E:7.**
The four-level ladder is representable with one registry identity and
three declaration/observation levels (§4.1) — no new identity machinery,
no manifest-granularity change (ADR-0101 §5.3 reservation). This mirrors
the AI track's CR-003 shape; as there, final retirement awaits the
engine-consumption validation work unit.

**AE-7 — Retrieval Fidelity vs Deterministic Replay**
Outcome: **Position Recorded — remains Escalation Candidate pending
ECOS-E:7 validation.**
The object model can *declare* fidelity conditions (§4.4) — that is
representation and required no architecture. What it **cannot** resolve
is whether the platform's runtime protocol — which requires deterministic
`retrieve`/`score` and makes replay/audit first-class — needs a fidelity
vocabulary to *host* fidelity-condition-bearing providers truthfully.
That is an engine-consumption and protocol question, exactly the PR-2
posture from the AI track: validation required before any escalation act.
Held for ECOS-E:7.

**No other escalation candidates arise.** CED-17/CR-002 remains routed
(§11); FC-001 is an existing directive with an existing consumer (§4.2).

---

## 10. Illustrative Reference Schema Draft (illustrative until adopted)

```yaml
# ILLUSTRATIVE — not an adopted contract. Declaration content is
# discovery output pending separate adoption (ADR-0101 §5.3).
memory-provider:
  identity: stdlib.memory.redis@1.0.0        # ADR-0101 composed identity
  origin: standard_library                   # governance metadata
  targets:
    - ref: primary
      kind: remote-cache-datastore
      address: declarative                   # FC-001 governs supply of values
      conditions:
        - {kind: reachability, scope: configuration,
           expression: "persistence none → class ephemeral"}
  spaces:
    - space-ref: default
      space-kind: key-prefix
      visibility: local
      tenancy-posture: descriptive-only
      lifecycle-policy: none-observed
  capabilities:
    - capability: write
      semantics: {ttl-interaction: cleared-on-overwrite}
      conditions: []
    - capability: expire
      semantics: {ttl-transfer: on-rename,
                  expiry-propagation: replicated-delete}
    - capability: subscribe                  # provisional (OQ-M-6)
      bindings: [keyspace-events]
  traits:
    - trait: persistence
      class: durable                         # under the AOF condition above
      loss-bound: "≤1s at AOF everysec; ~PG-grade at always"
      recovery-model: log-replay
      replay-posture: "expired-key DEL synthesised to AOF + replicas"
      conditions:
        - {kind: reachability, scope: configuration,
           expression: "AOF enabled"}
      state: verified
    - trait: visibility
      value: shared                          # remote service
  embedding-participation:
    posture: none-observed
  composition: []
```

---

## 11. Concern Record Review (CR-002 — mandatory)

**ECOS-I-CR-002 — Embedding Boundary.** Reviewed as mandatory input.

| Aspect | Determination |
|---|---|
| AI-side representation | Recorded by ECOS-E:2 (OM v1 §4.3: `embed` capability + conditions; dimensionality model-owned on Model Profiles). Unchanged. |
| Memory-side representation | **Now recorded**: Embedding Participation slot (§4.6) with postures A/B/C, embedder references, metric, dimensionality, determinism posture. |
| Cross-family ownership | **Not resolved. Not disclaimed. Not redefined.** The slot records posture only; no capability-token claim, no protocol-placement decision. |
| Disposition | **Unchanged: ROUTED — Remain Open.** Consumers remain Stream B (now supplied with both sides' representations), ECOS-F, ECOS-I. |
| Authority | No act taken or recommended beyond this record; CR-002 authority remains as previously recorded. |

---

## 12. Open Questions Update

| ID | Status after ECOS-E:5 |
|---|---|
| OQ-M-1 (loss-bound durability home) | **Answered at model level** — trait attributes + conditions (§4.5); vocabulary standardisation deferred to validation |
| OQ-M-2 (space level representation) | **Answered** — Spaces slot (§4.3); AE-6 position recorded |
| OQ-M-3 (mutation–lifecycle interaction home) | **Answered** — capability semantics attributes + Space lifecycle-policy (§4.4) |
| OQ-M-4 (fidelity vocabulary vs determinism) | **Partially answered** — declaration-level fidelity conditions exist (§4.4); **protocol/engine question explicitly held for ECOS-E:7** (AE-7) |
| OQ-M-5 (embedding postures home) | **Answered as representation** — Embedding Participation slot (§4.6); ownership remains CR-002-reserved |
| OQ-M-6 (subscription as capability) | **Carried** — provisional `subscribe` token recorded; standardisation deferred to validation |
| OQ-M-7 (tiering beneath persistence traits) | **Answered descriptively** — target/space attributes + observations (§7); no dedicated construct (R1) |
| OQ-M-8 (multi-mechanism retrieval) | **Answered** — `retrieve-exact/-approximate/-hybrid` as separate capabilities with per-mechanism fidelity (§4.4) |
| OQ-M-9 (unassessed candidates) | **Unchanged** — DuckDB, MinIO, Azure Blob, GCP remain unassessed; primary-source evidence required before classification reliance |

---

## 13. Contract Evolution Ledger Dispositions

Proposed dispositions for the ledger (§4.3 entries); **pressure records
only — no contract change authorised at work-unit level**:

| ID | Disposition proposed by ECOS-E:5 | Basis |
|---|---|---|
| CED-13 | **POSITION RECORDED — RESOLVED-WITHIN-BASELINE (proposed)** | persistence = trait class + loss-bound attributes + configuration/deployment conditions (§4.5); no new machinery; standardisation deferred to validation |
| CED-14 | **POSITION RECORDED — RESOLVED-WITHIN-BASELINE (proposed)** | Spaces slot represents the L3 level (§4.3); ladder representable without new identity machinery; AE-6 → retirement candidate pending ECOS-E:7 |
| CED-15 | **POSITION RECORDED (proposed)** | fidelity conditions are declaration content (§4.4); the protocol-vocabulary question (determinism vs fidelity) remains **routed as AE-7, pending ECOS-E:7 validation** |
| CED-16 | **POSITION RECORDED — RESOLVED-WITHIN-BASELINE (proposed)** | capability semantics attributes + Space lifecycle-policy (§4.4); no new construct |
| CED-17 | **ROUTED — unchanged** | memory-side representation now recorded (§4.6, §11); CR-002 remains ROUTED / Remain Open; ownership untouched |

---

## 14. Risk Compliance (R1–R4)

**R1 — Object-model inflation.** Held. Seven slots; each justified by
named observed systems in §5; §6 lists what was deliberately *not*
created. Tiering (OQ-M-7) was the strongest inflation temptation and was
resolved descriptively rather than with a new construct.

**R2 — Architecture drift.** Held. No engine, runtime, protocol, or
architecture content; every new construct is declaration content within
ADR-0101 §5.3; the fidelity-condition `kind` distinction is a modelling
position, explicitly not an evaluation or protocol decision (§6).

**R3 — Storage bias.** Held. Behaviour remains primary: `kind` is
descriptive; the same model covers cache, embedded-file, relational,
object-store, vector, and composite classes without technology-based
special cases.

**R4 — CR-002 resolution leakage.** Held. Embedding participation is a
dedicated posture-recording slot, deliberately not a capability token;
CR-002 disposition unchanged; ownership untouched (§11).

---

## 15. Closure Determination

### Against Commission Closure Criteria

| Criterion | Determination |
|---|---|
| Memory Provider Object Model v1 exists | **Met** — §4 (seven slots around one identity + observations) |
| Every ECOS-E:4 provider representable | **Met** — §8 coverage PASS across all nine systems, unknowns preserved as Unknown |
| Identity, Persistence, Retrieval, Mutation, Scope, Replay, Embedding Participation all have documented representation strategies | **Met** — §4.1 (identity/ladder), §4.5 (persistence/replay), §4.4 (retrieval/mutation), §4.3 (scope/visibility), §4.6 (embedding), §4.2 (store level), §4.7 (composition) |
| AE-6 and AE-7 have recorded dispositions | **Met** — §9 (Resolved Within Baseline / Position Recorded respectively) |
| No architecture changes were required | **Met** — declaration content only (ADR-0101 §5.3); no ADR, engine, protocol, or governance change |

Non-goal compliance: no memory engine designed, no architecture designed,
no providers implemented, no ADRs modified, CR-002 unresolved, no concern
records self-created, no vocabulary standardised. Implementation
authority and architecture authority: **NONE exercised.**

### Closure Question

> What is the smallest memory provider object model capable of faithfully
> representing the memory-provider landscape observed during ECOS-E:4?

**Answered through representation rather than redesign** (§4, §5, §8):
seven declaration slots around one registry identity — Identity & Origin,
Storage Targets, Spaces, Capabilities & Conditions (reachability +
fidelity), Traits (persistence class, loss bounds, recovery model),
Embedding Participation, Composition — consuming ADR-0103 observations
for deployment/runtime truth. Two slots carry the ladder (Targets, Spaces);
one exists to keep CR-002 unresolved-but-represented (Embedding
Participation); one exists because memory providers compose (Composition).
No new identity machinery, no new architecture, no ADR change.

The work unit is recommended for reconciliation and closure.