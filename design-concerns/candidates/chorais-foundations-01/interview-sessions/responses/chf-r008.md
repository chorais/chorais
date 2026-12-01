# CHF-R008 — Captured interview response

Question: CHF-06
Additional questions informed: CHF-07, CHF-09
Source: Commissioning user's response through the interview form
Interview date: 2026-11-30
Interview subject: Commissioning user; no additional authority inferred
Confidence: Unknown; no score supplied
State: Answered for the requested explanatory purpose
Evidence classification: Candidate explanatory evidence

The wording below is captured as supplied. Decision examples are hypothetical
and presuppose the relevant recorded authority; a review conclusion alone does
not constitute an acceptance act. These three scopes are not a new precedence
hierarchy or authority assignment.

---

CHF-06 — Governance In Three Different Senses
Draft Interview Response

Status: Candidate explanatory evidence

I think this is one of the most important distinctions in Chorais because governance appears everywhere, but not always with the same meaning.

The easiest mistake a reader can make is to assume:

Governance
    =
one thing


when in reality the corpus appears to use governance in at least three distinct scopes:

Runtime Governance
Architectural Governance
Programme Governance


These are related.

They are not interchangeable.

A decision in one scope does not automatically establish authority in another.

The Core Distinction

I would explain the three scopes through the question they answer.

Scope	Governs	Primary QuestionRuntime Governance	Executions	"May this happen?"
Architectural Governance	System design	"How must this work?"
Programme Governance	Project evolution	"How do we decide what to build and adopt?"

The same word appears in all three cases because each concerns control and accountability.

The objects being governed are different.

Runtime Governance

Runtime Governance governs behaviour.

Its concern is operational.

Questions include:

Is this action allowed?

Is this participant admissible?

Is this capability authorised?

What policy applies?

What constraints apply?

What identities are involved?


Runtime Governance operates on executions.

It exists at the point where work happens.

This is the governance most closely aligned with the Host authority discussions from CHF‑03.

The Host determines:

policy;
admissibility;
identity;
governance posture.

The Engine performs work within those constraints.

The Engine does not become the governance authority.

Architectural Governance

Architectural Governance governs structure.

Its concern is not whether an execution may occur.

Its concern is how systems are allowed to be constructed.

Questions include:

Who owns authority?

Where does capability belong?

How are boundaries defined?

What is identity?

How does resolution work?

What responsibilities belong to which subsystem?


ADRs primarily operate in this scope.

When ADR‑0093 establishes:

Host owns authority; Boundary owns translation; Engine owns capability.

that is not a runtime permission.

It is an architectural rule.

The rule constrains design.

It does not itself execute anything.

Programme Governance

Programme Governance governs change.

Its concern is neither execution nor architecture directly.

Its concern is:

How are decisions made?

How are reviews recorded?

How is work accepted?

How are disagreements resolved?

How is evidence evaluated?

How does the programme evolve?


Fugue largely exists in this space.

The programme concerns:

commissions;
reviews;
findings;
acceptance;
reconciliation;
evidence;
authority decisions.

These activities govern how the project evolves over time.

They do not directly govern runtime execution.

Why They Must Remain Separate

I think the most important point is:

A governance decision is only authoritative within the governance scope that produced it.

For example:

Example 1 — Programme Decision

A review may conclude:

ADR-0093 accepted.


That establishes programme acceptance.

It does not itself execute anything.

The acceptance does not automatically authorise a runtime action.

Example 2 — Architectural Decision

ADR‑0093 may establish:

Host owns authority.


That establishes an architectural rule.

It does not automatically permit a specific execution.

Runtime governance still determines whether a particular activity is admissible.

Example 3 — Runtime Decision

An execution may determine:

Provider B is authorised.


That authorises that execution within its runtime context.

It does not amend architecture.

It does not ratify programme policy.

It does not alter ADRs.

A Combined Illustration

Imagine the programme decides:

Introduce a Cognition engine.

Programme Governance

The proposal is reviewed.

Evidence is gathered.

Acceptance is recorded.

The programme decides that this work should enter the estate.

Architectural Governance

The architecture establishes:

Host owns authority

Boundary owns translation

Engine owns capability


and defines how a Cognition engine must integrate.

Runtime Governance

A running execution later asks:

May this Cognition capability be used
for this request?


Runtime policies determine the answer.

The fact that the engine exists does not automatically mean it is permitted to run.

Relationship Between The Three

I think the relationship is best understood as:

Programme Governance
    governs change

Architectural Governance
    governs structure

Runtime Governance
    governs behaviour


Each layer may influence the others.

None automatically overrides the others.

What A Decision Does Not Do

I would explicitly state:

Programme acceptance does not:
authorise runtime execution;
prove implementation conformance;
alter architecture automatically.
Architectural decisions do not:
authorise individual executions;
establish business approval;
guarantee implementation.
Runtime decisions do not:
modify architecture;
ratify programme doctrine;
establish future policy.
Why Chorais Uses The Same Word

The shared theme is accountability.

Each governance scope answers:

Who decides?

Under what authority?

Using what evidence?

Within what limits?


What changes is the thing being governed:

Runtime Governance
    governs actions

Architectural Governance
    governs system responsibilities

Programme Governance
    governs evolution

Draft Finding

The term Governance in Chorais should be treated as a family of related concepts rather than a single mechanism.

Runtime Governance determines what may happen.

Architectural Governance determines how the system is allowed to be structured.

Programme Governance determines how the estate evolves and how decisions are recorded.

A decision in one scope provides evidence and context to the others, but does not automatically establish authority within them.

This separation is intentional and mirrors a recurring Chorais principle:

authority remains with the authority that owns the concern.
