# OSSD-D11 — Runtime Exposure Decision Matrix

> Commission: AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01-DISPOSITION-01)

## 1. Scoring method (OSSD-11)

Five-level ordinal scale applied consistently:

```text
SF  Strongly Favourable     F  Favourable     N  Neutral     U  Unfavourable     SU  Strongly Unfavourable
```

Models: RM-A CLI-centric · RM-B SDK-centric · RM-C Service-oriented · RM-D Hybrid · RM-E Exchange-mediated offline. Matrix cells are relative to Tranche 17 conditions (pre-WS-S, NR-1, AG-4 on P5); RM-C/RM-D service legs are scored at their *future* feasible posture where noted.

## 2. DM-1..DM-18 decision matrix

| Dimension | RM-A CLI | RM-B SDK | RM-C Service | RM-D Hybrid | RM-E Exchange |
|---|---|---|---|---|---|
| DM-1 Alignment with current realised runtime | SF (the certified posture) | F (realised, secondary) | U (nothing realised) | F (CLI+SDK legs realised; service leg future) | F (realised plane, narrow scope) |
| DM-2 RegistryHub architecture alignment | SF | SF | F (read plane suits services — post-WS-S) | SF | F (export/audit only) |
| DM-3 Pathfinder architecture alignment | SF | SF | U (governance-coupled; CF-PFR-2 conditions) | F | N (discovery offline is atypical) |
| DM-4 Synthesis architecture alignment | SF | SF | F (post-WS-S S-5) | SF | N |
| DM-5 Synaptic architecture alignment | SF | SF | F (post-WS-S explain/trace) | SF | N |
| DM-6 Tension Primitive compatibility | SF (derivation-surface disclosure) | SF | SU (implies ownership; S-6 rejected) | SF via derivation surfaces | N |
| DM-7 Replayability | SF (byte-identical batteries) | SF | U pre-WS-S (transport layer uncertified) | F (phased) | SF (manifest-verified) |
| DM-8 Determinism preservation | SF | SF | U pre-WS-S (serialization boundaries must re-certify) | F (phased) | SF |
| DM-9 Operator usability | SF | N (operators don't embed) | N | SF | N |
| DM-10 SDK usability | N | SF | F (service SDKs possible) | SF | N |
| DM-11 Service usability | SU (none) | N | SF | F | N |
| DM-12 Trust dependency | SF (none required) | SF (none required) | SU (TR-3 network; AG-4) | F (trust only on the service leg) | F (TR-2 local flows) |
| DM-13 WS-S dependency | SF (none) | SF (none) | SU (blocked) | F (service leg gated) | F |
| DM-14 Complexity | F | F | SU (greenfield: transport, contracts, principals, re-certification) | U (three surface classes) | F (realised) |
| DM-15 Maintainability | SF | SF | U (surface + contract versioning burden) | F | SF |
| DM-16 Deployment flexibility | N (single-host) | F (embed anywhere Go embeds) | F (network reach) | SF (all postures) | SF (air-gapped) |
| DM-17 Future Chorais integration | U (script-parsing is fragile long-term) | SF (embed the runtime) | F (service consumption) | SF (embedding first, services later) | F (batch movement) |
| DM-18 Programme risk | F | F | SU (violates completion-bias; AG-4; re-certification burden) | F (phasing contains risk) | F |

**Totals (SF=2 F=1 N=0 U=-1 SU=-2):** RM-A +27 · RM-B +28 · RM-C −16 · RM-D +29 · RM-E +20. RM-D leads; RM-B and RM-A are its realised legs; RM-C is decisively rejected for now; RM-E is a strong niche posture.

## 3. Service candidate assessment matrix (Addendum)

| Capability | CLI | SDK | Local Service | Network Service |
|---|---|---|---|---|
| RegistryHub | **Suitable** (realised) | **Suitable** (realised) | **Conditional** (post-WS-S; SP-2 read plane suits it; write plane TR-3) | **Conditional** (post-WS-S; S-1/S-2 first) |
| Pathfinder | **Suitable** (realised) | **Suitable** (realised) | **Unsuitable** (T17: governance-coupled; CF-PFR-2 conditions) | **Unsuitable** (T17; TR-3) |
| Synthesis | **Suitable** (realised) | **Suitable** (realised) | **Conditional** (post-WS-S; S-5) | **Conditional** (post-WS-S; TR-3) |
| Synaptic | **Suitable** (realised) | **Suitable** (realised) | **Conditional** (post-WS-S; explain/trace; write side TR-3) | **Conditional** (post-WS-S) |
| Tension | **Suitable** (advisory disclosure only, realised) | **Suitable** (derivation via SDK) | **Unsuitable** (doctrine: no tension service) | **Unsuitable** (doctrine: S-6 rejected) |

## 4. Trust readiness matrix (TR-1/2/3 summary)

| Surface | Local | Network |
|---|---|---|
| Resolve / Query / Enumerate | TR-1 | TR-3 |
| Discover | TR-2 | TR-3 |
| Explain / Trace | TR-1 | TR-2 |
| Formulate | TR-2 | TR-3 |
| Assess Tension | TR-1 (disclosure) | **Rejected** (doctrine) |
| Persist / write | TR-3 | TR-3 |
| Exchange | TR-2 | TR-3 |

(Full basis: OSSD-D5.)

## 5. P3/P5 classification (authoritative matrix: OSSD-D4)

All six commission-named surfaces are **P3 realised**; all P5 counterparts are **Future Work post-WS-S**; Tension Assess is permanently P5-excluded.

## 6. Required determinations

```text
OSSD-D11-A  Recommended runtime model: RM-D Hybrid, phased — CLI + embedded SDK
            now (P3 completion); service legs post-WS-S (Registry read family
            first, S-1). This is the highest-scoring model (+29) and the only
            one whose top score is not bought by deferring a realised need.

OSSD-D11-B  Rejected runtime models: RM-C as primary/primary-now posture
            (SU across trust, complexity, risk, tension-compatibility — the
            only model with negative totals). RM-E rejected as primary
            interaction model (too narrow) and retained as deployment posture.
            RM-A and RM-B are not rejected — they are absorbed into RM-D as
            its realised legs; neither is sufficient alone (RM-A fails DM-17,
            RM-B fails DM-9).

OSSD-D11-C  Belong in P3 (now): every CLI/SDK operator, diagnostic, inspection,
            read-plane, replay-visibility and advisory-disclosure surface
            (OSSD-D4 §3 inventory) plus P3 gap closure (tension surfacing
            consolidation, explain/trace parity).

OSSD-D11-D  Belong in P5 (future, post-WS-S): Resolve, Query/Enumerate,
            Explain, Trace, Formulate, governed Persist, Exchange-over-network
            (OSSD-D6 catalogue, Justified/Premature split).

OSSD-D11-E  Should never become services: Tension (any standalone posture —
            derivation-without-ownership is terminal, ADR-0160); the internal
            store/repository layer (preservation substrate, never an exposed
            contract); administrative Reconcile/Audit (P3 territory absent a
            multi-operator posture).

OSSD-D11-F  Blocked by WS-S: every networked surface (TR-3 set — Resolve,
            Discover, Formulate, Persist, Exchange-over-network), NR-2
            multi-process posture, and Governance Stewardship coupling
            (RESCOPING routing). Exactly the AG-4 gate.
```

## 7. Traceability

```text
Finding:      RM-D scores highest (+29) and RM-C lowest (−16) under consistent scoring.
Evidence:     §2 matrix; DM-12/13/14/18 carry RM-C's negative weight.
Determination: The matrix outcome matches the qualitative assessments of D1..D9 —
              no tension between methods.
Implication:  AC-OSSD-11 satisfied: all models evaluated, boundaries classified,
              trust assessed, posture selected, rejections justified.
```
