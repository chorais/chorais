# F14-DS-D7 — Understanding Demonstration Pack

**Commission:** AUTHORITY-ECOS-F-14-D-SCENARIOS-COMMISSION-01 · Tranche ECOS-F:14
**Status:** REVIEW-READY — INEFFECTIVE UNTIL AUTHORITY-ECOS-F-14-D-SCENARIOS-REVIEW-01

This pack consolidates everything the canonical corpus demonstrates about **understanding** — its
formation, storage, addressability, and its limits at Register Revision 14.

## 1. What understanding formation looks like today (LS-6)

The commissioned chain Signal → Assertion → Perspective → Lens → Understanding → Engram executes as
follows on the realised estate:

```text
Signal                 — no record class (IR-1 refusal); enters as operator-captured assertions
Assertion              — full lifecycle: create / show / query / update / retire / verify / export / import
Perspective            — created as record (address perspective://…); content withheld (B-7)
Lens                   — created as record (address lens://…); content withheld (B-7)
Understanding          — in-tree realisation is the echo demonstrator: UNDERSTANDING: PASS
Engram                 — created as record (address engram://…); verified ACTIVE; content withheld
```

Executable evidence (LS-6 transcript section of `ECOS-F-14-DS-scenarios.log`):
`lattice lookup -class SIGNAL` → IR-1 refusal; two signal-capturing assertions created; DM-1 request
`ls6-chorais-request` resolves; `perspective create ls6-persp-support`; `lens create
ls6-lens-support-health`; `go run ./cmd/understanding` → `UNDERSTANDING: PASS`; `engram create
ls6-engram-support-health`; `trace`/`verify` PASS; `inspect` → honest VISIBILITY-DENIED.

## 2. Understanding demonstrator evidence

The demonstrator ran over a fresh root and wrote its reproducible behavioural evidence package:

- Evidence package preserved at:
  `lattice/tests/results/ECOS/ECOS-F/Tranche-14-Lattice-1-0-Implementation-Realisation/ECOS-F-14-DS-understanding-evidence/evidence-package.yaml`
- Demonstrator posture (from `cmd/understanding`): full Understanding Artefact lifecycle on live
  artefacts — create, persist/admit, inspect, resolve, trust-consume, replay, use — through the
  certified admission pipeline only.

## 3. Recorded gaps (Commission §9 — truth-optimised)

| Gap | Programme intent | Current reality | Where recorded |
|---|---|---|---|
| G-2 Understanding→engram production | Understanding machinery composes engrams | Engram creation is operator craft; the understanding-event reference is the placeholder `fa-understanding-event-000` (`internal/operator/craft.go`); no re-evaluation loop (`re_evaluation_executed: false`, `internal/evolution/doc.go`) | D1 §4; F:14:4 d2 matrix |
| G-4 Signal record class | Signals are first-class objects | No SIGNAL class at Register Revision 14; IR-1 typed refusal | D1 §4; F:14:4 d1 matrix |
| G-7 Content plane of understanding objects | Operator-inspectable perspectives/lenses/engrams | Stored, addressed, verified — content withheld on all CLI surfaces (B-7 fail-closed plane) | D1 §4 |
| Re-evaluation / maturity machinery | FF-family maturity on stimuli | FF-* classes declared, machinery dormant | F:14:4 d2 matrix (carried forward) |

## 4. What IS demonstrated (do not undersell)

- The full chain exists as **addressable, registry-governed records**: every object in the LS-6 chain is
  created, admitted through governed registries, assigned a canonical address, resolvable end-to-end and
  machine-verifiable.
- Understanding evolution is demonstrated at the assertion plane with full lineage (LS-5: V1→V2→V3 with
  retained predecessors and rising confidence).
- The understanding demonstrator passes reproducibly over the certified substrate (admission-only
  persistence; replay never mints).
- Every honest refusal is typed, content-free, and explained through `lattice explain`'s legend.

**Aha-moment status (SP-8):** "Understanding becomes a first-class object" is **partially** true —
first-class as records, not yet as machine-produced understanding.
