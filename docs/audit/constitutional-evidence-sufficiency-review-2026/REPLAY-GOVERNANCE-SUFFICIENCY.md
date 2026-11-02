# Replay and Governance Sufficiency

## 1. Pass identity and scope

Burn Batch 07, Pass 4; ES-5 and ES-4. [Shared classifications](README.md)
apply. Required proof relationships are Inferred; recorded local populations
are Supported within scope; complete positive claims remain Unsupported.

The [Batch 05 replay/governance boundaries](../constitutional-execution-and-conformance-review-2026/REPLAY-AND-GOVERNANCE-CONFORMANCE.md)
and [Batch 06 readiness assessment](../reference-implementation-readiness-review-2026/REPLAY-GOVERNANCE-REFERENCE-READINESS.md)
are consumed, not rerun. Successful codec equality, selected-chain comparison,
replay approval, evaluator decisions and complete execution equality differ.

## 2. Replay/Governance Proof Relationships

PO identifiers resolve to the [master proof register](CONSTITUTIONAL-EVIDENCE-SUFFICIENCY-CATALOGUE.md#3-proof-obligation-register).
All relationship requirements below are **Inferred**. Current grades concern
the named relationship, not an authority conclusion.

| ID | Required relationship | Available populations | Current sufficiency | Unclosed evidence |
|---|---|---|---|---|
| RG-01 | Reconstructible admissible executable/state inputs; PO-05/12 | P-08/12/20/28 | Partially Sufficient | Complete executable IR, continuation and state package, not governance projection alone. |
| RG-02 | Recorded-input selection/policy re-derivation; PO-12/16 | P-12/15 | Partially Sufficient | All candidates, policy, epochs/backend/lifetime and external-result material. |
| RG-03 | Addressed material distinguishes all outcome-significant inputs; PO-13 | P-13 | Insufficient | RGE projection omits policy material that changes local decision. |
| RG-04 | Declared normalization/equality and intentional exclusions; PO-06/14/20 | P-11/14 | Partially Sufficient | Complete replay target beyond exercised primitive and selected-chain domains. |
| RG-05 | Provenance causality/commitments with immutable history; PO-12/15/21 | P-14/16/17/20 | Partially Sufficient | All consumed findings/inputs; confidence and all result fields not implicitly committed. |
| RG-06 | Approval distinguished from equivalence; PO-06/14 | P-11/22 | Partially Sufficient | Scoped threshold/concurrency rule does not define complete exact replay equivalence. |
| RG-07 | Complete frozen evaluator inputs; PO-05/15/16 | P-15/16/29 | Partially Sufficient | Policy, epochs, overrides, identity, backend and findings actually consumed. |
| RG-08 | Required decision/admissibility/output comparison; PO-06/17 | P-15/18 | Partially Sufficient | Applicable allowed/denied/escalated outcomes, error classes and permitted diagnostic differences. |
| RG-09 | Engine lifetime/concurrency/history comparison; PO-02/07/18 | P-15/22/26/27 | Partially Sufficient | Recorded initial state and applicable variations; raw time changes are not normalized drift. |
| RG-10 | Independent evaluator or replay reproduction when claimed; PO-10/12/16/17 | P-28/29 | Absent | Independently produced complete comparisons, not another local audit or simulation. |
| RG-11 | Foundation/policy and fresh/frozen observation separation; PO-03/15/16/17 | P-01/16/24 | Partially Sufficient | Full applicable enforcement and consumed-observation evidence. |
| RG-12 | Joined complete replay/governance scope and coverage; PO-01 through PO-09 plus applicable PO-10 through PO-18/20/21 | P-29/30/32 | Absent | Complete targets and evidence package; present fragments do not imply joined sufficiency. |

## 3. State, provenance and addressing

**Supported:** [ReplayContext/ReplayResult](../../../chorais/runtime/replay_contract.py:192)
and [ProvenanceBundle](../../../chorais/runtime/replay_contract.py:289) are
different carriers. The [provenance hash](../../../chorais/runtime/replay_contract.py:353)
clears confidence and does not commit every ReplayResult audit/trace field.
P-11 local normalization remains useful, not complete commitment evidence.

The [registry](../../../chorais/runtime/replay_harness.py:61) addresses governance
IR and a reduced RGE payload. [W-18 / D06](../runtime-neutrality-and-mesh-federation-review-2026/CROSS-RUNTIME-DETERMINISM-ASSESSMENT.md#8-executed-falsification-probes)
shows replacement of policy-distinct objects and a changed local evaluator
decision. This is not SHA-256 collision or full replay divergence.

**Inferred:** Evidence for PO-13 must establish the relationship between the
retrieval reference and the complete consumed material. It need not require
every input to be hashed: explicit authoritative retained content can be part
of the declared retrieval contract. But equal projected addresses cannot be
used as proof of equal complete inputs. Legitimate normalization equivalence
must be distinguished from omission of decision-significant policy.

**Inferred:** Projection digests can evidence lost-field commitment without
reconstructing the dropped values. If the replay claim requires those values,
their reconstructible authoritative material must be evidenced separately.
No new artifact schema or hashing algorithm is prescribed.

## 4. Normalization and equality targets

**Supported:** Six-decimal replay floats and typed UTC-second timestamps can
erase differences; bare strings and typed timestamps do not share all rules.
W-20's raw-time difference does not establish normalized hash drift.

**Inferred:** The equality target identifies committed/compared fields,
normalization version, intentional excluded fields and admissible differences.
Evidence includes cases which distinguish unequal semantic inputs and cases
which intentionally normalize equally, with justification for the claimed
relation. Matching bytes is not enough if the comparator omitted required state.

The [approval helper](../../../chorais/runtime/replay_harness.py:517) is a
recorded confidence/concurrency policy. W-21 uses constructed reports, not
confidence-calculator/harness outputs. A 0.85 threshold is not a universal
constitutional equivalence threshold. Evidence for an approval-policy claim
and evidence for exact replay are different populations.

## 5. Governance equivalence

**Inferred:** Meaningful comparison fixes or explicitly relates actual policy,
candidate/capability sets, overrides, epochs, identity, backend state, initial
engine history and frozen findings. Required outputs include decisions and
admissibility/error/escalation semantics within a declared relation; different
internal trace details are not automatically required to be byte-identical.

**Supported:** [ADR-0105](../../adr/ADR-0105-provenance-trust-integrity.md:199)
defines an evidence-consuming foundation, not organisation-specific policy;
[consumed findings are frozen](../../adr/ADR-0105-provenance-trust-integrity.md:843).
Fresh changed trust observations and replaying one frozen finding are different
tasks. Different legitimate policies need not return identical judgements.

**Inferred:** Lifetime/concurrency evidence distinguishes equal complete initial
state from reusing an engine with accumulated history. Recovery/scheduling
behaviour is compared only against identified applicable obligations; no
unwritten scheduling algorithm is introduced.

## 6. Sufficiency interpretation

**Supported:** Present local codec, chain and governance populations meet
parts of future proof scopes. Complete addressing inference is Insufficient;
independent complete transcript evidence is Absent in the consumed chain.

**Inferred:** A future complete ES-4/5 argument would join applicable RG
relationships, comparator justification and actual coverage. It would not
confer a governance, replay or release authority decision.

**Unsupported:** Existing primitive hashes, local goldens, saved winners,
approval or repeated audits establish complete replay/governance sufficiency.
