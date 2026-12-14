# D13: RC-FCP-1 and FCQR Stream G Disposition Recommendation

Commission: AUTHORITY-CHORAIS-MVP-ER-01-RC-FCP-1-AGGREGATE-STRATEGY-REALISATION-01
Executor: Zed. Status: COMPLETE. Date: 2026-12-14.

## Concern lineage

- Origin: L-4 of the fixture-corpus corrective commission — "existing language
  cannot directly express FIRST, ANY or QUORUM strategy qualifiers on Level-S
  `> wait` or `> aggregate` declarations".
- Routed to the authoritative Fugue future-concern estate as **RC-FCP-1**
  (FCQR Stream G), recorded in
  `.fugue/work/AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-LIMITATIONS-RESOLUTION-01/RC-FCP-1-LEVEL-S-STRATEGY-AUTHORABILITY-RECORD-01.md`
  with index entries in `.fugue/future/fcqr/FCQR-CURRENT-STATE.md` and
  `.fugue/future/fcqr/INDEX.md`.
- This commission's disposition directive (§3) split RC-FCP-1 into:
  - **RC-FCP-1A — Aggregate Strategy Authorability**: PRIORITISED, consumed by
    this commission.
  - **RC-FCP-1B — Named-Subset Relaxed Joins**: DEFERRED, not
    implementation-eligible under this commission.

## Status at completion

### RC-FCP-1A — Aggregate Strategy Authorability

**Consumed by this commission.** Evidence: D3 (G4-first amendment limited to
`scenaAggregateQualifier`), D4 (G4/EBNF equivalence), D5 (parser regeneration
with AST preservation), D6 (carriage to `StageIR.parallel_strategy` and
coordinator consumption), D9 (AG-01..AG-18 all green), D11 (fixtures + sanity
104/104), D14 (regression). ALL/first/any/quorum_n authorable and materially
join-determining end-to-end (System Probe, Addendum AG-A).

**Closure eligibility: eligible for closure upon Authority acceptance of this
package.** Executor does not self-certify.

### RC-FCP-1B — Named-Subset Relaxed Joins

**Remains deferred and technically unresolved.** Per commission §3, this
commission does NOT establish equivalence between (a) a defined parallel
participant population followed by a strategy-bearing aggregate and (b) validated
named-subset relaxed joins. Any future proposal must separately address
participant-identity validation, required-set semantics, ambient-scope
membership, and the D3 §4 ambiguity rule. Scope evidence produced here (D7) shows
the ambient deferred-participant set has **no authored expected-participant-set
contract** (concern C-7b), which is precisely the gap RC-FCP-1B would need to
close.

### Additional residuals discovered during execution (not part of RC-FCP-1 scope)

- **C-7a**: `strategy named` on an aggregate with a non-empty deferred buffer
  succeeds silently (coordinator pinned; returned for Authority — D7 §).
- **C-8a/C-8b**: aggregate-stage binding gaps (D10) — participant outputs
  unreachable from aggregate bodies; unresolved `${name}` references carried
  literally without diagnostic (inherited WS-1 2a).
- **Level-S deferred participants cannot carry tool work** (D16 residual
  boundary).
- **Tree-sitter-chord grammar not mirrored** for the aggregate-strategy
  amendment (D16 residual).

## Recommendation to the Authority

**Recommend: RC-FCP-1 closeable as a split.**

1. On acceptance of this package, close **RC-FCP-1A** with this commission as
   its consuming authority act.
2. Retain a residual concern — either keep **RC-FCP-1 open with 1B-only scope**
   or create a successor concern under FCQR Stream G carrying exactly the RC-FCP-1B
   content (named-subset relaxed joins: participant identity validation,
   required-set semantics, ambient-scope membership, D3 §4 ambiguity rule,
   reconsideration trigger = Authority decision to authorise relaxed joins).
3. Do **not** record C-7a, C-7b, C-8a/8b, the Level-S participant-work boundary,
   or the tree-sitter gap under RC-FCP-1; they are separately owned by this
   package's recorded concerns and D16, and closing 1A must not be read as
   resolving them.

The original L-4 record
(`RC-FCP-1-LEVEL-S-STRATEGY-AUTHORABILITY-RECORD-01.md`) remains untouched as
historical evidence; the FCQR Stream G addendum (§2 of the recording update)
points at this package rather than rewriting it.

## No self-certification

Final concern closure, register changes, and any successor-concern creation
remain reserved to the Authority, per commission §13 and §19.
