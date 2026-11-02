# Determinism and Identity Reference Readiness

## 1. Pass identity and domain discipline

Burn Batch 06, Pass 5; [shared evidence discipline](README.md).
The accepted [Batch 05 determinism/identity domains](../constitutional-execution-and-conformance-review-2026/DETERMINISM-AND-IDENTITY-CONFORMANCE.md)
remain the baseline. This pass evaluates readiness, not desirability,
implementation plans or a new canonicalization scheme.

Determinism requires a stated equality domain. Source SHA-256 fingerprints,
CIR structure hashes, compact runtime digests, replay/provenance hashes,
execution UUIDs and invocation UUIDs are different identities/commitments.
Same algorithm or label does not establish same inputs or bytes.

## 2. Determinism/Identity Reference Register

| ID | Scope | Readiness | Evidence | Basis | Remaining boundary |
|---|---|---|---|---|---|
| D-01 | Exercised CIR byte/hash target | Ready | Supported | R-34; E-04/13 | Current finite codec/corpus, not all ingress or runtime hashes. |
| D-02 | Supplied-sequence pure state-chain target | Ready | Supported | R-10; E-05 | Only projected cursor/counter/transition record and entry snapshot. |
| D-03 | Compact runtime digest profile | Partially Ready | Supported | R-35; E-05/13/15 | Distinct scalar/structural rules; not universal canonical-family adoption. |
| D-04 | Exercised replay primitives/time/schema | Ready | Supported | R-36; E-07/13 | Normalization and selected scope, not every raw/result field. |
| D-05 | Fixed ASCII lexical provider selection | Ready | Supported | R-33; E-06/13 | Neither newest-semver nor arbitrary Unicode/live result equivalence. |
| D-06 | Declared fixed-input execution UUID fallback | Ready | Supported | R-17; E-13/16 | Formula target only; caller IDs and hash-domain provenance excluded. |
| D-07 | Tool invocation seed bytes across implementations | Partially Ready | Supported | R-38; E-13/15 | Python dictionary text is current input; UUIDv5 alone does not fix it. |
| D-08 | Logical semantic time versus raw time | Partially Ready | Supported | R-09/39; E-07/13/16 | Raw differences may disappear after replay second normalization. |
| D-09 | Ordered traversal and transition arbitration | Partially Ready | Supported | R-04/05/25; E-02/03 | Different ordering domains cannot be silently merged. |
| D-10 | Complete scalar/Unicode/regex normative target | Not Ready | Supported | R-30/31/42; E-13/15 | Observable Python details lack complete constitutional composition. |
| D-11 | Auditor as independent determinism evidence | Not Ready | Supported | R-40; E-16 | Audits the same trace twice, not an independent execution. |
| D-12 | Complete identity-category/hash-domain composition | Partially Ready | Supported | R-16/45; E-01/07/08/16 | Architectural identity model exists; all byte/seed domains unclosed. |
| D-13 | Compatibility as premise for equality | Partially Ready | Inferred | I-03; R-28/43; E-07 | Local version relation does not define universal compatible ingress. |
| D-14 | Complete deterministic program/identity reference | Undefined | Unsupported | R-47/49/50; E-01/05/09/14/16 | No closed aggregate independent-runtime relation/demonstration. |

## 3. Hash-family comparison scopes

The eight [accepted HF domains](../constitutional-execution-and-conformance-review-2026/DETERMINISM-AND-IDENTITY-CONFORMANCE.md)
are retained conceptually rather than merged under a generic hash label.

| Local family | Concrete comparison evidence | Current reference boundary |
|---|---|---|
| CIR serialized bytes/hash | [Serializer](../../../chorais/scena/canonicalisation/serialisation.py), E-04 golden tests | Fixed codec fixture target; not all independent ingress/execution. |
| CIR structure/projection evidence | [Hashing](../../../chorais/scena/canonicalisation/hashing.py), [projection builder](../../../chord/lowering/scena_provenance.py:61) | Separate evidence block is not automatically committed by canonical serialization. |
| Compact runtime digest | [Canonicalizer](../../../chorais/runtime/canonical.py), E-05 | Local scalar rules; CIR 1/1.0 equality does not transfer. |
| Governance-IR lookup | [Replay registry](../../../chorais/runtime/replay_harness.py:61) | Governance slice, not the complete executable semantic IR. |
| RGE lookup/full-input hashes | [Projected registry key](../../../chorais/runtime/replay_harness.py:84), [fuller admissibility hash](../../../chorais/runtime/admissibility.py:2246) | Distinct input scope; policy omission defeats complete-address commitment. |
| Replay/context/provenance hashes | [Replay codec](../../../chorais/runtime/replay_contract.py:353) | Six-decimal/second normalization; provenance confidence excluded. |
| Execution UUID | [Fallback](../../../chorais/runtime/admissibility.py:2303) | Fixed scena/hash UUIDv5 seed, not all supplied identities or digest provenance. |
| Tool invocation UUID | [Metadata helper](../../../chorais/runtime/tool_invoker.py:546) | Python-text seed; algorithm agreement is insufficient for seed agreement. |

## 4. Exact observations versus stronger claims

**Supported, accepted historical evidence:** [Batch 04 D01-D11](../runtime-neutrality-and-mesh-federation-review-2026/CROSS-RUNTIME-DETERMINISM-ASSESSMENT.md#8-executed-falsification-probes)
established CIR 1/1.0 equality but compact-runtime inequality; nearby replay
floats normalize together; lexical versions can select `1.10` before `1.2`;
a constructed UTF-16 comparator differs from Python code-point ordering.
The comparator construction was not a foreign runtime or grammar-acceptance
test. Fresh E-04/06/07 cases do not erase those boundaries.

The accepted tool-seed witness produced Python-text UUID
`9766da39-7045-58fc-94cc-6e55efee923b` versus JSON-counterfactual UUID
`8e620de2-a423-516c-b0ab-030723e176fd`. That was formula reproduction,
not execution of a full tool or a proposal to replace the encoding.

**Supported:** [Current execution identity fallback](../../../chorais/runtime/admissibility.py:2303)
uses UUIDv5 over scena/effective-IR-hash seed, not per-run wall-clock start.
Raw `timestamp_started` and engine logical-counter position remain distinct
audit inputs. Their variation does not prove normalized replay hash drift.

**Supported:** [Local determinism validation](../../../chorais/runtime/determinism_contract.py:458)
audits one supplied trace twice with one auditor. That can demonstrate
repeatable auditing, not independent program execution.

## 5. Suitability determination

**Supported:** Scoped D-01/02/04/05/06 comparisons have useful objective local
targets. Their Ready labels do not adopt all Python primitive semantics,
require every diagnostic byte to agree or certify independent conformance.

**Inferred:** Evaluating a stronger identity/determinism claim requires the
claimed inputs, hash-family version, comparator domain, committed fields and
permitted differences to be identifiable. This is an evidence boundary, not
a new byte-format specification.

**Unsupported:** Complete determinism/identity reference readiness follows from
stable hashes, the common UUIDv5 algorithm, repeated local golden outputs or
the necessity of a future Python reference substrate.
