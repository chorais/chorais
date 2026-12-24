# F18-D2 — F:18 Charter and Workstream Map (F18-0)

- **Deliverable of:** AUTHORITY-ECOS-F-18-OPENING-01 — **Status:** COMPLETE (design-only)
- **Charter provenance:** TIER-1 instrument-as-charter-authority (OPENING-01 itself; no separate draft successor charter exists at opening — recorded honestly, not invented). SUCCESSOR_TRANCHE_CHARTER.md (DRAFT · NOT APPROVED) is superseded where OPENING-01 and its companion instruments differ.

## 1. Tranche identity

| Field | Value |
|---|---|
| Formal name | ECOS-F:18 — Trust, Secure Service Exposure & Distributed Registry Foundations |
| Directory of record | `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-18-Trust-Service-Registry/` |
| Tranche question | How does Lattice become a trusted, secured, network-accessible foundation for cross-system integration — without weakening governance, protected surfaces or accepted knowledge models? |
| Proof lineage | Tranche-15 Proof Of Existence → Tranche-16 Proof Of Operational Utility → Tranche-17 Proof Of Usability · Proof Of Trust → Tranche-18 Proof Of Secured Service & Distributed Trust (design-phase establishment this tranche) |
| Governing instruments | OPENING-01 + SECURITY-ADDENDUM-01 + REGISTRY-ADDENDUM-01 + CHECKLIST-01 + MSS-DIRECTION-01 + CLI-SEC-ASSESSMENT-01 |

## 2. Workstream map

| Workstream | Governing responsibility | F:18 classification | Released in F18-0 | Implementation phase (RESERVED) |
|---|---|---|---|---|
| **WS-S** | Identity, security, authority, delegation and Trust Fabric — principal/service identity, authn/authz, delegation and revocation, Service/System Trust, Trust Exchange, Lattice-to-Lattice Trust, Provider Trust, System Trust Policies, attestation and federation, secrets/keys/encryption, governance-evaluated authority, credential lifecycle | ESSENTIAL — design released / implementation reserved | Trust Fabric architecture, storage separation, credential lifecycles, service-account model, as-user contract (F18-D3) | F18-1 (identity, credentials, service accounts) · F18-2 (delegation, Trust Fabric) |
| **P5-R** | Secure Lattice service exposure — supported operations, API schemas, lifecycle and deployment, authn/authz integration, Layer-A admission preservation, typed errors and controlled disclosure, provenance, health/readiness, timeouts/cancellation/resource limits, version compatibility, safe recovery | ESSENTIAL — design released / implementation reserved; GOVERNANCE-GATED realisation | P5-R design + minimum secure-service contract MSS-01..10 (F18-D4) | F18-3 — blocked until the MSS contract is separately Authority-accepted |
| **WS-I** | ADR-governed Distributed Registry and bounded PoC Mesh — taxonomy and families, identity/naming, versioning, registration/discovery, deterministic resolution, cross-registry references, stale/conflicting records, revocation, provenance, trust and authorisation, cross-node communication, cross-system call semantics | ESSENTIAL — design released / implementation reserved | ADR-to-implementation matrix WSI-D1..D7 (F18-D5) | F18-4 — consumes accepted WS-S identity and trust contracts |
| **F18-X** | Cross-workstream integrated acceptance — real service, real authentication, real governance evaluation, provenance, refusal, revocation, bounded cross-node execution, typed failure attribution, safe partial failure | MANDATORY ACCEPTANCE GATE — NOT a fourth implementation workstream | Integrated acceptance specification (F18-D6) | F18-5 |

## 3. Phase map and release status

| Phase | Scope | Status at F18-0 |
|---|---|---|
| F18-0 | Architecture, contracts, dependency reconciliation, design | **RELEASED** (this execution) |
| F18-1 | Identity, credential and service-account foundations | RESERVED |
| F18-2 | Delegation and Trust Fabric | RESERVED |
| F18-3 | Secure Lattice service exposure | RESERVED — requires separate MSS-contract acceptance first |
| F18-4 | Distributed Registry and PoC Mesh | RESERVED — consumes accepted WS-S contracts |
| F18-5 | Integrated security, service and regression acceptance (F18-X) | RESERVED |

Sequencing rules (binding): WS-S minimum security contracts precede public service exposure; P5-R may proceed once the accepted minimum security contract permits it (advanced federation may follow); WS-I must consume accepted service identity and trust contracts; F18-X requires accepted predecessor capabilities; **each implementation phase requires its own Authority release; no automatic progression** (R-18-8). The Security Addendum permits bounded design-proposed overlap where dependencies allow (proposal in F18-D8).

## 4. Boundaries of record (OPENING-01 §6 — all preserved)

Not authorised by F:18: ECOS-G opening/implementation · Chorais/Python registry implementation · Chorais-to-Lattice knowledge-consumer implementation · ECOS-H transport expansion · ECOS-I Chorais-side identity/trust implementation · ECOS-J plugin formalisation · RC Mesh standardisation · new Chord grammar · unrelated Presence/Sutarti development · redesign of accepted Lattice knowledge models · new Engram semantics · protected-surface or security-policy changes. ECOS-G: NOT OPENED / NOT CHARTERED.

WS-I remit of record (Tranche-17 §51–54, preserved): "WS-I establishes the first proven integration model. Chorais validates. RC standardises."

## 5. Ownership model

Workstream-level design ownership sits with the executor under the governing instruments; no inherited concern's ownership is invented (R-18-9) — where a recorded owner does not exist, F18-D7 records OWNER DESIGNATION PENDING with a proposed destination. Workstream commissioning beyond F18-0 design requires per-phase Authority release (R-18-8).

## 6. Acceptance framework

- **26 opening gates** (F18-OPEN-01..16 + F18-SEC-OPEN-01..10) — dispositioned in F18-D9; GREEN requires 26/26 PASS with no material unresolved conflict; identified future implementation gaps acceptable when design and destination are complete.
- **12 CLI-SEC gates** (CLI-SEC-AC-01..12) — dispositioned in the CLI-SEC acceptance matrix.
- **Future implementation acceptance tests:** SEC-01..16 (security), DR-AC-01..16 (registry), TS-01..16 (test security) — specified in D3/D5/CLI-SEC-D6 respectively; NOT required to pass during F18-0.
