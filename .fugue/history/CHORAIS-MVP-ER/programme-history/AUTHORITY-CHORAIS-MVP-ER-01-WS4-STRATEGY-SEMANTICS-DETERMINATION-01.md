# AUTHORITY-CHORAIS-MVP-ER-01-WS4-STRATEGY-SEMANTICS-DETERMINATION-01

**Authority Determination: Strategy-Driven Coordination Realisation, Parser Preservation and Concurrency Traceability**

Recorded verbatim on 2026-12-13 from the Authority's issued text.

---

Authority: figurativelycthulhu
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS-4 Scheduling, Parallelism and Coordination
Classification: Binding interpretation and implementation-direction determination
Status: Draft for issue
Date: 13 December 2026

## 1. Purpose

The Authority considers the completed WS-4 opening evidence package.

The evidence establishes:

- Existing scheduling and coordination constructs already survive through grammar, AST and EffectiveIR.
- Runtime consumption remains substantially unrealised.
- The principal WS-4 challenge is runtime realisation rather than language construction.
- ANY and QUORUM appear absent as explicit first-class language constructs.
- Existing strategy semantics may already provide a suitable representation mechanism.

This determination establishes how WS-4 shall approach coordination semantics before implementation begins.

## 2. Primary Determination

The Authority determines:

WS-4 SHALL prefer STRATEGY-BASED REALISATION before proposing new grammar, parser, AST or EffectiveIR structures.

The Executor must demonstrate that existing Strategy semantics cannot express a required coordination behaviour before returning with a language extension request.

## 3. Strategy-First Realisation Principle

The following coordination models SHALL initially be treated as candidate strategy behaviours rather than language gaps.

| Model | Initial interpretation |
|---|---|
| ALL | Strategy |
| FIRST | Strategy |
| ANY | Strategy |
| NAMED | Strategy |
| QUORUM | Strategy |

The runtime may implement different completion and aggregation behaviour while preserving a common fan-out/fan-in execution structure.

The Executor SHALL investigate whether existing Strategy declarations can provide sufficient expressiveness.

## 4. ANY and QUORUM Clarification

The Authority does not presently determine that ANY or QUORUM require new language syntax.

The Executor SHALL first attempt to establish whether:

```
parallel execution + strategy + join policy
```

can express the required behaviour.

Only if existing language structures are demonstrably incapable of representing the desired semantics may a language-gap determination be recommended.

## 5. QUORUM Investigation Requirement

The Authority specifically directs investigation of: QUORUM(2)

The Executor SHALL determine:

- Whether parenthesised strategy arguments can be authored today.
- Whether such forms parse successfully.
- Whether they survive AST construction.
- Whether they survive EffectiveIR.
- Whether the strategy name alone could encode the semantics.
- Whether runtime metadata can carry the required quorum value.
- Whether a parser change would be genuinely required.

The Executor SHALL provide evidence.

The Executor SHALL NOT infer parser capability.

The determination must be based on actual parser behaviour.

## 6. Parser Preservation Controls

**WS4-PC-5**: The following remain excluded by default: grammar modifications; new scheduling keywords; new join keywords; new concurrency keywords; AST redesign; EffectiveIR redesign.

**WS4-PC-6**: Any proposed parser change requires a dedicated Authority decision input containing: existing authoring examples; parse results; AST results; EffectiveIR results; runtime limitations; user-value justification; alternative strategy-based approaches considered.

A runtime limitation does not justify a parser change.

## 7. Runtime Priority

The Authority's preferred implementation order is: existing language → existing EffectiveIR → runtime materialisation → runtime consumption → runtime evidence → only then language evolution if unavoidable.

The Executor SHALL explicitly document where each investigated primitive fails.

## 8. Mandatory Traceability Requirement

The Authority requires a complete traceability chain for every scheduling and concurrency primitive:

Chord Source → Parse → AST → EffectiveIR → Materialisation → Runtime Consumer → Runtime Behaviour → Replay Evidence → User-Visible Evidence.

A primitive is not considered realised until the complete chain is evidenced.

## 9. New Deliverable

D12: Strategy Capability Matrix — `WS4-D12-STRATEGY-CAPABILITY-MATRIX-01.md`

Required structure: Strategy | Example Chord Source | Parses | AST | EffectiveIR | Runtime Consumer Exists | Runtime Realisable | Grammar Change Required.

Candidate rows SHALL include: ALL, FIRST, ANY, NAMED, QUORUM, and any additional strategies discovered.

The matrix must identify: actual parser support; actual runtime support; required implementation; required language changes, if any.

## 10. New Acceptance Test Family

The Executor SHALL add a strategy-specific conformance family:

- STG-01: Parse — a sample Chord file exists.
- STG-02: AST — the strategy survives AST construction.
- STG-03: EffectiveIR — the strategy survives EffectiveIR.
- STG-04: Materialisation — the strategy survives runtime materialisation.
- STG-05: Runtime Consumption — the strategy materially alters runtime behaviour.
- STG-06: Replay — the strategy's effect is observable in replay evidence.
- STG-07: User Evidence — the strategy's effect is visible in execution evidence.

A strategy may not be classified as realised unless all applicable tests pass.

## 11. Sample-Chord Validation Requirement

For every strategy examined, the Executor SHALL provide: source (a minimal Chord example); parse result (pass or fail); AST result (pass or fail); EffectiveIR result (pass or fail); runtime result (current behaviour); proposed behaviour (if not yet realised). These examples become part of the permanent evidence record.

## 12. System Probe Extension Control

The Authority confirms the existing System Probe surface remains: system_name, greet, read_fixture, delayed_echo. Before proposing additional operations, the Executor must demonstrate that these four operations cannot adequately exercise the primitive being investigated. Any proposed extension requires: documented gap, documented rationale, acceptance tests, governance assessment, Authority approval. No new operation may be implemented merely for convenience.

## 13. Additional WS-4 Acceptance Gates

WS4-H: every implemented concurrency capability maps to an authored Chord semantic. WS4-I: every discovered scheduling primitive has a recorded status. WS4-J: runtime consumption is demonstrated, not merely carriage. WS4-K: source → runtime → evidence traceability is complete. WS4-L: existing System Probe operations are demonstrated insufficient before any extension is proposed. WS4-M: no grammar modifications occur unless separately authorised by the Authority.

## 14. Preferred Outcome

Zero parser changes. Zero grammar changes. Zero AST changes. Zero EffectiveIR changes. Runtime-only realisation — where existing authored concurrency semantics are consumed by Chorais and become operational. If WS-4 succeeds under these constraints, the resulting implementation provides stronger evidence of language-runtime fidelity than any solution requiring additional scheduling syntax.

## 15. Final Determination

The Authority directs: strategy-first investigation; explicit ANY and QUORUM parse validation; D12 Strategy Capability Matrix creation; full source-to-runtime concurrency traceability; runtime realisation before language evolution; System Probe preservation as the primary evidence instrument.

No parser modification, grammar modification, AST modification or EffectiveIR modification is authorised by this determination.

Authority: figurativelycthulhu

End of Authority Determination

---

*Recorded verbatim by the Executor (Zed) on 2026-12-13 under the session recording discipline. No historical evidence rewritten.*
