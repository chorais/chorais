# AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M3-AND-PRE-M4-DOCUMENTATION-FINAL-ACCEPTANCE-01

> Recorded verbatim by Zed (FM-M7 Fugue-Fast) at HEAD 53c85b47, 2026-12-21. Drafted-for-authority text below transcribed without amendment.

---

INSTRUMENT 1
AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M3-AND-PRE-M4-DOCUMENTATION-FINAL-ACCEPTANCE-01
LE-M3 Bounded Iteration, Persona-Scoped with, Documentation Matrix Reconciliation and LE-M4 Entry Disposition

Authority: figurativelycthulhu
Executor: Zed (FM-M7 Fugue-Fast)
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS-LE, Language Evolution
Classification: Combined milestone and documentation-checkpoint acceptance
Disposition: GREEN / ACCEPT
Status: DRAFT FOR AUTHORITY ISSUE

1. Authority Decision

The Authority accepts:

LE-M3 bounded for each and persona-scoped with implementation.
Pre-LE-M4 examples, walkthroughs and tutorials matrix reconciliation.

Both are accepted within their respective commissioned scopes.

This combined instrument consolidates the two acceptance dispositions into one record. It does not create additional implementation authority or retrospectively expand either milestone.

2. LE-M3 Acceptance

The Authority accepts the evidence in WSLE-M3-BOUNDED-ITERATION-AND-WITH-REALISATION-IMPLEMENTATION-REPORT-01.md.

Population	Accepted result
ENTRY01..ENTRY16	16/16 PASS
BOUND01..BOUND12	12/12 PASS
GEN01..GEN12	12/12 PASS
GOLD01..GOLD20	20/20 PASS
DARK01..DARK20	20/20 PASS
INT01..INT18	18/18 PASS
EVID01..EVID12	12/12 PASS
AC01..AC28	28/28 PASS
New fixtures	83 passed
Full-unit regression	11,774 passed / 4 attributed failures / 12 skipped
Subtests	400 passed, 0 errors

The fourth failure was the EMJ-W12 import-window assertion, subsequently reconciled and targeted-tested.

Accepted implementation

for each:

Finite, bounded iteration.
Immutable current-item bindings.
Deterministic list and mapping order.
Per-invocation governance.
Per-iteration evidence.
Recorded replay without reinvocation.

with:

Persona-scoped invocation fan-out.
Explicit persona target validation.
with all/_all normalisation.
Deterministic target ordering.
Persona identity preservation.
Per-target evidence.
Recorded replay compatibility.

The two constructs remain semantically distinct while sharing one governed execution and evidence architecture.

3. LE-M3 Qualifications Accepted
Certified-surface addendum

chord/conformance/dispositions.py

ACCEPTED, limited to:

foreach_blocks registration as CONSUMED.
Supported with_blocks graduation to CONSUMED.
Preservation of REJECTED-LOUD behaviour for unsupported forms.
Preservation of barrier_stages REJECTED-LOUD.
Parser and fixture graduations

The Authority accepts:

ANTLR 4.13.2 regeneration.
Reserved-word progression 114 → 117.
FA/FB/FC/FD parser-pin reconciliation.
D2-L1 reserved-word pin reconciliation.
WS-1 conformance assertion graduation.
EffectiveIR fingerprint graduation.
EMJ-W12 import-window correction.

No historical behavioural golden rewrite is authorised or implied.

4. Documentation Reconciliation Acceptance

The Authority accepts the completed documentation-matrix reconciliation under the previously issued pre-M4 commission.

Accepted historical baseline

WS6-D D2-L1: 6489fb99

Reconciliation endpoint

LE-M3: f006f22b

Accepted matrices
Matrix	Accepted requirements
Examples	70
Walkthroughs	19
Tutorials	14
New requirement populations
DOC-EX-063..070
DOC-WT-014..019
DOC-TUT-013/014
Acceptance

DOC-AC01..AC20: 20/20 PASS.

All newly introduced generation statuses remain:

EVIDENCE-PENDING.

The Authority accepts the matrix updates as documentation planning and coverage records, not evidence of completed documentation content.

5. Documentation Backlog

The accepted priority order is:

Priority	Requirements
P1	DOC-TUT-013, DOC-EX-063..070, DOC-WT-014..017
P2	DOC-WT-018/019, DOC-TUT-014, DOC-TUT-012 promotion
P3	Stale-cell graduation and WS5-B supersession completion

LE-M4 SHALL NOT automatically implement these requirements.

Documentation generation remains separately commissioned.

6. FM-M9 Acceptance

The Authority accepts production-conformance evidence for:

Bounded for each.
Supported persona-scoped with.
Existing LE-M1 computed indexing.
Existing LE-M2 immutable publication.

The documentation matrices correctly distinguish production-executable functionality from deferred, restricted and test-only capabilities.

No unsupported language form may be documented as production-executable.

7. Preservation
XM8

SHA-256:

43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b

Membership: 405
Version: X.M.8
Status: LOCKED

Drift ledger: 31 attributed members, zero unexplained.

M7 pins remain unchanged.

All thirteen standing pauses remain binding.

FCQR remains:

R-17: OPEN
R-27: OPEN
R-28: CLOSED
R-29: OPEN
R-30: OPEN

No re-freeze, re-pin, FCQR mutation or remote push is authorised.

8. LE-M4 Entry Direction

The Authority confirms LE-M4 as the next scheduled implementation milestone.

LE-M4 SHALL use Model A′: authored access to the existing runtime ERROR stage type.

The milestone SHALL preserve:

WS-7 canonical error taxonomy.
Existing ON_ERROR transition semantics.
Existing error.* binding.
Governance-refusal precedence.
Existing error-stage runtime behaviour.
Journal and replay integrity.
Failed-but-complete termination.
Pause #12 restrictions.

No block-scoped handlers, try/catch/finally, automatic restart or recovery are authorised.

9. Acceptance Recording Direction

Zed SHALL:

Record this combined acceptance instrument verbatim.
Mark LE-M3 ACCEPTED GREEN.
Mark documentation reconciliation ACCEPTED GREEN.
Preserve the implementation and matrix evidence.
Preserve EVIDENCE-PENDING documentation statuses.
Append the session log and active tranche additively.
Return acceptance-recording evidence.
Proceed to LE-M4 entry verification only under Instrument 2.
STOP if any LE-M4 entry gate fails.
10. Final Authority Determinations

D-1: LE-M3 is ACCEPTED GREEN.

D-2: Bounded for each and supported persona-scoped with are accepted.

D-3: The LE-M3 certified-surface addendum and fixture graduations are accepted.

D-4: Pre-M4 documentation reconciliation is ACCEPTED GREEN.

D-5: The three documentation matrices are accepted through LE-M3.

D-6: Documentation generation remains EVIDENCE-PENDING and separately commissioned.

D-7: LE-M4 may proceed under its separately bounded commission.

D-8: XM8, M7, FCQR and all thirteen standing pauses remain binding.

D-9: No remote push is authorised.

Authority Sign-off

Authority: figurativelycthulhu

Disposition: ACCEPT LE-M3 AND PRE-M4 DOCUMENTATION RECONCILIATION; RELEASE LE-M4 ENTRY SUBJECT TO COMMISSION GATES

LE-M3: ACCEPTED
Documentation matrices: ACCEPTED
LE-M4: ENTRY RELEASED SUBJECT TO GATES
LE-M5: NOT RELEASED
XM8: LOCKED
Remote push: NOT AUTHORISED

End of Instrument 1.
