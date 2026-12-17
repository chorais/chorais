# RECEIPT-RECORD — VERBATIM AUTHORITY REVIEW, SCHEDULING ACCEPTANCE AND COMMISSION-02 ISSUE PRECURSOR

**Recorded by:** Zed (Executor), FM-M7 Fugue-Fast
**Recorded:** 2026-12-17
**Record class:** Authority review of the consolidated D2 design assessment; WS-LE scheduling-note acceptance; COMMISSION-02 readiness determination; pre-D2 commit-preservation authorisation
**Baseline at recording:** HEAD `6217047b1753cb224bf1e887cace9e41903f4dbe`; XM8 manifest `tests/fixtures/mvp/lockdown_manifest.json` SHA-256 `88747390c108686517767b9acb4dd7ebb275208d5199b2fd05ed7e522e83d922`, membership 399 (`files` dict), `locked`, X.M.8 — independently verified before recording; 14/14 protected-surface digests reconciled against the WS6D interim drift ledger (13 exact pre-change pins; `stage_executor.py` `7567ff5b…` per authorised D1-1). Zero unexplained drift.
**Disposition:** D2 DESIGN ACCEPTED — COMMISSION-02 READY FOR ISSUE; SCHEDULING NOTE ACCEPTED AS COMMISSION-02 BASELINE.

---

## Part 1 — Authority Review and Scope Ratification (verbatim)

WS6-D D2: Authority Review and Scope Ratification

Recommendation: ACCEPT the consolidated design assessment and proceed to the second D2 implementation commission.

Zed has returned sufficient evidence to close the design gate without another investigation cycle.

The important result is that the expanded language architecture appears implementable without introducing a second scheduler, a second WS-3 resolver or mutable global state.

### 1. Assessment Disposition

| Area | Finding | Proposed disposition |
|---|---|---|
| LANG-AP01..AP44 | 44/44 PASS | ACCEPT |
| LANG-D01..D19 | Complete | ACCEPT |
| D1 baseline | Preserved | ACCEPT |
| XM8 | 399 members, unchanged | PRESERVE |
| Protected surfaces | 14/14 match interim ledger | ACCEPT |
| Grammar regeneration | Consolidated approach feasible | AUTHORISE IN SECOND COMMISSION |
| Runtime implementation | Not yet performed | PENDING |

These are design-gate results, not evidence that the new language capabilities execute correctly.

### 2. Recommended Implementation Scope

The Authority ratifies the following allocation.

Mandatory D2 implementation:

- strategy map-key correction.
- Predicate-filtered uses.
- Versioned selection-policy references.
- Immutable lexical bindings through let.
- Typed expression evaluation.
- Numeric and Boolean comparison operators.
- if / else conditional execution.
- Literal ordinal indexing using [0].
- Finite-number validation.
- Deterministic evaluation and replay evidence.

Verify and preserve:

- Existing integer and floating-point literals.
- Multiline invocations.
- Existing WS-3 numeric-segment indexing.
- Existing configuration-value typing.
- PPRST and lexical namespace separation.

Explicitly exclude from D2 implementation:

| Capability | Disposition |
|---|---|
| define | Separate language-evolution workstream |
| for each | Separate language-evolution workstream |
| on error | Further taxonomy and transition-contract assessment |
| Computed indexing [i] | Deferred |
| General arithmetic | Excluded |
| Mutable variables | Excluded |
| Unbounded loops | Excluded |

Zed's recommendation not to reserve grammar productions for unimplemented constructs is accepted: document their contracts, but do not introduce their keywords or parser productions prematurely.

### 3. Three Important Implementation Conditions

**A. Grammar and runtime must remain aligned.** One consolidated parser-regeneration cycle is authorised. However, accepting all the syntax during L1 must not mean that unimplemented L2–L5 capabilities can pass executable validation. Each feature needs a fail-closed readiness boundary until its corresponding runtime milestone passes.

**B. Numeric correctness is mandatory.** The second commission explicitly requires:

```
let temperature = 0.8

if ${temperature} >= 0.75 {
    // Selected execution
}
```

with: native numeric comparison; integer/float numeric equivalence; no Boolean-to-integer coercion; no string-to-number coercion; explicit rejection of non-finite values; deterministic replay. The `1e400` and Python `True == 1` findings become mandatory negative-path acceptance tests.

**C. Branch execution must be genuinely conditional.** The implementation must demonstrate that an unselected branch: makes zero provider calls; produces no execution side effects; cannot publish bindings; does not bypass governance; cannot influence the selected branch's outcome. This is more important than simply demonstrating successful parsing.

### 4. Ratified Five-Milestone Implementation Sequence

| Milestone | Scope | Required checkpoint |
|---|---|---|
| D2-L1 | Consolidated grammar, parser regeneration, AST/IR foundations | Full mandatory regression |
| D2-L2 | Predicate-filtered uses and selection-policy carriage | Targeted resolution tests |
| D2-L3 | Expressions, typed comparisons and let | Evaluator and scope tests |
| D2-L4 | if / else execution | Runtime, governance and replay tests |
| D2-L5 | Literal bracket indexing and integration | Integration regression and D2 acceptance |

The full unit suite is additionally required at final D2 acceptance, alongside the mandatory L1 parser-regeneration regression. Each milestone stops for Authority inspection.

### 5. Architectural Safeguard — Expression Evaluation vs Reference Resolution

Expression evaluation is explicitly distinguished from reference resolution. The expression evaluator may calculate `${temperature} >= 0.75`, but it must obtain `${temperature}` through the accepted binding machinery. Similarly, `let first = a.b[0].result` must not create an independent path resolver. This preserves the existing architecture while expanding the authored language.

### 6. Recommended Authority Determinations (adopted by COMMISSION-02 as D-1..D-12)

D-1: LANG-AP01..AP44 are accepted as completed design gates.
D-2: LANG-D01..D19 form the authoritative D2 implementation-design baseline.
D-3: The minimum executable subset identified above is ratified.
D-4: define, for each, on error and computed indexing remain outside D2 implementation authority.
D-5: No grammar reservation for excluded constructs is authorised.
D-6: One consolidated parser-regeneration cycle is authorised, subject to mandatory full regression.
D-7: D2-L1..L5 become binding implementation checkpoints.
D-8: Immutable lexical scoping, typed evaluation and deterministic execution are mandatory.
D-9: No second WS-3 resolver or execution scheduler is authorised.
D-10: Existing governance, replay and certified-surface protections remain binding.
D-11: XM8 remains locked at 399 members.
D-12: No remote push or publication authority is granted.

**Final assessment:** The design is ready. Scope expansion stops; the agreed subset is implemented. The two most consequential additions are `let` and `if`/`else` — together with typed comparisons and ordinal indexing they give Chord enough expressiveness to act on collective outcomes rather than merely expose them. The deferred constructs can subsequently build on the same lexical-scope and expression architecture.

**Recommended disposition: D2 DESIGN ACCEPTED; D2 IMPLEMENTATION READY FOR COMMISSION.**

Authority: figurativelycthulhu

---

## Part 2 — WS-LE Scheduling Direction and Scheduling-Note Acceptance (verbatim)

For the items under 'Explicitly exclude from D2 implementation' — indicate the workstream, tranche or programme under which these should be implemented. Create the scheduling note into the WS6 record for WS-LE, route it to post WS-7, and include all deferred items that are not explicitly excluded — the only caveat being that 'if' constructs need evaluations that will parse integers, floats, strings, nils, booleans etc, even if those are exclusively a single scalar item rather than an arithmetic expression.

*(Executor compliance: WS6D-WSLE-SCHEDULING-NOTE-01 created at `.fugue/state/CHORAIS-MVP-ER/WS6D-WSLE-SCHEDULING-NOTE-01.md` and recorded in the session log.)*

### WS6-D / WS-LE Scheduling Note: Acknowledged (verbatim)

Disposition: ACCEPT as the scheduling baseline for COMMISSION-02.

The WS6D-WSLE-SCHEDULING-NOTE-01.md records the intended sequencing and deferred language scope without authorising implementation.

**1. WS-LE Scheduling.** The proposed sequence is accepted: WS6-D completes D2-L1..L5 and D3..D7; WS6-D receives formal closure; WS-7 opens and delivers its prerequisite outputs; WS-LE becomes eligible to open under separate Authority. The formal tranche-map amendment should be included in COMMISSION-02, explicitly distinguishing scheduling authority from implementation authority.

**2. Deferred Language Capabilities.** The following allocation is accepted:

| Capability | WS-LE disposition |
|---|---|
| Computed indexing [i] | First implementation candidate |
| define | Immutable published bindings, subject to frozen-contract gates |
| for each | Bounded deterministic iteration |
| on error | Gated on WS-7 taxonomy and ON_ERROR assessment; pause #12 remains binding |
| General arithmetic | Low-priority backlog; exact-Decimal decision required |

Mutable variables and unbounded loops remain excluded, not deferred. Reconsideration requires a new Authority act.

**3. Mandatory D2-L4 Scalar Evaluation.** The additional scalar-evaluation requirement is endorsed: the evaluator must recognise all five scalar categories — integer, floating-point number, string, null/nil, boolean. A condition may consist of a single scalar reference (e.g. `if ${decision.reached}`). Only Boolean values are admissible as conditions. An integer, float, string or nil used directly as a condition must produce a typed, machine-readable error. There must be no implicit truthiness, including treating 0, 0.0 or nil as false. This becomes a mandatory D2-L4 acceptance condition, with positive Boolean fixtures and negative fixtures for every other scalar type.

**4. COMMISSION-02 Implications.** The second implementation commission incorporates three additional binding requirements: (i) the WS-LE tranche-map amendment, establishing the post-WS-7 scheduling designation without prematurely opening WS-LE; (ii) the D2-L4 scalar acceptance — complete scalar typing, Boolean-only conditional admissibility and explicit typed failures; (iii) deferred-scope preservation — every scheduled language capability carried into WS-LE while retaining the two permanent exclusions.

**5. Integrity and Authority.** The reported baseline (HEAD `6217047b…`; XM8 SHA-256 `88747390…`; membership 399, locked; no implementation, commits or remote push) is acknowledged as the Executor's recorded verification results, not a new independent repository verification at that point.

**Authority Recommendation:** The scheduling and scope questions are now sufficiently resolved to issue COMMISSION-02. The tranche-map amendment and scalar-evaluation contract are made explicit sections of that instrument, rather than issuing further standalone addenda.

Authority: figurativelycthulhu
Disposition: SCHEDULING NOTE ACCEPTED; COMMISSION-02 READY FOR ISSUE

---

## Part 3 — Commit-Preservation Postscript (verbatim, binding)

Pre-D2 implementation commit preservation

Given the extent of the changes and the fact they have a large effect on grammer and parser regeneration, you are authorised to commit but not push the existing code, making not of the commit, as a potential rollback, you will abide by the existing grammar regeneration guidelines (scripts/rebuild_chord_parser.sh, edits into chord.g4, equivalents copied into chord.ebnf)

*Recorded as transmitted (including the original spellings "grammer" and "making not of"). Interpretation recorded at Stage 0: the Executor is authorised to create one local preservation commit of the existing working tree before D2-L1 begins, as a rollback anchor; NO remote push; the D2-L1 regeneration cycle SHALL use `scripts/rebuild_chord_parser.sh` with grammar edits into `chord/grammar/Chord.g4` and equivalents copied into `spec/chord.ebnf` in lockstep.*

End of Authority Review and Scheduling Acceptance Record.
