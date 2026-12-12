# OSSD-RA-D3 — RM-F Dual-Layer Runtime Exposure Assessment

> Commission: AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01 — Reanalysis · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01-DISPOSITION-01)

## 1. RM-F as commissioned (addendum)

```text
RM-F  Dual-Layer Runtime Exposure

  Layer 1 — Local Runtime Surfaces
    Consumers:  CLI, SDK, automation, local development, embedded runtime
                consumers
    Character:  trust-light, developer-oriented, local process, no federated
                assumptions
    Examples:   lattice registry resolve · sdk.Resolve() · sdk.Formulate() ·
                sdk.Trace()

  Layer 2 — Network Service Surfaces
    Consumers:  cross-runtime consumers, Chorais, remote callers, future
                services
    Character:  trust-aware, network-addressable, identity-aware,
                authorization-aware
    Examples:   Resolve Service · Discover Service · Formulate Service ·
                Explain Service
```

Assessment question posed by the addendum: *can Layer-2 contracts exist before WS-S trust implementation, provided trust enforcement remains incomplete and is delivered during WS-S?* — analysed in OSSD-RA-D4/D5; this document assesses RM-F as a runtime model against DM-1..18.

## 2. RM-F scored on DM-1..18

Scale of record (unchanged): SF=+2 · F=+1 · N=0 · U=−1 · SU=−2. RM-F is scored against Tranche 17 conditions, with its Layer-2 leg scored at its *designed-but-not-listening* posture (see §3) — the same convention OSSD-D11 applied to RM-C/RM-D service legs (scored at future feasible posture).

| Dimension | RM-F | Basis |
|---|---|---|
| DM-1 Alignment with current realised runtime | F | Layer 1 fully realised today; Layer 2 designed-only |
| DM-2 RegistryHub architecture alignment | SF | Layer-1 realisation = SP-2 read plane + SP-3 write plane; S-1 design-ready via RR-D2 |
| DM-3 Pathfinder architecture alignment | F | Layer-1 realised; any Layer-2 discovery contract remains bound by CF-PFR-2 reopening conditions FR-1..FR-4 |
| DM-4 Synthesis architecture alignment | SF | Layer-1 realised incl. TI-5A advisory disclosure |
| DM-5 Synaptic architecture alignment | SF | Layer-1 realised (explain/trace/impact) |
| DM-6 Tension Primitive compatibility | SF | Tension remains derivation-surface + advisory disclosure in both layers; no standalone Layer-2 posture exists or is proposed |
| DM-7 Replayability | F | Layer 1 byte-identical batteries; Layer 2 requires WBR-2 cross-language replay identity before realisation |
| DM-8 Determinism preservation | F | Layer 1 certified; Layer-2 serialisation boundary must re-certify (as RM-D's phased legs) |
| DM-9 Operator usability | SF | Layer 1 is the realised operator surface |
| DM-10 SDK usability | SF | Layer 1 includes the Go SDK leg |
| DM-11 Service usability | F | Layer 2 designed; not listening; nothing consumable over network pre-WS-S |
| DM-12 Trust dependency | F | Layer 1 zero trust dependencies; Layer 2 carries the TR-3 set, gated |
| DM-13 WS-S dependency | F | Layer-2 *realisation* gated on WS-S; Layer-2 *design* is WS-S-independent (this is the RM-F delta) |
| DM-14 Complexity | U | Adds a versioned design-artefact layer (contracts, hook interfaces, fail-closed defaults) ahead of its realisation |
| DM-15 Maintainability | F | Design layer is versioned and small; avoids post-hoc retrofit churn |
| DM-16 Deployment flexibility | SF | Layer 1 embeds/serves everywhere Go embeds; C-1 exchange extends reach to any language with file access |
| DM-17 Future Chorais integration | SF | Now scored on the corrected basis: exchange plane (realised) + wire-boundary-designed Layer-2 contracts (WBR-1..3) — not on the unsound embedding assumption |
| DM-18 Programme risk | F | Retrofit risk (Risk B) materially reduced; residual risk = premature contract freeze, mitigated by versioned design status (D6) |

**Total: 8 SF + 9 F + 0 N + 1 U = 16 + 9 − 1 = +24.**

## 3. What RM-F adds to RM-D — and what it does not

RM-F scores +24, identical to the corrected RM-D total (OSSD-RA-D1 §5). This is not a coincidence to be argued away — it is the finding:

```text
RM-F is not a new runtime posture competing with RM-D.
RM-F is RM-D with its implicit structure made explicit and disciplined:

  Layer 1 = RM-D's realised legs (CLI + SDK + automation), plus the exchange
            plane as the named cross-runtime channel (RM-E absorbed).
  Layer 2 = RM-D's future service legs, now carrying a design obligation
            (P5-D) instead of a silence, and a trust-seam obligation instead
            of an assumed post-hoc retrofit.
```

Determination of record:

```text
OSSD-RA-D3-A  RM-F is ADOPTED as the structuring discipline of the recommended
              posture. The recommended runtime model of record becomes:
              "RM-D phased, structured as RM-F dual-layer."

OSSD-RA-D3-B  The RM-F delta over RM-D is normative, not numeric:
              (i)  Layer-2 contracts may be DESIGNED before WS-S (P5-D layer;
                   OSSD-RA-D4/D5) — closing the Risk-B retrofit window;
              (ii) Layer-2 realisation remains AG-4/WS-S-gated without
                   exception;
              (iii) the exchange plane is the named Layer-1 cross-runtime
                   channel (correcting the D3-B embedding assumption).

OSSD-RA-D3-C  No surface moves between P3 and P5 under RM-F. Layer structure is
              a within-P5 design/realisation distinction (P5-D vs P5-R), not a
              reclassification. Outcome D (revised P3/P5 boundary) is NOT
              adopted — see OSSD-RA-D6.
```

## 4. Comparison at corrected totals

| Model | Corrected total | Role of record |
|---|---|---|
| RM-B (SDK-centric) | +28 | Realised leg; insufficient alone (DM-9 U-class: operators do not embed; DM-17 basis corrected in D1/D2) |
| **RM-D as RM-F** | **+24** | **Recommended posture — dual-layer structured, phased** |
| RM-A (CLI-centric) | +23 | Realised leg; insufficient alone (DM-17) |
| RM-E (exchange-mediated) | +15 | Absorbed into RM-F Layer 1 as the cross-runtime channel; retained as deployment posture (air-gapped) |
| RM-C (service-oriented primary) | −10 | Rejected as primary — unchanged |

The numeric lead of RM-B over RM-D/RM-F is acknowledged and does not alter the recommendation: RM-B's advantage is bought by its Go-consumer assumption, which this reanalysis has verified unsound for the ratified consumer set, and by its DM-9 deficit (operator surfaces cannot be embedded). RM-F retains RM-D's realised legs *and* adds the cross-runtime design discipline.

## 5. Traceability

```text
Finding:      RM-F scores +24 on the published scale and method; identical to
              corrected RM-D; the delta is the P5-D design obligation and the
              named cross-runtime channel.
Evidence:     §2 matrix (consistent scale); OSSD-RA-D1 §5 corrected totals;
              OSSD-RA-D2 channel determinations.
Determination: RM-F adopted as the structuring discipline of the recommended
              posture; no P3/P5 reclassification; RM-C remains rejected.
Implication:  The Authority's RM-F requirement is satisfied as an adoption of
              structure rather than a replacement of posture — the least
              disruptive outcome that still answers the dual-runtime reality.
```
