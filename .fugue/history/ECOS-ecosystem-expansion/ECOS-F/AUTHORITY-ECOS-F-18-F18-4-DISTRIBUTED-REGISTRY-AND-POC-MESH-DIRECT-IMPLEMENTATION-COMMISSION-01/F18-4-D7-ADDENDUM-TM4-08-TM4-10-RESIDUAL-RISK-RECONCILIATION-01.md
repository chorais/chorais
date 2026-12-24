# F18-4-D7 ADDENDUM — TM4-08 / TM4-10 RESIDUAL-RISK RECONCILIATION — ADDITIVE, NO REWRITE

- **Parent:** AUTHORITY-ECOS-F-18-F18-4-MILESTONE-REVIEW-AND-ACCEPTANCE-01 (ISSUED / OPERATIVE) §4.
- **Instruction:** "Zed shall record this reconciliation additively." — D1 and D7 are preserved byte-untouched; this addendum is the reconciliation of record.
- **Date:** 2026-12-24 · **Executor:** Zed (FM-M7 Fugue-Fast).

## Reconciliation of record

| Threat | D1 detailed assessment | D7 summary | Authority adjudication (governs) |
|---|---|---|---|
| TM4-08 Cross-node principal confusion | MEDIUM — node-qualification formalisation reserved for successor work | LOW | **MEDIUM / CARRIED** |
| TM4-10 Partition-induced stale trust | MEDIUM — inherent distributed revocation lag acknowledged | LOW | **MEDIUM / CARRIED** |
| TM4-01..07, TM4-09, TM4-11..18 | Assessed, mitigated | LOW | **LOW** as evidenced |

## Adjudication rationale (verbatim-carry of §4)

The two inconsistencies are residual-risk disposition inconsistencies within the same evidence package, not implementation failures. The earlier, more conservative assessment governs until a documented reassessment justifies reduction. F18-4 GREEN remains valid because its acceptance rule prohibits unresolved HIGH/CRITICAL risk, not all MEDIUM residual risk. No unresolved HIGH or CRITICAL risk exists on the implemented PoC surfaces.

## Effect on prior evidence

- `F18-4-D1-ENTRY-BASELINE-AND-CONTRACT-MAP-01.md` (TM4-01..18 detailed model) — preserved; its TM4-08/TM4-10 MEDIUM entries are the dispositions of record.
- `F18-4-D7-SECURITY-NEGATIVE-TEST-LEDGER-01.md` — preserved; its blanket LOW summarisation of TM4-08/TM4-10 is **superseded for closure purposes** by the MEDIUM/CARRIED adjudication. The executed negative tests underlying both threats remain valid evidence.
- No executed test is invalidated, re-run or weakened by this reconciliation.

## Reduction rule (binding forward)

A risk may be reduced from MEDIUM to LOW only with new executed evidence supporting the reduction. Otherwise MEDIUM is retained and the successor mitigation is recorded.

## Successor obligations (carried into F18-5)

- F18-5 must reconcile TM4-08 (node-qualified principal identity, cross-node same-name collision, credential-owner binding, receiving-node principal resolution, no remote-to-local principal substitution — RISK5-01..03) and TM4-10 (trust revocation during partition, revocation knowledge at the receiving node, behaviour before/after reconnection, residual revocation-lag exposure — RISK5-04..05), per the transmitted F18-5 draft package (RISK5 population; TM5-05, TM5-12; gates F18-5-AC-23/24; CK-46/47).
- ADR conformance observations O-1..O-5 and the SHA-256 integrity-vs-authenticity distinction are carried into F18-5 successor planning (RI5-03, TM5-07, F18-5-AC-16).
