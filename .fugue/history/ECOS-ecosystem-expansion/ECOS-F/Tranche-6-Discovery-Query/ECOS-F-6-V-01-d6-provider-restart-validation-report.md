# ECOS-F:6:V-01 D-6 — Provider & Restart Validation Report

Work unit ECOS-F:6:V-01. Deliverable D-6: independent challenge to
**provider equivalence** (VV-6) and **restart equivalence** (VV-7)
(AC-6). The review attempted to produce provider divergence, ordering
divergence and behaviour divergence. Status: Submitted for Authority
Acceptance Determination (no self-acceptance).

## 1. Provider-equivalence challenge (production CLI surface)

21 production-CLI invocations × 3 providers (filesystem / sqlite /
postgres), fresh process per invocation:

| Surface | Divergence hunt result |
|---|---|
| `enumerate` | byte-identical × 3 |
| 4 query shapes (records / filter / in / full) | byte-identical × 3 |
| discovery execution | byte-identical × 3 |
| `capabilities` | identical capability declarations; the only difference is the `PROVIDER: <name>` header (provider identity declaration, not behaviour) |
| error stderr (registry / boolean / malformed probes) | byte-identical × 3, exit 1 |
| trust-state-dependent queries | byte-identical × 3 |
| post-repair posture query (fs vs sqlite) | byte-identical (postgres post-verify probe unavailable — see OBS-V01-C) |

**No provider-specific execution path, ordering divergence or error
surface divergence was produced.** Three-way equivalence holds at the
production surface.

## 2. Restart-equivalence challenge (fresh third root set)

A complete fresh SD-1 chain was executed during this review on a third
distinct root set (`/tmp/ecos-f-6-v01/chain/{filesystem,sqlite,postgres}`),
every phase a fresh OS process:

| Phase | filesystem | sqlite | postgres |
|---|---|---|---|
| persist | PASS | PASS | PASS |
| enumerate-verify | PASS | PASS | PASS |
| discovery-persist | PASS | PASS | PASS |
| discovery-verify | PASS | PASS | PASS |
| query-persist | PASS | PASS | PASS |
| query-verify | PASS | PASS | PASS |
| verify (full revalidation) | PASS | PASS | PASS |

Cross-provider compares: **4 compares × 3 pairs = 12/12 AGREE**

- persist compare — after-restart verdict, classification and rule
  identity agree across providers;
- enumerate compare — 42 classes, identical canonical order;
- discovery compare — 3 requests, identical reproduction and
  persistence;
- query compare — 3 requests, byte-identical reproduction and
  unchanged populations.

## 3. R-1 availability verification

The postgres persist phase provisions a provider-owned certification
database (`postgres://127.0.0.1:5432/lattice_cert_443f6eee257f99c3`) —
provisioning succeeded this review (R-1 availability verified before
use). The verify phase disposes the database as its ratified
discipline; after disposal, further postgres probes correctly fail
(`SQLSTATE 3D000`) — the disposal behaviour was itself observed and is
consistent with the certification lifecycle.

**OBS-V01-C (recorded)**: because the postgres verify phase ran LAST
(per the mandated disposal discipline), post-verify CLI probes were
limited to filesystem and sqlite; postgres equivalence at the
production surface is carried by the pre-verify probe battery (all
byte-identical × 3) and by the 12/12 compare AGREE. Disposition:
RECORDED — sequencing discipline, not an evidence gap.

## 4. Determination

Three-way provider equivalence and restart equivalence are defensible.
Determinations VD-5 (Provider Equivalence Defensible) and the restart
component of VD-6 are carried in D-7/D-8.
