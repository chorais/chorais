# AUTHORITY RECEIPT — Steward Attribution, Origin Identity & Knowledge Authorship Validation

> Executor filing note (2026-12-09): this Authority act was received as a
> conversational directive carrying the Act ID
> AUTHORITY-ECOS-F-16-LRV2-OUV-4-01 ADDENDUM-02 (parent scenario
> AUTHORITY-ECOS-F-16-LRV2-OUV-4-01). It is filed verbatim of record at
> the ECOS-F act estate. The act text below is authoritative regardless
> of filename.

---

AUTHORITY-ECOS-F-16-LRV2-OUV-4-01
ADDENDUM-02
Steward Attribution, Origin Identity & Knowledge Authorship Validation

Authority: ECOS Authority
Parent Scenario: OUV‑4 Cross-Service Understanding
Status: ACTIVE ADDENDUM

1. Purpose

The Authority determines that:

Lineage

Governance

Replay

Knowledge Exchange


are necessary but not sufficient.

The operational fabric must also answer:

Who created this?

Who changed this?

Where did it originate?

How did it arrive here?


without relying on external investigation.

This addendum introduces:

Steward Attribution

Origin Identity

Knowledge Authorship

Cross-Service Provenance


validation.

2. Explicit Scenario

The review shall contain the following operational scenario.

Participant A

Service Identifier:

S1


Provenance Identifier:

Srv1


Role:

Origin Steward.

Participant B

Service Identifier:

S2


Provenance Identifier:

Srv2


Role:

Receiving Steward.

3. Exchange Sequence
Step A

Service:

S1


creates:

Assertion A


and persists it.

Step B

Service:

S2


receives Assertion A through the exchange mechanism.

Step C

Service:

S2


must determine:

Who created this?

Where did it originate?

Which steward owns it?


from exchange evidence alone.

Step D

Service:

S2


creates:

Assertion B


derived from, related to or influenced by Assertion A.

Step E

Service:

S1


receives Assertion B.

Step F

Service:

S1


must determine:

Who authored this?

Who currently stewards it?

How is it related to Assertion A?


without ambiguity.

4. Core Validation Question

The scenario shall answer:

Can authorship survive exchange
without becoming ownership?


and:

Can stewardship survive exchange
without becoming authorship?


Those two concepts must remain distinct.

5. Steward Attribution Matrix

Produce:

OUV4-SA1

Steward Attribution Matrix

Artefact	Origin Steward	Current Steward	Provenance Identifier	Exchange Path

Every transferred artefact must appear.

6. Authorship Verification

For every transferred assertion the runtime must be able to answer:

Original Author

Original Origin

Current Steward

Transfer History

Relationship History


using evidence alone.

7. Acceptance Criteria
AC-LRV2-62

Origin service preserved.

AC-LRV2-63

Origin provenance identifier preserved.

AC-LRV2-64

Receiving steward preserved.

AC-LRV2-65

Authorship survives transfer.

AC-LRV2-66

Stewardship survives transfer.

AC-LRV2-67

Authorship and stewardship remain distinct.

AC-LRV2-68

Derived assertions retain relationship to source assertions.

AC-LRV2-69

Cross-service provenance replayable.

AC-LRV2-70

Independent reviewer can answer:

Who wrote this?

Who owns this now?

Where did it originate?


without implementation access.

8. Quantitative Thresholds
TD-LRV2-19
100%


of transferred assertions retain origin identity.

TD-LRV2-20
100%


of transferred assertions retain provenance identity.

TD-LRV2-21
100%


of stewardship transitions replay correctly.

TD-LRV2-22
0


authorship losses.

TD-LRV2-23
0


stewardship losses.

TD-LRV2-24
0


unexplained ownership transitions.

9. Failure Conditions

Execution must stop if:

STA-1

Origin identity disappears.

STA-2

Steward identity disappears.

STA-3

Derived assertion loses source linkage.

STA-4

Authorship becomes indistinguishable from stewardship.

STA-5

Replay cannot explain:

Who

Where

Why


for a transferred artefact.

10. Evidence Requirements

Every exchange chain shall preserve:

Origin Identity

Origin Steward

Receiving Steward

Transfer Event

Governance Event

Replay Path

Lineage Path


as first-class evidence.

11. Authority Observation

This addendum is intentionally not security.

It does not establish:

Authentication

Identity Proof

Trust Fabric

Authorisation


which remain future concerns.

It establishes:

Operational Provenance.


The question is not:

Can Service A prove it is Service A?


The question is:

Once the exchange is accepted,

can the system explain
who created something
and who now stewards it?

12. Authority Intent

A successful OUV‑4 should prove that understanding can move across services without losing:

Origin

Authorship

Stewardship

Lineage

Governance


and that future operational ecosystems can answer:

Who created this?

Who changed this?

Who owns this now?

How do we know?


through evidence rather than institutional memory.
