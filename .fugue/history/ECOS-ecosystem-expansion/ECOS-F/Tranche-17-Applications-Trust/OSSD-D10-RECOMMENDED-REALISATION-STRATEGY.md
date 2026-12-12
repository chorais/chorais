# OSSD-D10 — Recommended Realisation Strategy and Implementation Recommendation

> Commission: AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01-DISPOSITION-01)

## 1. Recommended strategy (OSSD-10 outcomes)

**Adopt RM-D Hybrid, phased. Realise now: P3 operator-surface completion over the realised CLI + SDK posture. Defer: all P5 service interfaces to post-WS-S. Retain: RM-E exchange plane as the deployment posture for offline estate movement.**

### Phase 1 — P3 completion (Tranche 17 remainder; pre-WS-S)

Operate entirely within the realised NR-1 posture:

1. **Tension advisory surfacing consolidation** — the Understanding Tension Derivation Surface already ratified but uncommissioned, surfaced read-only through the same TI-5A disclosure discipline (advisory context only; PT-1..PT-6 preserved).
2. **Operator surface gap closure** — explain/trace/verify/inspect coverage parity across registry, synaptic and pathfinder domains, per WSG-D5 P3 backlog.
3. **SDK parity continuation** — every new P3 CLI surface mirrors into the SDK with parity tests (TestSDKRegistryResolveCLIParity discipline).
4. **P4 Iceberg Preservation Package** and **DP-1..DP-6** per TRANCHE-BOUNDARY-DISPOSITION-01.

No service, listener, API or contract is created in Phase 1 (Explicit Non-Goals honoured; commission itself creates none).

### Phase 2 — post-WS-S service realisation (future tranche, ECOS-I reserve)

Sequence per OSSD-D6 §3: Registry read family (S-1/S-2) → disclosure family (S-4) → Formulate (S-5, with tension advisory disclosure) → governed write contract (S-7). S-3 (Discover service) requires explicit Authority re-confirmation of discovery semantics under CF-PFR-2 FR-1..FR-4 conditions. S-6 (tension service) permanently excluded.

### Future release gates assessment (OS-G1..G8 for the REALISATION commission)

| Gate | Assessment |
|---|---|
| OS-G1 Service exposure model accepted | **Assessable now** — RM-D phased recommended (OSSD-D11-A) |
| OS-G2 P3/P5 boundary accepted | **Assessable now** — OSSD-D4 matrix is the authoritative classification |
| OS-G3 Trust dependency assessment accepted | **Assessable now** — OSSD-D5 matrix |
| OS-G4 Runtime posture accepted | **Assessable now** — NR-1 now / NR-2 conditional post-WS-S (OSSD-D7) |
| OS-G5 Candidate contracts accepted | **Assessable now** — OSSD-D6 catalogue with Justified/Premature/Rejected |
| OS-G6 WS-S dependency analysis complete | **Assessable now** — OSSD-D8 (all six dependencies; governance routing coupling) |
| OS-G7 Realisation scope approved | **Dependent on the above six** — scope must be P3-only for the Tranche 17 remainder |
| OS-G8 Operator and service surfaces demonstrably separable | **Demonstrable now structurally** — P3 exists and P5 does not; separation is proven by absence plus the classification matrix |

## 2. Implementation recommendation (OSSD-D10 determination)

```text
SERVICE REALISATION PROGRAMME JUSTIFIED?   YES — but not yet:
                                           justified by the post-WS-S contract
                                           catalogue (S-1..S-5, S-7), unjustified
                                           by any current consumer of record.

RECOMMENDED NEXT PROGRAMME:                OPERATOR-SURFACES-SERVICES-REALISATION-01
                                           scoped to Phase 1 (P3 completion) only;
                                           P5 scope admitted to the gate set as
                                           OS-G1..G6-assessed but held at OS-G7
                                           until WS-S trust fabric posture exists.

WHAT MAY PROCEED BEFORE WS-S:              all P3 operator surfaces (realised),
                                           P3 gap closure, P4, Understanding
                                           Tension surface, DP-1..6.

WHAT MUST WAIT UNTIL WS-S:                 every P5 service contract (OSSD-D5 §4),
                                           NR-2 multi-process posture, and any
                                           Governance Stewardship coupling.
```

## 3. Determinations

```text
OSSD-D10-A  Remain CLI+SDK-centric for the Tranche 17 remainder; expand SDK
            parity, not surface classes.
OSSD-D10-B  Introduce no local or network services in Tranche 17; the
            realisation programme's service leg is a post-WS-S phase.
OSSD-D10-C  Registry Resolve's service contract (S-1) is the designated first
            post-WS-S realisation — design-ready, trust-gated.
OSSD-D10-D  A service realisation programme IS justified in principle
            (AC-OSSD-10 satisfied affirmatively), with sequencing fixed by
            trust posture, not technical readiness.
```

## 4. Traceability

```text
Finding:      OS-G1..G6 are assessable from this commission alone; OS-G7 is
              the single trust-bound gate.
Evidence:     OSSD-D4..D8 matrices; AG-4 clause of TRANCHE-BOUNDARY-DISPOSITION-01.
Determination: The REALISATION commission can be scoped now with its service
              leg pre-gated.
Implication:  No further analysis commission is needed before REALISATION —
              the boundary work is complete.
```
