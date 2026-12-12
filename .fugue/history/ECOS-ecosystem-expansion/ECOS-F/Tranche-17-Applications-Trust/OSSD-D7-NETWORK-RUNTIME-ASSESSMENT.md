# OSSD-D7 — Network Runtime Assessment

> Commission: AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01-DISPOSITION-01)

## 1. Question of record

Does ECOS-F require NR-1 (local process runtime) only, NR-2 (multi-process), NR-3 (distributed), or NR-4 (alternative deployment posture)?

## 2. Assessment

### NR-1 Local Process Runtime — REQUIRED NOW, SUFFICIENT

The entire accepted programme record was produced under NR-1: single-process Go runtime, CLI + embedded SDK, estates on local stores, batteries executed locally. Every doctrinal property the programme certifies — determinism, replay, byte-identical replay identity, fail-closed discipline — was certified in this posture. **NR-1 is the required and sufficient posture for all Tranche 17 remaining scope (P3 completion, P4 Iceberg, Understanding Tension surface, DP-1..6).**

### NR-2 Multi-Process Runtime — NOT REQUIRED; CONDITIONAL POST-WS-S

Multi-process separation (e.g. a registry process behind local IPC) buys isolation, not capability: no consumer of record requires it (OSSD-D3), and it introduces serialization boundaries that must preserve replay equivalence (determinism across a process boundary is achievable but must be re-certified). Conditional: becomes assessable once WS-S defines local service trust; not justified now.

### NR-3 Distributed Runtime — NOT JUSTIFIED

No requirement of record exists for multi-node operation: no concurrent multi-writer requirement, no federation requirement (federation is WS-S scope, reserved Tranche 18/ECOS-I), no scale evidence demanding distribution (mass-event stability certified at CE-8 scale for tension; replay identities byte-stable). Introducing distribution now would violate the completion-bias determination (TRANCHE-BOUNDARY-DISPOSITION-01: complete accepted usability foundations before new trust foundations) and would multiply the replay/determinism certification burden without a consumer.

### NR-4 Alternative Deployment Posture — REALISED AS THE EXCHANGE PLANE

The realised alternative is offline/air-gapped record movement via Exchange (`registry export`/`import`, `ExchangeExport`/`ExchangeImport`, manifest-verified). This covers the genuinely-observed deployment need — moving estates between environments — without any listener. Entered into the model set as RM-E (OSSD-D1 §2, RM-E).

## 3. Determination

```text
OSSD-D7-A  ECOS-F requires NR-1 only. NR-1 is certified by the entire
           accepted evidence record.
OSSD-D7-B  NR-2 is conditional post-WS-S and requires re-certification of
           determinism across the process boundary.
OSSD-D7-C  NR-3 is not justified by any requirement of record; it is a
           future-tranche question contingent on federation (WS-S).
OSSD-D7-D  NR-4 is realised and accepted in the form of the Exchange plane
           for offline/air-gapped estate movement.
```

## 4. Traceability

```text
Finding:      Zero listeners; all evidence is single-process.
Evidence:     grep sweep (OSSD-D1 §1); scripts-rr harness posture.
Determination: NR-1 is not merely current state — it is the certified state.
Implication:  Any runtime-posture change is a re-certification event, not a
              deployment option to be taken lightly — this prices NR-2/NR-3
              correctly in OSSD-D11 (DM-14 complexity, DM-18 risk).
```
