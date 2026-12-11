# SYN-I5 — Replay Compatibility Analysis

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-03 · Deliverable of §15 (SYN-I5) · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-03-DISPOSITION-01)
> Evidence discipline: **Fact** / **Inference** / **Assumption** as in SYN-I1.

## 1. Purpose

Establishes that the Synthesis Service realisation preserves the accepted replay doctrine (SYN-X7, AC-SYN-9, TD-SYN-7): replay means *validate the captured formation*, never regenerate understanding; the service surface is byte-compatible with the replay semantics of record.

## 2. Replay mechanism of record (Fact)

`internal/synthesis.Replay` performs **QFG-2 per-stage re-derivation** over a formed `Formation`: RS-9/RS-10 provider execution, RS-10 result, RS-11 proposal estate, RS-13 candidate estate, RS-14 Engram Candidate, RS-15 governance handoff — each re-derived from the formation's captured inputs and pinned against the formation digests. The only passing posture is **zero divergence**; any digest drift surfaces the runtime `ReplayEngramCandidate` typed refusal verbatim, classified **RAT-RS14-F5** (replay drift) — demonstrated by `TestReplayDetectsTamperedPin`.

**Replay before report:** the CLI runs `synthesis.Replay` before emitting anything; every emitted formation therefore carries its own zero-divergence replay report (`replay: complete — zero divergence (TD-SYN-7)` observed on every realisation record in `/tmp/syn-evidence/`).

## 3. Compatibility determinations (Fact)

| Doctrine | Compatibility evidence |
|---|---|
| Replay = validate captured formation (RB-PC-1 §7) | `Replay` re-derives and pins; it never consults an estate, never regenerates from sources, and performs no writes |
| No wall clock / byte-identical replay (UR-F3) | no timestamp or salt anywhere in the chain; `40-replay-identity.txt` shows byte-identical output across independent executions on a pristine estate copy |
| Deterministic echo posture (WS-D-UR-01 C5) | the surface consumes declared references verbatim; estate content behind identifiers does not enter formation — the posture the replay doctrine is defined against |
| Runtime replay semantics (RAT-RS14) | tampered-pin path routes through the runtime replay surface and carries the typed classification verbatim; no local re-classification, no silent mismatch |
| `understand` command of record | RG-1 parity test: `runUnderstandingCore` and `synthesis.Formulate` derive identical digests at every stage over identical inputs — the replay surface is shared, not forked |
| `lrv` (Permanent Reference Instrument) | untouched; the clean-room remains authoritative; no lrv surface or semantics referenced or modified |
| SDK gates SDK-C1..C6 | no SDK surface touched; no protected mechanism crossed the SDK boundary; the CLI remains the realisation surface (SP-6 maturity posture) |

## 4. Replay evidence battery (Fact — `/tmp/syn-evidence/`)

| Record | Scenario | Result |
|---|---|---|
| 01 / 02 / 03 / 10 | first executions | each carries `replay RS-9/RS-10 … RS-15: match` for every stage + `replay: complete — zero divergence (TD-SYN-7)`; exit 0 |
| 20 replay-pristine | re-execution over a pristine copy of the Blue estate, identical inputs | exit 0; output **byte-identical** to 01 (`40-replay-identity.txt`: byte-identical — Fixture A equivalence at the service surface) |
| 21 replay-conditioned-pristine | re-execution of the conditioned run over the pristine copy | exit 0; all six stage pins match; zero divergence |
| (package) TestReplayComplete | full replay of a formed formation | zero divergence |
| (package) TestReplayDetectsTamperedPin | pinned digest tampered | typed RAT-RS14-F5 replay-drift refusal — fail closed |

## 5. Estate interaction (Fact)

The Synthesis Service surface reads the declared estate and writes nothing (zero-estate-write statement on every output; baseline-relative assertion in tests). Replay therefore never touches an accepted estate, and the battery's pristine-copy discipline (`/tmp/syn-estate-pristine`) demonstrates replay independence from post-execution estate state.

## 6. Divergence register (Fact)

Zero replay divergences were observed anywhere in the battery or the test suite. The only divergence-producing path is deliberate tampering, which is typed (RAT-RS14-F5) and exits non-zero. TD-SYN-7: SATISFIED.

## 7. Determination

Replay compatibility is fully preserved: the Synthesis Service realisation is a consumer of the accepted replay semantics, not a variation of them. Every emitted formation is self-replaying, byte-reproducible, and fail-closed under tampering.
