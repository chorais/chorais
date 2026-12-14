AUTHORITY-CHORAIS-MVP-ER-01-WS1-X8419-LOADER-DISPOSITION-01
Authority Ruling: Provenance-Aware Provider Loading and Bounded D-OPT-1 Adoption

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS-1
Classification: Authority disposition and bounded certified-surface amendment
Status: Draft for issue
Parent commission: AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01

1. Purpose

The Authority considers the X8419 blocker recorded in:

WS1-PHASE2-RECORD.md §3

The investigation establishes that:

The System Probe distribution can be built and independently executed.
Its version declaration and distribution metadata agree.
Its manifest can be admitted through existing component-level mechanisms.
The canonical provider entry-point loader rejects the installed distribution before loading.
The rejection arises from authoritative-envelope requirements that ordinary installed entry points cannot satisfy.
No currently sanctioned distribution-signing mechanism was identified.
The existing pipes-category loader provides a recorded shadow-compatible precedent.

The Authority must determine how local developer-owned plugins may participate without weakening the general provider trust boundary.

2. Decision

The Authority SELECTS D-OPT-1 WITH A PROVENANCE-AWARE RESTRICTION.

The accepted pipes-category shadow-compatible loading precedent MAY be extended to the provider category, but only for explicitly authorised local development plugins.

This ruling does not establish a general warning-first posture for independently installed third-party providers.

The distinction between plugin origin, ownership, installation scope, trust and execution authority SHALL remain explicit.

3. Plugin Origin Classifications

The loader SHALL distinguish the following proposed classifications.

Classification	Meaning	Loading posture
LOCAL-DEVELOPER	Explicitly registered plugin owned or controlled by the current developer	Eligible for bounded shadow-compatible loading
WORKSPACE-OWNED	Plugin explicitly registered within the active workspace's authorised configuration	Eligible only after workspace authority validation
INSTALLED-THIRD-PARTY	Installed distribution without verified local ownership	Existing strict posture
VERIFIED-DISTRIBUTION	Distribution satisfying an independently established verification contract	Existing applicable verified posture
UNKNOWN-ORIGIN	Ownership or provenance cannot be established	Fail closed

These classifications are proposed loader-policy inputs, not new canonical registry identity categories.

The Executor SHALL map them to existing provenance and trust contracts wherever possible.

Important distinction

A plugin's namespace is not evidence of ownership.

A distribution declaring workspace does not thereby become workspace-owned.

Likewise, a distribution installed into a developer's virtual environment is not automatically developer-owned.

4. Local Developer Ownership

A plugin may qualify for the LOCAL-DEVELOPER loading posture only when all applicable conditions hold.

LD-1: Explicit registration

The plugin is explicitly identified in an authorised local development configuration.

LD-2: Distribution identity

The installed distribution identity and version are known and exact-match validated.

LD-3: Source attribution

The plugin's source or installed artefact is associated with the declared local development registration.

LD-4: Environment scope

The registration is explicitly limited to the applicable development or test environment.

LD-5: Authorisation

The current development authority has explicitly permitted that plugin to be loaded.

LD-6: Provenance

The loader records the source of the ownership determination.

LD-7: No trust promotion

Local ownership does not imply verified publisher signature, production trust or execution authorisation.

LD-8: Revocation

Removal or invalidation of the local registration makes subsequent loading ineligible.

No single indicator, including path location, package name, editable installation or namespace, is sufficient on its own.

5. Workspace Plugin Alternative

The Authority recognises a second possible implementation pathway:

Explicit workspace-level plugin registration.

This may provide a cleaner developer experience than treating every local plugin as a globally installed provider.

5.1 Workspace identity

A workspace plugin SHALL be associated with:

An identified workspace.
An explicit plugin registration.
A declared plugin identity and version.
A controlled source or distribution reference.
Applicable workspace governance.

5.2 Loader precedence

The Executor SHALL examine the existing static-registration precedence rule before introducing workspace participation.

The proposed policy is:

Existing canonical identity and collision rules remain authoritative.
Explicit workspace registrations may participate through the existing registration machinery.
A workspace registration must not silently override a different admitted plugin identity.
Static precedence must not bypass admission or governance.
An invalid higher-precedence registration must not silently fall back to a lower-precedence candidate.
Candidate selection and refusal must remain attributable.

5.3 Workspace eligibility

Workspace ownership SHALL be established by explicit registration and applicable authority evidence.

A plugin does not qualify merely because it resides under a workspace directory.

5.4 Relationship to System Probe

System Probe may be used to evaluate workspace-level participation if that can be achieved through existing authorised contracts.

However, the existing chorais-probe distribution and its canonical chorus.providers entry-point pathway remain the primary WS-1 conformance target.

The Executor SHALL NOT replace that target with a workspace-only shortcut.

6. Loader Decision Sequence

The provider loader SHALL distinguish:

Discovery → Origin Classification → Loader Eligibility → Loading → Canonical Admission → Capability Resolution → Runtime Authorisation → Execution

These stages must not collapse.

6.1 Discovery

Identify the plugin candidate and its declared identity.

6.2 Origin classification

Determine whether the candidate has sufficient evidence for an authorised local-development or workspace loading posture.

6.3 Loader eligibility

Select the applicable pre-load policy.

Unknown or unsupported origin classifications SHALL fail closed.

6.4 Loading

Only an eligible candidate may enter the corresponding loading pathway.

6.5 Canonical admission

Loaded plugin material must still satisfy the existing admission and manifest contracts.

6.6 Runtime execution

Invocation remains governed by the existing tool governance and capability-resolution mechanisms.

Successful loading is not successful admission. Successful admission is not permission to execute.

7. D-OPT-1 Scope

The Authority authorises a narrowly bounded extension of the existing provider loader's gate-payload construction.

Permitted surface

chorais/execution/admission.py

Specifically, the provider entry-point loading branch and the minimum associated logic required to distinguish authorised local loading from the existing strict pathway.

Required behaviour

For explicitly authorised local-development candidates:

The loader may use the accepted shadow-compatible precedent.
Missing authoritative signature evidence must remain recorded as missing.
Loading must not fabricate verified provenance.
Canonical post-load admission remains mandatory.
Runtime authorisation remains mandatory.

For other candidates:

Existing strict loader behaviour remains in force.
X8419 refusal remains available.
No warning-first fallback is introduced merely because strict verification fails.

Scope limitation

This is an I-11 certified-surface extension, not a general change to provider trust doctrine.

8. Security and Provenance Requirements
8.1 No fabricated authority

The implementation SHALL NOT fabricate:

Signature status.
Signature authority.
Publisher verification.
Provenance chains.
Developer ownership.
Workspace ownership.

8.2 No implicit trust

Installation does not establish trust.

Manifest declaration does not establish trust.

Namespace selection does not establish trust.

8.3 Pre-load versus post-load protection

The Authority recognises that importing a Python plugin may execute module-level code.

Consequently, post-load admission cannot be represented as equivalent to pre-load security verification.

The local-development pathway SHALL be described as an explicitly authorised execution-risk posture, not as cryptographic verification.

8.4 Auditability

Every loading decision SHALL record:

Plugin identity.
Distribution identity.
Origin classification.
Basis of local or workspace authorisation.
Selected loader policy.
Admission outcome.
Applicable warnings or refusals.

8.5 Production boundary

The local-development shadow-compatible pathway SHALL NOT become the default production loading policy.

9. Implementation Boundary

The Authority permits:

A bounded provider-loader change in admission.py.
Reuse of the accepted pipes-category precedent.
A minimal policy input for explicit local/workspace eligibility, provided it uses existing authorised configuration and provenance contracts.
Additive conformance tests.
Diagnostic and evidence carriage.
An I-11 freeze-ledger entry.

The Authority does not permit:

Changes to admission_security_gate.py.
New signature fabrication.
General third-party warning-first loading.
Unrestricted workspace auto-discovery.
A second plugin registry.
Governance bypass.
Modification of frozen tool vocabulary.
New provider execution engines.
Changes to unrelated certified surfaces.

If origin classification requires a new trust authority, registry category or governance mechanism beyond the existing contracts, implementation SHALL stop for further Authority determination.

10. Relationship to Existing Rulings

This disposition SHALL consume:

G-14 Option A′ + D.
EBC-1A..I.
D9 version-carrier ruling.
D10 capability participation ruling.
D11 entry-point declaration ruling.
CS-B certified-surface ratification.
A-2 Option 1 plugin invocation bridge.
Existing standing pauses.

No previous ratification is superseded except to the extent of the explicitly authorised I-11 provider-loader extension.

11. Freeze Requirements

admission.py remains XM8-pinned.

The Executor SHALL record:

Original digest.
I-3 version-carrier modification.
I-11 loader-policy modification.
Resulting digest.
Regression evidence.
Required re-freeze authority.

I-11 SHALL remain separately attributable from I-3.

No lockdown manifest update is authorised merely by this ruling.

12. Implementation Stop Conditions

Implementation SHALL stop if:

ST-I11-1: Local ownership cannot be established without inventing authority.

ST-I11-2: The proposed workspace mechanism bypasses canonical admission.

ST-I11-3: An unknown third-party distribution becomes eligible for warning-first loading.

ST-I11-4: Strict X8419 negative-path behaviour is weakened for non-eligible candidates.

ST-I11-5: A new trust model is required.

ST-I11-6: An excluded certified surface requires modification.

ST-I11-7: Loader precedence causes an unauthorised identity override.

ST-I11-8: A rejected candidate silently falls back to another candidate.

ST-I11-9: Plugin import is represented as safe solely because post-load admission exists.

ST-I11-10: The implementation cannot distinguish an authorised local candidate from an unverified installed distribution.

13. Final Determination

D-OPT-1 SELECTED WITH LOCAL-DEVELOPMENT RESTRICTIONS.

WORKSPACE-LEVEL PARTICIPATION PERMITTED FOR CONFORMANCE ASSESSMENT, NOT AS AN ADMISSION BYPASS.

I-11 BOUNDED PROVIDER-LOADER MODIFICATION AUTHORISED UPON ISSUE.

STRICT THIRD-PARTY LOADING POSTURE RETAINED.

NO SIGNATURE OR PROVENANCE FABRICATION AUTHORISED.

NO STANDING PAUSE LIFTED.

NO GENERAL PLUGIN TRUST POLICY CHANGE AUTHORISED.

Authority: figurativelycthulhu

End of Ruling.

ADDENDUM I-11: Acceptance Test Matrix

Parent ruling: AUTHORITY-CHORAIS-MVP-ER-01-WS1-X8419-LOADER-DISPOSITION-01
Classification: Binding conformance and negative-path acceptance requirements
Authority: figurativelycthulhu

1. Acceptance Objective

Prove that the provider loader:

Distinguishes explicitly authorised local plugins from unverified installed distributions.
Preserves the strict loading posture for non-eligible candidates.
Uses canonical admission after eligible loading.
Does not confuse ownership, provenance, trust and execution authority.
Preserves deterministic, attributable failure behaviour.

2. Test Matrix

ID	Test	Expected outcome
I11-01	Explicitly authorised local System Probe	Eligible for bounded loading
I11-02	Local plugin without explicit registration	Refused
I11-03	Installed third-party distribution	Strict loader policy retained
I11-04	Unknown-origin distribution	Fail closed
I11-05	Plugin falsely declares local ownership	Refused
I11-06	Plugin declares workspace namespace without workspace authority	Refused
I11-07	Valid workspace registration	Eligible only under recorded workspace policy
I11-08	Workspace registration outside active workspace	Refused
I11-09	Workspace registration removed	Subsequent loading refused
I11-10	Entry-point/distribution version mismatch	Fail closed
I11-11	Manifest version mismatch	Fail closed
I11-12	Missing signature evidence on authorised local plugin	Recorded as missing; never verified
I11-13	Missing signature evidence on third-party plugin	Existing strict refusal
I11-14	Eligible plugin fails canonical admission	No registration committed
I11-15	Eligible plugin admitted but invocation prohibited	No subprocess started
I11-16	Invalid higher-precedence workspace registration	No silent fallback
I11-17	Plugin identity collision	Explicit collision outcome
I11-18	Loading decision trace	Origin, policy and outcome attributable
I11-19	Existing pipes-category tests	Unchanged and passing
I11-20	Existing X8419 negative tests	Applicable strict-path refusals remain passing
I11-21	Real installed System Probe wheel	Canonical provider scan succeeds only when explicitly authorised
I11-22	Same wheel without local authorisation	Canonical scan refuses
I11-23	Unauthorised capability invocation	SP-08 process-non-start evidence
I11-24	Replay/provenance inspection	No fabricated signature or ownership claim
I11-25	Loader configuration absent	Strict default posture
I11-26	Local-development policy used in production posture	Refused
I11-27	Multiple candidates with different eligibility	Each evaluated independently; no trust inheritance
I11-28	Loader import failure	Explicit failure; no partial admission

3. Mandatory Real-Distribution Tests

At least three tests SHALL use actual installed distribution metadata rather than synthetic entry-point doubles.

RD-1: Authorised local distribution

Install the actual System Probe wheel in an isolated test environment.
Establish explicit local authorisation.
Execute canonical discovery and admission.
Verify correct identity, version and provenance.
Verify the eligible loading pathway is selected.

PASS: Real installed distribution admitted under the authorised local posture.

RD-2: Same distribution without authorisation

Use the same wheel and metadata.
Remove the local authorisation.
Execute canonical discovery.

PASS: The strict loader policy refuses the distribution.

RD-3: Unverified third-party distribution

Use an independently identified test distribution.
Do not grant local ownership or workspace authorisation.
Execute canonical discovery.

PASS: The distribution does not acquire local-development eligibility.

These tests must not rely on fabricated signature attributes.

4. Workspace Precedence Tests

The Executor SHALL verify the existing static-registration precedence behaviour before relying on it for workspace plugins.

Required tests:

Explicit workspace registration is distinguishable from discovered distribution registration.
Workspace ownership evidence is validated independently of namespace.
Versioned identities remain exact-match.
An invalid workspace registration cannot silently override an admitted plugin.
A refused higher-precedence candidate does not silently trigger an unauthorised fallback.
Registry and invocation provenance identify the selected registration source.

Important: If the existing precedence contract cannot express these distinctions, the Executor SHALL record a design gap rather than invent a new precedence model under I-11.

5. Security Boundary Tests

The Executor SHALL establish that:

No unverified distribution receives fabricated signature status.
No plugin gains execution authority from successful loading alone.
No plugin gains trust merely by using the workspace namespace.
No arbitrary installed distribution qualifies as developer-owned.
Strict-path X8419 refusal remains effective.
Post-load admission failures do not commit registry state.
Runtime refusal prevents System Probe subprocess execution.
Local-development eligibility cannot silently propagate into production.

Critical distinction

SP-08 proves refusal before the shell subprocess starts. It does not prove that Python plugin import was prevented.

The acceptance report SHALL state both facts separately.

6. Freeze and Regression Acceptance

I-11 recorded separately from I-3.
admission.py original and resulting digests recorded.
Existing loader tests remain green.
Existing pipes-category behaviour unchanged.
Existing strict X8419 tests remain green.
Full unit regression suite passes.
No excluded certified surface modified.
No unauthorised manifest re-pin.
No standing pause lifted.

7. Acceptance Gates

Gate I11-A: Origin Classification

Authorised local, workspace, third-party and unknown origins are distinguishable through verifiable evidence.

Gate I11-B: Loader Policy

Only eligible local/workspace candidates receive the bounded shadow-compatible posture.

Gate I11-C: Canonical Admission

Eligible loading still passes through canonical admission and registry mechanisms.

Gate I11-D: Governance

No loading decision grants invocation authority.

Gate I11-E: Regression

Existing strict-path security behaviour and accepted pipes behaviour remain intact.

Gate I11-F: Real Distribution

The actual installed System Probe wheel passes the authorised path and fails without the required authorisation.

8. Required Executor Deliverables

I11-D1: Origin and ownership classification report.
I11-D2: Loader-policy implementation report.
I11-D3: Workspace precedence assessment.
I11-D4: Real-distribution conformance results.
I11-D5: Negative-path security results.
I11-D6: Freeze and regression report.
I11-D7: Authority acceptance recommendation.

The Executor SHALL classify the result as:

PASS
PASS WITH RESIDUAL CONCERNS
BLOCKED
RETURN FOR AUTHORITY

No self-acceptance or closure is authorised.

9. Final Addendum Direction

The Executor SHALL implement the smallest conformant solution that distinguishes explicitly authorised local plugin participation from unverified third-party loading.

The existing pipes-category precedent may be consumed, but its warning-first behaviour SHALL NOT become a general provider-loading default.

Workspace-level plugin participation may be evaluated and demonstrated where existing contracts permit.

Any new workspace trust or precedence semantics require separate Authority determination.

I-11 must prove that local developer convenience and canonical governance can coexist without treating unverified code as trusted code.

Authority: figurativelycthulhu

End of Addendum I-11.
