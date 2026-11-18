# ECOS-E:10 — P-6 Disposition Report

Work Unit: ECOS-E:10
Status: Executed — awaiting authority disposition

Origin: E10-8 (P-6 Disposition)

## P-6 assessed (P6-1)

P-6 is the version-aware lowering stub family at
`chorais/execution/versioning.py:73-146`, owned by `chorais/execution`:

- `lower_scena_to_ir(scena, version)` — dispatches v1/v2.
- `lower_ir_to_effective_ir(ir, version)` — dispatches v1/v2.
- `_lower_scena_v1` / `_lower_ir_to_effective_v1` — **placeholder
  passthroughs**: return the input wrapped in a dict
  (`{"version": 1, "type": "ir", "content": scena}`), with the literal
  comment "For now, return scena as-is (placeholder)" (L115).
- `_lower_scena_v2` / `_lower_ir_to_effective_v2` — same passthrough plus
  metadata keys (`optimizations`, `version_info`) that nothing consumes.

Direct source inspection confirms the earlier census classification
(ECOS-B-3 Lowering Path Census §P-6): **DORMANT — test-only, passthrough**;
no lowering is owned or performed; the naming overlap with the lowering
path is nominal. [Evidence: E-S — versioning.py:113-146]

## P-6 evidence (P6-2)

- E-S: the stub bodies themselves (above), including the placeholder
  comment and unconsumed metadata keys.
- E-S: census record ECOS-B-3 §P-6 (test-only classification).
- Known unknown U2 (dynamic-dispatch reachability) remains unresolved;
  balance of evidence remains dormant. [Evidence: E-S census + Claim on
  balance-of-evidence reading]
- No memory-surface interaction: the stubs lower Scena → IR → EffectiveIR;
  they touch no memory backend, boundary, or capability surface.
  [Evidence: E-S — module imports and bodies]

## Disposition (P6-3): RE-SCOPE

P-6 is **RE-SCOPED**, with the following recorded justification:

1. **The original consumption premise is revoked.** P-6 was adopted into
   Stream F at ECOS-E opening with the original E:10 charter
   ("Substrate Consumption & Versioning / Evolution") as its consumption
   point. The programme direction update reclassified E:10 as
   Governance + Operational Evidence + Evolution Control — explicitly not
   an implementation tranche — so consumption of implementation stubs
   cannot lawfully occur here. [Evidence: E-S —
   ECOS-E-PROGRAMME-DIRECTION-UPDATE.md; E:10 commission classification]
2. **The capability-versioning half is superseded.** To the extent P-6's
   "versioning/evolution" substance concerned capability versioning, that
   concern is settled by ADR-0114 Determination 7 (source-versioned
   capabilities, `capabilities_version`, additive evolution, deliberate
   migrations). No memory-side substance remains for P-6 from that half.
   [Evidence: E-S — ADR-0114 ratified]
3. **The residual substance is execution-side implementation debt.** The
   stubs are dormant Phase 8B.3 placeholders whose eventual fate — real
   lowering implementation or removal — is an implementation-sweep
   decision, with the unresolved U2 reachability question as its gate.

Re-scope is chosen over the alternatives because: **Adopt** would require
implementation authority E:10 does not hold; **Reject** would be
unsound — the stubs exist, are recorded programme inventory, and cannot be
dismissed without resolving U2; **Defer** alone would carry the stubs
forward under their original (now-invalid) scope. Re-scope preserves the
inventory while correcting its scope and destination.

## Rationale documented (P6-4)

See P6-3. Supplementary rationale: the stubs carry lowering *names* but
own no lowering — they are naming-overlap only with the lowering path, and
the lowering path itself belongs to execution, not to the memory
programme's governance scope. The memory programme's stake in P-6 was
always its "consumption" by a tranche map slot; that slot's premise is
revoked, so the memory-programme stake is exhausted by this disposition.

## Routing determined (P6-5)

**P-6 routes to the E:11+ implementation sweep** carrying:

- Stub inventory: `execution/versioning.py:73-146` (six functions, two
  public dispatchers, four placeholder bodies).
- Census classification: DORMANT (test-only, passthrough).
- Gate condition: U2 (dynamic-dispatch reachability) must be resolved
  before either realisation or removal.
- Supersession note: capability-versioning substance closed by ADR-0114
  Determination 7; no further memory-governance action exists for P-6.

P-6 is hereby dispositioned and is **not silently carried forward**. The
ECOS-E successor-inputs chain (ECOS-B §8 → ECOS-C → ECOS-D → ECOS-E,
RETAIN PENDING) terminates with this formal disposition.

## Constraint compliance

No code change. No ADR action. Disposition is advisory until authority
records it; this report does not close, reject or adopt anything on its
own authority.
