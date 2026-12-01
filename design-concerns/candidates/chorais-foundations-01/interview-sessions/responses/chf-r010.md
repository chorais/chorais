# CHF-R010 — Captured interview response

Question: CHF-09
Source: Commissioning user's response through the interview form
Interview date: 2026-11-30
Interview subject: Commissioning user; no additional authority inferred
Confidence: Unknown; no score supplied
State: Answered for the requested evidence-classification purpose
Evidence classification: Candidate explanatory evidence

The wording below is captured as supplied. K classifies bounded known
instances, not recurrence. For governance scopes, the subject specifically
limits K to a clarification need, not a demonstrated erroneous belief.
No O-class recurrence is established.

---

CHF-09 — Which Misunderstandings Are Actually Observed?
Draft Interview Response

Status: Candidate explanatory evidence
 Purpose: Distinguish observed misunderstandings from architectural distinctions, documentation risks and interview hypotheses.

I strongly agree with the framing of the question.

A distinction existing in an ADR or discovery report is not evidence that readers repeatedly make that mistake.

Likewise, a documentation warning is not proof of an observed misunderstanding.

For CHF-09 I would therefore explicitly separate:

Observed
Known Once
Plausible Risk
Source-Prohibited Conflation
Unknown


rather than reducing everything to "common misunderstanding".

Classification Framework
O — Observed

Observed repeatedly through actual discussions, reviews, implementation work or interviews.

Evidence of recurrence exists.

K — Known Instance

At least one concrete instance exists.

Recurrence not established.

P — Plausible Reader Risk

The misunderstanding has not been observed but is likely because of terminology, naming or concept relationships.

S — Source-Prohibited Conflation

The sources explicitly distinguish the concepts.

Whether readers actually confuse them remains unknown.

U — Unknown

No evidence available.

1. Chorais = Runtime
Classification

P + S

Rationale

The corpus repeatedly distinguishes:

Chorais
Chord
Runtime
Cognition
Programme

and CHF‑01 spent considerable effort establishing that Chorais names the platform rather than a single subsystem.

However I cannot honestly claim a recurring history of people misunderstanding this.

The risk feels real.

The evidence for recurrence is absent.

Status

Recurrence Unknown.

2. Chorais = Chord
Classification

P

Rationale

Languages often become synonymous with platforms.

Because Chord is highly visible, readers may assume it is the whole platform.

But I do not have direct evidence of recurring confusion.

Status

Recurrence Unknown.

3. Registry = RegistryHub
Classification

S

Rationale

The concept inventory explicitly warns against collapsing Registry into RegistryHub, an API, a store or a discovery service. The distinction exists in the source material.

However the existence of that warning is not proof of repeated misunderstanding.

Status

Recurrence Unknown.

4. Discovery = Selection
Classification

S

Rationale

The ADRs and concept seeds clearly separate:

Discovery
    finds candidates

Selection
    chooses candidates


The distinction is source-backed.

Direct evidence of recurring confusion has not been established.

Status

Recurrence Unknown.

5. Selection = Resolution
Classification

S

Rationale

The resolution family explicitly preserves distinctions between these concepts rather than collapsing them into a single pipeline.

That distinction is architectural doctrine.

Evidence of recurring user confusion has not yet been demonstrated.

Status

Recurrence Unknown.

6. Registry Identity Confers Authority
Classification

S

Rationale

Registry Identity explicitly does not confer authority.

This is an important architectural distinction.

I do not know whether anybody has actually confused the two.

Status

Recurrence Unknown.

7. Freeze = Replay
Classification

K

Rationale

We have at least one concrete occurrence during this interview process.

My own earlier explanation drifted between:

replay,
selection replay,
restart,
recorded artefact validation.

That required correction.

The instance is real.

The recurrence is not established.

Status

Known Instance.

8. Replay = Restart
Classification

K

Rationale

Similarly, the distinction emerged during CHF‑04 refinements.

The concepts clearly required separation.

A concrete example now exists.

A recurring pattern has not been demonstrated.

Status

Known Instance.

9. Boundary Owns Admissibility
Classification

K

Rationale

The CHF‑03 clarification identified exactly this issue.

My explanation drifted toward:

Boundary
    = admissibility


where ADR‑0093 reserves admissibility and governance to the Host.

The misunderstanding occurred.

The recurrence has not been established.

Status

Known Instance.

10. Engine Receives Authority
Classification

K

Rationale

The same CHF‑03 review identified ambiguity around:

receives authority

versus

operates under Host-owned authority.

Again:

one instance exists;

recurrence has not been demonstrated.

Status

Known Instance.

11. Federation = Multiple Machines
Classification

S + P

Rationale

ADR‑0155 explicitly rejects topology-based interpretations and repeatedly states that federation is determined by authority boundary crossing rather than machine count, deployment shape or transport topology.

The distinction is source-backed.

I cannot demonstrate recurring confusion from available evidence.

Status

Recurrence Unknown.

12. Memory = Temporary Storage + Database
Classification

P

Rationale

This is precisely the simplification I nearly made in CHF‑05.

It feels like a natural interpretation.

The interview itself demonstrates the temptation.

However I cannot prove historical recurrence.

Status

Recurrence Unknown.

13. Runtime Governance = Architectural Governance = Programme Governance
Classification

P + K

Rationale

The three concepts naturally share terminology.

CHF‑06 existed largely because they are easy to collapse into a single governance idea.

The interview demonstrates at least one instance requiring clarification.

Recurrence beyond that is not established.

Status

Known Instance for clarification need; recurrence unknown.

14. Fugue = Runtime Governance
Classification

P

Rationale

Given the prominence of governance language in Fugue, a new reader could reasonably assume Fugue governs executions.

The interview answers suggest otherwise, but I have no evidence that people actually make this mistake.

Status

Recurrence Unknown.

Draft Finding

The honest conclusion is that we currently possess very little evidence of recurring audience misunderstanding.

What we possess is:

Confirmed During This Interview
Boundary versus Host authority.
Engine capability versus authority ownership.
Replay versus restart.
Replay versus selection-equivalence replay.
Replay versus recorded-artefact validation.

These are known instances requiring clarification.

Strongly Distinguished By Sources
Registry versus RegistryHub.
Discovery versus Selection.
Selection versus Resolution.
Federation versus topology.
Registry Identity versus authority.

These are source-backed distinctions.

Recurrence remains unknown.

Plausible Documentation Risks
Chorais versus Runtime.
Chorais versus Chord.
Memory versus storage.
Governance-scope collapse.
Fugue versus runtime governance.

These should be documented as risks and explanatory concerns, not as proven audience misunderstandings.

Draft Conclusion

The evidence currently supports an Anti-Collapse Register, not a Misunderstanding Register.

The corpus repeatedly identifies concepts that must remain distinct.

What it does not yet provide is sufficient evidence to claim that readers repeatedly confuse them.

Where recurrence has not been demonstrated, the correct finding is:

Unknown. Distinction is documented; misunderstanding is not yet evidenced.
