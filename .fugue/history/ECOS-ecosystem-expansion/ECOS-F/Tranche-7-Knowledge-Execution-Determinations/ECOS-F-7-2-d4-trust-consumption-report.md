# ECOS-F:7:2
# D-4 Trust Consumption Report (S-6)

## Status

Deliverable of ECOS-F:7:2 (trust consumption preservation; commission S-6;
charter D-3 Trust Never Cached). This report records how trust is consumed
by the determination runtime, the no-cache evidence, and the divergence
posture.

## Consumption Discipline

Trust is consumed at use, per execution, mirroring the certified B-6
posture:

```text
enumerate postures   FB-TRUST-POSTURE-RECORD records enumerated read-only
match identity       postures matched to the proposed subject identifier
evaluate at use      one B-6 ASSESS evaluation per matched posture through
                     the behaviour runtime — nothing cached
resolve              positive resolution only via the TRUST-USE-DECISION
                     proposal; divergence resolves None + ambiguous
fail closed          zero matched postures resolves None (lawful), with
                     consumed=true recorded — the evaluation happened
```

The trust evidence block of every outcome is content-free:
`consumed / matched / evaluations / resolved / ambiguous`. The resolution
level and the ambiguity flag enter the proposal detail verbatim, so the
governance reviewer sees the trust posture at use, not a cached value.

## Request-Surface Integration (TRUST-USE-DECISION)

Trust resolution is proposal-mediated: the runtime never resolves trust
runtime-side into an authority state. The TRUST-USE-DECISION proposal is
the only positive-resolution evidence surface, consistent with the certified
query and assessment postures (ECOS-F:6:3, ECOS-F:7:1).

## No-Cache Evidence (Tri-Phase)

`TestTrustNoCacheTriPhase` executes the same propose request three times
against one executor and store while re-seeding the trust estate between
phases:

```text
phase 1  no posture                resolved None, matched 0
phase 2  Strong posture seeded     positive resolution via
                                   TRUST-USE-DECISION, matched 1
phase 3  posture removed           resolved None, matched 0 — tracks the
                                   current store state, not any remembered
                                   value
```

The executor instance is deliberately reused across all three phases: any
cached trust state would surface as a phase-3 divergence. The test passes —
trust is evaluated at use, never cached.

## Divergence Posture

`TestTrustDivergenceAmbiguous` seeds divergent postures for one subject and
verifies:

```text
resolved   None (fail-closed)
ambiguous  true
proposal   still emitted — ambiguity is recorded evidence, never a
           suppression of the governance input; the divergence travels to
           the Authority in the proposal detail
```

## Cross-Provider Trust Ordering

`TestDeterminationCrossProviderTrustOrdering` executes the same propose
against two different trust postures (None vs usable Strong) on each
provider and verifies the trust region of the outcome payloads differs
between postures and is byte-identical for the same posture across
Filesystem, SQLite and PostgreSQL — trust evidence is provider-independent
and posture-sensitive.

## Restart Chain Trust Posture

The determination restart chain (D-6) seeds no trust postures: every
canonical and reproduction execution resolves None with zero matched
postures, and the reproduction comparison asserts the trust evidence
(`trust_resolved`, `trust_matched`, `trust_ambiguous`) reproduces
identically across the restart on every provider — a lawful fail-closed
resolution proven restart-stable.

## Conclusion

Trust consumption is preserved under the determination runtime: evaluated
at use, never cached, proposal-mediated, divergence-ambiguous, fail-closed
to None, provider-equivalent and restart-stable. S-6 is satisfied; charter
D-3 is carried as executable behaviour, not declaration.
