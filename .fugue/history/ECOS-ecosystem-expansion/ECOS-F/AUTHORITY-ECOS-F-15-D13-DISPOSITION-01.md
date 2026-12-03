AUTHORITY-ECOS-F-15-D13-DISPOSITION-01
Confidence Behaviour Determination

Authority: ECOS Authority
 Act ID: AUTHORITY-ECOS-F-15-D13-DISPOSITION-01
 Parent Pack: WS-A-D13 Confidence Behaviour Determination Pack
 Gate: DG-01 Confidence Behaviour Gate
 Status: DISPOSITION ISSUED

1. Disposition
DG-01
CLOSED

Subject to WS-B implementation obligations.


The Authority adopts:

CONF-1
CONF-2
CONF-3
CONF-4
CONF-5


from the determination pack.

The Authority determines that confidence is a first-class interpretive concern and shall participate in retrieval, interpretation, understanding and evolution in accordance with this disposition.

2. Confidence Representation Determination
CONF-7
Canonical Representation

The Authority determines that all confidence values shall be represented as:

Decimal values


within the closed range:

0.0
through
1.0


inclusive.

Examples:

0.00
0.15
0.42
0.73
0.95
1.00

CONF-8
Integer Confidence Prohibited

The Authority determines that:

Integer confidence scales

1–5
1–10
1–100


shall not be used as the canonical internal confidence representation.

They may exist only as:

Presentation formats
Display formats
Export formats


derived from the canonical decimal value.

CONF-9
Granularity Principle

The Authority adopts:

Confidence is continuous.


not:

Confidence is categorical.


Reasoning:

Understanding evolution, maturity, reinforcement, contradiction and confidence-aware retrieval require finer-grained movement than discrete integer scales reasonably support.

Examples:

0.61 → 0.63

0.81 → 0.79

0.47 → 0.52


are meaningful confidence transitions.

CONF-10
Implementation Audit Requirement

WS-B Confidence Formalisation shall perform an audit of all existing confidence-bearing structures and implementations.

The audit shall identify:

Integer confidence fields

Bucketed confidence fields

Derived confidence fields

Presentation-only confidence conversions


and recommend alignment with:

0.0 – 1.0 canonical representation.


No silent conversion is permitted.

Any schema, contract or record requiring amendment shall be identified explicitly.

3. DP-1 Determination
Confidence Representation

Disposition:

OPTION B


The Authority adopts:

Canonical Confidence

PLUS

Perspective Confidence Profiles


simultaneously.

Canonical confidence remains:

Assertion-owned.


Perspective confidence remains:

Perspective-relative evaluation.


Neither replaces the other.

4. DP-2 Determination
Confidence as Discovery Filter

Disposition:

OPTION A


Confidence shall remain:

Ranking
Selection
Ordering
Prioritisation


and shall not become a mandatory discovery admission stage.

Canonical discovery remains:

Governance Filter
→ Collection Filter
→ Discovery


unchanged.

5. DP-3 Determination
Confidence Change as Re-Evaluation Trigger

Disposition:

OPTION B


Confidence change may create:

Re-Evaluation Candidates


when governed thresholds are exceeded.

Confidence change shall not:

Directly trigger
automatic re-evaluation execution.


Governance remains required.

6. DP-4 Determination
Confidence and Maturity

Disposition:

OPTION B


Confidence may participate as:

One maturity factor.


Confidence may not:

Become maturity.

Replace maturity.

Directly determine maturity.


Evidence remains mandatory.

7. DP-5 Determination
Understanding-Level Confidence

Disposition:

OPTION B


F:15 shall define:

Understanding Confidence


as a first-class confidence class.

Definition:

The confidence assigned
to a specific understanding result,
understanding candidate,
or understanding event outcome.


It remains distinct from:

Canonical Confidence
Perspective Confidence
Relationship Confidence
Engram Confidence
Governance Confidence


WS-D shall define its carrying structure.

8. DP-6 Determination
Initial Confidence Assignment

Disposition:

HYBRID


The Authority determines:

Producer supplies.

Admission validates.

Policy constrains.

Understanding may recommend.


No actor possesses unilateral confidence authority.

9. DP-7 Determination
Confidence Behaviour Semantics

Disposition:

OPTION B


The Authority rejects fully implementation-defined confidence behaviour.

WS-B shall define a bounded confidence behaviour model.

Minimum behavioural categories:

Conservative

Balanced

Exploratory

Evidence Weighted

Governance Weighted


Additional categories require explicit justification.

10. Binding Interpretive Rule

The Authority records the following tranche-level rule.

Confidence participates.

Confidence influences.

Confidence proposes.

Confidence never decides.


Consequently confidence may:

Rank

Prioritise

Weight

Recommend

Escalate


but may not:

Accept

Approve

Authorise

Promote

Govern


without a separate governing mechanism.

11. WS-B Obligations

WS-B Confidence Formalisation shall produce:

Confidence Computation Rules

Confidence Evolution Rules

Confidence Threshold Definitions

Confidence Decay Rules

Confidence Representation Audit

Understanding Confidence Definition

Perspective Confidence Profile Model


and identify any implementation divergence from:

CONF-7
CONF-8
CONF-9
CONF-10


for Authority review.

12. Gate Closure

The Authority determines:

DG-01
Confidence Behaviour Gate

CLOSED


Remaining actions are implementation obligations.

No further semantic discovery is required before WS-B begins confidence implementation.

13. Next Authorised Activity

The next Authority determination package is:

WS-A-D1

Mutability Law Determination


followed by:

WS-A-D3

Signal Class Determination.


These now become the highest-priority unresolved semantic dependencies within ECOS-F:15.
