# ECOS-F:6:2 D-3 — Visibility-Gated Discovery Report

Implementation deliverable, produced under the ECOS-F:6:2 Discovery
Behaviour Implementation commission (S-3 — Visibility-Gated Discovery).
Reports what WAS implemented: discovery consumes B-7 Visibility
Behaviour at access time, denies fail-closed, never bypasses and never
caches. Submitted for the ECOS-F:6:2 Disposition Review; no
self-acceptance occurs.

---

# 1. Basis and Doctrine

| Input | Locator |
|---|---|
| Commission | `ECOS-F-6-2-commission-authority-act.md` — S-3, C-8/C-9 constraints |
| Doctrine | **Visibility Evaluated At Access** (binding, C-9); **Trust Never Cached** (binding, C-8) |
| Behaviour consumed | B-7 Visibility (ECOS-F:5, ADR-0133) through `behaviour.Runtime.Evaluate(doc, view, behaviour.Action{Kind: "ACCESS"})` |
| Gate code | `internal/discovery/discovery.go` Stage 4 |

The gate is a runtime consumption of B-7 — discovery owns no visibility
semantics of its own. The criterion is the evaluation's fail-closed
tally (`eval.Held()` — zero FailClosed determinations): an evaluation
that refused, for any reason (reserved classification, missing or
duplicate determination, unsupported action), denies uniformly
(ADR-0133 D-9). Denials are counted, never content-identified.

# 2. Gate Behaviour, As Implemented

## 2.1 Admission postures (denied=0, results produced)

| Corpus behaviour | Gate outcome |
|---|---|
| FA-ASSERTION, Visibility Classification `Standard` | proposal + Pass → Held → admitted |
| FA-COLLECTION | NotEvaluable/Observation determinations → Held → admitted |
| FA-RELATIONSHIP, FA-ENGRAM | BEHAVIOUR-GATE-ACTION refusal (no ACCESS handler for the class) → FailClosed → denied — a governance refusal is a denial, not an error |

## 2.2 Denial postures (fail-closed, uniform)

| Posture | Trigger | Disposition |
|---|---|---|
| Reserved classification | FA-ASSERTION with `Visibility Classification: Mesh` (the B-7 Mesh reservation gate) → VIS-CLASS-MESH FailClosed | denied, counted in `Visibility Context.denials` |
| Missing / duplicate marker | candidate lacking the visibility determination field | FailClosed → denied |
| Gate refusal | no ACCESS handler registered for the candidate's class | FailClosed → denied |
| Out-of-scope request | scope class outside the register-derived set | content-free denial record — no enumeration, no retrieval, no evaluation of any content (ADR-0126) |

All three certified providers produce identical gate outcomes for
identical populations (D-6/D-7).

# 3. No-Cache Discipline (AC-9)

`Runtime.Evaluate` is invoked per candidate per execution; the outcome
binds to the access event that produced it. Nothing evaluated at one
access is reused at a later access. This is executable-tested:
`TestDiscoveryEvaluationAtAccessNoCache` persists a Mesh-classified
assertion BETWEEN two executions of the same discovery request — the
second execution sees the denied candidate (a changed denial tally and
changed result set), proving the gate re-evaluated at the second access
rather than replaying a cached determination.

# 4. No-Bypass Discipline (AC-8)

There is no code path from a discovery request to record content that
does not pass through the Stage-4 gate:

- the scope gate precedes all content access;
- enumeration yields references only;
- retrieval feeds the realised view and the gate — an admitted
  candidate and only an admitted candidate reaches Stage 5 evaluation
  and the `Result References` output;
- the content-free denial path touches no content at all.

A visibility bypass would require a second read path; discovery owns
none (the only read path is the ECOS-F:6:1 enumeration capability).

# 5. Observation Recording

The record's `Visibility Context` carries the admission/denial tally
and the authority statement; the outcome payload carries the proposals
tally. No trust (B-6) consumption occurs in ECOS-F:6:2: discovery has
no computed-field or WHERE surface on which trust postures could be
consumed, so Trust Never Cached is preserved trivially and structurally
in this unit (recorded in D-8 as an execution observation; trust
consumption rides with computed fields in ECOS-F:6:3).
