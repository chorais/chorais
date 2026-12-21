# AUTHORITY-CHORAIS-MVP-ER-01-WSLE-WS7-DEPENDENCY-AND-ACCEPTANCE-GATE-MAP-01
WS-7 Contract Inheritance, Language-Evolution Dependencies and Mandatory Preservation Gates

Authority: figurativelycthulhu
Executor: Zed (FM-M7 Fugue-Fast)
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Successor workstream: WS-LE, Language Evolution
Classification: Binding dependency map
Status: DRAFT FOR AUTHORITY ISSUE

## 1. Purpose

The Authority establishes the WS-7 contracts that WS-LE must preserve.

WS-LE SHALL extend Chord language expressiveness without introducing competing execution, governance, error-handling, binding or replay mechanisms.

WS-7 closure does not authorise WS-LE to redesign the contracts that WS-7 established.

## 2. WS-7 → WS-LE gate mapping

| WS-7 source | Inherited contract | WS-LE application | Mandatory gate |
|---|---|---|---|
| W7-M1 | Governance admission and refusal | Iteration, publication and handlers cannot bypass admission | LE-GOV01 |
| W7-M2 | Canonical error taxonomy | Typed language and evaluation failures | LE-ERR01 |
| W7-M3 | Error propagation, termination and non-fabrication | on error, iteration failure and publication failure | LE-ERR02 |
| W7-M4 | Deterministic transition selection and priority | Handler precedence and error transitions | LE-ROUTE01 |
| W7-M5 | Model attribution and source provenance | Values published or consumed during iteration | LE-PROV01 |
| W7-M6 | Journal integrity and actual replay-harness consumption | Iteration/publication evidence and replay | LE-EMR01 |
| W7-M7 | Full regression and cross-contract integrity | WS-LE baseline and final regression | LE-REG01 |
| RC-WS5A | Canonical provider identity binding | Language changes must preserve production CLI binding | LE-BIND01 |
| MVP-R1/R2 | Production execution, tool stages and replay boundaries | New language constructs use existing runtime contracts | LE-CLI01 |
| FM-M9 | Role-appropriate production conformance | Each implemented construct must be reachable through its intended authorised interface | LE-PROD01 |

The W7-M7 evidence confirms preservation of governance, provenance, replay, provider binding and production CLI contracts, with all 28 final acceptance gates satisfied.

## 3. Additional language-specific gates

**LE-LANG01: Single expression evaluator**

WS-LE SHALL reuse the accepted D2 typed-expression architecture.

No second expression evaluator is authorised.

**LE-LANG02: Single binding contract**

WS-LE SHALL preserve immutable lexical binding and the existing WS-3 resolver.

No mutable global state is authorised.

**LE-LANG03: Single execution scheduler**

Iteration and handler execution SHALL not introduce a competing scheduler.

**LE-LANG04: Deterministic evidence**

New language behaviour SHALL preserve deterministic identity, ordering, journalling and replay.

**LE-LANG05: Fail-closed unsupported syntax**

Deferred language constructs SHALL remain non-executable until separately commissioned and accepted.

**LE-LANG06: Parser regeneration**

Any authorised grammar modification SHALL include generated-parser reconciliation and the required full-unit regression.

## 4. Acceptance rule

LE-GOV01, ERR01, ERR02, ROUTE01, PROV01, EMR01, REG01, BIND01, CLI01, PROD01 and LANG01..LANG06 are binding WS-LE preservation gates.

These are inherited controls. They do not independently authorise implementation.

End of Authority Instrument.

AUTHORITY-CHORAIS-MVP-ER-01-WSLE-WS7-DEPENDENCY-AND-ACCEPTANCE-GATE-MAP-01
