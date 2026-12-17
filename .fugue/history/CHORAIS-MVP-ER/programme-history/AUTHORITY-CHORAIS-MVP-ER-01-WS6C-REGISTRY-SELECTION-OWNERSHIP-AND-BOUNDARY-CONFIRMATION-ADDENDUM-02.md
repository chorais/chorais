# AUTHORITY-CHORAIS-MVP-ER-01-WS6C-REGISTRY-SELECTION-OWNERSHIP-AND-BOUNDARY-CONFIRMATION-ADDENDUM-02

WS6-C Scoped Design: Registry Selection Responsibility and Mandatory Boundary Verification

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Phase: WS6-C
Classification: Binding architectural clarification and evidence-only verification
Status: DRAFT FOR AUTHORITY ISSUE

Governing instruments
AUTHORITY-CHORAIS-MVP-ER-01-WS6C-SCOPED-DESIGN-AND-MEMBER-IDENTITY-REGISTRY-COMMISSION-01
AUTHORITY-CHORAIS-MVP-ER-01-WS6C-PERSISTENT-PREDICATE-READY-SYMBOL-TABLE-AND-RESOLUTION-DESIGN-ADDENDUM-01

1. Authority Determination

The Authority establishes the following boundary contract:

A symbol may resolve to zero, one or multiple candidate Registry objects.

Where an executable member requires singular resolution, selection of one eligible candidate from that set SHALL be the responsibility of the Registry, operating under its authorised resolution and selection contract.

Effective IR SHALL consume the Registry's selected identity and preserve the associated resolution evidence.

Effective IR, assembly lowering, WS-3 interpolation and the Chorais runtime SHALL NOT independently implement competing candidate-selection logic.

The symbol table SHALL preserve:

Authored alias.
Registry resolver identity.
Resolution query.
Reserved predicate specification.
Candidate-set evidence.
Registry-selected identity.
Selection provenance.
Stable logical member identity.

This determination assigns architectural responsibility. It does not assert that the existing Registry already implements the required behaviour.

2. Mandatory Registry Boundary Verification

Zed SHALL inspect the existing Registry interfaces, contracts and implementation.

The Executor SHALL provide explicit YES or NO answers to each question.

ID	Required confirmation
REG-C01	Does the Registry currently support resolution returning multiple candidates?
REG-C02	Does the Registry currently own selection of a singular candidate?
REG-C03	Does the Registry expose the selected candidate's stable identity?
REG-C04	Can the Registry distinguish candidate discovery from final selection?
REG-C05	Does the Registry expose sufficient selection evidence for attribution?
REG-C06	Can Effective IR consume the Registry-selected identity without performing independent selection?
REG-C07	Can the existing boundary represent resolver identity and future predicate fields without changing Registry behaviour?
REG-C08	Can the existing Registry contract support repeatable resolution, subject to its current authorised capabilities?

Each answer SHALL include:

Exact interface or implementation reference.
Relevant source location.
Current supported behaviour.
Any missing capability.
Required future contract change, if applicable.

A proposed design, documentation claim or unimplemented interface SHALL NOT be reported as an implemented YES.

3. Negative Findings

If any answer is NO, Zed SHALL:

Record the precise capability gap.
Identify the affected Registry contract.
Explain the implications for WS6-C symbol resolution.
Determine whether WS6-C can proceed with a bounded existing capability.
Propose the smallest separate Registry-authority decision required.

A negative answer SHALL NOT automatically block the entire WS6-C design assessment.

However, an unresolved singular-selection boundary SHALL prevent implementation approval for any pathway depending on that capability.

4. Explicit Registry Modification Prohibition

NO REGISTRY MODIFICATION IS AUTHORISED BY THIS ADDENDUM.

Zed SHALL NOT:

Modify Registry code.
Change Registry selection algorithms.
Extend Registry APIs.
Introduce predicate evaluation.
Introduce new Registry resolvers.
Change Registry identity semantics.
Add implicit fallback selection.
Implement Registry-equivalent selection in Effective IR or runtime.
Modify Registry persistence or recovery behaviour.

Any required Registry modification SHALL return for separate, explicit Authority authorisation.

This prohibition applies even if the proposed change appears additive or backward-compatible.

5. Design Reconciliation

Zed SHALL incorporate the verified Registry boundary into the WS6-C symbol-table design.

The design SHALL distinguish:

Registry responsibility

Candidate discovery.
Candidate eligibility under the Registry contract.
Singular candidate selection.
Selected-object identity.
Resolution evidence.

Effective IR responsibility

Authored alias carriage.
Resolution-contract representation.
Consumption of Registry-selected identity.
Stable logical member identity.
Preservation of selection evidence.

Runtime responsibility

Execution of the resolved member.
Governance admission.
Typed output materialisation.
Collective agreement.
Provenance and EMR carriage.

Historical replay SHALL use recorded resolution evidence and SHALL NOT require Registry rediscovery.

Future governed recovery may request a new Registry resolution, but such behaviour remains separately authorised.

6. Additional Design Gates

The following gates are appended to the WS6-C scoped design acceptance population.

Gate	Requirement
DES-C33	REG-C01..REG-C08 answered explicitly YES/NO with evidence
DES-C34	Registry singular-selection ownership preserved
DES-C35	Effective IR does not duplicate Registry selection
DES-C36	Registry capability gaps and separate authority requirements recorded
DES-C37	No Registry modification undertaken

DES-C01..DES-C37 remain mandatory for the consolidated WS6-C design return.

7. Required Addendum Deliverable

WS6C-DES-D25: Registry Selection Boundary Verification and Authority Gap Assessment

This deliverable SHALL contain:

REG-C01..REG-C08 evidence matrix.
Existing Registry interface inventory.
Candidate-discovery versus selection determination.
Selected-identity and provenance assessment.
Predicate-readiness assessment.
Effective IR consumption contract.
Identified gaps.
Separate Authority decisions required.
Explicit no-Registry-modification attestation.

8. Final Authority Determination

D-1: Singular selection from a resolved candidate set is REGISTRY-OWNED.

D-2: Effective IR SHALL consume the Registry-selected identity, not independently select it.

D-3: REG-C01..REG-C08 verification is MANDATORY, with explicit YES/NO findings.

D-4: Registry capability gaps SHALL be returned for separate Authority determination.

D-5: Registry modifications are NOT AUTHORISED.

D-6: DES-C33..DES-C37 and WS6C-DES-D25 are ADDED to the scoped design commission.

D-7: Historical EMR replay remains independent of Registry rediscovery.

D-8: WS6-C remains Chairman-free; institutional Arbiter and Chairman semantics remain WS6-D scoped.

D-9: O-R10, XM8 preservation and all thirteen standing pauses remain binding.

D-10: No behavioural implementation or remote push is authorised.

Authority Sign-off

Authority: figurativelycthulhu

Disposition: CONFIRM REGISTRY-OWNED SINGULAR SELECTION AND COMMISSION EVIDENCE-ONLY BOUNDARY VERIFICATION

Registry selection: Sole responsibility of Registry
Effective IR: Resolution consumer and evidence carrier
Registry modification: PROHIBITED WITHOUT SEPARATE AUTHORITY
WS6-C: Scoped design only
WS6-D: Institutional Arbiter and Chairman
XM8: Existing locked baseline preserved
Remote push: Not authorised

End of Authority Addendum.

AUTHORITY-CHORAIS-MVP-ER-01-WS6C-REGISTRY-SELECTION-OWNERSHIP-AND-BOUNDARY-CONFIRMATION-ADDENDUM-02

---

Filing note: recorded verbatim by the Executor (Zed) within the bounded read-only FM-M7 design cycle, 2026-12-17. Repository HEAD at recording: 6217047b1753cb224bf1e887cace9e41903f4dbe (unchanged, no commits). XM8 manifest independently recomputed at recording: 7d4c409327b9f62510cc255f6521e4549ea442e0cfd6836d1489250c31791081, membership 399, locked, X.M.8 — exact match. Recording is additive; no historical record rewritten; no remote push.
