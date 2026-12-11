# TD10 — Implementation Recommendation

Commission: AUTHORITY-ECOS-F-17-WS-G-TENSION-DEFINITION-01
Work Package: TD-WP9
Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-TENSION-DEFINITION-01-DISPOSITION-01)
Date: 2026-12-11

## 1. Determination

**IMPLEMENTATION RECOMMENDED.**

Not "required" and not "no implementation": nothing in the current runtime is
broken or dishonest without it, but the programme has now ratified the
definition, the placement, the persistence posture and the governance
interaction, and the remaining value is operational unification of behaviour
that currently exists as four disconnected informal mechanisms.

## 2. Justification

**Why not NO IMPLEMENTATION REQUIRED.** The primitive is now formally defined
(TD1), placed (TD2), persistence-doctrined (TD4) and governance-bounded
(TD6). Leaving it unimplemented would leave four live informal mechanisms
without a common contract:

1. the provider disclosure obligation (`cmd/lrv/provider_llm.go:173`) —
   prose contract, no mechanical realisation;
2. the replay divergence-of-record posture (TD-SYN-7) — behaviour without
   the signal name;
3. the synaptic "claims in tension" trace/impact language (trace.go:242,
   cmd/lattice/synaptic.go:303) — prose within one service only;
4. the TR-8 preserved future-capability observation — a recorded, dormant
   expectation with no runtime counterpart.

Each is honest today. Together they are the primitive, fragmented. The
definition act exists precisely so that a future implementation can unify
them under one deterministic contract instead of letting them diverge.

**Why not IMPLEMENTATION REQUIRED.** No acceptance gate, fixture, doctrine
or disposition depends on the primitive existing. All I05/I04 behaviour is
complete and accepted without it. The commission explicitly requires that
placement be resolved *before* implementation authority is granted — it has
now been resolved — but nothing makes the capability load-bearing.

## 3. What a Future Implementation Would Deliver

Scoped to the ratified model (per TD1–TD9, no scope creep):

1. **`internal/tension`** — leaf package (contracts + store only), Tension
   type per TD1 §3, deterministic per-axis derivation functions per TD5,
   fail-closed on invalid inputs, resolved-state classification per TD5 §4.
2. **Axis integration, one surface at a time, each under its own authorising
   act or explicit extension:**
   - *Relationship axis* — wrap existing synaptic machinery
     (`NegationOf`, conflict classification, `ReversalDelta`); SYN-TP1
     conditions 1–5 hold verbatim.
   - *Understanding axis* — mechanically realise the provider disclosure
     obligation; preserve `cmd/lrv/main.go:673` ("no divergence is narrated
     into existence") as the derivation discipline.
   - *Governance axis* — derived over governance record state; consumed
     advisory-only per TD6.
   - *Assertion axis* — evidence-chain divergence over assertion records.
3. **Replay** — R1 deterministic recompute (byte-stable), R2 witnessed
   disclosure for live providers (TD4 §5).
4. **No new record classes. No persistence. No governance policy change. No
   CLI surface unless separately authorised (SYN-X10 discipline applies).**
5. **Fixture discipline.** No existing fixture (FX-A..FX-F, EX-SUN, I05
   battery estates/evidence) is regenerated. New tension-specific evidence
   would be genuinely new behaviour and may create new evidence under the
   journal-evidence-reuse doctrine.

## 4. Risks if Implemented Without Further Commission

- **Scope creep into governance influence** — prohibited by TD6 PX-1..PX-4;
  any breach is a rollback gate.
- **Corpus widening during derivation** — prohibited by TD5 §4(5); the
  IMPLEMENTATION-04 no-widening threshold applies.
- **Silent persistence** — prohibited by TD4 P-2; snapshots require separate
  authorisation.
- **TR-8 conflation** — the primitive must not be presented as resolving
  `concept:tension` criterion E or reopening the Level-3 gate (TD8 NR-3).

## 5. Suggested Programme Sequence

```
TENSION-DEFINITION-01 (this act)
        ↓
ADR-TENSION-001 (candidate ADR — Authority review)
        ↓
AUTHORITY ratification / disposition
        ↓
TENSION-IMPLEMENTATION-01 (axis-scoped; relationship axis first,
preserving SYN-TP1 conditions)
```

IMPLEMENTATION-05-DISPOSITION-01 remains paused and is unaffected: upon
issuance it accepts the Synaptic realisation as executed; the primitive, if
later implemented, *wraps* the accepted relationship machinery and changes no
accepted behaviour.

## 6. Determination

Implementation recommendation produced: **IMPLEMENTATION RECOMMENDED**, with
the rationale, scope and risks recorded above.

AC-T10 (clear implementation recommendation produced): SATISFIED.
