# ECOS-E:14 — Trust Audit Reassessment Report

**Work Unit:** ECOS-E:14
**Date:** 2026-11-06
**Status:** Executed — awaiting authority disposition

## Scope

E14-1 Trust Audit Reassessment. The ECOS-E:10 capability trust audit
re-executed against the current implementation state, with an explicit
delta against the E:10 baseline. This report records classifications using
the E:10 verification vocabulary (Unverified / Self-Declared /
Declaration-Pinned / Demonstrated / Verified / Misadvertised / Unsupported /
Unverifiable) and the E:10 evidence classes (E-S source, E-T test, E-R
runtime, E-C configuration, E-D deployment, E-O operational). These are
**evidence-model classifications, not governance trust verdicts** — no GOV
evaluation is performed by ECOS-E:14.

## Provider census (E-T evidence)

All six recognised providers re-censused
(`tests/memory/test_trust_audit_alignment.py::TestTrustAuditReassessment`):

| Provider | Constructed offline | Mechanics invoked |
|---|---|---|
| SQLiteMemoryBackend | yes (temporary db) | yes — write/embed/retrieve/delete |
| InMemoryMemoryBackend | yes | yes — write/embed/retrieve/delete |
| FaissVectorMemoryBackend | yes | yes — write/embed/retrieve/delete/vector-search |
| FilePersistentMemoryProvider | yes (temporary root) | yes — full sequence incl. replay |
| RedisMemoryBackend | yes (lazy client) | no — declarations/projection/gates only |
| QdrantMemoryBackend | yes (lazy client) | no — declarations/projection/gates only |

## Delta against the E:10 baseline

| Claim | E:10 position | E:14 position | Evidence | Verification state |
|---|---|---|---|---|
| `supports_write` | Trusted ×5 (SQLite/Redis/Qdrant/InMemory/Faiss) | Declared ×6 (FilePersistent now censused); demonstrated offline ×4 | E-S + E-T | Declaration-Pinned; Demonstrated (offline providers) |
| `supports_filters` | Demonstrated-or-Unverified | Declared ×6; **filter-key coverage asymmetry recorded** (see below) | E-S | Declaration-Pinned |
| `supports_embedding` | Demonstrated-or-Unverified | Declared ×6; demonstrated offline ×4 | E-S + E-T | Declaration-Pinned; Demonstrated (offline providers) |
| Faiss `index` | **Misadvertised** (`"faiss-compatible"`, no faiss import) | **Remediated** — `"in-process-brute-force-cosine"`; states the implemented mechanics | E-S + E-T | Remediated; no longer Misadvertised |
| `supports_delete` | Vocabulary absent | **New**: declared ×4 (SQLite/InMemory/Faiss/File) — every provider with `delete_json` mechanics; Redis/Qdrant have neither mechanics nor declaration | E-S + E-T | Demonstrated (offline providers); honest absence ×2 |
| `supports_json_crud` | Partially censused | Declared+mechanics ×4; Redis/Qdrant honest absence (INV-9-8 adjacent finding: accepted) | E-S | Declaration-Pinned ×4 |
| Redis `persistence: "configurable"` | Unverified (no E-D/E-O) | **Reaffirmed Unverified** — claim is honest Class C fact; remediation requires evidence, not declaration edits | E-S | Unverified (evidence-gated) |
| Qdrant `persistence: "durable"` | Unverified (no E-D/E-O) | **Reaffirmed Unverified** — same disposition | E-S | Unverified (evidence-gated) |
| Qdrant `supports_vector_search` | Not separately dispositioned at E:10 | Declared True; truthful (server-side vector search via retrieve/query_points); dedicated `consume_vector_search` surface maps to `search_json` and fails loudly (`E13-CON-002`) — generic `consume_operation` route is declared and loud | E-S | Declaration-Pinned (surface mismatch routed, see alignment report) |
| `continuity_class` | Vocabulary absent | Declared where honest: Faiss `execution-only` (new), FilePersistent `restart-survivable`; absent on SQLite/Redis/Qdrant/InMemory (declaration gap routed, not invented) | E-S | Declaration-Pinned ×2 |
| `durability_conditions` | Vocabulary absent | FilePersistent prose expression present — remains **UNEVALUABLE by design** (INV-E13-3 reaffirmed: prose conditions are surfaced, never adjudicated) | E-S | Unverifiable (by design) |
| Replay-Survivable | **UNMET ×5** (no identity-carriage inputs, no replay inputs, no recovery evidence) | **Not provider-declared anywhere** (Class D discipline holds); **runtime-demonstrable** through the file-provider path under the capability-aware runtime (E:11 principal sequence re-executed: persist → terminate → recreate → recover → replay → identity continuity) | E-T + E-R (E:11/E:13 evidence preserved) | Derived, Demonstrated (conditionally — within file-provider continuity conditions) |

## Filter-key coverage asymmetry (new census observation)

All six providers declare `supports_filters: True`, but the *key space*
honoured differs: SQLite/Redis/Qdrant honour `source` (and backend-specific
keys); Faiss honours `namespace`; InMemory/FilePersistent honour
`namespace`, `key` and `source`. The single boolean capability cannot
express this coverage asymmetry. This is **not a misadvertisement** (each
declaration is truthful for its provider) — it is routed as a vocabulary
expressiveness observation for future capability-evolution consideration
(see Findings Report, INV-E14-5).

## Evidence-class summary

- **E-S (source):** all six `capabilities()` declarations censused; Faiss
  remediation verified at source (no faiss import; old claim survives only
  inside the explanatory remediation comment).
- **E-T (test):** 50 tests in `tests/memory/test_trust_audit_alignment.py`;
  full `tests/memory` suite 158 passed; `tests/unit -k memory` 699 passed;
  golden/faiss suites (mvp x1322, fastlane x1011) 18 passed.
- **E-R/E-C/E-D/E-O:** unchanged from the E:10 baseline — no new runtime,
  configuration, deployment or operational evidence was produced by E:14.
  Consequently no claim's evidence class rises to L4/L5 on E:14 evidence
  alone.

## Determinations

1. The E:10 trust-audit baseline is refreshed with a complete, evidence-
   attached delta per provider and per capability.
2. The sole standing Misadvertisement (Faiss `index`) is remediated and
   validated.
3. `supports_delete` declaration now exists on exactly the providers that
   expose delete mechanics — mechanics-without-declaration is eliminated
   across the corpus.
4. Redis/Qdrant persistence claims are reaffirmed Unverified: their
   remediation path is evidential (E-D/E-O), not declarative.
5. Replay-Survivable remains derived-not-declared and is now
   runtime-demonstrable within declared continuity conditions — the E:10
   "Unmet" conclusion no longer holds unconditionally, pending authority
   reassessment of maturity state (which remains GOV/E:10-framework
   territory, not exercised here).
