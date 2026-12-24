# ECOS-F17-WSS-F18-BOUNDARY-01

**Instrument:** AUTHORITY-ECOS-F-17-STATE-OF-PLAY-AND-CLOSURE-REMAINDER-ASSESSMENT-01 (Instrument C)
**Deliverable:** EF-D4 — WS-S and ECOS-F:18 boundary assessment
**Authority:** figurativelycthulhu · **Executor:** Zed (FM-M7 Fugue-Fast)
**Status:** EVIDENCE-ONLY · VERIFIED AGAINST RECORDED PROGRAMME CORPUS
**Date:** 2026-12-24

## 1. WS-S Original Remit (verified against the scoping declaration)

Source: `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/AUTHORITY-ECOS-F-15-WS-S-SCOPING-DECLARATION-01.md`

| Section | Verified content |
|---|---|
| §2 Scope | Trust Fabric, Identity, Authentication, Authorisation, RBAC, Service Trust, Secrets, Keys, Encryption, Federated Trust |
| §3 Explicit Boundary | WS-S does not absorb application/runtime-surface work owned by WS-G; boundaries preserved |
| §4 Foundation Constraint | WS-S realises trust foundations on accepted programme foundations |
| §5 Retrofit Prevention Rule | No retroactive fitting of trust capabilities onto unauthorised surfaces |
| §6 Authority Intent | Trust Fabric realisation is deliberate, governed WS-S work |

## 2. WS-S Implementation and Acceptance State

| Dimension | Verified state |
|---|---|
| Implementation | **NONE.** No WS-S runtime capability exists in Lattice. No authentication, authorisation, identity-contract, RBAC, secrets, keys, encryption or federated-trust realisation is present in the accepted codebase (`cmd/`, `sdk/`, `internal/` — verified 2026-12-24; grep for server/listen surfaces matches only LLM-provider endpoints, which are not trust surfaces) |
| Acceptance state | WS-S status of record: **ACTIVE · UNCOMMENCED** |
| Routing | **ECOS-F:18** by the ratified ECOS-F:15→F:17 preservation/transition baseline (RATIFICATION-01, scoping declaration SD-2). **ECOS-F ownership retained** — no transfer to ECOS-I is authorised or recorded |
| Tranche | ECOS-F:18 — **NOT OPENED**. WS-S activation is not authorised under Instrument C |

## 3. Governing Transfer Verification

The transfer of WS-S Trust Fabric realisation to ECOS-F:18 is **verified and intact**:

- RATIFICATION-01 SD-2 records the routing decision.
- The CLOSURE-ASSESSMENT-DISPOSITION-01 (§4 AD-DP-2) explicitly confirmed the federation-trust classification correction "does not alter WS-S ownership of Trust Fabric realisation".
- The POST-BASELINE-PRESERVATION act (§13) re-confirms WS-S/Trust Fabric and WS-I concerns as future ECOS-F work and states "No future workstream is authorised to commence through this preservation act".
- Instrument B (EF-R-04) preserved the WS-G/WS-S boundary at resumption.

## 4. WS-S Dependencies on WS-G (verified)

| Dependency | Source | State |
|---|---|---|
| Iceberg → WS-S security requirements (ISR-1..5) | IPD-D10 (Iceberg design disposition) | Recorded and routed; consumed in ECOS-F:18 |
| Trust matrix for surface exposure | OSSD-D5 (operator surface design) | Recorded; trust dimensions unimplemented pending WS-S |
| Historical-access documentation | FUTURE-DOC-DP-6 | Preserved, consumer WS-S, ECOS-F:18; no pre-emptive documentation of unimplemented trust behaviour |
| Security and federation status wording | FUTURE-DOC-DP-10 | Preserved, ECOS-F documentation owner + WS-S, ECOS-F:18 alignment |
| Pathfinder follow-up | CF-PFR-1 | Routed to WS-S |
| Trust classification of record | AD-DP-2 correction | Layer-A Admission Gate REALISED; Federated Trust NOT YET REALISED |

## 5. Required Security/Identity/Provenance Contracts Before ECOS-G

The following contracts are **identified but not designed or realised** (this is expected — they are WS-S realisation content, ECOS-F:18):

- Client/service identity contract and identity lifecycle.
- Authentication enforcement (valid/invalid identity behaviour).
- Authorisation enforcement (allowed/denied access).
- Admission policy at service exposure (beyond the realised Layer-A admission gate).
- Provenance actor-attribution extension beyond the realised journal source-attribution.
- Error-disclosure policy at network exposure.
- Federated trust (explicitly NOT REALISED of record).
- Secrets, keys, encryption handling.

Provenance baseline already present and accepted: `internal/journal/` source attribution (journal.go, builder.go) — verified live. Admission baseline already present and accepted: Layer-A admission gate (`internal/repository/layer.go` + certify.go/chains.go) — verified live. These are foundations WS-S will extend, not substitute.

## 6. WS-I Boundary (adjacent, verified)

WS-I is also routed to ECOS-F:18 under its ratified charter (session-log §51–54): **ECOS-F WS-I** owns Initial Distributed Registry, Proof-of-Concept Mesh and Cross-System Call Semantics. Historical references assigning mesh realisation to ECOS-I are interpreted through the ratified charter per CLOSURE-ASSESSMENT-DISPOSITION-01 §7. ECOS-I (Chorais Identity & Trust) remains unchanged. Future ECOS-wide mesh standardisation remains reserved to the RC Programme.

## 7. Negative Verification

- No WS-S capability is claimed as realised anywhere in the accepted corpus (WSG-N7 recorded 10/10 PASS at closure assessment).
- No pre-emptive trust documentation exists in the published website corpus (AD-DP-2 correction verified in the deployed documentation).
- Nothing in Instrument C opens ECOS-F:18 or activates WS-S.

## 8. Boundary Conclusion

The WS-S → ECOS-F:18 boundary is **correctly recorded, correctly routed and intact**. WS-S remains uncommenced, ECOS-F-owned, ECOS-F:18-executed. The transfer carries a complete dependency set (ISR-1..5, OSSD-D5 trust matrix, DP-6/DP-10, CF-PFR-1). No work is incorrectly assumed complete. This is a successor dependency of ECOS-F:17 closure, not a blocker.
