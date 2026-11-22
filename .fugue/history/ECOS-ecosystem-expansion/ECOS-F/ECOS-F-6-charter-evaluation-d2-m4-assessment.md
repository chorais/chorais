# ECOS-F:6:C-01 Charter Evaluation — D-2
# M-4 Assessment (CE-2) — Condition C-1 (Milestone Half)

## Status

Inter-tranche evaluation deliverable, produced under the ECOS-F:6:C-01
Charter Evaluation commission. Read-only evaluation; produces a
definition requirement implemented in the enclosed charter redraft.
No charter approved, no tranche opened. Evidence-backed only.

---

## Condition C-1 (Milestone Half)

The readiness review (D-8, condition C-1) required charter evaluation
to **bind M-4 and define CP-3**. This deliverable resolves the M-4
half; D-3 resolves the CP-3 half.

## Ratified Core (adopted verbatim)

```text
P-01 D-6 roadmap, T3:
ECOS-F:6  Discovery & Query Engine  (may parallel T2 partially)
Milestone M-4: "discoverable and queryable" — IA-04 conformance,
discovery pipeline on realised records.
Certification point CP-3: discovery/query conformance suite.
```

Roadmap milestone summary: `M-4 discoverable & queryable (end ECOS-F:6)`.

## Precedent Form

The ECOS-F:5 charter evaluation produced the same resolution for M-3
(`ECOS-F-5-charter-revision-package/D4-milestone-certification-definition.md`):
a ratified-core adoption, a one-paragraph definition, numbered
achievement criteria, success conditions, and an explicit statement of
the milestone's relationship to its entry dependency. That form is
adopted here.

## M-4 — Discoverable & Queryable

### Definition (redraft requirement R-1)

M-4 is achieved when realised records become **discoverable and
queryable through executing runtime behaviour** — a discovery pipeline
(B-8) and a query capability (B-9) operating over the layer-2
semantics substrate established by ECOS-F:5 — without any regression
of the realised model, its certification posture, or any governance
boundary.

### Achievement Criteria (redraft requirement — M4-1..M4-5)

```text
M4-1  Discovery behaviour (B-8) executes over realised records via
      the layer-2 substrate; discovery records round-trip through
      realised persistence (D-5 ECOS-F:6 acceptance boundary).
M4-2  Query behaviour (B-9) executes within the positioned B-9/OP-3
      boundary (D-5 of this evaluation) and conforms to the IA-04
      query contract §1–18: non-procedural query contract (§1–2),
      registry vs knowledge query semantics (§3, §16–17), evaluation
      context (§4), filter algebra (§5), operator set (§6), sorting
      and multi-level sorting (§13), result shapes (§15), query
      validation (§18) (P-01 D-1 C-17 table).
M4-3  Discovery and query honour consumed behaviours at runtime:
      visibility-gated discovery (C-21 → C-16 dependency, P-01 D-2),
      trust posture preserved; Engines Propose, Governance Decides
      intact; Trust Never Cached and Visibility Evaluated At Access
      hold on the consuming surface.
M4-4  Negative and fail-closed suites PASS for discovery and query:
      invalid queries rejected per IA-04 §18 validation; ambiguity
      handled fail-closed (VIS-CLASS-AMBIGUITY posture, ECOS-F:5:3
      precedent); canonical ordering deterministic (D-5 acceptance
      boundary "canonical ordering tests").
M4-5  Floors held: CP-1 battery and CP-2 behaviour corpus posture
      re-executed and PASS; Register Revision 11 unchanged; layer-1
      unregressed; ADR-0140 D-5 boundary preserved as amended by G-7.
```

### Measurability Assessment

| Criterion | Source | Measurable? |
|---|---|---|
| M4-1 | P-01 D-5 ECOS-F:6 acceptance boundary ("discovery records round-trip through realised persistence") | Yes — round-trip execution evidence |
| M4-2 | P-01 D-1 C-17 family table (IA-04 §1–18 items enumerated) | Yes — per-clause conformance evidence |
| M4-3 | P-01 D-2 C-16 dependency row; ECOS-F:5 governance-boundary estate | Yes — boundary evidence per consumed behaviour |
| M4-4 | IA-04 §18; ECOS-F:5:3 VIS-CLASS-AMBIGUITY posture; P-01 D-5 canonical-ordering clause | Yes — negative/fail-closed suites |
| M4-5 | CP-1/CP-2 batteries; Register Revision 11; ECOS-F:5:5/V-01 verification pattern | Yes — fresh battery execution |

### Achievability Assessment

M-4 is achievable on the inherited baseline: the layer-2 evaluation
engine, family behaviours, trust and visibility behaviour, X-12
consumption, provider/restart equivalence and the CP-2 corpus estate
were all certified and independently validated at ECOS-F:5 (R-01 D-5
capability baseline, SUFFICIENT). The only unresolved capability
dependency is the B-9/OP-3 enumeration boundary, dispositioned in
D-5 of this evaluation.

### Closure-Suitability Assessment

M-4 is closure-suitable: each criterion maps to executable evidence
(runtime execution, conformance suites, negative suites, floor
batteries), consistent with the ECOS-F:5 repository-truth discipline
(EBR/FBR posture: behaviour = code + tests + repository truth;
documentation never counts as implementation). M-4 cannot be achieved
by specification or corpus-only evidence alone — M4-1 and M4-2 require
executing runtime paths, which is precisely why the invocation-surface
condition (C-2) must be resolved in the same charter (D-4).

### Relationship to M-3

M-3 (Semantics Executable — ACHIEVED, CP-2-certified, V-01-validated)
is the **entry state** of ECOS-F:6 — inherited, not re-executed.
M-4 converts executing semantics into discoverable and queryable
knowledge. M-4 is the exit milestone of ECOS-F:6 and, per the ratified
roadmap, precedes M-5 (end ECOS-F:7). Note recorded, not resolved: the
programme charter also records M-3 as an entry dependency of
ECOS-F:7 (Knowledge Execution); successor selection is the Authority's
alone and is not presumed by this evaluation.

## CE-2 Output

```text
M-4: DEFINED, MEASURABLE, ACHIEVABLE, CLOSURE-SUITABLE
Resolution vehicle: redraft achievement criteria M4-1..M4-5,
adopting the ECOS-F:5 D-4 precedent form.
```

Condition C-1 (milestone half): **RESOLVED BY REDRAFT** — the
conditions-matrix status is updated in D-7 with this evidence.

## End Of D-2
