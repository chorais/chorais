# WSG-SR5 — Registry Storage Analysis

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-01 (§10 storage assessment; §11 architecture questions AR-1..AR-5; §13 WSG-SR5)
> Workstream: T17-W1 WS-G · Date: 2026-12-10 · Status: EXECUTED — ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-01-DISPOSITION-01)
> Accepted-baseline rule: WSG-D2 store-class findings are authoritative and applied, not reopened.
> Evidence discipline: Fact = verified; Inference = derived; confidence HIGH (~87%).

## 1. Store-class suitability for registry duties (commission §10)

| Store | Verdict for registry duties | Reasoning of record |
|---|---|---|
| **Filesystem** | **Conditionally Suitable** | **Fact:** realised provider (CLI default); the registry operates over it today. Suitable within the single-operator/single-lattice posture and as a dissemination-payload medium (export packages, exchange copies — WSG-D2 fs row). Unsuitable-shape when concurrent operational writers or networked multi-service fan-in appear: no query engine, no multi-connection concurrency. |
| **SQLite** | **Conditionally Suitable** | **Fact:** realised provider (modernc.org/sqlite, pure-Go, zero-op). Single-writer/many-reader transactional shape matches the Phase-1 read-plane service and the single-authoritative-writer governance posture exactly (WSG-D2 sqlite row: "single-owner natural"). Becomes the wrong shape only where concurrent operational writers or networked multi-service consumption exist (AR-2). |
| **Postgres** | **Suitable** (for multi-service operational deployment) | **Fact:** realised provider (`internal/store/postgres`, documented `docs/providers/postgres.md`); WSG-D2 names Postgres as the natural RegistryHub canonical-definition store — "multi-connection natural — concurrent governed writers behind one authoritative boundary". Networked, concurrent readers/writers, mature operations. |
| **Future store classes** | Assessed as candidates only | WSG-D2 future-classes row; no assumption adopted (WS-G commission §10 non-goal posture, honoured). |

**Fact (gating portability):** Registry Mode gating is realised by the additive
repository layer, not by any raw provider — all three providers declare
`SupportsRegistryMode: false` and RM-1/RM-2 gates are applied by
`internal/registry`'s repository layer (`ECOS-F:11 RM-4` comments in each
provider; `internal/registry/registry.go:68–71`). **Inference:** governance
portability across store classes is therefore structural, and a store migration
changes the engine, never the discipline.

## 2. AR-1 — Can RegistryHub operate on filesystem storage?

**Yes — it does today.** **Fact:** `registryCommand` opens
`invocation.ProviderSpec{Name: "filesystem"}` by default and constructs the
registry over it (`cmd/lattice/registry.go:55–66`); the SDK facade and all 41
acceptance tests exercise the filesystem estate. Suitable within the
single-operator posture and for dissemination payloads; conditionally suitable
only in the senses of §1.

## 3. AR-2 — At what point does SQLite become insufficient?

**Inference of record, from the realised capability model (WSG-D2 sqlite row):**
SQLite becomes insufficient for registry duties when **any** of the following
holds:

1. **Concurrent writers appear** — sqlite admits exactly one writer; two
   steward processes admitting definitions concurrently is past its boundary.
2. **Networked multi-service consumption appears** — the registry is consumed
   by Synthesis/Perspective/Goal/Strategy/Capability resolution across
   services (WSG-D1 #6 fan-in); a networked fan-in needs a networked store.
3. **Write fan-in grows beyond local-operator scale** — the WSG-D2 named
   Postgres trigger: "RegistryHub's definition fan-in".

Until one of those holds, sqlite is not merely workable but the *natural*
single-node shape (single authoritative writer, cheap reads, zero-op).

## 4. AR-3 — Which registry functions strongly prefer Postgres?

**Inference of record:**

- **Concurrent definition writes at operational scale** (single-writer storage
  serialises steward fan-in; postgres does not).
- **Multi-service read fan-in at scale** — networked consumers
  (Synthesis/Perspective/Discovery resolution) rather than single-node CLI/SDK.
- **Reconcile/Audit at operational scale** — estate-wide scans benefit from a
  query engine and concurrent scan capacity.
- **Any future Registry Write API (OUTCOME-C)** — service-scale write surfaces
  imply networked multi-connection storage behind the authoritative boundary.

**Fact:** no registry *function* requires Postgres semantically — the operation
set is provider-portable (§1 gating portability); the preference is operational,
not doctrinal.

## 5. AR-4 — Where should dissemination occur?

**At the exchange/locality boundary, never inside the authoritative store
(accepted doctrine, WSG-D2 §1).** Applied to the registry:

- `registry export` produces the dissemination payload (revision-stamped,
  tombstones included) — the *source side* of dissemination, already realised.
- Disseminated copies live as exchange-mode deliveries (F:11 §14), local
  definition caches (F:12.4 posture — speed only, no governance participation),
  and subscription-delivered copies (F:11 §16) — each disclosing its register
  revision (WSG-SR4 §4 condition 1).
- The authoritative registry estate never *becomes* dissemination.

## 6. AR-5 — What remains authoritative: the Registry or RegistryHub?

**The Registry. RegistryHub is a steward, never the authority.**

- **Doctrine of record (commission §5):** RegistryHub is a Runtime Realisation
  of Registry Capabilities, not a replacement for Registry Architecture; the
  Registry is defined by ADR-0151..0159 and the accepted registry estates.
- **Fact:** the registry surface resolves against primary repository truth at
  read time and holds no mutable state of its own (SI-1) — it *has* nothing to
  be authoritative *about*; it *serves* the authority of the estate.
- Full analysis: WSG-SR6.

## 7. Storage verdict of record

| Question | Verdict |
|---|---|
| Filesystem for registry duties | **Conditionally Suitable** (single-operator posture; dissemination payloads; today's default — operational) |
| SQLite for registry duties | **Conditionally Suitable** (natural single-node shape until concurrent writers / networked fan-in) |
| Postgres for registry duties | **Suitable** (multi-service operational deployments; the WSG-D2 named canonical-definition store) |
| Which store is *required*? | **None** — governance is provider-portable by construction (repository-layer Registry Mode); store choice follows scale posture, per WSG-D2's responsibility-property finding |
