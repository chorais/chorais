# Determinism and Identity Sufficiency

## 1. Pass identity and equality rule

Burn Batch 07, Pass 5; ES-3 and ES-6. [Shared evidence vocabulary](README.md)
applies. Proof relationships are Inferred; historical witness observations
are Supported. No deterministic/identity equivalence is certified.

Determinism has a stated equality domain and complete input premise. Identity
equivalence can mean equal deterministic derivation or corresponding identity
roles/causal bindings; distinct participants/messages may legitimately have
different identifiers. No blanket UUID or diagnostic byte equality is enacted.

## 2. Determinism/Identity Proof Relationships

All requirements are **Inferred** and point to the [canonical obligations](CONSTITUTIONAL-EVIDENCE-SUFFICIENCY-CATALOGUE.md#3-proof-obligation-register).

| ID | Relationship | Available population / obligation | Current sufficiency | Unclosed boundary |
|---|---|---|---|---|
| DI-01 | Scalar/operator/version domain agrees where required | P-01/06/11/22; PO-04/06 | Partially Sufficient | Boolean/integer/precision/regex/Unicode normative composition. |
| DI-02 | Ordering and comparator preserve applicable semantics | P-07/10/22; PO-06/19 | Partially Sufficient | Authored/graph/trace/arbitration/key order are distinct domains. |
| DI-03 | Hash family fixes actual committed inputs/bytes | P-06/09/11/13/14/17; PO-20 | Partially Sufficient | Equal algorithm/label is not equal domain/normalization/commitment. |
| DI-04 | Replay normalization/comparator relation is justified | P-11/14; PO-06/14/20 | Partially Sufficient | Primitive equality is not all raw/result/provenance/approval fields. |
| DI-05 | Execution state/effects/outcome relation is closed | P-08/09/30; PO-05/06/11 | Partially Sufficient | Pure transition projection omits complete mutable effects/state. |
| DI-06 | Independent production/validation where claimed | P-23/28/29; PO-10 | Absent for independent comparison | Same trace audited twice does not reproduce execution. |
| DI-07 | Participant identities correspond to actual admitted subjects | P-17/24/25; PO-21/22 | Partially Sufficient | Signed/local identity material is not every participant/runtime/authority relation. |
| DI-08 | Invocation identity has declared seed, version and causal role | P-17/22; PO-20/21 | Partially Sufficient | Python-text seed witness, not full independent invocation identity. |
| DI-09 | Execution identity binds the declared authoritative input domain | P-17/22; PO-05/20/21 | Partially Sufficient | Fallback formula useful; caller IDs/hash-domain provenance remain separate. |
| DI-10 | Message identity/content/freshness and relaying roles are explicit | P-17/24/25; PO-20/21/22 | Partially Sufficient | Signed content, fallback ID and execution identity are not interchangeable. |
| DI-11 | Provenance identity preserves consumed inputs and causal history | P-14/16/17/20; PO-12/15/20/21 | Partially Sufficient | Selected chains/digests do not demonstrate all historical provenance/unknown cases. |
| DI-12 | Joined deterministic/identity equivalence has justified coverage | P-28/29/30/32; applicable PO-01 through PO-21 | Absent for the complete package | Complete aggregate target and independent claim evidence unestablished. |

## 3. Canonical Hash-Family Scope Register

These eight HG rows retain the exact [Batch 05 HF-01 through HF-08 scopes](../constitutional-execution-and-conformance-review-2026/DETERMINISM-AND-IDENTITY-CONFORMANCE.md#3-hash-family-register),
not a new merged family taxonomy. Existing scope observations are **Supported**;
the proposed sufficiency relationship to PO-20 is **Inferred**. Every family
is Present and Partially Sufficient for the broader ES-3/6 claim.

| ID | Parent | Existing family | Evidence needed for the claimed equality | Insufficient proxy |
|---|---|---|---|---|
| HG-01 | HF-01 | CIR semantic hash | Codec/version, canonical fields, hash-clearing bytes and semantic applicability | Generic JSON or inclusion of separate provenance assumed without evidence |
| HG-02 | HF-02 | Compact runtime/part digests | Actual structural/scalar encoding and digest-part composition | CIR 1/1.0 equality transferred to runtime family |
| HG-03 | HF-03 | Admissibility governance/RGE hashes | Included policy/governance material, conversion, versions and input closure | Same label as reduced replay lookup hash |
| HG-04 | HF-04 | Replay registry addresses | Retrieval/content relationship and complete outcome-significant material | Equal projected address means equal policy |
| HG-05 | HF-05 | Replay/provenance hashes | Normalized fields, selected chains/outcome/schema, explicit confidence/result exclusions | Hash equality means all raw fields/approval equal |
| HG-06 | HF-06 | State-transition digest chain | Equal prior state, ordered transition carriers and projected evolution | Chain commits every memory/output/effect |
| HG-07 | HF-07 | Capability lineage/provider invocation freeze | Resolved lineage/frozen composition, candidate/policy/tie-break inputs and versions | One universal runtime identity |
| HG-08 | HF-08 | Signed communication identity/content | Envelope/scalar/Unicode/newline/signature/freshness rules and actual verification scope | Verified message means received-IR execution or full admission |

The additional [execution/invocation UUID formulas](../reference-implementation-readiness-review-2026/DETERMINISM-IDENTITY-REFERENCE-READINESS.md#4-exact-observations-versus-stronger-claims)
and [L1 projection digests](../../../chord/lowering/scena_provenance.py:61)
remain distinct input/identity scopes. They are not silently substituted for
these canonical HF identifiers.

## 4. Identity-specific evidence

**Inferred:** A participant comparison identifies the actual subject, runtime
and admitted identity/authority roles. It need not assign identical IDs to
different participants. An invocation comparison fixes whether identity denotes
one logical invocation, retry, physical request or locally generated trace.
An execution comparison fixes authoritative scena/hash and supplied-identity
scope. A message comparison distinguishes envelope ID, content claim and
freshness/relay roles. Provenance comparison preserves causal history and the
findings actually consumed.

**Supported:** W-19 reproduces a non-wall-clock execution fallback, while W-23
shows Python-text versus JSON-counterfactual UUID seed sensitivity. W-27 shows
equal fallback message IDs with differing content hashes locally; it is not
a cryptographic collision. W-26 verifies a signed message locally, not an
independent participant execution.

**Inferred:** Exact byte equality is required only for domains where the
applicable rule/declared comparator requires it. Where equality instead concerns
corresponding roles, authorized participant-local differences need an explicit
relation. Missing meaning cannot be replaced with "all UUIDs must match."

## 5. Comparator and execution sufficiency

**Inferred:** A justified comparator demonstrates detection of required
differences and intentional acceptance of permitted differences. Evidence must
not rely only on two identical implementations omitting the same field.
Independence and completeness are properties of the actual observation and
coverage argument, not names such as deterministic, canonical or replay.

**Supported:** W-15 is a pure projected-state witness. W-14's UTF-16 comparison
is constructed, not a foreign executor. W-22's raw audit time can normalize
away. P-23 supplies an auditor, not an independent program run.

**Unsupported:** Stable hash values, common algorithms, lexical tie-breaks or
local repeated goldens establish complete determinism/identity sufficiency.
**Inferred:** Future support requires the applicable domain/input/identity
relations and coverage to be closed; authority decision remains separate.
