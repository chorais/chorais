# D04-I4 — Replay Validation Report

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-04 (+ ADDENDUM-01 D4-I4, ADDENDUM-02 §11) · Deliverable of §12 (D04-I4)
> Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: T17-W1 WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-04-DISPOSITION-01)
> Evidence discipline: **Fact** (verified by execution, cited with digests), **Inference** (reasoned from facts), **Assumption** (unverified).

## 1. Two-Tier replay realised as ratified

Tier **R1** (deterministic, re-derived, byte-identical) and Tier **R2** (witnessed request, witnessed response, request-identity replay) per DESIGN-04-DISPOSITION-01 §7; TD-SYN-7 split ratified as **TD-SYN-7A** (request identity) / **TD-SYN-7B** (response identity). No provider is required to be deterministic to participate in R2. Rollback gate *Replay Identity Broken* never triggered.

## 2. R1 evidence (FACT)

- FX-A two-run equivalence: byte-identical results (`90`), identical materialised renders (`91`), synthesis replay matching all 7 stages including `RS-9/RS-10 provider execution (R1 re-derivation): match` (`97`) — the request-with-content-pins re-derives the identical provider execution under the echo provider.
- Additive-nil discipline preserved: `Evidence == nil` yields byte-identical legacy output; a non-nil zero-block Evidence still appends the RD-1 trace (not equivalent to nil) — legacy replay invariants hold in-suite.
- SUN echo leg: 396/396 replay entries Reproduced, 0 Diverged across 36 journals (D04-I7 §4).

## 3. TD-SYN-7A — request identity across the provider boundary (FACT)

Cross-provider request identity: echo vs live request digests **identical for all six checks** (LLM-A, B-blue, B-red, C, D, E — full digests in D04-I1 §3). The materialised request is provider-independent, so R2's replay object (request identity) is stable across providers. Additionally LLM-A's request identity is equal across two independent live runs (`71-llm-a-posture.txt`).

## 4. TD-SYN-7B — response posture (FACT / disclosed posture)

Live result digests are **recorded, never asserted equal** (`71`): a live model's response identity is witnessed (captured request/response verbatim, write-once capture dirs; SUN live leg 100 completions all `done_reason: stop`), not reproduced. Within-run reproduction on live journals is capture-and-pin over recorded evidence (F-LLM-2 posture; SUN live leg 396/396 within-run Reproduced). This is the ratified R2 posture — divergence of response across live invocations is honest, disclosed, and never forced into identity.

## 5. SUN dual-leg replay posture (FACT — per Authority direction)

Per the governing direction, SUN under both legs must show the same overall outcome structure with replay mechanics intact — **not** byte-reproduction of the historical SUN digests. Both legs: 396/396 Reproduced, 0 Diverged, governance boundary 36/36, outcome chain valid-event → proposals → candidates → signals → handoff preserved (D04-I7 §6, classification **EQUIVALENT (structural) — PASS**). The echo leg's incidental reproduction of the accepted per-journal estate counts (11 replay entries · 9 proposals · 9 candidates · 0 raised citations) is recorded as observed confirmation; structural equivalence is the gate.

## 6. SDK replay compatibility (FACT)

The byte-identical SDK facade (`sdk/understand.go`) gained the dereference step with render-gate-then-digest ordering and now discloses `RequestIdentityDigest` + `DereferenceCarriage` — CLI↔SDK digest parity re-established and AT-tested after the fix (D04-I1 §5.2). `go test ./...` green; `go build ./... && go vet ./...` clean.

## 7. Posture

**EXECUTED — COMPLETE.** AC-D04-I5 (replay preserves request identity), AC-D04-I8/I9 (request identity preserved; response evidence attributable) satisfied; TD-D04-I thresholds supported; no replay divergence introduced anywhere in the exercised surface.
