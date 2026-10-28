ADR-0105
Provenance, Trust & Integrity

Status: Ratified
 Date: 2026-10-27
 Category: Plugin Architecture
 Depends On: ADR-0006, ADR-0095, ADR-0096, ADR-0097, ADR-0098, ADR-0099, ADR-0100, ADR-0101, ADR-0102, ADR-0103, ADR-0104
 Blocks: ADR-0106

1. Status

Ratified.

Ratified by authority disposition AD-ADR-0105-RATIFICATION-01 (Authority Date: 2026-10-27).

Adopted into the architectural baseline. Binding architectural reference for future Plugin Architecture work. Successor ADRs shall consume ADR‑0105 as foundational guidance. ADR‑0106 shall not re-litigate Provenance, Trust, Integrity, Governance Consequences, Trust Participation or Integrity Participation except where explicitly authorised by future authority disposition.

2. Context

ADR‑0101 established:

Plugin

Manifest

Distribution

Identity

Registration


ADR‑0102 established:

Capability

Trait

Capability Matching


ADR‑0103 established:

Resource

Observation

Federation

Freshness

Resource Filtering


ADR‑0104 established:

Candidate

Candidate Set

Selection

Resolution

Admission


The architecture now defines:

What exists.

What can be done.

What environment exists.

How decisions are produced.


The architecture does not yet define:

Why information should be trusted.

How provenance is represented.

How integrity is evaluated.

How governance reacts to findings.

How trust participates in architectural decisions.


This ADR establishes those concerns.

3. Problem Statement

The architecture requires explicit ownership of:

Provenance

Trust

Integrity

Trust Evaluation

Integrity Evaluation

Governance Consequences


without redefining:

Identity

Capability

Resource

Selection

Resolution

Admission

Language Surfaces


The architecture must distinguish:

Observation
        ≠
Trust

Identity
        ≠
Trust

Trust
        ≠
Integrity

Integrity
        ≠
Governance Consequence


and provide a destination for the trust-related concerns intentionally routed here by ADR‑0103 and ADR‑0104.

3A. Illustrative Examples

Examples appearing in this ADR are illustrative.

They are not normative syntax.

Language ownership remains ADR‑0106.

4. Decision

The architecture adopts:

Provenance

Trust

Integrity

Governance Consequences


as first-class architectural concepts.

ADR‑0105 owns:

Trust Evaluation

Integrity Evaluation

Governance Consequences

Provenance Evaluation


ADR‑0105 does not own:

Identity

Capability

Resource Observation

Filtering

Selection

Resolution

Admission

4A. Normative Requirements
NR‑1

Provenance SHALL be representable.

Unknown provenance SHALL be representable.

NR‑2

Trust SHALL be separable from:

Identity

Capability

Resource Observation

NR‑3

Integrity SHALL be separable from trust.

NR‑4

Governance consequences SHALL be explicit.

NR‑5

Trust participation, integrity evaluation, provenance evaluation and governance consequences SHALL be auditable.

NR‑6

Trust SHALL consume evidence.

Trust SHALL NOT create evidence.

NR‑7

Integrity SHALL consume evidence.

Integrity SHALL NOT fabricate evidence.

NR‑8

Trust participation SHALL NOT redefine:

Selection

Resolution

Admission

NR‑9

Governance consequences SHALL follow findings.

Governance consequences SHALL NOT produce findings.

NR‑10

Historical provenance SHALL be immutable.

Trust, integrity and governance outcomes SHALL NOT rewrite provenance.

4B. Foundation Versus Policy

ADR‑0105 establishes architectural foundation.

It does not establish policy.

FA‑1

ADR‑0105 establishes governance participation.

FA‑2

ADR‑0105 does not establish governance policy.

FA‑3

ADR‑0105 establishes trust evaluation surfaces.

FA‑4

ADR‑0105 does not establish trust decisions.

FA‑5

ADR‑0105 establishes integrity evaluation surfaces.

FA‑6

ADR‑0105 does not establish organisation-specific integrity rules.

5. Architectural Positions
P‑1

Observation is not trust.

ADR‑0103 owns observation.

ADR‑0105 owns trust evaluation of observations.

P‑2

Identity is not trust.

ADR‑0101 owns identity.

ADR‑0105 owns trust evaluation concerning identity evidence.

P‑3

Trust is not integrity.

Trust and integrity remain separate evaluations.

P‑4

Governance consequence is not trust evaluation.

Governance acts on findings.

Governance does not create findings.

P‑5

Trust participates in decisions.

Trust does not own decisions.

6. Provenance
6.1 Ownership

ADR‑0105 owns provenance evaluation.

Provenance records where evidence originated.

6.2 Provenance Does Not Imply Trust

Known origin provides evidence.

Known origin does not establish trust.

6.3 Provenance Participation

Provenance may participate in:

Trust Evaluation

Integrity Evaluation

Governance Evaluation


while remaining distinct from all three.

6A. Provenance Immutability And Trust Revocation

6A.1 Immutability

Provenance records historical facts.

Historical provenance is immutable.

Trust SHALL NOT rewrite provenance.

Integrity SHALL NOT rewrite provenance.

Governance SHALL NOT rewrite provenance.

6A.2 Trust Revocation

Trust may change.

Historical facts do not.

Trust revocation does not modify:

Existing Traces

Existing Logs

Historical Provenance

Trust revocation may affect future behaviour through governance decisions.

6A.3 Replay Posture

Replay is a new execution request.

Replay is evaluated under current trust.

Replay is evaluated under current governance.

A previously valid execution may become non-replayable following trust revocation.

Historical records remain unaffected.

Replay ownership, including Deterministic Replay Inputs, remains ADR‑0104.

This section records participation posture only.

6B. Provenance Evaluation Inputs

Provenance evaluation consumes historical records.

A meaningful provenance chain is capable of answering:

User / Account / Role

Assembly

Scena

Registry Object

Plugin Distribution

Plugin Version

Namespace

Plugin-of-Origin is an architectural fact.

The platform should remain capable of determining which plugin distribution caused a registry object to exist.

Publisher identity is governance-relevant.

Publisher identity, when known, is historically preserved.

Subsequent changes do not rewrite historical records.

Dependency note: Plugin Distribution and Plugin Version chain links cannot exist until ADR‑0101 implementation work lands.

No provenance storage model or serialization format is adopted (OQ‑3).

7. Trust
7.1 Ownership

ADR‑0105 owns trust evaluation.

7.2 Trust Inputs

Trust evaluation may consume:

Identity Evidence

Provenance Evidence

Observation Evidence

Federation Evidence

Integrity Findings

7.3 Trust Outputs

Trust evaluation produces:

Trust Findings

Confidence Findings

Governance Inputs

7.4 Trust Does Not Own Resolution

Resolution ownership remains ADR‑0104.

Trust participation does not transfer ownership.

7A. Composite Trust Layering

Trust is a composite concern.

Plugin declares trust-related metadata.

Runtime evaluates trust.

Engines apply findings through admissibility and policy.

Governance determines consequences.

Declaration-side trust metadata participates as evidence.

Declaration is not evaluation.

Evaluation ownership remains ADR‑0105.

Application ownership remains ADR‑0104.

Consequence ownership remains ADR‑0105.

8. Integrity
8.1 Ownership

ADR‑0105 owns integrity evaluation.

8.2 Integrity Inputs

Integrity evaluation may consume:

Observation Records

Provenance Records

Signatures

Verification Evidence

Federation Records

8.3 Integrity Is Not Trust

Integrity findings do not imply trust findings.

Trust findings do not imply integrity findings.

8A. Integrity Events And Audit Records

Integrity changes are recorded as historical events.

Illustrative integrity event records include:

Original Hash

Current Hash

Integrity Status

Integrity Failure Reason

Integrity failure does not rewrite provenance.

Governance events exist as independent records.

Governance events do not mutate historical execution records.

No integrity event format is adopted (OQ‑4).

9. Governance Consequences
9.1 Ownership

ADR‑0105 owns governance consequences.

9.2 Governance Consequences Follow Findings

Governance consumes:

Trust Findings

Integrity Findings

Provenance Findings


Governance does not produce them.

9.3 Illustrative Outcomes

Illustrative outcomes include:

Allow

Restrict

Require Review

Deny

Record

Escalate


No governance taxonomy is ratified.

9A. Change Tolerance

A strict integrity-failure-immediately-rejects model is insufficient.

The adopted principle is:

Integrity State

Governance Decision

Operational Consequence

rather than:

Integrity State

Automatic Execution Failure

Governance determines consequences (§9.2).

10. Accepted Handoffs From ADR‑0103

ADR‑0103 explicitly routed the following concerns to ADR‑0105.

ADR‑0105 accepts ownership of:

Observation Transport Integrity

Trust-Boundary Exposure

Provenance Relationship

10.1 Observation Transport Integrity

ADR‑0103 §11.6 assigned ownership of transport integrity concerns to ADR‑0105.

ADR‑0105 accepts that ownership.

The current estate registry-object sync engine operates with signature verification disabled (verify_signatures=False).

That posture is a recorded estate fact and a recorded boundary hazard (ADR‑0103 §11.6).

Observation federation SHALL NOT inherit integrity-weakening transport postures without explicit ADR‑0105 governance.

Signature verification remains an integrity evaluation input (§8.2).

Transport integrity ownership does not transfer observation ownership.

Observation remains ADR‑0103.

10.2 Trust-Boundary Exposure

ADR‑0103 OQ‑6 identified:

What information
may safely cross
trust boundaries?


ADR‑0105 accepts this concern.

10.3 Provenance Relationship

ADR‑0103 OQ‑5 identified the relationship between:

Observation

Provenance


ADR‑0105 accepts ownership of that relationship.

11. Accepted Handoffs From ADR‑0104

ADR‑0104 explicitly routed trust participation concerns to ADR‑0105.

ADR‑0105 accepts ownership.

11.1 Resolution Participation

Trust may participate in resolution.

Resolution ownership remains ADR‑0104.

11.2 Admission Participation

Trust may participate in admission.

Admission ownership remains ADR‑0104.

11.3 Governance Participation

Governance participation ownership belongs to ADR‑0105.

11.4 FB‑3 Trust & Integrity Routing

ADR‑0104 routes FB‑3 trust and integrity implications to ADR‑0105.

ADR‑0105 accepts ownership of:

Trust Implications

Integrity Implications

Governance Implications


ADR‑0105 does not assume ownership of:

Failure Behaviour

Resolution Behaviour


which remain ADR‑0104 concerns.

11A. Participation Surfaces

Trust and governance findings participate through distinct surfaces.

Resolution-time participation occurs within the resolution pipeline (ADR‑0104 §14).

Admission participation occurs within admission evaluation (ADR‑0104 §10.4).

The two surfaces shall not be collapsed (ADR‑0104 §21).

The pipeline trust and governance-consequence ownership grant originates in ADR‑0103 §14.1.

Participation does not transfer ownership.

Resolution, admission and candidate-set ownership remain ADR‑0104.

12. Trust Evaluation

ADR‑0105 owns trust evaluation.

Trust evaluation consumes evidence.

Trust evaluation produces findings.

ADR‑0105 does not mandate implementation mechanisms.

13. Integrity Evaluation

ADR‑0105 owns integrity evaluation.

Integrity evaluation consumes evidence.

Integrity evaluation produces findings.

ADR‑0105 does not mandate implementation mechanisms.

14. Governance Evaluation

ADR‑0105 owns governance consequences.

ADR‑0105 does not mandate governance policy.

ADR‑0105 defines ownership only.

15. Relationship To ADR‑0101

ADR‑0101 owns:

Identity

Manifest

Distribution

Registration


ADR‑0105 consumes identity evidence.

ADR‑0105 does not redefine identity.

16. Relationship To ADR‑0102

ADR‑0102 owns:

Capability

Trait

Capability Matching


ADR‑0105 consumes outputs.

ADR‑0105 does not redefine capability architecture.

17. Relationship To ADR‑0103

ADR‑0103 owns:

Observation

Resources

Federation

Filtering

Freshness


ADR‑0105 consumes observations.

ADR‑0105 evaluates trust concerning observations.

ADR‑0105 does not create observations.

18. Relationship To ADR‑0104

ADR‑0104 owns:

Candidate

Candidate Set

Selection

Resolution

Admission


ADR‑0105 participates.

ADR‑0105 does not assume ownership.

18A. Relationship To ADR‑0095 Through ADR‑0100
ADR‑0095

Trust is not a new semantic resolution domain.

ADR‑0105 introduces ownership, not a fifth domain.

ADR‑0096

Trust evaluation participates in deterministic processes.

ADR‑0105 does not weaken deterministic selection.

ADR‑0097

Trust participation operates within the RegistryHub architectural model.

ADR‑0098

Trust participates through established participation mechanisms.

ADR‑0099

ADR‑0105 consumes trust, provenance and integrity vocabulary.

No duplicate vocabulary is introduced.

ADR‑0100

Identity remains evidence.

Identity does not become trust.

No identity-resolution mechanism is introduced.

18B. Determinism Composition

Trust findings participate in deterministic processes as recorded inputs.

Integrity findings participate in deterministic processes as recorded inputs.

Inputs are frozen at the point of consumption.

ADR‑0096 replay identity is preserved.

ADR‑0104 frozen selection composition is preserved.

No alternate replay logic is introduced.

The changing nature of trust evaluation does not weaken determinism.

18C. Relationship To Estate And Earlier Baseline

The estate contains existing trust, provenance and security architecture.

ADR‑0105 relates to it as follows.

ADR‑0005 Registry Provenance Model — Consumed.

Provenance evaluation builds upon, and does not redefine, the registry provenance model.

ADR‑0010 Registry Provenance Contract — Consumed.

The provenance contract is existing estate machinery.

ADR‑0011 Provenance Invariants — Consumed.

Provenance invariants remain binding.

ADR‑0012 Provenance Serialization Format — Consumed.

No new serialization format is introduced (OQ‑3).

ADR‑0013 Provenance Governance Semantics — Consumed.

Provenance governance semantics remain estate machinery.

ADR‑0019 Registry Trust Model — Clarified.

ADR‑0105 establishes architectural ownership of trust evaluation without redefining the registry trust model.

ADR‑0020 Registry Signature Verification Model — Consumed.

Signature verification remains an integrity evaluation input (§10.1).

ADR‑0021 Registry Tamper Detection Model — Consumed.

Tamper evidence remains an integrity concern within ADR‑0105 ownership.

ADR‑0022 Security Governance Semantics — Consumed.

Security governance semantics remain estate machinery.

ADR‑0048 Federation Trust Model — Clarified.

Federated trust concerns are acknowledged.

Federated trust synchronisation is recorded, not resolved (§21A).

ADR‑0007 Registry Security Model — Consumed.

ADR‑0018 Loader Discovery Security Gate — Consumed.

Security gating remains estate machinery.

ADR‑0054 Canonical Governance Policy Set — Consumed.

ADR‑0105 establishes governance participation, not governance policy (§4B).

Consumption-inventory guardrail:

RegistrySignature — acknowledged, not redefined.

trust_rank — acknowledged, not redefined.

TrustScale — acknowledged, not redefined.

SecurityLevel — acknowledged, not redefined.

Provenance chain machinery — acknowledged, not redefined.

Governance-fatal machinery — acknowledged, not redefined.

Attestation surfaces — acknowledged, not redefined.

Existing estate surfaces are consumed as context.

Their vocabulary and behaviour are not redefined by ADR‑0105.

18D. Relationship To ADR‑0006

Compatibility remains owned by ADR‑0006.

ADR‑0105 consumes compatibility.

Compatibility is not redefined.

19. Consequences
Positive

Establishes ownership for:

Provenance

Trust

Integrity

Governance Consequences


Provides the architectural destination for all trust-related concerns routed by ADR‑0103 and ADR‑0104.

Negative

Introduces future requirements concerning:

Trust Models

Governance Models

Integrity Verification

Provenance Representation


which remain future architectural concerns.

They are recorded, not resolved, in §21A Forward Architectural Concerns.

20. Rejected Alternatives
RA‑1

Trust = Identity

Rejected.

RA‑2

Trust = Capability

Rejected.

RA‑3

Observation = Trust

Rejected.

RA‑4

Integrity = Trust

Rejected.

RA‑5

Trust Owns Selection

Rejected.

RA‑6

Trust Owns Resolution

Rejected.

RA‑7

Governance Consequence = Trust Evaluation

Rejected.

RA‑8

Provenance Automatically Creates Trust

Rejected.

RA‑9

Integrity Failure Automatically Prevents Execution

Rejected.

Governance determines consequences (§9A).

21. Open Questions
OQ‑1

What trust model should become canonical?

Deferred.

OQ‑2

What governance taxonomy should become canonical?

Deferred.

OQ‑3

How should provenance be represented?

Deferred.

OQ‑4

How should integrity evidence be standardised?

Deferred.

OQ‑5

What trust-boundary exposure rules are required?

Deferred.

OQ‑6

How should provenance be represented across federation?

Deferred.

OQ‑7

How should governance consequences participate in runtime admission?

Deferred.

21A. Forward Architectural Concerns

The following concerns are recorded but not resolved.

They are not adopted by this ADR.

They are recorded to prevent silent embedding of future governance concerns into foundational architecture.

Governance policy frameworks.

Admission policy frameworks.

Trust scoring schemes.

Reputation systems.

Federated governance models.

Cross-domain governance.

Risk models.

Operational exception models.

Human approval workflows.

Deferred Shared Understanding concerns:

DQ‑1 Frozen Scena trust behaviour.

DQ‑2 In-flight Scena trust behaviour.

DQ‑3 Trust revocation policy levels.

DQ‑4 Governance override semantics.

DQ‑5 Deterministic build guarantees.

DQ‑6 Federated trust synchronisation.

DQ‑7 Integrity-recovery workflows.

Shared Understanding open questions routed here:

SU OQ‑3 Interaction between future GOV architecture and provenance-depth levels.

SU OQ‑4 Frozen and in-flight execution handling after trust changes.

These concerns are recorded, not adopted.

They do not block ratification of this ADR.

A programme-level Plugin Architecture Open Questions Review is expected after ADR‑0105 and ADR‑0106 ratification (commission §11).

22. Outcome

The architecture adopts:

Provenance

Trust

Integrity

Governance Consequences


as first-class architectural concepts.

ADR‑0105 accepts the trust, provenance and integrity handoffs originating in ADR‑0103 and ADR‑0104.

Trust participates in decisions.

Trust does not own decisions.

Integrity evaluates evidence.

Governance consequences respond to findings.

Identity, Capability, Resource, Resolution and Language ownership remain delegated to their respective ADRs.

---

**Filed:** Plugin Architecture Programme (ADR-E — Provenance, Trust & Integrity), 2026-10-27; entered as Draft. Status Ratified — AD-ADR-0105-RATIFICATION-01, 2026-10-27. Ratified following draft review (PASS WITH AMENDMENTS; A-1…A-13 applied) and amendment review (PASS); added to the architectural baseline. ADR-0106 shall consume ADR-0105 as foundational guidance.
