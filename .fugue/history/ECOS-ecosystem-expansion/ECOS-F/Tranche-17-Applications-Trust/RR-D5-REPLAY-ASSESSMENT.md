# RR-D5 — Replay Assessment

> Commission: AUTHORITY-ECOS-F-17-WS-G-REGISTRY-RESOLVE-IMPLEMENTATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-REGISTRY-RESOLVE-IMPLEMENTATION-01-DISPOSITION-01)

## 1. Requirement of record (RR-7)

Equivalent registry state and equivalent identifier input shall produce equivalent resolution results. No acceptable variance across: identity, revision, lineage and outcome.

## 2. Determinism sources

`Resolve` is a pure function of register state:

- candidate population reads `EnumerateAllState()` — the canonical listing in sorted order; match order is inherited, not computed
- posture reads `CurrentOf`, the canonical listing's retirement disclosure, and `SpineOf` — all deterministic chain-graph walks (single-successor invariant, RR-D3 §6)
- `RegisterRevision` is a register constant disclosed on every verdict
- the operation holds no mutable state and consults no wall clock, no randomness, no environment (declared in the package header of record and honoured by construction)

Invalid paths are typed refusals on the verbatim identifier — no normalisation step that could introduce environment-dependent behaviour.

## 3. Replay evidence — RRV-5 (rrv5-01-replay-identity)

Method: both estates (`/tmp/rr-estate`, `/tmp/rr-estate-superseded`) were copied to `-replay` copies; the full battery was re-executed into `/tmp/rr-ev-replay` against the copies; every leg capture was compared byte-for-byte after normalising the estate-root path labels (`-replay` suffix) on both sides — the only pre-normalisation differences were the manifest label lines themselves.

```text
REPLAY IDENTITY: byte-identical across every leg capture; no acceptable variance
identity-exit=0
```

## 4. In-process determinism evidence

- `internal/registry/resolve_test.go` `TestResolveDeterministicAcrossExecutions`: identical results across repeated executions, including AMBIGUOUS candidate ordering and lineage.
- `sdk/registry_test.go` `TestSDKRegistryResolveCLIParity`: SDK and CLI produce equivalent resolution results for the same input.

## 5. Read-plane purity — RRV-6 (rrv6-01..03)

`shasum -a 256` digest manifests over both chain estates were captured before (rrv6-01) and after (rrv6-02) the resolve legs; the diff is empty (rrv6-03, exit 0). Zero registry mutations occurred during resolution — SP-2 stateless read plane and RR-5 read-plane purity are proven, not asserted.

## 6. Variance posture

| Dimension | Acceptable variance |
|---|---|
| Verdict | none |
| RegisterRevision | none |
| Ref / Current / State | none |
| Superseded / RetiredBy / TombstoneFor | none |
| Lineage order and content | none |
| Candidates set and order | none |
| DerivedFrom | none |
| Document bytes | none |
| CLI exit codes and golden output | none |

## 7. Boundary of this assessment

Replay here covers resolution determinism over fixed register state. Estate construction itself is outside scope: admissions run through the governed write plane with its own replay discipline, and estates were built once per battery run from identical crafted sources (RR-D6 §2), which is what makes the replay comparison well-formed.

## 8. Traceability

```text
Finding:      Full battery replay is byte-identical after estate-label normalisation.
Evidence:     rrv5-01; /tmp/rr-ev vs /tmp/rr-ev-replay cmp sweep.
Determination: RR-7 discharged with no acceptable variance on every dimension.
Implication:  Resolution outputs are recreatable from equivalent register state — no persistence of resolution outcomes is needed or permitted.

Finding:      Zero registry mutation across all resolve legs.
Evidence:     rrv6-01/02/03 identical digest manifests, diff exit 0.
Determination: SP-2 read plane purity proven behaviourally.
Implication:  Resolve cannot disturb replay of any other capability.
```
