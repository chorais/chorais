# OSSD-RA-D2 — Cross-Runtime Integration Analysis (Chorais ↔ Lattice)

> Commission: AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01 — Reanalysis · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01-DISPOSITION-01)

## 1. Question of record

Does Chorais↔Lattice cross-runtime integration (Go Knowledge Runtime ↔ Python Content Runtime) justify a different outcome than the OSSD-01 analysis produced under Go-consumer assumptions — and what channels exist, or should exist, between the two runtimes?

## 2. The dual-runtime structure is ratified doctrine, not speculation

AUTHORITY-ECOS-PROGRAMME-RATIFICATION-01 (ratified 2026-12-11, in force) fixes the programme structure of record:

```text
ECOS-F   Knowledge Runtime        Lattice (Go)
ECOS-G   Content Providers        Chorais (Python)
ECOS-H   Data & Flow              Chorais (Python)
ECOS-I   Cross-System Trust       Chorais + completed ECOS-F trust outputs
ECOS-J   Plugin Formalisation     Chorais + Canonical Documentation
```

Doctrine of record: *"ECOS-F completes the trust model. ECOS-I consumes and extends the trust model."*

Consequence: the Go↔Python boundary is a **ratified, scheduled architectural fact** with three successor tranches (ECOS-G/H/I) depending on it. The OSSD-01 evaluation lens (in-process Go consumers) is therefore structurally incomplete for exactly the consumer class the programme has ratified as primary.

## 3. Verified current coupling state

```text
Lattice → Chorais:   zero. No Go code references Chorais.
Chorais → Lattice:   zero code coupling. Repository-wide search of the Chorais
                     Python estate finds no Lattice consumption (only incidental
                     token matches in governance scripts and test names).
FFI surface:         zero. No `import "C"`, no `//export`, anywhere in Lattice.
Network surface:     zero. No listeners (verified in OSSD-01, unchanged).
```

The two runtimes are fully decoupled today. Every integration statement in this document is therefore about *channels that exist unexercised* and *channels that are designed* — none about live coupling.

## 4. Cross-runtime channel matrix

| # | Channel | Status | Mechanism | Trust posture | Determinism/replay |
|---|---|---|---|---|---|
| C-1 | **Exchange plane (file-mediated)** | **REALISED** | `registry export` / `registry import`; SDK `ExchangeExport` / `ExchangeImport`; YAML manifests + records (`internal/exchange`); manifest-verified | TR-2 local flows (D5); no network | SF — manifest-verified, byte-faithful; replay doctrine already certified |
| C-2 | CLI subprocess | REALISED (unexercised by Chorais) | Chorais executes `lattice` commands, parses output | TR-1 local | Output parsing is contract-by-convention — fragile long-term (RM-A DM-17 was scored U for exactly this reason) |
| C-3 | FFI / cgo binding | **REJECTED** | Would require new cgo export surface | n/a | Would couple runtime lifecycles, add platform-specific builds, and dissolve the ratified independent-runtime structure |
| C-4 | Layer-2 service contract | FUTURE — realisation post-WS-S (AG-4) | Contract + transport + trust hooks behind a boundary | TR-3 networked | Requires wire-stable serialisation + cross-language replay identity (see §6) |

## 5. Determinations

```text
OSSD-RA-D2-A  C-1 (exchange plane) is the sanctioned cross-runtime channel of
              record today. It is realised, Python-consumable (YAML),
              manifest-verified, deterministic, replayable, offline-capable and
              air-gappable. RM-E is thereby elevated: it is not merely a
              "deployment posture" (OSSD-D11) — it is the current canonical
              Chorais↔Lattice channel.

OSSD-RA-D2-B  C-2 (CLI subprocess) is viable and realised but is a convention,
              not a contract. It is acceptable for development and diagnostics;
              it is not accepted as the long-term integration mechanism.

OSSD-RA-D2-C  C-3 (FFI/cgo) is rejected permanently for cross-runtime
              integration. It contradicts the ratified independent-runtime
              structure (ECOS-F completes; ECOS-G/H/I consume) and would import
              Go build complexity into the Python estate.

OSSD-RA-D2-D  C-4 (Layer-2 service contracts) is the future cross-runtime
              channel, and its realisation remains AG-4-gated. What changes
              under reanalysis is the design priority: because the first real
              C-4 consumer is cross-language, the contracts must be specified
              at the wire boundary, not at Go-API ergonomics (see §6).
```

## 6. The wire-boundary requirement (new, first-order)

OSSD-01 assessed contracts against Go in-process semantics. A cross-language boundary adds a requirement class that OSSD-01 did not carry:

```text
WBR-1  Wire-stable serialisation: contract payloads must have a canonical,
       versioned serial form (the exchange plane's YAML-manifest discipline is
       the in-programme precedent).
WBR-2  Cross-language replay identity: Equivalent Inputs → Equivalent Outputs
       must hold at the wire boundary — a Python consumer replaying a captured
       exchange must be able to verify equivalence against the manifest, exactly
       as Go consumers do today.
WBR-3  Failure transparency: FOUND / NOT_FOUND / AMBIGUOUS / INVALID outcomes
       (RR-1 doctrine) must survive serialisation as explicit states, never as
       error-shaped silence.
```

Note the doctrinal fit: these requirements **strengthen** rather than strain existing doctrine. SP-4 (revision-disclosed dissemination), SP-5 (fail closed) and the replay model (R1/R2) already demand exactly this discipline in-process; WBR-1..3 extend the same discipline across the language boundary.

## 7. Answer to the Authority's framing question

```text
Q (framing):  "Go Runtime ↔ Python Runtime differs materially from
               Go Runtime ↔ Go Consumer."
Answer:       Confirmed and materialised. The difference does not change which
              surfaces are P3 or P5, and does not change the AG-4 gate. It
              changes three things:
              1) the current sanctioned channel is the exchange plane (C-1),
                 not SDK embedding — correcting OSSD-D3-B;
              2) future P5 contracts (S-1/S-2 first) must be designed to the
                 wire boundary (WBR-1..3);
              3) cross-runtime integration becomes a named primary concern of
                 the recommended posture — realised as RM-F (OSSD-RA-D3).
```

## 8. Traceability

```text
Finding:      Chorais cannot embed the Go SDK; the exchange plane is the only
              realised, contract-grade cross-runtime channel; FFI is absent and
              rejected; future contracts need wire-boundary requirements.
Evidence:     Zero cgo repo-wide; zero Chorais→Lattice coupling; internal/
              exchange YAML manifest discipline; RATIFICATION-01 tranche map;
              OSSD-D5 TR-2 exchange classification.
Determination: Cross-runtime integration justifies a different *design* outcome
              (wire-boundary contracts, RM-F layering) but not a different
              *boundary* outcome (P3/P5 membership and AG-4 unchanged).
Implication:  CRI-6 answered YES with limits; Chorais is a primary first-party
              consumer whose integration path is exchange plane now, designed
              contracts later, networked services post-WS-S.
```
