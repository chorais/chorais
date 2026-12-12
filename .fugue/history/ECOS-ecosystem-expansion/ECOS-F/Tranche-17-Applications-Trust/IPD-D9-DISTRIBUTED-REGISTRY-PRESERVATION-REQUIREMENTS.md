# IPD-D9 — Distributed Registry Preservation Requirements

> Commission: AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-DESIGN-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-DESIGN-01-DISPOSITION-01)

## 1. Question of record

What preservation requirements must future WS-I work (Distributed Registry, Cross-Node Resolution, Mesh Topology) satisfy (IPD-9) — without defining mesh behaviour?

## 2. Boundary of record

This deliverable defines **requirements on**, not **design of**, mesh behaviour. Mesh topology, federation semantics, node discovery, routing and cross-node addressability remain WS-I scope under the ratified charter (Lattice-first reference model; Chorais validation; RC Programme standardisation). This commission does not amend that ownership. What follows are the obligations Iceberg places on any future distributed preservation model.

## 3. Requirements of record

| ID | Requirement | Rationale of record |
|---|---|---|
| **DR-1** | **Node-authoritative custody.** Every node's Iceberg is authoritative for the chains admitted on that node; no cross-node model may create a second authoritative custody for the same chain identity. | Tombstones bind chain identity (DEL-4); a chain identity has exactly one custodian. |
| **DR-2** | **Chain-identity invariance across nodes.** Cross-node synchronisation or resolution must preserve chain identity and revision ordering bit-stably; federation may not re-chain, re-key or re-order history. | RR-PD-3 replayability is per-chain; re-chaining destroys equivalence. |
| **DR-3** | **Perpetual replay floor travels.** RP-1 obligations (Registry, Synthesis replay — IPD-D7) are per-node obligations that federation cannot dilute: each node's material must satisfy single-runtime replay equivalence before it participates in any cross-node model. | "Mesh replay obligations may not be weaker than single-runtime obligations." |
| **DR-4** | **Family-aware addressability must survive preservation.** Any future addressability scheme (e.g. `lattice://node/identifier` — preserved concept, UNDEFINED, not authorised for implementation) must address **archived** and **dark-tier** material as readily as active material; an address that cannot resolve to a tombstoned chain is not a valid address. | Resolution locates retired chains (realised doctrine); addressability inherits that duty. |
| **DR-5** | **Preservation catalogue portability.** The Preservation Catalogue (IPD-D3 §6) must be expressible at a wire-grade, language-neutral boundary so cross-node rehydration requests can be formed and verified without Go-runtime assumptions. | Cross-runtime integration is a first-class programme concern (SCD-PD-4); Chorais↔Lattice is the sanctioned channel pattern (OSSD-PD-2). |
| **DR-6** | **Truth-kind framing travels.** PD-IPD-6a (historical truth disclosed, not served) holds at every node and across every cross-node read: a federated read may not merge historical truth into current truth at any hop. | SP-4 and PD-IPD-6a are runtime-wide postures, not node-local conveniences. |
| **DR-7** | **Terminality is global.** DEL-3 terminality of a retired chain is recognised by every participating node; no federation mechanism may resurrect or re-admit a retired chain identity. | Terminality is a lifecycle invariant; distribution cannot soften it. |
| **DR-8** | **Fail closed across the boundary.** Cross-node rehydration/replay failures disclose as typed failures (UNRECOVERABLE / DENIED / INVALID) at the requesting node; partial cross-node results are disclosed as PARTIAL with per-node omission lists. | SP-5; IPD-D4 outcome model. |
| **DR-9** | **Trust seams at every preservation boundary.** Any future cross-node preservation access passes the TS-1..TS-4 fail-closed seams (Principal, Authentication, Authorisation, Audit) once WS-S realises them; pre-WS-S, cross-node preservation access is out of scope by AG-4, not merely unimplemented. | Trust seam inventory of record (SCD disposition); fail-closed-by-default guidance. |
| **DR-10** | **Cross-node replay equivalence is a WS-I acceptance gate input.** Whatever verification semantics WS-I defines for cross-system replay must consume the replay-equivalence doctrine defined here (variance NONE) rather than inventing a weaker one. | WS-I consumes P5-D contracts and accepted doctrine; it may not redefine semantics (ratified charter). |

## 4. What this commission does NOT determine

- No mesh topology, routing, or node-discovery semantics.
- No addressability syntax or scheme (concepts preserved, UNDEFINED).
- No federation protocol, replication model, or synchronisation policy.
- No cross-node trust model (WS-S owns trust; ECOS-I owns identity expansion).

## 5. Determination

Ten distributed-registry preservation requirements (DR-1..DR-10) are entered as the preservation floor for future WS-I work. IPT-8 satisfied (requirements available for future WS-I work); AC-IPD-8 and AC-IPD-13 satisfied; WS-I and Trust ownership unamended.
