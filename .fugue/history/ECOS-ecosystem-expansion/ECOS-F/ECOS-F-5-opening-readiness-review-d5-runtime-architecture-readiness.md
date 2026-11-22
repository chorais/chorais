# ECOS-F:5 Opening Readiness Review — D-5
# Runtime & Architecture Readiness Assessment (OR-5, OR-6, OR-7)

## Status

Inter-tranche review deliverable, produced under the ECOS-F:5 Opening
Readiness Review commission. Read-only: no tranche opened, no
architecture invented, no pause lifted. Evidence-backed only.

---

## OR-5 — Boundary Verification

The ratified roadmap (ECOS-F:P-01 acceptance and ratification act,
D-5/D-6 RATIFIED) defines ECOS-F:5 as **Behaviour & Invariants**,
between M-2 (43/43 realised) and M-3 (Semantics executable).

| Boundary Question | Evidence | Determination |
|---|---|---|
| Is ECOS-F:5 Contract-Capable? | The realised population carries executable contracts: 42 classes, 426 fields, 259 invariants reconciled non-sampled at ECOS-F:4:6/V-01 | YES |
| Is ECOS-F:5 Model-Consuming? | Runtime behaviour work consumes the realised model; no realisation debt remains (0 derived, 0 staged) | YES |
| Is ECOS-F:5 Runtime-Oriented? | Ratified roadmap positions F:5 as Behaviour & Invariants; M-3 is "Semantics executable" | YES |
| Is ECOS-F:5 Model-Realising? | No — and it must not be: ECOS-F:4 completed the realisation obligation | NO (correctly) |
| Did ECOS-F:4 complete realisation? | M-2 verified 42 + 1 (FABRIC-FF-A determined-no-derivation) = 43/43 dispositioned-or-better; CP-1 C-1 PASS; ECOS-F:4 charter completion condition "leaving no architectural-only classes in the register" satisfied; closure act findings C-1..C-5 | YES |

The commission's boundary formulation (Contract-Capable ·
Model-Consuming · Runtime-Oriented, not Model-Realising) is
**consistent with programme reality**. No boundary conflict exists.

---

## OR-6 — Runtime Readiness Review

Population under review: 42 implemented + 1 determined (FABRIC-FF-A)
= 43 total, Register Revision 11.

| Prerequisite | Evidence | Exists? |
|---|---|---|
| Executable contracts | 42 classes realised; 426 fields, 259 invariants reconciled non-sampled (ECOS-F:4:6 C-1; V-01 V-1/V-7) | YES |
| Validation surfaces | Layer-1 validation at population scale; typed-target rejection evidenced; invalid-composition rejection tested live (V-01 V-2/V-3) | YES |
| Persistence surfaces | 42/42 classes verified per-class on Filesystem, SQLite, PostgreSQL (V-01 V-4 persistence capability matrix) | YES |
| Reference networks | 124 edge instances over 98 distinct references; cycle-bearing, multi-hop, self-referential composites live-tested; 0 orphans, 0 impossible graphs, 0 unstable compositions (V-01 V-2) | YES |
| Provider support | Three certified providers; 401/401 fixtures per provider; pairwise + three-way equivalence at realised-model level (V-01 V-5) | YES |
| Restart support | SD-1 restart validation 42/42 positive + 359/359 negative per provider; three-way restart equivalence (ECOS-F:4:6 C-6; V-01 V-5) | YES |
| Repository truth | Closing non-sampled inspection; zero shadow implementations; no architectural substitution (ECOS-F:4:6 F-3) | YES |

### Honest Caveats (starting conditions, not blockers)

The substrate is **structural only** — by design:

1. **No runtime-semantic substrate exists yet.** Layer-1 never
   evaluates meaning (ADR-0140 D-5). Semantic resolution is exactly
   the work ECOS-F:5 exists to do (M-3).
2. **Ghost identifiers admit at layer-1** (OBS-V-01-D; ADR-0140 D-5
   designed boundary). F:5 runtime identity/semantic layers must
   treat this as a known admission boundary, not discover it.
3. **Untyped reference surfaces accept any target class** — 9
   registered `RecordReference`/`RecordReferenceSet` fields carry no
   `typed_targets` (OBS-V-01-B). This defines part of F:5's semantic
   governance scope.
4. **Identity fallback** (5 classes resolving via exactly-one
   `Identifier`) is register-unmarked; verified fail-closed on
   ambiguity (OBS-V-01-E, accepted).
5. **Graph separation**: the typed-reference graph has 4 components
   over 42 classes; the 6 FB bridge classes connect to other families
   only via untyped Identifier-bearing references (OBS-V-01-A).
   Traversal scope assumptions in F:5 must account for this.

### OR-6 Output

```text
YES — there is now enough model substrate for runtime behaviour
work to begin.
```

All seven prerequisites exist and are independently validated. The
caveats define F:5's starting point; none blocks opening.

---

## OR-7 — Architecture Readiness Review

Sources reviewed: ECOS-F:4 charter (APPROVED, 648 lines); ECOS-F:4
closure act and closure record; ECOS-F:4:V-01 determination and
closure recommendation; ECOS-F:5 candidate charter
(`Tranche-4-Domain-Model-Realisation/SUCCESSOR_TRANCHE_CHARTER.md`,
**DRAFT — NOT APPROVED**).

### Compatibility

| Area | Finding |
|---|---|
| Roadmap alignment | Candidate charter (Behaviour & Invariants) matches the ratified roadmap position for F:5 | CONSISTENT |
| F:4 exclusion carry-down | Every item the F:4 charter excluded and deferred to F:5 (runtime semantic-invariant evaluation citing "ECOS-F:5; WBS gate G-7; ADR-0140 D-5"; runtime discovery/understanding/evolution/maturity/dissonance behaviour) maps to candidate-charter territory | CONSISTENT |
| No overlap with F:4 | Candidate charter consumes, does not realise; no re-realisation scope detected | CONSISTENT |
| Determination posture | FABRIC-FF-A determined-no-derivation preserved; candidate charter does not touch it | CONSISTENT |

### Conflicts

None found between the candidate charter and the F:4 charter, closure
record, or V-01 findings.

### Missing Assumptions

1. **No milestone/certification boundary is defined anywhere for
   F:5.** M-3 exists in the ratified roadmap, but no CP-2-equivalent
   certification boundary is recorded in any programme artefact. The
   candidate charter carries only a draft exit condition. ECOS-F:4
   had CP-1 fixed at charter approval; F:5 has nothing equivalent.
2. The candidate charter is DRAFT and unapproved — no commitment is
   presumed by this review.

### Hidden Dependencies

1. **WBS gate G-7** — semantic-invariant evaluation gate; must
   execute under its recorded owning authority.
2. **ADR-0140 D-5** — layer-1 never evaluates meaning; F:5 runtime
   must be built *through* this boundary, not around it.
3. **OBS-V-01-B** — untyped reference surfaces materially define the
   semantic-governance scope the candidate charter implies.
4. **OBS-V-01-A** — 4-component graph separation shapes any
   traversal-scope assumption in the candidate charter.
5. **X-12 Estate Policy Pack** — estate vitality/retention/decay
   policy consumption; the charter-approval act (OG-4) recorded that
   "X-12 shall be deferred to ECOS-F:5 Behaviour & Invariants" with
   "a recorded destination exists and the dependency is explicit".
   The dependency is now due at the F:5 opening review.

### OR-7 Output

```text
ARCHITECTURALLY COMPATIBLE — no conflicts; two missing assumptions
(milestone/certification boundary; draft status of candidate
charter) and five hidden dependencies identified, all carryable
into charter evaluation as conditions rather than defects.
```

## End Of D-5
