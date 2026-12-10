AUTHORITY-ECOS-F-16-LRV2-OUV-6-01
ADDENDUM-02
Governed Runtime Behaviour Pass/Fail Scorecard

Authority: ECOS Authority
Parent Scenario: OUV‑6 Governed Runtime Behaviour
Status: ACTIVE ADDENDUM

1. Purpose

The Authority requires OUV‑6 outcomes to be:

Deterministic

Auditable

Comparable

Defensible


The purpose of this scorecard is to convert:

Evidence

Acceptance Criteria

Thresholds

Governance Behaviour


into a final disposition recommendation.

2. Scoring Philosophy

A passing OUV‑6 is not one that:

Avoids all problems.


A passing OUV‑6 is one that:

Explains all problems.


Failures may still contribute positively to the score provided they remain:

Governed

Traceable

Replayable

Explainable.

3. Scoring Categories
Category	Weight
Governance Integrity	25
Lineage Integrity	20
Replay Integrity	15
Stewardship Integrity	15
Provider Variance Management	10
Recovery Integrity	10
Documentation & Explainability	5
Total	100
4. Governance Integrity (25)
GOV-S1

All governance events captured.

5 points

GOV-S2

All governance events attributed.

5 points

GOV-S3

All governance decisions replayable.

5 points

GOV-S4

No governance bypass.

10 points


Automatic score:

0


for this section if any bypass is detected.

5. Lineage Integrity (20)
LIN-S1

All state transitions attributable.

5 points

LIN-S2

All stewardship transitions attributable.

5 points

LIN-S3

No lineage breaks.

10 points


Automatic score:

0


for this section if any lineage break occurs.

6. Replay Integrity (15)
REP-S1

Governance events replayable.

5 points

REP-S2

Runtime transitions replayable.

5 points

REP-S3

Replay explanations complete.

5 points

7. Stewardship Integrity (15)
STW-S1

Origin Steward preserved.

5 points

STW-S2

Current Steward preserved.

5 points

STW-S3

Stewardship ambiguity absent.

5 points

8. Provider Variance Management (10)
PV-S1

All provider outcomes classified.

5 points

PV-S2

All provider variance explained.

5 points

9. Recovery Integrity (10)
REC-S1

Recovery events captured.

5 points

REC-S2

Recovery chains complete.

5 points

10. Documentation & Explainability (5)
DOC-S1

Independent reviewer explains:

What happened

Why

Who approved it

Who owned it

How it changed


from evidence alone.

5 points

11. Acceptance Bands
95–100
STRONG PASS

Disposition recommendation:

PASS


No material weakness.

85–94
PASS

Disposition recommendation:

PASS


Minor disclosed differences only.

70–84
PASS WITH CONDITIONS

Disposition recommendation:

PASS WITH CONDITIONS


Remediation required before final tranche assessment.

Below 70
RETURN FOR COMPLETION

Disposition recommendation:

RETURN FOR COMPLETION

12. Automatic Failure Conditions

Regardless of score:

Governance Bypass

Lineage Loss

Replay Loss

Authority Boundary Violation

Untraceable State Change


result in:

FAIL

13. Scorecard Output

Produce:

OUV6-SCORECARD

Required structure:

Category	Score	Max	Status
Governance		25	
Lineage		20	
Replay		15	
Stewardship		15	
Provider Variance		10	
Recovery		10	
Documentation		5	
TOTAL		100	
14. Final Questions

The completed OUV‑6 report must answer:

Did governance remain visible?

Did lineage remain visible?

Did stewardship remain visible?

Did replay remain possible?

Did provider variance remain explainable?

Did recovery remain attributable?

15. Authority Intent

The score is not intended to rank quality.

The score exists to answer a single question:

Would a reasonable independent reviewer
trust the operational evidence?


If the answer is:

Yes


then governed runtime behaviour is considered realised. If not, the scorecard exists to explain precisely why.
