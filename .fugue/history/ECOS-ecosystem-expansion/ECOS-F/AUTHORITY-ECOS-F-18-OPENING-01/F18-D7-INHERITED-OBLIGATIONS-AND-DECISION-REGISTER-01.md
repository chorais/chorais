# F18-D7 — Inherited Obligations, Successor Boundaries and Decision Register (F18-0)

- **Deliverable of:** AUTHORITY-ECOS-F-18-OPENING-01 §5 — **Status:** COMPLETE. No concern silently retired or activated; no ownership invented (R-18-9).

## 1. Inheritance register

| Concern | Original source | Current status | F:18 destination | Dependency | Required acceptance evidence | Owner |
|---|---|---|---|---|---|---|
| WS-S ratified remit (F:15 scoping: Service/System Trust, identity, authn/authz, delegation, attestation, federation, secrets/keys/encryption, governance-evaluated authority) | ECOS-F:15 WS-S charter + F:17 routing | PRESERVED — design released in F:18 | WS-S (F18-1/F18-2) | Minimum secure-service contract acceptance gates F18-3 | SEC-01..16 implementation tests | OWNER DESIGNATION PENDING (proposed: WS-S F18-1 commission) |
| WS-I ratified charter (Distributed Registry · PoC Mesh · Cross-System Call Semantics) | Tranche-17 §51–54 + F:17 routing | PRESERVED — design released in F:18 | WS-I (F18-4) | Accepted WS-S identity/trust contracts | DR-AC-01..16 implementation tests | OWNER DESIGNATION PENDING (proposed: WS-I F18-4 commission) |
| P5-D accepted design (SCD-D1..D10; CF-1/CF-2; wire spec; TS-1..4; seven forward gates) | ECOS-F:17 P5-D acceptance | PRESERVED as foundation | P5-R realisation path (F18-3) | MSS contract acceptance | Seven P5-D forward gates + MSS-10 matrix | OWNER DESIGNATION PENDING (proposed: P5-R F18-3 commission) |
| P5-R | ECOS-F:15/F:17 routing; OPENING-01 §3.2 | GOVERNANCE-GATED / NOT IMPLEMENTED | F18-3 after separate MSS acceptance | MSS-01..10 acceptance | MSS-10 + SEC-14 + TS-15 | OWNER DESIGNATION PENDING |
| ISR-1..5 | Recorded ISR dependency set | PRESERVED | Mapped to WS-S requirements | WS-S identity/trust realisation | Mapped per-item evidence at F18-1 commissioning | OWNER DESIGNATION PENDING |
| CF-PFR-1 | Recorded standing concern | PRESERVED | Mapped to WS-S and Pathfinder dependencies | WS-S + Pathfinder | Per-commission evidence | OWNER DESIGNATION PENDING |
| DR-1..10 | Recorded DR dependency set | PRESERVED | Mapped to WS-I | WS-I realisation | Per-item evidence at F18-4 commissioning | OWNER DESIGNATION PENDING |
| DP-6 / DP-10 | Recorded documentation + security/federation obligations | PRESERVED | Successor documentation and security/federation obligations | Respective WS-S/WS-I realisations | Documentation at realisation acceptance | OWNER DESIGNATION PENDING |
| DP-4 (FUTURE-DOC-DP-4) | Recorded future documentation obligation | PRESERVED — does not block any gate | Future documentation concern | Future documentation cycle | Future-doc delivery | OWNER DESIGNATION PENDING |
| X-5 / X-6 / G1 | Reserved DECOR concerns (executor-proposed, require confirmation) | RESERVED | Future governing cycles | Authority confirmation | Authority disposition | ECOS Authority |
| CF-WSG-4 / CF-WSG-5 | Standing WS-G concerns | PRESERVED / STANDING | Future WS-G-relevant cycles | — | Per-cycle disposition | OWNER DESIGNATION PENDING |
| CF-LRV2-1..3 | F:16 carry-forward | PRESERVED (routed at F:17) | Future LRV2 scope | — | Future commission | OWNER DESIGNATION PENDING |
| MVP successor handover (R-33 / R-34) | CHORAIS-MVP-ER-01 closure | PRESERVED WITHOUT ACTIVATION | MVP successor lane | — | Successor governance | OWNER DESIGNATION PENDING |
| WS-8 / WS-10 future integration concerns | MVP-era records | PRESERVED WITHOUT ACTIVATION | Future integration cycles | — | Future commission | OWNER DESIGNATION PENDING |
| FCQR dispositions (existing) | FCQR register | PRESERVED | FCQR governance | — | FCQR process | FCQR governance of record |
| Thirteen standing pauses | F:13/F:14 origin; inventory of record | UNLIFTED / BINDING | No lift authorised in F:18 | PATH-01 pause-gating | Pause-gating evidence per commission | ECOS Authority |
| F:17 Lattice preservation baseline | `d50c2f8` / tag `ecos-f17-wsg-accepted-preservation-baseline` | ACCEPTED FOUNDATION | Accepted substrate for all F:18 work | — | Baseline immutability checks at each release | Executor of record |

## 2. Successor boundaries (preserved verbatim from OPENING-01 §6)

ECOS-G · ECOS-H · ECOS-I · ECOS-J · RC — none opened, chartered, or activated by F:18. F:18 does not authorise Chorais/Python registry implementation, Chorais-to-Lattice consumer implementation, transport expansion, Chorais-side identity/trust implementation, plugin formalisation, Mesh standardisation, new Chord grammar, unrelated Presence/Sutarti development, knowledge-model redesign, or new Engram semantics.

## 3. Decision register (F18-0-level decisions taken under issued authority)

| # | Decision | Basis | Recorded at |
|---|---|---|---|
| D-1 | Argon2id named as the password-hashing design choice (Argon2id or equivalently justified modern algorithm) | SECURITY-ADDENDUM-01 §2 | F18-D3 §3.1 |
| D-2 | Two-mode execution model (service / delegated-user) with authority intersection | SECURITY-ADDENDUM-01 §5 | F18-D3 §4 |
| D-3 | MSS contract returned as specified and READY for separate Authority acceptance | MSS-DIRECTION-01 §3 | F18-D4 §3 |
| D-4 | Four registry implementation choices (U-1..U-4) explicitly disposition-pending | R-18-3 (no silent resolution) | F18-D5 §8 |
| D-5 | Test-security architecture direction: Option C (hybrid), subject to the full CLI-SEC comparison | CLI-SEC-ASSESSMENT-01 §3 | CLI-SEC-D3/D4 |
| D-6 | Bounded design overlap permitted in F18-D8 proposals ONLY where dependencies are accepted contracts | OPENING-01 §4 | F18-D8 |

No decision above releases implementation, mutates security policy, or assumes a protected-surface change.
