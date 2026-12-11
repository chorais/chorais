# D04-D4 — Replay Model Assessment

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-04 · Deliverable of §15 (D04-D4)
> Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: T17-W1 WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-04-DISPOSITION-01)
> Design-only. Answers act §12: Re-Derived vs Witnessed Request Replay, the transition implications, and **what becomes the replay object** once content enters formation.

## 1. The replay problem content creates (Fact + Inference)

Today, replay is **re-derived**: `Replay` re-executes every formation stage deterministically and pins digests against the formation's captured inputs; zero divergence is the only passing posture (TD-SYN-7; `internal/synthesis/replay.go:57-147`; RAT-RS14-F5 typed drift refusal). This works because the request is a pure function of declared inputs — identifiers, code-pinned vocabularies, declared text — and the only provider is deterministic (`generation-echo v1`).

Dereferenced content changes the substrate in exactly two ways:

1. **The request grows a content component** — the DereferencedEvidenceBlocks (D04-D1 §4). This component is still a pure function of (declared inputs × estate revision read), so *request identity remains deterministic*. Content digests join the identity function.
2. **The response may cease to be deterministic** — a live reasoning provider is not a pure function. Byte-identical re-derivation of the *result* is no longer guaranteeable across providers, models, or time (doctrine already concedes this: "Regenerated engrams are not guaranteed identical — Understanding Drift" — operational-model Tier 2; provider metadata informative, not authoritative — IA-05 §16.3).

The gap statement anticipated this: "replay can no longer re-derive a live-LLM result byte-identically. The request and its content pins become the replay object; the response becomes attributable evidence" (WSG-SYN-GAP1 §4).

## 2. Determination of record — the Two-Tier Replay Model

**Tier R1 — Deterministic-Surface Re-Derived Replay (retained, unchanged).** For deterministic providers (echo, and any provider declared deterministic), replay remains QFG-2 per-stage re-derivation with byte-identity; TD-SYN-7 continues to apply verbatim. The only change: the identity function extends from *declared inputs* to *declared inputs + dereferenced content digests* — so re-derivation also re-dereferences and re-pins content, and content drift trips the typed refusal (RAT-RS14-F5 posture extended to corpus content, D04-D1 §8).

**Tier R2 — Witnessed-Request Replay (new, for non-deterministic providers).** For a provider that is not deterministic:

- The **replay object is the witnessed request**: the complete `ProviderRequest` including the DereferencedEvidenceBlocks, each item stamped with RevisionPin + ContentDigest, plus the Dereference Manifest digest (the ordered set of projected content digests).
- The **provider response is witnessed evidence, not a re-derived artefact**: it is recorded, attributed (provider, model, version — IA-05 §16.1 fields), digest-pinned, and carried into the Engram Candidate's provenance as *what this formation actually received back*.
- Replay of a Tier-R2 formation re-derives everything up to and including the request (deterministic — same estate revision pins required), then **compares the witnessed request against the re-derived request**: identity of request = replay success. The stored response is re-presented as evidence; it is never re-synthesised.

**What becomes the replay object**: the request-with-content-pins (both tiers) and, for R2, the witnessed response alongside it. Formation determinism is guaranteed at the request boundary, not the response boundary — the same instrument pattern CF-PFR-2 ratified for the influence differential: the instrument (here, request identity) is realised, replayable and repeatable even where the measured outcome is provider-dependent.

## 3. Transition implications (act §12)

| Implication | Determination |
|---|---|
| TD-SYN-7 (zero replay divergences) | **Splits**: TD-7a — zero *request-identity* divergence (applies to both tiers, absolute); TD-7b — zero *result* divergence (R1 only). R2 formations are never failed for response divergence; divergence of responses is expected behaviour of non-deterministic providers and is *witnessed*, not hidden |
| Replay of record per surface | Echo/structural reference surface: R1 (byte-identity preserved — FX-A unchanged). Content-resolving provider with deterministic declaration: R1 with extended identity. Live provider: R2 |
| Estate interaction | Re-derivation re-dereferences the estate and requires revision/content pin match — a mutated estate *fails replay with a typed refusal* rather than silently re-deriving over changed knowledge. This is fail-closed drift detection (D04-D1 §8), closing the W3 class for replay too |
| Doctrine compatibility | understanding-model §13 already lists Knowledge State and Provider/Model Version as replay inputs; PSU-008 separates Replay (event reconstruction) from Reconstitution (artefact evolution) — R2 witnesses events; reconstitution doctrine is untouched. No doctrine contradiction; the model operationalises the existing replay-input list |
| Provenance | Provider provenance gains the Dereference Manifest and (R2) the response digest — lineage records what was read and what was returned |
| Candidate model | No new EngramCandidate fields beyond provenance extension — SYN-EC4's "existing model sufficient" determination stands; the witness is provenance carriage, not schema growth |
| `lrv` / SDK / runtime packages | Untouched. The structural chain does not fork (WS-D-UR-01 C5); the echo surface remains the R1 reference forever |
| Governance | Unchanged: the candidate — witnessed or re-derived — enters governance handoff identically; a witnessed response is evidence *for* admissibility evaluation, never an admissibility decision |

## 4. Fail-closed replay semantics (completing the model)

| Condition | Behaviour |
|---|---|
| Re-derived request ≠ witnessed request (any field, incl. content digests) | Typed refusal — replay drift (RAT-RS14-F5 class) |
| Estate content no longer matches RevisionPin/ContentDigest | Typed refusal — stale/drifted content; never re-derive over changed knowledge silently |
| Witnessed response missing its attribution/digest | Typed refusal — unwitnessed evidence cannot enter candidates |
| Provider deterministic but response diverges | Typed refusal — a declared-deterministic provider that diverges is a defect, caught by R1 |

## 5. What this does NOT change

The Engram Candidate remains a replayable, reconstructable, auditable, governance-reviewable object (SYN-EC4, Disposition-01 §7). Replay-before-report (SYN-X7) remains the output posture — for R2, the witnessed request/response pair is what the replay report attests. Fixture expectations are reinterpreted in D04-D5 under this model; fixtures themselves are preserved (Disposition-01 §11) and no replacement is permitted.
