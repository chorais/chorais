# F18-D5 — WS-I ADR-Governed Distributed Registry, Taxonomy and Interoperability Design (F18-0)

- **Deliverable of:** AUTHORITY-ECOS-F-18-OPENING-01 §3.3; implements AUTHORITY-ECOS-F-18-DISTRIBUTED-REGISTRY-ADR-AND-INTEROPERABILITY-ADDENDUM-01 (WSI-D1..WSI-D7)
- **Status:** COMPLETE (design-only). Contains WSI-D1..D7 as §2..§8. Implementation RESERVED (F18-4).

## 1. Architectural authority statement (R-18-3)

The accepted Distributed Registry ADR architecture is authoritative. The existing Go implementation (`internal/registry`, `resolve.go`, `family.go`, `internal/registryseam`, 9 family contracts at `contracts/families/`, `contracts/register.yaml` revision 18) is the realisation substrate. No simplified node-discovery registry may replace it; no competing taxonomy may be introduced (DR-AC-15).

## 2. WSI-D1 — Accepted ADR inventory and binding requirements

| ADR | Subject (accepted) | Binding requirement for WS-I |
|---|---|---|
| ADR-0151 | Registry identity | Canonical resource identity preserved across nodes; identity not implementation-language-bound (DR-AC-02/05) |
| ADR-0152 | Addressability (authority-anchored layered, O-4) | Address grammar anchored in authority layers; the illustrative `lattice://engrams/<name-or-id>` remains NON-NORMATIVE — no final syntax authorised this tranche |
| ADR-0153 | Resolution semantics (RG-1..5; silent fallback ELIMINATED) | Deterministic resolution; ambiguity and absence fail explicitly — NEVER silent fallback (DR-AC-04/07) |
| ADR-0154 | Overlay | Overlay/precedence semantics of registry layers preserved in multi-registry resolution |
| ADR-0155 | Federation (RG-6; Replica Equality REJECTED) | Registry federation follows RG-6; replica-equality semantics remain rejected — no replication shortcut |
| ADR-0156 | Discovery | Node/service discovery bounded to PoC Mesh scope; discovery results are governed records, not free-form endpoints |
| ADR-0157 | Trust (TR-LAYER-1: Layer A/B) | Resolution and cross-node operations pass Layer-A admission; Layer-B cross-node trust consumed from WS-S contracts (never self-invented) |
| ADR-0158 | Family governance (TM-1/FM-7) | Registry families governed per TM-1/FM-7; family catalogue changes require governed process, not ad-hoc extension |
| ADR-0159 | Family federation (structural-only; cross-level references) | Cross-family/cross-level references structurally bounded; no semantic merging across levels |

Also binding: CONV-01..05 (ADR-0145..0149 convergence decisions) and foundational ADR-0100/0101/0103/0104.

## 3. WSI-D2 — Taxonomy and registry-family coverage matrix

The nine accepted family contracts (`contracts/families/`) are the taxonomy of record. Coverage:

| Registry family (of record) | Existing Go realisation | F:18 obligation |
|---|---|---|
| Engrams family | registry/family realisation present | Preserve; PoC Mesh cross-node resolution extends it |
| Relationship family | present | Preserve |
| Tension family | present | Preserve |
| Understanding family | present | Preserve |
| Exchange family | present | Preserve; trust seams integration |
| Registry-meta / governance families | present | Preserve; ADR-0158 governance applies |
| Diagnostic family | P5-D CF-2 designed | P5-R service surface |
| Discovery family | ADR-0156 realisation | PoC Mesh bounded extension |
| (further families per `contracts/register.yaml` r18) | present | No new family without governed ADR-0158 process |

Unresolved implementation choices are identified per §8 (decision register) and must be dispositioned before F18-4 release — none silently (R-18-3).

## 4. WSI-D3 — Canonical identity, naming and resolution contract (design)

- **Canonical resource reference:** stable identity triple of record — (authority namespace, registry family, resource identity). The illustrative `lattice://engrams/<name-or-id>` demonstrates intent only; the normative grammar remains governed by ADR-0151/0152 and must be finalised through explicit disposition before F18-4 (listed in the decision register).
- **Naming rules:** names resolve deterministically within (namespace, family); ambiguity is a first-class outcome (AMBIGUOUS, per the accepted P5-D wire spec and ADR-0153 RG-1..5).
- **Resolution semantics:** registry-family resolution → cross-registry references resolve deterministically (ADR-0154 overlay + ADR-0159 cross-level rules) → unknown/ambiguous/revoked/stale fail explicitly — silent fallback ELIMINATED (ADR-0153; DR-AC-07/10).
- **Versioning and compatibility:** registry records carry version + compatibility constraints (DR-AC-06); `contracts/register.yaml` revisions remain the governed mutation path.
- **Provenance:** every registration/resolution retains provenance (DR-AC-08) referencing principals per the F18-D3 provenance rules.

## 5. WSI-D5 — Trust, provenance and cross-node authorisation dependencies

WS-I consumes accepted WS-S contracts (R-18-1): registry principal identity and service identity (MSS-01) · authority evaluation for registration/discovery operations (MSS-03) · trust establishment and revocation for cross-node communication (F18-D3 §5 Lattice-to-Lattice Trust + ADR-0157 Layer-B) · delegation for cross-system calls (MSS-07) · actor attribution for every registry mutation and governed resolution (MSS-06). Cross-system call semantics: every cross-node operation carries authenticated caller, acting principal, governance decision, source attribution; cross-node failures are typed with failure attribution (F18-X requirements). Revoked/stale registrations are rejected at admission (DR-AC-10); cross-tenant/system authority confusion fails closed (SEC-13/DR-AC-09).

## 6. WSI-D4 — Language-neutral Go/Python interoperability contract (design)

- The Go implementation exposes a **language-neutral contract surface**: typed wire contracts for registration, resolution, reference, and revocation — identical to the P5-D wire discipline (explicit FOUND/NOT_FOUND/AMBIGUOUS/INVALID plus governance-refusal types), serialisable without Go-specific semantics (DR-AC-13).
- **Cross-application conformance fixtures:** canonical fixtures (identity samples, family records, ambiguous/unknown/revoked/stale cases, version-incompatibility cases) defined once and consumable by any language — the conformance harness for future Python tests (DR-AC-12/14).
- **Python consumer stance (design only):** Python conformance tests are SPECIFIED (fixtures + expected behaviours); implementation and full Chorais-side integration remain ECOS-G obligations. F:18 must not claim Chorais/Lattice integration from wire-contract conformance alone (REGISTRY-ADDENDUM-01 §5).
- **Stability rules:** stable identity across nodes (DR-AC-05); version negotiation at the contract surface (aligned with MSS-09); unknown/unsupported contract versions fail explicitly, never downgrade silently.

## 7. WSI-D6 — Bounded Go implementation and PoC Mesh milestone proposal

Proposed F18-4 scope (RESERVED — release requires separate Authority act):

1. **Registry service exposure:** expose registry read/resolve operations through the P5-R service surface (consumes accepted MSS contract — never a parallel transport).
2. **Two-node PoC Mesh:** a minimal two-node deployment demonstrating registration on one node and governed resolution on another (DR-AC-11); cross-node calls authenticated and attributed; partial network failure handled typed (F18-X scenario); revocation propagates between nodes (DR-AC-10).
3. **Bounded exclusions (scope limit preserved):** no general-purpose distributed consensus, no global registry replication, no arbitrary-node automatic failover, no ECOS-wide Mesh standardisation, no general provider orchestration (OPENING-01 §3.3 scope limit; RC reserved).
4. **Realisation discipline:** ADR-0158 governance for any family-catalogue interaction; register.yaml revision discipline; protected surfaces and standing pauses unmodified.

## 8. Decision register — unresolved ADR-implementation choices (must be dispositioned before F18-4)

| # | Unresolved choice | Source ADR | Disposition requirement |
|---|---|---|---|
| U-1 | Final canonical reference grammar (normative form of the `lattice://` intent) | ADR-0151/0152 | Explicit disposition; no silent choice; illustrative form remains non-normative |
| U-2 | Cross-node transport instantiation for the PoC Mesh (within P5-R accepted transport posture) | ADR-0157 + MSS-DIRECTION | Must align with the accepted minimum secure-service contract |
| U-3 | Node identity issuance vs declaration for Mesh nodes | ADR-0151 + F:15 attest-never-grant | Must preserve attest-never-grant; governance decides authority |
| U-4 | PoC Mesh trust-establishment handshake mechanics | ADR-0155/0157 | Bounded PoC only; no federation shortcut (RG-6; Replica Equality stays REJECTED) |

## 9. WSI-D7 — Cross-application acceptance specification (summary)

DR-AC-01..DR-AC-16 adopted verbatim as the future WS-I implementation acceptance matrix (REGISTRY-ADDENDUM-01 §4). F:18 realisation distinction: Go-side registry functionality demonstrated through real implementation tests; cross-application compatibility established through language-neutral contract fixtures; Python consumer tests specified and, where feasible, validated through a minimal conformance harness; full Chorais-side Python integration remains an ECOS-G delivery obligation.

## 10. Verdict

WS-I design is **COMPLETE at F18-0 level**: ADR inventory complete (WSI-D1), taxonomy mapped (WSI-D2), identity/naming/resolution contract specified (WSI-D3), interoperability contract specified (WSI-D4), trust dependencies mapped to accepted WS-S contracts (WSI-D5), bounded F18-4 proposal recorded (WSI-D6), acceptance matrix adopted (WSI-D7). Four unresolved implementation choices are explicitly dispositioned-pending in the decision register — none silent. No registry code, family contract, register.yaml revision or protected surface was or may be changed by this design.
