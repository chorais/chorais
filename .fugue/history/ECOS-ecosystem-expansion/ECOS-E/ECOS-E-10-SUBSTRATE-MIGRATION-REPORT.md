# ECOS-E:10 — Substrate Migration Report

Work Unit: ECOS-E:10
Status: Executed — awaiting authority disposition

Origin: E10-7 (Substrate Migration Model)

## Problem

Substrates change beneath backends: a SQLite file may move engines, a
Redis deployment may change persistence configuration, a Qdrant collection
may be re-tiered, an in-process store may be replaced. Each change can
invalidate capability claims — above all durability claims, whose evidence
is scope-bound to the configuration it was gathered under. This report
governs how substrate changes are detected, evidenced, classified and
routed.

## Migration triggers (SUB-2)

A substrate migration event exists when any of the following occurs:

1. **Claim revision** — a backend's `capabilities()` output changes
   (additive or otherwise). Identity-affecting changes route through the
   registry-hash migration discipline (ADR-0114 Det. 7;
   `regenerate_core_hashes.py`). [Evidence: E-S — hash flow]
2. **Condition scope change** — the deployment/configuration under which a
   capability is reachable changes (e.g. Redis persistence mode toggled).
   No declaration may change, yet trust changes: evidence gathered under
   the old scope is invalid for the new. [Evidence: E-C — CED-13
   condition-gating, delta ledger L82]
3. **Substrate replacement** — the storage engine beneath a backend name
   changes (e.g. in-process dicts → embedded engine). All E-D/E-O evidence
   is void; the backend returns to L2/L3 at best.
4. **Backend removal** — registry identity migration; downstream loud
   failure; no silent absence.

## Migration evidence (SUB-2, continued)

Per the Evidence Model:

- Every migration re-runs the capability trust audit for affected claims.
- Durability (Class C) claims require fresh E-D evidence under the new
  condition scope before returning to L4; E-T alone is inadmissible for
  that rung.
- Behavioural (Class B) claims require fresh E-T at minimum.
- Evidence decay is signalled by registry identity change — the same
  mechanism that already treats identity-affecting capability changes as
  deliberate migrations. [Evidence: E-S — providers/registry.py:405-427
  projection; regenerate_core_hashes.py]

## Compatibility rules (SUB-2, continued)

- Tolerant readers: consumers ignore unknown keys; migrations that only
  add keys are non-breaking by construction.
- Loud failure: migrations that remove or narrow behaviour surface as
  loud failures at consumption, never silent degradation (ADR-0114
  Determination 3).
- No ambient fallback: a migrated substrate does not silently degrade to
  weaker behaviour; declared fallbacks only (E:9 negotiation model).

## Operational risk classification (SUB-5)

| Risk tier | Migration class | Handling |
|---|---|---|
| R1 — Data-loss-capable | Substrate replacement, durability condition downgrade | Authority visibility mandatory; fresh E-D before trust restoration; audit re-run |
| R2 — Trust-reducing | Condition scope change, claim revision (narrowing) | Audit re-run; evidence decay; loud-failure verification |
| R3 — Trust-neutral | Additive claims, deprecation marks | Standard audit refresh |

R1 classification is mandatory for any migration touching a Class C
durability fact, because durability evidence cannot be transferred across
substrate or scope boundaries. [Claim about risk framing — supported by
E-C: scope-bound evidence model; no counter-precedent observed]

## Governance routing (SUB-5, continued)

- Migrations are governance events, not implementation details: each one
  produces an audit delta recorded against the tranche or concern that
  performed it.
- No migration machinery is authorised by ECOS-E:10. The model defines
  what must happen; the implementation sweep (E:11+) wires it.
- P-6 (versioning stubs) is dispositioned separately — see the P-6
  Disposition Report; its residual routes to E:11+.

## Constraint compliance

No substrate contact, no implementation, no protocol change. Migration
governance operates entirely within ADR-0114 Determination 7 and the
evidence model.
