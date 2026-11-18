# ECOS-E:10 — Capability Trust Audit

Work Unit: ECOS-E:10
Status: Executed — awaiting authority disposition

Origin: E10-9 (Capability Trust Audit)

## Scope

First operational validation pass against the ADR-0114 capability model.
Every claim in each provider's `capabilities()` output is classified using
the Verification Model states. Evidence classes per the Evidence Model.
Reuse of E:9 file:line evidence where identical; new test-evidence findings
recorded as INV-E10-1 in the Findings Report.

## Provider claim inventory

[Evidence: E-S — backend `capabilities()` implementations, verified in E:9]

- **SQLite**: `supports_write`, `supports_filters`, `supports_embedding:true`,
  `supports_json_crud:true`, `supports_vector_search:false`, `storage:"sqlite"`
- **Redis**: as SQLite minus json_crud, plus `persistence:"configurable"`,
  `network:true`
- **Qdrant**: plus `supports_vector_search:true`, `persistence:"durable"`,
  `storage:"qdrant"`
- **InMemory**: as SQLite minus storage key
- **Faiss**: `supports_vector_search:true`, `index:"faiss-compatible"`

## Trust matrix

States: Trusted (T) / Declaration-Pinned (DP) / Demonstrated (Dem) /
Unverified (U) / Misadvertised (M) / Unsupported (—, claim absent).

| Claim | SQLite | Redis | Qdrant | InMemory | Faiss |
|---|---|---|---|---|---|
| supports_write | T | T | T | T | T |
| supports_filters | Dem | U | U | Dem | U |
| supports_embedding | Dem | Dem | Dem | Dem | Dem |
| supports_json_crud | Dem | — | — | Dem | Dem |
| supports_vector_search | — (false, consistent) | — (false, consistent) | U | — | Dem |
| storage / index kind | DP | DP | DP | — | **M** |
| persistence claim | — | U | U | — | U (ephemeral reality) |
| delete | — | — | — | — | — |
| TTL / archive | — | — | — | — | — |
| continuity_class / durability_conditions | — | — | — | — | — |
| Replay-Survivable (derived) | Unmet | Unmet | Unmet | Unmet | Unmet |

## Rationale per row

- `supports_write`: sole production consumer is the write gate
  (`execution/write_pipeline.py:218-225`), exercised by policy tests
  (`tests/mvp/scena/test_scena_memory_policy_golden_x113.py:40-44`) and
  golden write tests. [Evidence: E-S + E-T]
- `supports_filters`: InMemory honours ns+key+source and golden tests
  exercise namespaces; SQLite/Redis/Qdrant ignore ns/key on retrieve
  (E:9) — claims Demonstrated only where tested, Unverified elsewhere.
  Redis query-discard additionally flagged as INV-8EA-2 (roadmap Phase 3).
  [Evidence: E-T + E-S]
- `supports_embedding`: every backend implements an embedder (4-dim
  ord-hash ×3, sha256 8-dim, pluggable); vector tests exercise embedding
  paths. [Evidence: E-S + E-T]
- `supports_vector_search`: Faiss in-proc cosine proven by deterministic
  top-k golden test (`test_memory_vector_search_golden_x1322.py:18-22`).
  Qdrant self-declared: test suite exists (`test_ecose8a`, live-endpoint)
  but is environment-dependent and durability unproven → Unverified, not
  Misadvertised. [Evidence: E-T (Faiss); E-S (Qdrant declaration only)]
- Kind declarations: storage/index kinds pinned by A6 assertions
  (`test_ecose8a:592-603`). **Faiss `index:"faiss-compatible"` is
  Misadvertised** — no faiss import, pure dicts, ephemeral (E:9 INV-9-6,
  unchanged). [Evidence: E-S + E-T]
- Persistence: Redis `"configurable"` and Qdrant `"durable"` are Class C
  facts with zero E-D/E-O evidence. Unverified. [Evidence: E-S absence;
  E-C — CED-13 condition-gating means even test evidence would be
  scope-bound]
- Delete/TTL/archive/continuity vocabulary: absent from all providers
  (PF-MEM-004; ADR-0114 vocabulary not yet realised anywhere). Unsupported.
  [Evidence: E-S]
- Replay-Survivable: Derived property; inputs unmet (identity carriage not
  populated — E:8D/E:9 accepted finding). Unmet for all providers; never a
  claim. [Evidence: E-S]

## Headline determinations (FIN-2/3/4)

- **Trusted claims exist only for `supports_write`** (all five providers).
- **No provider has any Verified (L4+) or Operational (L5) claim.**
  [Evidence: E-S — no durability/operational machinery exists]
- **One Misadvertisement stands**: Faiss index kind. [Evidence: E-S + E-T]
- **Dominant state is Unverified** for every durability, continuity and
  reachability claim. This is expected at this programme stage: ADR-0114
  is ratified, its vocabulary not yet realised; the audit is the baseline
  against which E:11+ implementation evidence will be measured.

## Refinement of E:9 findings

E:9 recorded capabilities as "decorative" with claims "effectively
Unverified by runtime evidence". This audit refines, not contradicts:
declarations are partially **pinned** (A6, x431 Mapping conformance) and
several behaviours are **Demonstrated** (x1322 golden/dark suites, x113
policy tests). The decorative finding survives in narrowed form: the sole
production consumer reads only `supports_write`
(`write_pipeline.py:218-225`); hub accessors `hub.py:2552-2564` remain
unused. [Evidence: E-S + E-T]

## Constraint compliance

Read-only audit. No provider modification, no protocol change, no
misadvertisement correction authorised (Faiss correction is implementation
work routed to E:11+).
