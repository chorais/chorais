# DX-FC-ABYSS-001 — Abyss Provider Expansion

FUTURE CONCERN RECORD

Concern ID:
DX-FC-ABYSS-001

Title:
Abyss Provider Expansion

Status:
OPEN

Classification:
Future Programme Concern

Origin:
ECOS-E-FC-002 (Abyss / Memory Boundary Assessment) — bounded and
closed for ECOS-E by authority disposition
(`.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-FC-002-DISPOSITION-AND-SUCCESSOR-ROUTING.md`,
2026-11-05, authority figurativelycthulhu)

Lineage:
DX / Knowledge / Content expansion

Authority:
figurativelycthulhu

Consumer:
Future DX / Knowledge / Content tranche activity (uncommissioned)

---

## Context

The ECOS-E boundary assessment determined that Abyss sits **BESIDE**
the Memory Provider family:

- Memory Providers are concerned with recall, retrieval, search,
  similarity, and persistence of memory state.
- Abyss is concerned with canonical storage, artifact preservation,
  versioning, integrity, and deterministic object addressing.
- Overlap exists at persistence, storage substrates, and replay
  adjacency — not sufficient to place Abyss inside the Memory Provider
  family.

Evidence: `ECOS-E-7-MEMORY-PROVIDER-ENGINE-ASSESSMENT-REPORT.md` §8.

Abyss is an implemented, documented, deterministic versioned object
store ("Object Store for Large/Unstructured/Binary Outputs",
`chorais/natos/abyss.py:1-19`; user guide
`chorais/docs/guides/abyss-storage.md:20-28`) currently served by
filesystem backends, addressed by the canonical `abyss://` reference
contract.

---

## Purpose

Determine whether future Abyss deployments require:

- Filesystem Providers
- S3 Providers
- Azure Blob Providers
- GCP Object Storage Providers
- Other Artifact Storage Providers

behind the existing:

**abyss://**

addressing contract.

---

## Closure Question

Can Abyss support multiple storage-provider implementations while
preserving a stable abyss:// reference model?

---

## Explicit Scope

- Provider Hosting
- Storage Backends
- Administration
- Deployment
- Artifact Retention

---

## Explicit Non-Scope

- Memory Providers
- Memory Retrieval
- Similarity Search
- Vector Recall
- Memory Object Models

---

## Programme Intent

> Abyss remains a distinct provider family.
>
> Its future evolution belongs under DX / Knowledge / Content
> expansion.
>
> Not under Memory Provider Expansion.

---

## Known as-built observations inherited from ECOS-E:7 (evidence only)

Recorded during the ECOS-E:7 reconnaissance; not repaired, not
resolved, carried as starting evidence for any future Abyss work:

- The `chorais abyss` CLI path lazily imports
  `chorais.cli.abyss_client` (`chorais/cli/main.py:1543-1554`) — a
  module that does not exist in the repository; the command path would
  raise `ModuleNotFoundError` at runtime.
- `chorais/cli/abyss_commands.py` `setup_abyss_commands` has no
  callers outside its own definition.
- Batch M verdict (governance history): "Abyss today = reference
  grammar + CLI tooling + governance scanning; deep storage/routing
  test-only."
- Cloud substrate (S3/GCS) is planned-but-unbuilt (Batch F audit
  roadmap item); implemented substrates are filesystem
  (`natos/abyss_backend_file.py`) and in-memory test store
  (`natos/abyss_store.py`).
- No Abyss ADR exists (`docs/adr/`: zero matches); the most detailed
  definitions are the user guide and the module contract.
- Programme routing tension recorded: the programme map routes "Abyss
  providers (large-file storage)" to ECOS-F
  (`.fugue/history/ECOS-ecosystem-expansion/programme-map.md:46`),
  while ECOS-B routed P-6 versioning/persistence material to ECOS-E.
  This routing record resolves the forward-looking intent: Abyss
  evolution belongs to the DX / Knowledge / Content lineage.