# ECOS-F:6:4 D-4 — Dark-Path Coverage Report

Execution deliverable, produced under the ECOS-F:6:4 commission (S-4).
Establishes explicit dark-path certification fixtures for the nine
commissioned categories. Every dark-path execution is evidenced by
executable fixtures and fresh test results; no category is discharged
by narrative. Submitted for the ECOS-F:6:4 Disposition Review; no
self-acceptance occurs.

---

# 1. Category Coverage Matrix

| # | Category | Fixtures / evidence | Outcome | Status |
|---|---|---|---|---|
| 1 | Malformed requests | qry-neg-unparseable, qry-neg-empty, qry-neg-root-scalar, qry-neg-duplicate-key, dis-neg-unparseable, dis-neg-empty, dis-neg-root-scalar, dis-neg-duplicate-key | ET-1 fail-closed; rule recorded; no record persisted (discovery) / no outcome (query) | COVERED |
| 2 | Unsupported operators | qry-neg-unknown-operator (no operator token — proximity is not an operator), qry-neg-boolean-and, qry-neg-boolean-or (§5.3), dis-neg-bad-materialisation (enum) | E-UNKNOWN-OPERATOR / E-BOOLEAN-OPERATOR / E-ENUM-MEMBERSHIP | COVERED |
| 3 | Visibility denial | qry-visibility-gate-refusal (uniform class-level refusal, ADR-0133 D-9), qry-visibility-mesh-denial (per-record reservation denial, content-free), dis-dark-mesh-denial, dis-dark-gate-refusal-engram, dis-dark-gate-refusal-relationship, dis-ambiguity-mixed-scope | Denied identities never enter outcomes; denials content-free; `VIS-EVAL-AT-ACCESS` doctrine constant asserted on evaluated outcomes | COVERED |
| 4 | Trust refusal | qry-neg-trust-without-using, qry-neg-sort-trust-without-using (no context), qry-trust-suspended, qry-trust-partial-lineage, qry-trust-level-none (no positive resolution), qry-trust-ambiguous (divergence → None) | E-EVALUATION-CONTEXT or fail-closed None; `TR-EVAL-AT-USE` asserted; ambiguity never resolves positive | COVERED |
| 5 | Unavailable capabilities | qry-neg-registry-chorais, qry-neg-registry-plugins (§16 registry mode fail-closed — OBS-6:3-A), qry-neg-unknown-from-class, qry-neg-unknown-scheme (no realised target/scheme) | E-REGISTRY-SURFACE / E-UNKNOWN-FIELD | COVERED |
| 6 | Restart inconsistency | SD-1 chain per provider: manifest sha256 binding, `byte_identical`, `reproduction_match`, `populations_unchanged` assertions across fresh-process boundaries; any inconsistency fails the chain | Chain PASS on all three providers (D-5 §2) | COVERED |
| 7 | Provider divergence | Corpus provider-conformance gates (byte-identical estates across providers) + four restart compare phases (`compare`, `enumerate-compare`, `discovery-compare`, `query-compare`) — all three pairs AGREE (D-5 §3) | No divergence detected | COVERED |
| 8 | Ambiguity handling | dis-ambiguity-mixed-scope (mixed admitted/denied scope), qry-trust-ambiguous (divergent trust levels) | Content-free denial / fail-closed to None | COVERED |
| 9 | Fail-closed pathways | Full fail-closed estates: discovery 17 negatives (D-1 §4.1), query 27 negatives (D-2 §4.5) spanning every rule family; every fail-closed branch tested (CD-3) | ET-1 with rule identity on every negative | COVERED |

# 2. Evidence Discipline

- Every category-1–5 and 8–9 row is executable corpus evidence
  (fixtures under `tests/fixtures/{discovery,query}/`, executed by the
  conformance gates — D-1 §5, D-2 §5).
- Categories 6–7 are executable chain evidence (fresh-process SD-1
  chain and compare phases — D-5 §2–§3).
- Dark-path execution is included in the corpus tallies: 2 query
  visibility dark-path fixtures, 1 trust dark-path fixture, 2
  discovery dark-path denial fixtures, plus the fail-closed estates.

# 3. Completeness Statement

All nine commissioned dark-path categories possess explicit executable
fixtures or fresh chain evidence with recorded outcomes. No dark-path
category is discharged by assertion alone.

End of D-4.
