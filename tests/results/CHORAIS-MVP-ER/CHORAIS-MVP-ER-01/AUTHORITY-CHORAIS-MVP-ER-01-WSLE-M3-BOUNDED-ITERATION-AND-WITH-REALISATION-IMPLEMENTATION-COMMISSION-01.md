INSTRUMENT 2
AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M3-BOUNDED-ITERATION-AND-WITH-REALISATION-IMPLEMENTATION-COMMISSION-01
Deterministic for each, Persona-Scoped with, Shared Governed Execution, Per-Iteration Evidence and Replay

Authority: figurativelycthulhu
Executor: Zed (FM-M7 Fugue-Fast)
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS-LE
Milestone: LE-M3
Classification: Bounded language/runtime implementation commission
Execution model: FM-M7 Fugue-Fast
Methodology: FM-M9
Status: DRAFT FOR AUTHORITY ISSUE

Governing authority
- WS-7 Final Closure and Successor Handover.
- WS-7 → WS-LE Dependency and Acceptance Gate Map.
- LE-M0 Assessment and Acceptance.
- LE-M3 for each/with Scope Ratification.
- LE-M1 Computed Indexing Acceptance.
- LE-M2 Immutable Publication Acceptance.
- WS6-D D2 Immutable Lexical Scope.
- Applicable XM8, M7, FCQR, EMR and standing-pause instruments.

9. Purpose

The Authority commissions LE-M3 to implement two distinct Chord constructs:

- for each: Bounded iteration over finite data collections.
- with: Persona-scoped invocation fan-out.

Both SHALL use one common governed execution and evidence architecture.

LE-M3 SHALL NOT introduce:

- A second scheduler.
- A second expression evaluator.
- A second WS-3 resolver.
- Mutable loop-carried state.
- Implicit parallel execution.
- Implicit retry.
- Automatic recovery.
- New governance authority.
- General-purpose asynchronous execution.

10. LE-M3 Entry Gates
LE-M3-ENTRY01..ENTRY16
Gate	Required condition
ENTRY01	LE-M2 Authority acceptance recorded
ENTRY02	LE-M3 scope ratification recorded
ENTRY03	Current HEAD and working tree verified
ENTRY04	Pre-M1 preservation anchor verified
ENTRY05	XM8 manifest independently verified
ENTRY06	Twenty-eight attributed drift members reconciled
ENTRY07	M7 pins and DS18 qualifications verified
ENTRY08	Existing let contract verified
ENTRY09	Existing define contract verified
ENTRY10	LE-M1 computed indexing verified
ENTRY11	Existing with REJECTED-LOUD baseline verified
ENTRY12	Existing > parallel semantics verified
ENTRY13	Existing journal/replay contracts verified
ENTRY14	Exact certified surfaces identified
ENTRY15	Thirteen standing pauses and FCQR verified
ENTRY16	No excluded implementation required

16/16 PASS before behavioural edits.

11. for each Language Contract

11.1 Intended syntax

Illustrative commissioned form:

for each item in ${stages.Search.results} {
    let title = ${item.title}
}

The exact syntax SHALL be reconciled with the accepted grammar and typed-expression model.

Required semantics
- Resolve the input collection.
- Verify that it is finite and iterable.
- Establish deterministic order.
- Enforce the iteration ceiling.
- Create an immutable child lexical scope.
- Bind the current item.
- Bind the optional ordinal where supported.
- Execute the body in authored order.
- Apply governance admission to each invocation.
- Record per-iteration evidence.
- Propagate failures through canonical error handling.
- Complete or terminate deterministically.

Current-item reference

${item.field} SHALL resolve through the accepted lexical-first reference architecture.

No new interpolation namespace is authorised.

12. with Language Contract

The existing with construct SHALL be realised according to its accepted authored intent.

Existing semantics

with identifies a persona target or authorised persona set and contains authored invocation statements.

It is not a collection iterator.

Required implementation
- Resolve the persona target.
- Validate it against the authorised persona context.
- Resolve all/_all consistently.
- Establish deterministic target ordering.
- Execute the invocation body for each applicable target.
- Preserve persona identity.
- Preserve authored invocation ordering.
- Apply governance admission per invocation.
- Attribute errors per target.
- Journal per-target evidence.
- Preserve replay determinism.

Mandatory restriction

with SHALL NOT be implemented as an alias for for each.

It may reuse the same execution/evidence machinery, but its binding namespace and target semantics remain distinct.

13. Shared Execution Architecture

The Authority requires one common bounded-execution contract.

Dimension	for each	with
Target	Finite collection	Authorised persona set
Binding	Immutable current item	Persona execution context
Identity	Iteration ordinal	Persona identity and ordinal
Ordering	Collection order	Deterministic persona order
Governance	Per invocation	Per invocation
Error attribution	Iteration/item	Persona/invocation
Evidence	Per-iteration	Per-target
Replay	Recorded iteration	Recorded persona fan-out

Shared invariants
- No second scheduler.
- No implicit parallelism.
- No mutable global state.
- No silent result loss.
- No implicit retries.
- No provider substitution.
- No governance bypass.
- No fabricated evidence.

14. Bounded Execution
LE-M3-BOUND01..BOUND12
Gate	Required behaviour
BOUND01	Finite collection accepted
BOUND02	Empty collection deterministic
BOUND03	Single-item collection
BOUND04	Multi-item collection
BOUND05	Nested iteration scope isolated
BOUND06	Iteration ceiling enforced
BOUND07	Deterministic ordering
BOUND08	Immutable current-item binding
BOUND09	No mutable loop-carried state
BOUND10	No implicit parallelism
BOUND11	Per-item failure attributed
BOUND12	Termination deterministic

12/12 PASS required.

15. Immutable Publication Compatibility

LE-M3 SHALL preserve the LE-M2 define contract.

Mandatory rules
- Iteration-local let remains local.
- A publication remains execution-scoped.
- A published name cannot be overwritten.
- Duplicate publication from multiple iterations fails closed.
- Persona fan-out cannot create nondeterministic publication winners.
- No hidden accumulator is introduced.
- No mutable loop-carried variable is introduced.

Important scope boundary

LE-M2 currently rejects define inside conditional branches.

LE-M3 SHALL NOT silently relax that restriction.

If loop-body publication requires a new scope rule, Zed SHALL return the minimum amendment before implementing it.

16. with Materialisation Graduation

The existing rejection:

scena.materialisation.unsupported_with_blocks

SHALL remain in force until executable with behaviour is complete.

Graduation requirements
- Existing parse/lower/round-trip tests preserved.
- Persona-target validation implemented.
- Invocation body execution implemented.
- Governance admission implemented.
- Error attribution implemented.
- Evidence journalling implemented.
- Replay compatibility implemented.
- Positive production fixtures pass.
- Negative-path fixtures pass.
- Historical REJECTED-LOUD evidence preserved.

Only then may the rejection gate be retired for supported with forms.

Unsupported with forms SHALL continue to fail explicitly.

17. Journal and Replay

LE-M3 SHALL extend the accepted evidence architecture additively.

Required identity

For for each:

- Execution ID.
- Stage ID.
- Iteration ordinal.
- Current-item identity.
- Source collection reference.
- Invocation identity.
- Result identity.
- Error disposition.

For with:

- Execution ID.
- Stage ID.
- Persona target.
- Target ordinal.
- Invocation identity.
- Result identity.
- Error disposition.

Replay contract

Recorded replay SHALL:

- Locate the exact recorded evidence.
- Verify journal integrity.
- Verify execution isolation.
- Reconstruct ordering.
- Reconstruct item/persona identity.
- Preserve governance evidence.
- Preserve result identity.
- Preserve error attribution.
- Perform zero provider/tool reinvocation.
- Perform zero Registry/CSP rediscovery.

Closed journal vocabulary

Any new record class or event kind requires an explicit additive schema declaration.

No existing event kind may be repurposed silently.

18. Certified-Surface Authority

Candidate surfaces include:

Surface	Permitted purpose
spec/chord.ebnf	for each grammar
scripts/generate_chord_g4_from_spec.py	Grammar reconciliation
chord/grammar/Chord.g4	Generated/reconciled grammar
chord/parser/generated/*	Strict parser regeneration
chord/parser/ast.py	Iteration AST
chord/ir/builder.py	Iteration IR
chord/ir/types.py	Iteration carriage
chord/ir/validator.py	Bounded iteration validation
chord/ir/effective_builder.py	EffectiveIR carriage
chorais/scena/ast.py	with materialisation
chorais/runtime/stage_executor.py	Shared bounded execution
chorais/runtime/expression_evaluator.py	Existing evaluator reuse
chorais/runtime/accepted_output_journal.py	Additive iteration evidence
chorais/runtime/replay_contract.py	Iteration replay carriage
chorais/runtime/replay_harness.py	Replay consumption

Mandatory pre-edit controls

Zed SHALL:

- Verify exact SHA-256.
- Verify XM8 membership.
- Verify M7 pin status.
- Verify frozen contracts.
- Identify minimum change.
- Record expected drift.
- Identify regression population.
- Verify standing-pause applicability.

Restriction

No unlisted protected surface may be modified without a narrow Authority addendum.

The candidate list is not blanket modification authority.

19. Strict Parser Regeneration

Because for each introduces grammar, LE-M3 SHALL follow the accepted strict regeneration path.

Mandatory sequence
- Update canonical EBNF.
- Reconcile generator grammar text.
- Regenerate Chord.g4.
- Run grammar reconciliation.
- Regenerate parser with pinned ANTLR 4.13.2.
- Verify generated artifact inventory.
- Verify no manual generated-file edits.
- Verify parser-pin changes.
- Execute grammar fixtures.
- Execute the mandatory full-unit suite.
- Reconcile XM8/M7 drift.

Commands
- python scripts/reconcile_grammar.py --check
- bash scripts/rebuild_chord_parser.sh
- .venv/bin/python -m pytest tests/unit -q -p no:warnings

A mandatory locked-epoch transition requires separate Authority disposition.

No silent parser-version change is authorised.
