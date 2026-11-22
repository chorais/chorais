# ECOS-F:6:3 D-4 — Trust & Visibility Consumption Report

Implementation deliverable, produced under the ECOS-F:6:3 Query
Behaviour Implementation commission (S-7, S-8, AC-13..AC-18). Reports
the runtime consumption of B-7 visibility behaviour and B-6 trust
behaviour within query execution, the executable no-cache evidence for
both doctrines, and the explicit disposition of the ECOS-F:6:2
trust-consumption observation (OBS-6:2-A) required by S-8. Submitted
for the ECOS-F:6:3 Disposition Review; no self-acceptance occurs.

---

# 1. Basis

| Input | Locator |
|---|---|
| Commission | S-7 (visibility-constrained query), S-8 (trust consumption), AC-13..AC-18, T-12..T-17 |
| Doctrines | Visibility Evaluated At Access (ADR-0133 D-3); Trust Never Cached (ADR-0134 D-4); Engines Propose, Governance Decides |
| Substrate | B-7 ACCESS surface and B-6 ASSESS surface of `internal/behaviour` (consumed, never reimplemented) |
| Tests | `TestQueryVisibilityGateMeshDenial`, `TestQueryVisibilityEvaluationAtAccess`, `TestQueryVisibilityNoCache`, `TestQueryTrustConsumption`, `TestQueryTrustNoCache`, `TestQueryTrustFailClosedBoundaries` |

# 2. Visibility-Constrained Query (S-7, T-12..T-14)

Stage 3 of the pipeline evaluates the B-7 ACCESS gate per candidate, in
canonical order, on every execution:

- **Evaluated at access** — the gate runs against the behaviour runtime
  for this access event; nothing about the decision outlives it. The
  outcome context records `visibility {discipline: VIS-EVAL-AT-ACCESS
  (ADR-0133 D-3), evaluated, denied}`.
- **Denial honoured** — a denied candidate is excluded and counted
  content-free: `TestQueryVisibilityGateMeshDenial` seeds a Mesh-class
  assertion and asserts `enumerated=2, count=1, denied=1, evaluated=1`
  with the denied candidate absent from results and nothing disclosed.
- **No bypass** — there is exactly one read path into result content,
  and it passes the gate. Filters, sorting and materialisation operate
  only on the admitted set.
- **No caching** — `TestQueryVisibilityNoCache` and
  `TestQueryVisibilityEvaluationAtAccess` mutate the visibility posture
  between executions on the same executor: a candidate admitted in the
  first execution is denied after the posture changes, proving the gate
  is re-evaluated per access and no outcome is cached.

Visibility gate proposals are tallied into `governance_proposals`
(Engines Propose, Governance Decides).

# 3. Trust Consumption at Use (S-8, T-15..T-17)

Stage 4 consumes B-6 trust behaviour only where the computed `trust`
field is queried (IA-04 §9.4 context rule — without a USING context the
query fails closed with `E-EVALUATION-CONTEXT` before any evaluation):

1. **Enumeration** — `FB-TRUST-POSTURE-RECORD` postures are enumerated
   read-only through the 6:1 capability (no privileged path).
2. **Matching** — postures are matched to candidate identities by the
   register-declared subject field; unmatched candidates evaluate no
   posture.
3. **Evaluation** — each matched posture is evaluated through the
   behaviour runtime's ASSESS surface against the realised view. The
   outcome context records `trust {discipline: TR-EVAL-AT-USE
   (ADR-0134 D-4), consumed, matched, evaluations}`.

**Positive-resolution discipline (the 6:2 finding carried forward).** A
posture resolves its trust level only when its evaluation reached
positive resolution — evidenced by the `TRUST-USE-DECISION` governance
proposal the behaviour runtime emits exactly at positive resolution
(Active status, taxonomy trust level, lineage availability Full).
Detection is by proposal, **never** by the absence of fail-closed
outcomes: a partial-lineage posture completes its evaluation as
governance-configured `NotEvaluable` outcomes — it does not fail closed
and it does not resolve positive. All proposals, trust and visibility,
are tallied into `governance_proposals`.

**Boundary posture (T-17, `TestQueryTrustFailClosedBoundaries`).** For
each of Suspended status, Terminated status, partial lineage,
unrecorded-lineage and `None` taxonomy level, the candidate resolves
`None`: `trust=None` queries match it, `trust=Moderate` queries exclude
it. No posture class resolves a level beyond what the behaviour runtime
positively resolved.

**No-cache (T-16, `TestQueryTrustNoCache`).** A divergent posture is
persisted between two executions on the same executor: the first
execution consumes the positive posture (matched=1, candidate
included); the second consumes the diverged corpus (matched=2, both
postures evaluated, candidate excluded). Trust is consumed at use from
the live corpus on every execution; nothing is cached.

# 4. OBS-6:2-A Disposition (S-8 obligation)

The ECOS-F:6:2 observation that discovery consumes no trust posture is
dispositioned by this work unit: trust consumption is now live in the
query surface (S-8), with its own executable no-cache evidence (§3),
positive-resolution detection discipline and boundary battery. The
observation is closed by realisation, not by argument; its evidence
estate is CP3-C7 input (D-7 §3).

# 5. Governance-Boundary Statement

Neither B-7 nor B-6 is reimplemented inside the query package: the
query surface consumes the behaviour runtime's ACCESS and ASSESS
surfaces and tallies its proposals. No governance authority is created
(E-8 held); no engine outcome is treated as a decision; no posture,
visibility or trust outcome is cached anywhere in the pipeline.

End of D-4.
