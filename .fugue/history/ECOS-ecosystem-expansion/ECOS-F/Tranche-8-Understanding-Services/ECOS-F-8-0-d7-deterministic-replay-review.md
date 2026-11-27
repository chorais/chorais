# ECOS-F:8:0 — D-7 Deterministic Replay Review

> Work unit: **ECOS-F:8:0** · Commission: **AUTHORITY-ECOS-F-8-0-COMMISSION-01**
> · Date: 2026-11-27. Commission question **Q9** answered: replay
> obligations, replay evidence model, certification posture, and replay's
> relationship to Understanding production — with **M6-10 achievability**
> assessed (commission: "M6-10 must remain achievable").
>
> **ANALYSIS RECORD — FORMAL RECOMMENDATION ONLY.** No replay machinery is
> built; no production artefact is created.

---

## 1. Replay obligations (recommended)

**R-1 Deterministic replay of understanding production.** Re-executing an
Understanding Event with pinned inputs SHALL produce the same
Understanding Artefact (same content, same provenance chain structure,
same identity semantics) — M6-2 and M6-10; IS-6 (Deterministic Replay of
the understanding artefact pipeline, charter evaluation package D-2
SA-scope / draft charter IS-6).

**R-2 Pinned inputs.** Replay input pinning follows the historical replay
model (understanding-model.md §13 L737–757: knowledge state, perspective,
lens chain, reasoning goal, strategy, provider, provider version, model
version, context), adapted to certified carriage: every pinned input is
carried as PR-1..PR-6 provenance (PR-3 Lineage / PR-4 Evidence) or as
canonical digests, never as unpinned ambient state (D-2 #15 MINOR
ADAPTATION).

**R-3 Provider independence.** Replay is provider-independent, joining the
certified determinism lineage: "proposal/assessment artefacts deterministic
and provider-independent; deterministic replay demonstrated end-to-end"
(RESTART-BASELINE-01 §7 L120–121). Provider equivalence is preserved
(M6-9): replay outcomes do not depend on which of the three providers
persistence rides on (ECOS-CON-ADM-01 §2A).

**R-4 Replay is an Understanding concern.** The historical principle
"Replay is an Understanding concern rather than an Engram concern"
(understanding-model.md L781–783) is preserved: F:8 replays understanding
production only; Engram outcome taxonomy (Same/New/Replacement/Branched/
Updated Engram, L763–775) is out of F:8 scope and remains with Engram
Construction ownership (D-2 #16; D-6 §3).

**R-5 Round-trip integrity.** Replay evidence SHALL satisfy the estate's
round-trip byte-identity posture for persisted evidence
(RESTART-BASELINE-01 §7 L110–112).

**R-6 Fail-closed replay.** A replay that cannot pin a required input
fails closed with a typed failure; it never approximates, never silently
substitutes inputs, and never writes a trust outcome. Unanswerable
provenance elements fail closed (FF-9, ADR-0157 D-5) — replay cannot
reconstruct what provenance does not carry.

## 2. Replay evidence model (recommended)

| Evidence element | Pattern source | Certified-grade requirement |
|---|---|---|
| Canonical production digest | `chord/test_runner/evidence.py` L45 `runtime_canonical_digest` | Digest over the deterministic production of the artefact; byte-stable |
| Persisted run evidence | same file, L78 `persist_run_evidence`; persisted evidence with embedded digest (L97–108) | Evidence record per replay run, persisted via certified paths, round-trip byte-identity |
| Trace corpus | 159-trace demo corpus pattern (AD-SC-7) | Corpus of pinned-input replay demonstrations sufficient to certify M6-10 |
| CR-9 delta record | ECOS-CON-ADM-01 §4/§5 discipline | Any consumption-pattern divergence classified, not silently absorbed |
| M6-2/M6-10 cross-evidence | DI-A certification model | Same demonstrations serve both milestones; evidence assembled in :8:5/:8:8 scope |

**Standing caveat (AP-6):** the demo digest/persist machinery is
demonstration-grade — "shall not be interpreted as completion of the
owning programme" (RESTART-BASELINE-01 L50). Its *patterns* are consumed
(D-4 #2); no demo machinery is claimed as certified ECOS-F:8 capability.

## 3. Certification posture

- M6-10 remains **achievable**: M6-2 (deterministic production) is
  anchored in a **certified** guarantee (RESTART-BASELINE-01 §7) and
  M6-10's demonstration consumes a **proven pattern** (demo digest/
  persist machinery, 159-trace corpus) re-realised at certified grade
  under D-CON-1 stage discipline (BC-7; RESTART-BASELINE-01 §8 item 2).
- No new certification family: replay evidence extends the CP-4 lineage
  (DI-A; CP4-C1..CP4-C8 floor re-demonstrated).
- Replay obligations are closure-critical per the charter evaluation
  (D1 RF-2 replay+engram boundaries closure-critical; CA-4 closure
  criteria; :8:5 closure-critical dependency, work-package definition §3).

## 4. Replay relationship to Understanding production

Replay is the certification lens on production, not a second production
path: a replay run is an Understanding Event execution constrained to
pinned inputs, producing evidence of determinism. Replay produces no
governance effect (M6-3), performs no admission of new artefacts beyond
the evidence record itself (admission posture D-5 §1 applies to any
persisted replay evidence), and never converts a replayed artefact into
an Engram (D-6 B-1..B-5).

## 5. Recommendation summary

1. Adopt obligations R-1..R-6 as the F:8 replay model (D-8 posture).
2. Consume demo machinery as patterns; re-realise at certified grade in
   successor work-unit scope (:8:5).
3. Treat replay evidence as part of the Understanding Capability
   Extension within the CP-4 lineage (no new family).
4. Route any replay-input ambiguities (e.g. context carriage shape)
   under D-CON-1 CR-3 at design time.

*End of D-7.*
