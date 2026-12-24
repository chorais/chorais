# F18-D8 — Bounded Implementation Milestone Proposals and Independently Releasable Commissions (F18-0)

- **Deliverable of:** AUTHORITY-ECOS-F-18-OPENING-01 + consolidated package execution instructions — **Status:** PROPOSALS ONLY. **No phase below is released.** Each requires its own Authority commission; no automatic progression (R-18-8).

## 1. Proposed phase releases (refined sequence — Security Addendum refinement adopted for design planning)

| Phase | Proposed scope | Prerequisites (must be ACCEPTED, not merely designed) | Independently releasable? |
|---|---|---|---|
| F18-1 | Identity, credential and service-account foundations: Identity Store + Authority Store contracts; Argon2id password lifecycle; API-key/PAT lifecycle with scopes/expiry/rotation/revocation; first-class service accounts; secrets-management boundary; audit boundary | F18-0 accepted (this return) | YES — self-contained foundation; no service exposure |
| F18-2 | Delegation and Trust Fabric: two-mode execution model; delegation chains, revocation cascades, authority intersection; service identity rotation; Trust Exchange/Lattice-to-Lattice trust extension of TS-1..4; attestation design realisation | F18-1 accepted | YES — extends F18-1; still no network exposure |
| F18-3 | P5-R secure service exposure: realisation per F18-D4 + seven P5-D forward gates; explicit supported-operation registry; typed errors; versioning; transport security | **Minimum secure-service contract (MSS-01..10) separately Authority-accepted** + F18-2 accepted (or F18-1 subset if the accepted contract permits staged exposure) | YES — gated specifically on MSS acceptance |
| F18-4 | WS-I Distributed Registry and PoC Mesh: registry service exposure through P5-R; two-node PoC; cross-node trust from accepted WS-S contracts; decision-register items U-1..U-4 dispositioned first | F18-2/F18-3 accepted (WS-I consumes accepted service identity and trust contracts) | YES — gated on service surface existing |
| F18-5 | Integrated acceptance and regression: F18-X flagship execution; full SEC/DR-AC/TS matrices; regression and preservation verification | F18-3 + F18-4 accepted | YES — final gate |

## 2. Sequencing and overlap rules (binding)

- WS-S minimum security contracts precede public service exposure (R-18-1).
- P5-R may proceed before advanced federation completes IF the accepted minimum security contract permits staged exposure — the F18-D4 contract is written to allow this; the decision is the Authority's at MSS acceptance.
- WS-I must consume accepted service identity and trust contracts — never invent parallel security/transport.
- F18-X requires accepted predecessor capabilities.
- Bounded design overlap between F18-1 and F18-2 is proposed as permissible (shared identity/credential substrate) where the F18-1 commission's acceptance contract covers the consumed surface; **no overlap is authorised until each phase is released**.

## 3. Per-phase commission shape (proposed template for the Authority)

Each phase commission should carry: entry conditions (predecessor-phase acceptance evidence; pauses/protected-surface posture) · scoped deliverables (bounded, non-expanding) · the applicable future-implementation acceptance tests (SEC / TS / DR-AC / MSS-10 subsets) · preservation gates (protected surfaces, standing pauses, accepted knowledge models, lrv protected-asset regime) · recording instructions (per-path staging, local commit, no push, STOP at Authority review).

## 4. Immediate next Authority decision (after this return)

1. **Accept or amend the minimum secure-service contract** (F18-D4) — the P5-R gate.
2. **Release or defer F18-1** (and optionally F18-2) against the F18-0 design.
3. **Accept or amend the CLI-SEC test-security architecture** (CLI-SEC-D1..D7) so F18-1+ commissions inherit the secure testing posture from the start.
