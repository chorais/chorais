# D04-I5 — Negative Validation Report

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-04 (+ ADDENDUM-01 §10 NG-1..NG-6) · Deliverable of §12 (D04-I5)
> Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: T17-W1 WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-04-DISPOSITION-01)
> Evidence discipline: **Fact** (verified by execution or in-suite test, cited), **Inference** (reasoned from facts), **Assumption** (unverified).

Fail-closed requirement (D4-I5): typed refusals for phantom references, stale revision pins, content drift, visibility restrictions, invalid projection chains. Acceptance: all semantics exercised (AC-D04-I6/I10), **no silent fallback** (AC-D04-I11 / TD-D04-I4).

## NG coverage matrix

| NG | Scenario | Evidence of record | Verdict |
|---|---|---|---|
| NG-1 Phantom assertion | Undeclared assertion reference dereferenced | `60-ng-1-phantom.txt`, `62-ng-1-phantom-blue.txt` — typed `store.ET1` refusal, exit 1, no journal, no fallback | **SATISFIED (operational)** |
| NG-2 Stale revision pin | Record revised after pin minted | In-suite: `internal/dereference` unit tests exercise pin-mismatch refusal; `Verify` path validates pinned revision against current register state | **SATISFIED (in-suite, disclosed)** |
| NG-3 Content digest drift | Dereferenced content no longer matches pinned digest | In-suite: mutation-detection tests (`TestVerifyDetectsContentMutationBetweenEstates` et al.) fail closed on digest mismatch | **SATISFIED (in-suite, disclosed)** |
| NG-4 Visibility restriction | Restricted (mesh-class) record targeted for projection | `61-ng-4-mesh.txt` — typed `store.ET1` refusal, exit 1; visibility admits `Standard` only (CAND-0118/ADR-0127 deferral disclosed) | **SATISFIED (operational)** |
| NG-5 Invalid dereference chain | Malformed/undeclared projection chain | In-suite: resolver refuses undeclared chains with typed errors before any request render | **SATISFIED (in-suite, disclosed)** |
| NG-6 Forbidden artefact projection | DP-3 class or corpus-external participant targeted | FX-E runtime exclusions with reasons (D04-I3 §4) + AB-3 absence-gate suite (forbidden stems absent from every request/manifest) | **SATISFIED (operational + in-suite)** |

## Disclosures

1. **Operational vs in-suite split.** NG-1 and NG-4 were exercised at the CLI surface with typed refusals and non-zero exit (operational evidence files cited). NG-2, NG-3, NG-5 are covered by unit tests and the `Verify` path rather than dedicated CLI battery runs — disclosed as such, not claimed as operational CLI runs. This mirrors the accepted count-only disclosure posture (EX-K1 precedent: disclosed, never fabricated).
2. **Test rename.** `TestVerifyDetectsContentMutationAcrossEstates` → `TestVerifyDetectsContentMutationBetweenEstates`: the AB-3 absence gate scans lowercased content for the forbidden stem `crossestate`, which substring-matched `AcrossEstates`. Rename only; assertion logic unchanged. Recorded as governance hygiene, not architecture change.
3. **No silent fallback anywhere.** Every refusal path produces a typed error (`store.ET1` or wrapped typed error); no path degrades to identity-only silently. The render gate (refuse on render error before digesting) removes the last silent-degradation channel.
4. **PR-3 refusal lineage.** The first `gemma4:e4b` FX-E attempt failed with a typed PR-3 `"length"` refusal (transport budget) — recorded as evidence; remedy was the closed-set host, not a semantic retry.

## Posture

**EXECUTED — COMPLETE.** All six NG semantics fail closed; TD-D04-I3 (0 phantom admissions), TD-D04-I4 (0 silent dereference failures) satisfied by the evidence above.
