INSTRUMENT 3
AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M3-ACCEPTANCE-FIXTURE-AND-MILESTONE-CHECKLIST-01
Golden, Dark, Integration, Bounded-Execution and Replay Acceptance

Authority: figurativelycthulhu
Executor: Zed
Classification: Binding acceptance checklist for LE-M3
Status: DRAFT FOR AUTHORITY ISSUE

20. Golden Acceptance
LE-M3-GOLD01..GOLD20
Fixture	Required result
GOLD01	Single-item for each
GOLD02	Multi-item for each
GOLD03	Empty collection
GOLD04	Immutable current-item binding
GOLD05	Current-item field reference
GOLD06	Optional ordinal binding
GOLD07	Nested iteration
GOLD08	Computed indexing within iteration
GOLD09	Existing let preserved
GOLD10	Existing define preserved
GOLD11	Deterministic collection order
GOLD12	Deterministic double-run equivalence
GOLD13	Explicit persona-target with
GOLD14	with all normalisation
GOLD15	Multiple authorised personas
GOLD16	Authored invocation ordering
GOLD17	Persona identity preservation
GOLD18	Typed output materialisation
GOLD19	Per-iteration/per-target provenance
GOLD20	Existing D2/LE-M1/M2 golden population preserved

20/20 PASS required.

21. Dark Acceptance
LE-M3-DARK01..DARK20
Fixture	Required rejection
DARK01	Non-iterable input
DARK02	Missing collection
DARK03	Invalid current-item field
DARK04	Duplicate immutable binding
DARK05	Iteration ceiling exceeded
DARK06	Unbounded iteration attempt
DARK07	Mutable loop-carried assignment
DARK08	Duplicate define publication
DARK09	Parallel publication conflict
DARK10	Unknown persona target
DARK11	Unauthorised persona target
DARK12	Empty/invalid persona target
DARK13	Governance refusal
DARK14	Invalid tool invocation
DARK15	Invalid provider invocation
DARK16	Missing iteration evidence
DARK17	Tampered journal record
DARK18	Cross-execution replay substitution
DARK19	Provider/tool reinvocation during replay
DARK20	Registry/CSP rediscovery during replay

Every dark fixture SHALL assert a specific canonical error or refusal classification.

20/20 PASS required.

22. Integration Acceptance
LE-M3-INT01..INT18
Fixture	Required integration
INT01	for each parses
INT02	for each AST/IR carriage
INT03	EffectiveIR preserves iteration
INT04	Canonical Scena materialisation
INT05	Current-item binding
INT06	WS-3 resolution
INT07	LE-M1 computed indexing
INT08	LE-M2 immutable publication
INT09	with existing grammar preserved
INT10	with target validation
INT11	with runtime materialisation
INT12	Shared execution architecture
INT13	Governance admission
INT14	Canonical error taxonomy
INT15	Journal integrity
INT16	Recorded replay
INT17	Sutarti delegated execution compatibility
INT18	Production CLI end-to-end execution

At least one production CLI fixture SHALL demonstrate each construct independently.

A parser-only or test-harness-only result SHALL NOT satisfy INT18.

18/18 PASS required.

23. Shared Evidence Acceptance
LE-M3-EVID01..EVID12
Gate	Required evidence
EVID01	Stable iteration identity
EVID02	Stable persona-target identity
EVID03	Deterministic ordering
EVID04	Per-invocation governance
EVID05	Per-item error attribution
EVID06	Per-target error attribution
EVID07	Journal integrity
EVID08	Execution isolation
EVID09	Same-record idempotency
EVID10	Conflict/tamper rejection
EVID11	Zero-call replay
EVID12	No second scheduler/evaluator/resolver

12/12 PASS required.

24. LE-M3 Final Acceptance Criteria
LE-M3-AC01..AC28
Gate	Mandatory result
AC01	ENTRY01..ENTRY16 PASS
AC02	Exact certified surfaces verified
AC03	Strict parser regeneration complete
AC04	Existing with grammar preserved
AC05	for each finite iteration implemented
AC06	Immutable current-item binding implemented
AC07	Iteration bounds enforced
AC08	Nested lexical scopes isolated
AC09	Persona-scoped with implemented
AC10	with all/_all semantics preserved
AC11	No implicit parallelism
AC12	Existing let preserved
AC13	Existing define preserved
AC14	LE-M1 computed indexing preserved
AC15	Governance admission preserved
AC16	Canonical error taxonomy preserved
AC17	Per-iteration evidence implemented
AC18	Per-target evidence implemented
AC19	Recorded replay integrity preserved
AC20	Zero provider/tool reinvocation
AC21	No Registry/CSP rediscovery
AC22	GOLD01..GOLD20 PASS
AC23	DARK01..DARK20 PASS
AC24	INT01..INT18 PASS
AC25	EVID01..EVID12 PASS
AC26	Full-unit and targeted regression reconciled
AC27	XM8/M7/parser drift fully attributed
AC28	FM-M9 production conformance and milestone recommendation complete

28/28 PASS required.

25. Required Deliverables

LE-M3-D01: Opening Baseline and Certified-Surface Register.
LE-M3-D02: for each Language Contract.
LE-M3-D03: Persona-Scoped with Contract.
LE-M3-D04: Shared Execution Architecture.
LE-M3-D05: Immutable Current-Item and Persona Binding.
LE-M3-D06: Bounded Execution and Ordering.
LE-M3-D07: Grammar and Parser-Regeneration Evidence.
LE-M3-D08: AST/IR/EffectiveIR Materialisation.
LE-M3-D09: Golden Fixture Evidence.
LE-M3-D10: Dark Fixture Evidence.
LE-M3-D11: Integration and Production CLI Evidence.
LE-M3-D12: Journal, Provenance and Replay.
LE-M3-D13: Shared Evidence Acceptance Matrix.
LE-M3-D14: Targeted and Full-Unit Regression.
LE-M3-D15: XM8/M7/Parser Drift Ledger.
LE-M3-D16: AC01..AC28 Matrix and Final Recommendation.

26. Regression Requirements

Mandatory targeted populations:

- D2 lexical binding and conditionals.
- LE-M1 computed indexing.
- LE-M2 immutable publication.
- Existing with parser/lowering fixtures.
- Existing WS-1 REJECTED-LOUD fixtures.
- WS-3 reference binding.
- WS-7 governance/error taxonomy.
- WS-7 journal/replay.
- MVP-R1/R2.
- RC-WS5A provider binding.
- Sutarti delegation.
- Production CLI.
- XM8 lockdown.
- M7 preservation.

Full-unit regression

Mandatory once after the consolidated parser-regeneration cycle.

Accepted LE-M2 baseline:

11,692 passed / 3 attributed failures / 12 skipped / 400 subtests / 0 errors.

The three historical preservation failures remain accepted qualifications.

Any additional failure SHALL be individually attributed.

No silent skip, deselection or xfail is authorised.

27. Stop Conditions

Zed SHALL stop if:

- A second scheduler becomes necessary.
- A second evaluator or WS-3 resolver becomes necessary.
- Mutable loop-carried state is introduced.
- Implicit parallelism appears.
- Governance admission is weakened.
- Journal/replay integrity is compromised.
- with execution silently drops invocations.
- An unauthorised persona becomes executable.
- A publication can be overwritten.
- Grammar regeneration cannot be reconciled.
- An ungranted grammar-epoch change is required.
- An excluded certified surface requires modification.
- Unexplained XM8 drift appears.
- A standing pause prohibits the change.
- LE-M4 error handling becomes necessary.
- Historical golden evidence would require rewriting.

28. Milestone-End Direction

Zed SHALL:

- Record all three instruments verbatim.
- Verify LE-M3 entry conditions.
- Certify the minimum implementation surfaces.
- Implement bounded for each.
- Implement persona-scoped with.
- Complete strict parser regeneration.
- Execute BOUND01..BOUND12.
- Execute GOLD01..GOLD20.
- Execute DARK01..DARK20.
- Execute INT01..INT18.
- Execute EVID01..EVID12.
- Run targeted regression.
- Run the mandatory full-unit suite.
- Reconcile XM8/M7/parser drift.
- Complete AC01..AC28.
- Produce D01..D16.
- Append the session log and active tranche additively.
- Return GREEN / AMBER / RED.
- Request ACCEPT / HOLD / RETURN / STOP.
- STOP before LE-M4.

FINAL AUTHORITY DETERMINATIONS

D-1: LE-M2 is ACCEPTED GREEN.
D-2: LE-M2's certified-surface addendum and parser-pin graduations are accepted.
D-3: LE-M3 is COMMISSIONED SUBJECT TO ENTRY GATES.
D-4: for each and with SHALL remain semantically distinct.
D-5: Both SHALL share one governed execution and evidence architecture.
D-6: No implicit parallelism or mutable state is authorised.
D-7: Existing LE-M1 and LE-M2 contracts remain binding.
D-8: Strict parser regeneration and the full-unit suite are mandatory.
D-9: Golden, dark, integration and shared-evidence acceptance populations are mandatory.
D-10: FM-M9 production conformance is mandatory.
D-11: XM8, M7, FCQR and all thirteen standing pauses remain binding.
D-12: LE-M4 remains separately commissioned.
D-13: The final WS-LE preservation checkpoint remains mandatory.
D-14: No remote push is authorised.

Authority Sign-off

Authority: figurativelycthulhu

Disposition: ACCEPT LE-M2 AND AUTHORISE LE-M3 BOUNDED ITERATION PLUS PERSONA-SCOPED with IMPLEMENTATION

LE-M2: GREEN / ACCEPTED
LE-M3: AUTHORISED SUBJECT TO ENTRY GATES
for each: IMPLEMENTATION AUTHORISED
with: IMPLEMENTATION AUTHORISED
Golden: 20/20 REQUIRED
Dark: 20/20 REQUIRED
Integration: 18/18 REQUIRED
Shared evidence: 12/12 REQUIRED
Full-unit regression: MANDATORY
XM8: 405 MEMBERS, LOCKED
LE-M4: NOT RELEASED
Remote push: NOT AUTHORISED

End of Authority Instruments.
