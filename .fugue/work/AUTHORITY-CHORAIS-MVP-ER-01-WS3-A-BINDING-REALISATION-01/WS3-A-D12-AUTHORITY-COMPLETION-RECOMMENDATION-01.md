# WS3-A D12: Authority Completion Recommendation

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-BINDING-REALISATION-01
Executor: Zed · Date: 2026-12-14

## Recommendation

**PASS WITH RESIDUAL CONCERNS**

WS3-A implementation is complete within the issued authority; all ten acceptance
gates are satisfied. C-8a closure and WS3-A acceptance remain Authority-reserved.

## Gate status

| Gate | Requirement | Status |
|---|---|---|
| WS3-A0 | Opening baseline and authority scope verified | PASS (D1, issue disposition `20526feb`) |
| WS3-A1 | C8A-01..10 pass | PASS (D7, 27 tests) |
| WS3-A2 | SP-A1..A4 real execution | PASS (D8, subprocess-proven) |
| WS3-A3 | Reference and type integrity | PASS (D3, D7) |
| WS3-A4 | Authoring clarity | PASS (D9; `stages.` id ergonomics carried as RC-WS3A-1) |
| WS3-A5 | Binding provenance and replay | PASS (D6; Row 11 kinds + schema companions) |
| WS3-A6 | Reserved-key protection | PASS (D5; GOV1-03) |
| WS3-A7 | No silent unresolved-reference carriage | PASS (D3; SP-A3 proves pre-execution refusal) |
| WS3-A8 | Existing runtime behaviour preserved | PASS (full regression 10,293/0; WS-1/WS-4/C-7a families green) |
| WS3-A9 | Chord fixture corpus green | PASS (sanity 106/106; no corpus change — RC-WS3A-5) |
| WS3-A10 | Regression and XM8 reconciliation | PASS (12/12 lockdown failures reconciled to ledger Rows 1–12; manifest unchanged `c29c6aeb…`) |

## Separately identified completion items (per commission §14)

- **C-8a closure eligibility**: evidence complete; closure reserved to the Authority.
- **Binding-producer realisation**: markers survive v1 lowering; resolution at the
  canonical executor locus; `assembly_lowering.py` correctly untouched (D2 disclosure).
- **Hosted-input carriage**: additive `inputs.query` (AD-16), no overrides (D4).
- **Governance status**: MVP-GOV1-01 consumes the existing governance locus; no
  competing mechanism (GOV1-01..10). Declaration syntax for
  `binding_root_permissions` in authored governance is not yet defined (RC-WS3A-2).
- **Provenance and replay**: `binding_resolved`/`binding_refused` events with
  attributable metadata; deterministic (D6).
- **Remaining WS3-B dependencies**: `joins.` root operationalisation, identity
  ergonomics, eligibility derivation from join evidence (D11).
- **Deferred syntax concerns**: escape / optional-absence / filter syntax remain
  Authority-reserved (AD-3, AD-4, WS3-C).
- **XM8 preservation status**: interim ledger current through gate 2; re-freeze
  deferred until post-WS-3 consolidation (D10).

## Residual concerns

Six carried concerns (RC-WS3A-1..6, D11) — none blocking, all individually
attributable, none weakening existing behaviour.

## Executor attestation

- No production behaviour changed outside the authorised surfaces (Rows 10–12 +
  unpinned companions).
- No grammar, parser, AST, EffectiveIR, System Probe, or XM8 manifest modification.
- No remote push performed; nothing committed beyond local repository state.
- C-8a not closed; WS3-A not self-accepted; WS3-B/C/D and WS-5 not opened.
