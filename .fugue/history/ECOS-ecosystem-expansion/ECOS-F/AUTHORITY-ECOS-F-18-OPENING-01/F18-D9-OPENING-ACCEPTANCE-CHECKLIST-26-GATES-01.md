# F18-D9 — Complete 26-Gate Opening Acceptance Checklist, Preservation and Recording Evidence (F18-0)

- **Deliverable of:** AUTHORITY-ECOS-F-18-OPENING-ACCEPTANCE-CHECKLIST-01 — **Status:** DISPOSITIONED.
- **Recording format per gate (CHECKLIST-01):** Status (PASS/PARTIAL/FAIL/BLOCKED) · Exact evidence · Observed finding · Remaining gap · Proposed owner/destination · Required next action.
- **GREEN rule:** all 26 PASS, no material unresolved conflict. An identified future implementation gap is acceptable when the design and its disposition are complete. GREEN does not authorise implementation.

## Part 1 — Core opening gates (F18-OPEN-01..16)

**F18-OPEN-01 — F:17 closure and preservation verified — PASS**
Evidence: `717120cd` (F17-CL-01..12 12/12 PASS) + review `16836734` ACCEPTED GREEN; lattice `d50c2f8` == `ecos-f17-wsg-accepted-preservation-baseline` unchanged. Observed: closure chain intact. Gap: none. Owner/destination: —. Next action: none.

**F18-OPEN-02 — WS-S charter reconciled — PASS**
Evidence: WS-S F:15 remit (Service/System Trust, Trust Exchange, Lattice-to-Lattice, Provider Trust, System Trust Policies, attestation, federation, secrets/keys/encryption, governance-evaluated authority) reconciled against OPENING-01 §3.1 and the Security Addendum in F18-D3 §5/§6. Observed: full remit carried; attest-never-grant preserved. Gap: none at design level. Destination: WS-S F18-1/F18-2. Next action: Authority release decisions.

**F18-OPEN-03 — WS-I charter reconciled — PASS**
Evidence: WS-I ratified charter (Distributed Registry · PoC Mesh · Cross-System Call Semantics; ownership triangle of record) reconciled against OPENING-01 §3.3 + Registry Addendum in F18-D5 §1–§2. Observed: ADR-0151..0159 all inventoried (WSI-D1). Gap: none. Destination: WS-I F18-4. Next action: disposition U-1..U-4 before F18-4.

**F18-OPEN-04 — P5-D/P5-R boundary verified — PASS**
Evidence: P5-D accepted (SCD-D1..D10); P5-R governance-gated/unimplemented; boundary and seven forward gates recorded in F18-D4 §1 (R-18-7). Observed: boundary preserved, not merged. Gap: realisation gap only (reserved by design). Destination: F18-3. Next action: MSS acceptance then F18-3 release decision.

**F18-OPEN-05 — Trust Fabric architecture mapped — PASS**
Evidence: F18-D3 §5 six trust layers mapped over ADR-0157 TR-LAYER-1 with existing accepted contracts (declared identity, PS-3/PS-4, operator authority records, Layer-A gate) as substrate. Observed: no blank-slate redesign. Gap: realisation reserved. Destination: F18-1/F18-2. Next action: release decisions.

**F18-OPEN-06 — Minimum secure-service contract identified — PASS**
Evidence: MSS-01..MSS-10 fully specified in F18-D4 §2; acceptance-rule readiness assessed MET per MSS-DIRECTION-01 §3 in F18-D4 §3. Observed: contract returned for separate Authority acceptance; P5-R correctly still blocked (R-18-1). Gap: acceptance itself (Authority act, not a design gap). Destination: Authority review. Next action: accept/amend the MSS contract.

**F18-OPEN-07 — Registry/PoC Mesh scope bounded — PASS**
Evidence: F18-D5 §7 bounded F18-4 scope with explicit exclusions (no consensus, no replication, no failover, no ECOS-wide standardisation, no orchestration). Observed: exclusions verbatim from OPENING-01 §3.3. Gap: none. Destination: F18-4 commission. Next action: separate release.

**F18-OPEN-08 — F18-X acceptance scenario specified — PASS**
Evidence: F18-D6 flagship 10-step scenario + matrix; real service/evaluator mandatory; fakes prohibited. Observed: scenario is acceptance-future, correctly not executed now. Gap: execution reserved for F18-5. Destination: F18-5. Next action: per-phase releases.

**F18-OPEN-09 — DP/ISR/DR/CF-PFR obligations mapped — PASS**
Evidence: F18-D7 inheritance register — ISR-1..5 → WS-S; CF-PFR-1 → WS-S+Pathfinder; DR-1..10 → WS-I; DP-6/DP-10, DP-4, X-5/X-6/G1, CF-WSG-4/5, CF-LRV2-1..3, MVP successors, FCQR all mapped with source/status/destination/dependency/evidence. Observed: no concern retired or activated; owners not invented. Gap: OWNER DESIGNATION PENDING on several rows (explicitly recorded, not silently assigned). Destination: per-phase commissions. Next action: owner designation at commissioning.

**F18-OPEN-10 — ECOS-G/H/I/J and RC boundaries preserved — PASS**
Evidence: OPENING-01 §6 exclusions preserved verbatim in F18-D7 §2; ECOS-G NOT opened/chartered; no consumer/provider/transport/identity/plugin/standardisation work initiated. Observed: no boundary crossed. Gap: none. Destination: —. Next action: none.

**F18-OPEN-11 — Protected surfaces and pauses preserved — PASS**
Evidence: thirteen standing pauses UNLIFTED (inventory of record; #9 protects `docs/adr/` etc.); no protected-surface or pin touched in this execution; lrv protected-asset regime untouched. Observed: zero protected writes. Gap: none. Destination: binding on all future phases. Next action: none.

**F18-OPEN-12 — Bounded milestones and Authority STOP recorded — PASS**
Evidence: F18-D8 phase proposals each independently releasable with prerequisites; STOP-at-Authority-review recorded in session §1, TRANCHE_OPEN_SUMMARY §7, and this return. Observed: no automatic progression mechanism proposed. Gap: none. Destination: Authority review. Next action: release decisions.

**F18-OPEN-13 — Accepted Distributed Registry ADR inventory complete — PASS**
Evidence: F18-D5 §2 WSI-D1 — ADR-0151..0159 each with binding requirement; CONV-01..05 and ADR-0100/0101/0103/0104 recorded as also binding; no ADR omitted or treated as superseded. Observed: 9/9 registry ADRs inventoried. Gap: none. Destination: WS-I design of record. Next action: none.

**F18-OPEN-14 — Taxonomy/family coverage mapped — PASS**
Evidence: F18-D5 §3 WSI-D2 — nine accepted family contracts mapped to realisation status and F:18 obligations; register.yaml r18 mutation discipline preserved. Observed: no family silently extended. Gap: none. Destination: F18-4. Next action: ADR-0158 governance for any future family change.

**F18-OPEN-15 — Go/Python language-neutral contract specified — PASS**
Evidence: F18-D5 §6 WSI-D4 — typed wire contracts, cross-application conformance fixtures, Python conformance tests specified (implementation ECOS-G); DR-AC-12/13/14 adopted. Observed: `lattice://` kept illustrative. Gap: Python implementation (ECOS-G, by design). Destination: F18-4 fixtures; ECOS-G consumption. Next action: none this phase.

**F18-OPEN-16 — ECOS-F/G interoperability boundary established — PASS**
Evidence: F18-D5 §6/§9 — F:18 delivers Go-side foundation + language-neutral contracts; ECOS-G implements Chorais/Python consumption; F:18 must not claim integration from wire-contract conformance alone. Observed: boundary explicit. Gap: none. Destination: ECOS-G (future). Next action: none.

## Part 2 — Security and Identity gates (F18-SEC-OPEN-01..10)

**F18-SEC-OPEN-01 — Identity/authority/knowledge storage separation — PASS**
Evidence: F18-D3 §2 three-store model with access-path rules and mandatory rules (credentials never in knowledge/Engrams; roles never inferred from knowledge; provenance principal-IDs only; deletion preserves provenance). Observed: separation designed at contract level; no store implementation exists yet. Gap: realisation (SEC-16, F18-1). Destination: F18-1. Next action: release decision.

**F18-SEC-OPEN-02 — Password hashing, salting and migration policy — PASS**
Evidence: F18-D3 §3.1 — Argon2id, unique random salts, versioned work factors, configurable, safe migration, constant-time verification, no reversible storage/logging; pepper only via secrets-management (D-1). Observed: risk-based expiry, no arbitrary forced rotation. Gap: implementation (SEC-01/02). Destination: F18-1. Next action: release decision.

**F18-SEC-OPEN-03 — Reset and recovery policy — PASS**
Evidence: F18-D3 §3.1 policy surface — creation, change, forgotten-password reset, compromise response, recovery, lockout/abuse protection, session invalidation on reset, legacy-hash migration. Gap: implementation (SEC-03). Destination: F18-1. Next action: release decision.

**F18-SEC-OPEN-04 — API-key/PAT lifecycle — PASS**
Evidence: F18-D3 §3.2 — secure generation, verifier-only storage, reveal-once, explicit scopes, governed expiry, bounded-overlap rotation, revocation, audit attribution, no disclosure via logs/errors/provenance/replay; PAT-as-delegated-credential intersection rule. Gap: implementation (SEC-04/05). Destination: F18-1. Next action: release decision.

**F18-SEC-OPEN-05 — Service-account model — PASS**
Evidence: F18-D3 §3.3 — first-class principals (stable identity, accountable owner, purpose, capabilities, credential lifecycle, suspension/revocation, audit attribution); preference for workload identity/short-lived credentials; not user records with naming conventions. Gap: implementation (SEC-06). Destination: F18-1. Next action: release decision.

**F18-SEC-OPEN-06 — Direct/delegated as-user execution — PASS**
Evidence: F18-D3 §4 two-mode model + Chorais as-user field schema; critical impersonation rules (service-owned keys cannot impersonate arbitrary users; delegation separately validated; no silent permission substitution). Gap: implementation (SEC-07/08). Destination: F18-2. Next action: release decision.

**F18-SEC-OPEN-07 — Effective-authority and revocation rules — PASS**
Evidence: F18-D3 §5 — end-to-end delegation-chain validation, expiry at every hop, revocation cascade, authority intersection at decision time (never cached across revocation points); default-deny. Gap: implementation (SEC-09/13). Destination: F18-2. Next action: release decision.

**F18-SEC-OPEN-08 — Secrets management and audit boundaries — PASS**
Evidence: F18-D3 §3.4 — dedicated secrets-management boundary (concrete system selection = F18-1 implementation decision requiring its own release); credential-event audit in the audit boundary, never knowledge storage. Gap: implementation (SEC-11/12). Destination: F18-1/F18-2. Next action: release decision.

**F18-SEC-OPEN-09 — WS-B-3 and governance contracts preserved — PASS**
Evidence: WS-B-3 M-B3-1..6 PASS (foundation-only, no authentication by design) preserved as authoritative; PB-2/PB-3, PS-3/PS-4, operator authority records, Layer-A gate (ADR-0157) reconciled as substrates in F18-D3 §1, not replaced. Observed: no contract rewritten. Gap: none. Destination: —. Next action: none.

**F18-SEC-OPEN-10 — SEC-01..SEC-16 implementation tests specified — PASS**
Evidence: F18-D3 §7 full SEC-01..16 specification with per-test design source and F:18 destination. Observed: future implementation tests — correctly not executed now. Gap: none. Destination: F18-1/F18-2/F18-3. Next action: none.

## Part 3 — Aggregate disposition

| Aggregate | Count | Result |
|---|---|---|
| Core opening gates PASS | 16/16 | PASS |
| Security & Identity gates PASS | 10/10 | PASS |
| **Total opening gates** | **26/26** | **GREEN (design-level)** |

Material unresolved conflicts: **ZERO.** Future implementation gaps identified are all explicitly classified and routed (F18-1..F18-5, destinations recorded per gate) — acceptable under the CHECKLIST-01 recording format. **GREEN does not authorise implementation: F18-1..F18-5 remain RESERVED; P5-R remains blocked pending separate MSS acceptance; no product, CLI, test-framework, security-policy or protected-surface change has been made.**
