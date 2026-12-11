# D04-I2 — Fixture Comparison Report

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-04 (+ ADDENDUM-01 §4–§8, ADDENDUM-02 §6) · Deliverable of §12 (D04-I2)
> Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: T17-W1 WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-04-DISPOSITION-01)
> Evidence discipline: **Fact** (verified by execution, cited with digests), **Inference** (reasoned from facts), **Assumption** (unverified).

## 1. Fixture corpus of record

FX-A, FX-B, FX-C, FX-D are the preserved DESIGN-04 fixtures (no substitution permitted — Disposition-01 §8, Implementation-04 §6–§7). FX-E (full knowledge-graph rehydration) was constructed for this commission and serves as **FX-F Full Artefact Expansion** (ADDENDUM-02 §7) — the alias is disclosed: one corpus, two act references. Estates are read-only; every run copies to fresh `/tmp/d04-*` directories.

## 2. FX-A — Equivalent Replay (must remain equivalent) — **PASS (FACT)**

Two identical echo runs: **byte-identical** results (`90-fx-a-equivalence.txt`); identical materialised renders (`91`); synthesis replay matches all 7 stages including `RS-9/RS-10 provider execution (R1 re-derivation): match` (`97`). The dereference layer is deterministic under identical declared inputs: content projection did not disturb Tier R1 replay identity.

## 3. FX-B — Blue → Red Mutation (principal acceptance gate) — **PASS, NOW DIVERGENT (FACT)**

| State | Evidence | Result digest | Request digest | Manifest digest |
|---|---|---|---|---|
| **Before (canonical)** | `lattice/tests/results/ECOS/ECOS-F/Tranche-17-Applications-Trust/WSG-D04-Evidence-Dereference/syn-before-state/41-fixture-b-echo-posture.txt` — `a8611f906f04d07b3ec975039e5e71a7be4fcd06652ee84838b5377e220ff0d6`; understanding event `fa-understanding-event-syn-fe38f66eee7792aaa26540beba4c66ea` **identical for Blue and Red** | identical | none (identity-only formation) | none |
| **After (this commission)** | `lattice/tests/results/ECOS/ECOS-F/Tranche-17-Applications-Trust/WSG-D04-Evidence-Dereference/echo-battery/92-fx-b-divergence.txt` | Blue `d38505a18ba344d2198e95b3aa90c5df68685d15182aaaf2b663134f424b06a3` ≠ Red `7a7277e103d55653675af144845d4e99b00d07fbc42d26e6f1ab8a67e41e4a72` | Blue `7048926fb5f8369258ef66a5c2f001d726ca58eb3731f7f623729646eaa3bf89` ≠ Red `1546e1c1cf0715479c708e92d4280eae930db9509d1559ba382335103b9c620b` | Blue `3d9be3f7c74d124df5d7a13810cf6c35daaedf3b47756d2506e6b66df67b78b2` ≠ Red `27355807d6d84011a14a26ea433e40f4b183ae1d662726fc79ef58795d7f5f7a` |

**The divergence is explained (AC-D04-I9 / TD-D04-I6):** mutating the assertion's SVO content (favourite colour Blue → Red) changes the dereferenced `Statement` in the projected AssertionBlock → different content digest and revision pin in the manifest → different materialised request → different understanding outcome → different candidate. All identifiers, references, relationships and collections are unchanged; the **only** causal channel is projected knowledge content. The live leg reproduces the gate (`72-llm-b-divergence.txt` — the mutated statement reaches the live request). CF-SYN-1's canonical before-state is preserved untouched and remains the reference corpus; this report is the after-state of record.

## 4. FX-C — Relationship Mutation — **PASS (FACT)**

Relationship `Type: Supports → Contradicts` on a corpus copy (`fa-relationship-901.yaml`) diverges the outcome: contradicts-conditioned result `5d3fd98bb487f9e405dab9a7b4fc4b490055a4d4133f95fca3d29dd6a1827843` (`93`). The relationship block (type, direction, acceptance state, confidence, strength) enters the materialised request corpus-scoped; relationship content demonstrably influences formation (AC-D04-I10). No widening beyond the declared corpus.

## 5. FX-D — Conditioning Mutation — **PASS (FACT)**

Identical knowledge, different conditioning (perspective/lens chain): conditioned result `45f902b61131bad3e8884399e9d8743df0551074f2d9ce9f0effdcf9123c5104` (`94`), with different materialised requests and explicit attribution. Conditioning influence survives the dereference transition intact (AC-D04-I11) — the conditioning channel and the content channel are independently causal.

## 6. FX-E ≡ FX-F — Full Knowledge Graph Rehydration / Full Artefact Expansion — **PASS (FACT)**

`95-fx-e-materialisation.txt`: corpus containing assertions, relationships, collections, an accepted engram, perspective, lens, confidence and provenance context. Materialisation matrix: **5 assertion blocks + 5 relationship blocks** materialised (each with revision pin + content digest); **2 exclusions, each explained**: `rel-105` (mesh participant) and `rel-107` (FA-ENGRAM participant) — *participant outside declared corpus (PCG-9 no-widening)*; **no FA-COLLECTION or FA-ENGRAM projection** (DP-3 classes; the accepted engram influences as declared context, never as projected prompt text); the mesh-class record is never projected. Manifest digest `0e4cb10e75c239a2f7ab78bb3a4dbec74f96c01d78d3a20e48160271b40a0fe8`; request digest `07b74de86fd96d7d2f47920979e0829735eb5ed58b8a9c3110ce5d1246575f97` — byte-identical to the LLM-E live request digest (cross-provider identity, D04-I1 §3). Every inclusion and exclusion is explainable (AC-D04-I29 / TD-D04-I9, I10).

## 7. No-widening validation (ADDENDUM-02 §9)

Cross-corpus relationships, deep provenance chains, governance decisions, approval records and undeclared artefacts do **not** enter formation: FX-E's exclusions evidence this at runtime; the AB-3 absence-gate tests enforce it in-suite (forbidden stems absent from requests and manifests). **0 corpus-widening events** (TD-D04-I5).

## 8. Dual-provider execution (ADDENDUM-02 §2)

Every fixture executed in Mode A (echo) and Mode B (live): LLM-A..E corpus, all exit 0, cross-provider request identity 6/6 (D04-I1 §3). Live legs add witnessed-request evidence (`73-provider-posture.txt`: ollama gemma4:12b, live witnessed-request posture, materialised render as request of record).

## 9. Posture

**EXECUTED — FIXTURE COMPARISON PASS.** FX-A equivalent, FX-B divergent-and-explained (the Identity→Content transition proven), FX-C/FX-D influence channels operational, FX-E complete with zero widening, zero silent regressions. The preserved fixture corpus required no regeneration.
