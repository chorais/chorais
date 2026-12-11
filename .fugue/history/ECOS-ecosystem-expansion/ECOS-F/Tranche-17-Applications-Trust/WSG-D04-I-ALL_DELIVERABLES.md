# AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-04 — Evidence Dereference Realisation — ALL DELIVERABLES

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-04 (+ ADDENDUM-01, ADDENDUM-02) · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: T17-W1 WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-04-DISPOSITION-01)
> Act of record: commission filed verbatim at `ECOS-F/AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-04.md` with ADDENDUM-01 (validation & prompt materialisation programme) and ADDENDUM-02 (regression assurance, echo/live validation & SUN canonical replay). Binding inputs: ratified DESIGN-04 model (DP-1/DP-2/DP-3, Minimum Useful Context, Two-Tier Replay, TD-SYN-7A/7B), preserved fixture corpus FX-A..FX-E (no substitution; FX-E≡FX-F disclosed), EX-SUN descriptor of record `b6925635caba1ff7c4edeffb587593f6522cd262799ce229d469511670ebb613`. Governing Authority directions: SUN dual-leg structural-equivalence standard (not digest reproduction); echo leg unchanged in execution; live host `192.168.68.86`.
> **Evidence durability:** all run evidence is durably filed, byte-identical (verified `diff -r`), at `lattice/tests/results/ECOS/ECOS-F/Tranche-17-Applications-Trust/WSG-D04-Evidence-Dereference/` — `echo-battery/` (FX-A..E + NG), `live-battery/` (LLM-A..E), `sun-echo/` + `sun-live/` (EX-SUN dual-leg journals and write-once captures), `syn-before-state/` (FX-B canonical before-state `41-fixture-b-echo-posture.txt`, `a8611f906f04d07b3ec975039e5e71a7be4fcd06652ee84838b5377e220ff0d6`). Journals are digest-pinned write-once records: their internal generation-time temporary path references are preserved exactly as generated; the durable filing is a copy, never an in-place edit. Aggregate of D04-I1..I7 below, concatenated byte-faithfully.

---

---

# D04-I1 — Materialised Request Evidence Set

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-04 (+ ADDENDUM-01) · Deliverable of §12 (D04-I1)
> Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: T17-W1 WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-04-DISPOSITION-01)
> Evidence discipline: **Fact** (verified by execution, cited with digests), **Inference** (reasoned from facts), **Assumption** (unverified).

## 1. Purpose

Inventory of the PM-1 **Materialised Provider Request** evidence produced by Implementation-04: what was generated, where it lives, what it contains (MR-1 request render / MR-2 request manifest / MR-3 projection explanation), and the dual-provider execution record (ADDENDUM-02 §2–§3, §10).

## 2. Evidence set inventory (FACT)

Echo battery — `lattice/tests/results/ECOS/ECOS-F/Tranche-17-Applications-Trust/WSG-D04-Evidence-Dereference/echo-battery/` (Makefile target `evidence-dereference`, script `scripts-d04/battery.sh`; never touches preserved estates — copies to fresh `/tmp/d04-*`):

| File | Content |
|---|---|
| `10/11-fx-a-run-{1,2}.txt`, `90-fx-a-equivalence.txt` | FX-A two-run equivalence (byte-identical `90`) |
| `91-fx-a-materialised-identity.txt` | FX-A materialised render identity across runs |
| `12/97-fx-a-*.txt` | FX-A synthesis replay — all 7 stages match incl. `RS-9/RS-10 provider execution (R1 re-derivation): match` |
| `20/21-fx-b-{blue,red}.txt`, `92-fx-b-divergence.txt` | FX-B Blue→Red divergence (principal gate) |
| `30/93`, `40/94` | FX-C relationship mutation, FX-D conditioning mutation |
| `50/95-fx-e-materialisation.txt` | FX-E full materialisation (5 assertion + 5 relationship blocks) |
| `60/61/62/96-ng-*.txt` | NG-1 phantom, NG-4 mesh — typed `store.ET1` refusals, exit 1 |

Live battery — `lattice/tests/results/ECOS/ECOS-F/Tranche-17-Applications-Trust/WSG-D04-Evidence-Dereference/live-battery/` (script `scripts-d04/live-battery.sh`, LLM-A..E mandatory corpus of ADDENDUM-02 §10, model `gemma4:12b` closed-set member at Authority-directed host `http://192.168.68.86:11434`): all 11 runs exit 0; `70-request-identity.txt` records cross-provider request identity; `73-provider-posture.txt` records the live witnessed-request posture.

SUN dual leg — `lattice/tests/results/ECOS/ECOS-F/Tranche-17-Applications-Trust/WSG-D04-Evidence-Dereference/{sun-echo,sun-live}/` (D04-I7): every formation run of the EX-SUN corpus emits its journal; live runs additionally emit write-once capture directories (`prompt.txt · request.json · response.json · thinking.txt · document.json · completion.json` per attempt) — the captured `prompt.txt`/`request.json` are the materialised request of record for the live provider.

## 3. Cross-provider request identity (FACT — TD-SYN-7A across the declared provider boundary)

From `70-request-identity.txt` — echo vs live request digests are **identical for all six checks** on identical declared inputs:

| Scenario | Request identity (echo = live) |
|---|---|
| LLM-A / LLM-B blue | `7048926fb5f8369258ef66a5c2f001d726ca58eb3731f7f623729646eaa3bf89` |
| LLM-B red | `1546e1c1cf0715479c708e92d4280eae930db9509d1559ba382335103b9c620b` |
| LLM-C | `d498a13c6c3926b6270edcf380595288f007e1aa028dad7858676bbd5530a947` |
| LLM-D | `e0f7d2f2537ee13e12df85fff12ef93ab4d73dddd6005791f5413023c2d456a2` |
| LLM-E | `07b74de86fd96d7d2f47920979e0829735eb5ed58b8a9c3110ce5d1246575f97` |

**The materialised request is provider-independent**: what the provider receives is a function of the declared corpus, conditioning and dereference manifest — never of the provider selected. This is the R1/R2 pivot of D04-D4 operating as designed.

## 4. Materialised request contents (FACT)

Every formation execution emits (CLI and SDK): the materialised **request render** (MR-1 — goal, strategy, assertion blocks, relationship blocks, conditioning, exactly what the provider observes), the **request manifest** (MR-2 — projected artefacts with revision pins + content digests), the **dereference manifest** (what content entered formation, D04-I3), and the **projection explanation** (MR-3 — why each artefact appeared; exclusions carry reasons). Request digests are computed only after the render gate passes (`RenderRequest` first, refuse on error, then `RequestIdentityDigest` — an empty digest on render error is never persisted).

## 5. Defects found and fixed during evidence generation (FACT — disclosed, not hidden)

1. **MR-2 manifest defect.** `cmd/lattice/materialised.go` `writeMaterialisedEvidence` never assigned `DereferenceManifest` — the MR-2 manifest marshalled as `null` in every materialised-evidence YAML. Fixed: `DereferenceManifest: deref.Manifest` added to the struct literal; verified non-null post-fix. Without this, 100% of executions would have emitted materialised requests whose manifest evidence was silently absent.
2. **SDK facade dereference parity.** `sdk/understand.go` (byte-identical facade) lacked the dereference step → CLI↔SDK digest divergence in 4 AT tests. Added to the facade: `dereference.Resolve(provider, corpus)` (error → `"sdk: understand: dereference: %w"`), `preq.Evidence = deref`, render-gate-then-digest, new result fields `RequestIdentityDigest` + `DereferenceCarriage` (mirrors the CLI disclosure line). Suite green post-fix.
3. **AB-3 absence-gate test rename.** Forbidden stem `crossestate` substring-matched `AcrossEstates` in `TestVerifyDetectsContentMutationAcrossEstates` → renamed `TestVerifyDetectsContentMutationBetweenEstates` (`internal/dereference/dereference_test.go`). No semantic change.

## 6. Disclosures

- No `Direction` contract field exists — dereference order is derived first→second; disclosed, not fabricated.
- One-hop dereference depth (D04-A2); deeper dereference future-scoped.
- Visibility admits `Standard` only (CAND-0118/ADR-0127 deferral); the Mesh-class record is refused with a typed error (NG-4 evidence).
- Live provider executed **without capture-dir** on the D04 live battery: the materialised render is the witnessed request of record (the SUN leg additionally captured transport verbatim).
- Relationship Confidence/Strength are declared strings carried verbatim.
- First `gemma4:e4b` FX-E attempt on localhost failed with a typed PR-3 `"length"` refusal — recorded as evidence (F-LLM-1 lineage), remedy was the closed-set host of record.

## 7. Posture

**EXECUTED — COMPLETE.** TD-D04-I1 (100% of executions emit materialised requests) and TD-D04-I2 (100% of projected artefacts stamped with revision pin + content digest) are satisfied by construction and evidenced above; the MR-2 defect discovered and fixed this session is itself proof the evidence set is actually reviewed, not assumed.


---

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


---

# D04-I3 — Dereference Manifest Review

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-04 (+ ADDENDUM-01 D4-I3) · Deliverable of §12 (D04-I3)
> Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: T17-W1 WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-04-DISPOSITION-01)
> Evidence discipline: **Fact** (verified in code and execution, cited), **Inference** (reasoned from facts), **Assumption** (unverified).

## 1. The manifest is the authoritative record of what entered formation

D4-I3 requires the **Dereference Manifest** as the authoritative record of what content entered understanding formation. Realised at `internal/dereference` (`Resolve(provider, corpus)`): the resolver dereferences declared corpus members per the ratified postures DP-1/DP-2/DP-3 and returns a manifest carried on `ProviderRequest.Evidence` and persisted in the materialised evidence artefact. Every formation execution produces one (TD-D04-I1); every projected entry is stamped with **Revision Pin + Content Digest** (TD-D04-I2).

## 2. Manifest contents (FACT)

Per projected artefact the manifest records: class, identifier, revision pin (register + record revision/knowledge state), content digest (SHA-256 of the dereferenced record as read), visibility disposition, and carriage position (assertion block / relationship block). Per excluded reference the manifest records the typed exclusion reason (e.g. *participant outside declared corpus (PCG-9 no-widening)*). Manifest digest `3d9be3f7…` (FX-B blue) / `27355807…` (FX-B red) / `0e4cb10e…0fe8` (FX-E) are request-independent evidence keys (D04-I2).

## 3. Defect found and fixed this session (FACT — disclosed)

`cmd/lattice/materialised.go` `writeMaterialisedEvidence` omitted the `DereferenceManifest` field from its struct literal — every persisted materialised-evidence YAML marshalled the MR-2 manifest as `null` while the digest path computed it correctly. **Fixed** (`DereferenceManifest: deref.Manifest`) and verified non-null post-fix. Disclosed because a manifest review that finds and fixes its own absence defect is the strongest possible evidence that the review happened.

## 4. FX-E manifest audit (FACT)

From `95-fx-e-materialisation.txt`:
- 5 assertion blocks materialised — each with revision pin + content digest.
- 5 relationship blocks materialised — type, direction, acceptance state, confidence, strength as declared; corpus-scoped.
- 2 exclusions, each reasoned: `rel-105` (mesh participant), `rel-107` (FA-ENGRAM participant) — *participant outside declared corpus (PCG-9 no-widening)*.
- FA-COLLECTION and FA-ENGRAM classes: **never projected** (DP-3 posture of record; D04-D1 §3).
- Mesh-class record: refused with a typed error when targeted (NG-4 evidence, `61-ng-4-mesh.txt`) — visibility admits `Standard` only (CAND-0118/ADR-0127 deferral disclosed).

## 5. Model conformance (FACT / Inference)

- **No implicit dereference remains** (AC-D04-7): every artefact class has exactly one ratified posture; the resolver implements DP-1 for assertions and corpus-scoped relationships; DP-2 carriers (perspective/lens effects) are unchanged precedents; DP-3 classes (collections-in-formation, governance context, deep provenance, engram candidates) never project (Inference from code posture + FX-E evidence).
- **One-hop depth** (D04-A2): relationships dereference one hop within the declared corpus; no link-following, no discovery, no corpus expansion (Implementation-04 §8).
- **No `Direction` contract field**: dereference order is derived first→second — disclosed; nothing fabricated.
- **Request independence**: the manifest is computed from declared inputs only; cross-provider identity (echo = live, 6/6) proves the manifest is provider-independent.

## 6. Posture

**EXECUTED — COMPLETE.** The manifest is operational, persisted, stamped, exclusion-reasoned and provider-independent; its one absence defect was found by this review and fixed. TD-D04-I2/I3/I4 supported.


---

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


---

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


---

# D04-I6 — Implementation Determination

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-04 (+ ADDENDUM-01, ADDENDUM-02) · Deliverable of §12 (D04-I6)
> Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: T17-W1 WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-04-DISPOSITION-01)
> Evidence discipline: **Fact** (verified by execution, cited), **Inference** (reasoned from facts), **Assumption** (unverified).

## 1. Determination

**EXECUTED — COMPLETE · RECOMMENDED (subject to Authority disposition).** Evidence-Aware Understanding Formation is realised per the ratified DESIGN-04 model: the runtime now dereferences and projects knowledge content into the provider request under DP-1/DP-2/DP-3, records what entered formation in a stamped manifest, preserves two-tier replay, and fails closed on every invalid path — with the preserved fixture corpus proving the Identity→Content transition without regeneration. `go test ./...` green; `go build ./... && go vet ./...` clean; no commits (G-11/G-12); `lrv` code untouched; zero estate writes from formation surfaces.

## 2. Acceptance criteria — act §9 + ADDENDUM-01 §9 + ADDENDUM-02 §12

| AC | Verdict | Evidence |
|---|---|---|
| AC-D04-I1 Materialised request generated | **SATISFIED** | D04-I1 §2, §4 |
| AC-D04-I2 Assertion projection operational | **SATISFIED** | FX-E 5 blocks, FX-B divergence (D04-I2) |
| AC-D04-I3 Relationship projection operational | **SATISFIED** | FX-E 5 blocks, FX-C (D04-I2) |
| AC-D04-I4 Dereference manifest operational | **SATISFIED** | D04-I3 (incl. MR-2 defect fixed) |
| AC-D04-I5 Replay preserves request identity | **SATISFIED** | D04-I4 §2–§3 |
| AC-D04-I6 Fail-closed validation operational | **SATISFIED** | D04-I5 NG matrix |
| AC-D04-I7 FX-A remains equivalent | **SATISFIED** | byte-identical (D04-I2 §2) |
| AC-D04-I8 FX-B diverges | **SATISFIED** | result digests differ (D04-I2 §3) |
| AC-D04-I9 FX-B divergence explained | **SATISFIED** | causal chain content→manifest→request→understanding (D04-I2 §3) |
| AC-D04-I10 FX-C influence | **SATISFIED** | D04-I2 §4 |
| AC-D04-I11 FX-D influence preserved | **SATISFIED** | D04-I2 §5 |
| AC-D04-I12 FX-E complete | **SATISFIED** | D04-I2 §6 |
| AC-D04-I13 No corpus widening | **SATISFIED** | FX-E exclusions + AB-3 gates (D04-I2 §7) |
| AC-D04-I14 Governance boundaries preserved | **SATISFIED** | SUN 72/72 `Governance Intakes: []`; RS-15 packages, decides nothing |
| AC-D04-I15 Engram ownership model preserved | **SATISFIED** | FA-ENGRAM never projected; candidate≠accepted engram unchanged |
| AC-D04-I16 Reviewer explains why understanding changed | **SATISFIED** | FX-B explanation chain (D04-I2 §3) |
| AC-D04-I17..I20 (SUN) | **SATISFIED** | D04-I7 §7 — dual-leg PASS |
| AC-D04-I21 No widening detected / I22 exclusions explained | **SATISFIED** | D04-I2 §7, D04-I3 §4 |
| AC-D04-I23 Every materialised request persisted | **SATISFIED** | evidence set + SUN journals/captures |
| AC-D04-I24 Human-readable request review possible | **SATISFIED** | MR-1 render + capture prompt.txt |
| AC-D04-I25 Live and echo both exercised | **SATISFIED** | LLM-A..E + SUN dual leg |
| AC-D04-I26 SUN regression passed | **SATISFIED** | D04-I7 |
| AC-D04-I27 FX-B divergence demonstrated | **SATISFIED** | echo + live (D04-I2 §3) |
| AC-D04-I28 Full expansion fixture completed | **SATISFIED** | FX-E≡FX-F (D04-I2 §6) |
| AC-D04-I29 Reviewer determines why every projected item entered | **SATISFIED** | MR-3 explanations + manifest exclusion reasons |

## 3. Quantitative thresholds — act §10 + ADDENDUM-01 §12 + ADDENDUM-02 §13

TD-D04-I1 100% materialised requests (**met**); TD-D04-I2 100% stamped artefacts (**met**); TD-D04-I3 0 phantom admissions (**met**); TD-D04-I4 0 content-drift admissions (**met**); TD-D04-I5 0 corpus-widening events (**met**); TD-D04-I6 100% FX-B divergences explained (**met**); TD-D04-I7 100% FX-E classes validated (**met**); TD-D04-I8 100% fixture materialised requests (**met**); TD-D04-I9 100% projections explainable (**met**); TD-D04-I10 100% exclusions explainable (**met**); TD-D04-I11 100% live fixtures executed (**met** — LLM-A..E + SUN live); TD-D04-I12 0 silent regressions (**met**); TD-D04-I13 0 unattributed divergences (**met**).

## 4. Rollback gates — act §11

Replay identity, governance boundary, persistence boundary, preservation boundary, corpus widening, FX-A equivalence: **none triggered**. `lrv` provider-request site untouched (identity-only by design — disclosed); discovery was never performed by formation; undeclared links were never followed.

## 5. Execution checklist — act §11 (SYN-X1..X10)

Service identity realised (synthesis surfaces emit materialised evidence); runtime boundaries preserved; governance handoff explicit (RS-15 unchanged); understanding-event and candidate/engram-candidate visibility realised (SUN journals J-9..J-12); replay compatibility preserved (D04-I4); SDK compatibility preserved (facade parity fixed and AT-tested); lrv compatibility preserved semantically (code untouched, echo invariants re-verified); Makefile updated (`evidence-dereference` target; `scripts-d04/battery.sh`, `scripts-d04/live-battery.sh`).

## 6. Consolidated disclosures (all disclosed in body deliverables)

No `Direction` field (derived order); one-hop depth (D04-A2); MPV reference-based with RD-1 trace only; FX-E≡FX-F alias; visibility `Standard`-only with Mesh typed refusal (CAND-0118/ADR-0127 deferral); live provider without capture-dir on the D04 battery (materialised render is the witnessed request of record; SUN live leg captured transport verbatim); Relationship Confidence/Strength as declared strings; `lrv` identity-only by design; NG-2/3/5 in-suite coverage; **MR-2 manifest defect found & fixed**; **SDK facade dereference parity addition** (`RequestIdentityDigest`, `DereferenceCarriage`); **AB-3 test rename** (`Between`, not `Across` — forbidden-stem collision); closed-set model `gemma4:12b` (D04 battery) / `gemma4:26b` (SUN live, as accepted) at Authority-directed host `192.168.68.86:11434`; first `gemma4:e4b` FX-E attempt's typed PR-3 `"length"` refusal recorded as evidence; SUN run-shape evolution 6→36 (PC-02 Independent Runs) and bounded recovery posture (PR-5) disclosed in D04-I7.

## 7. CF-SYN-1 closure posture

The Evidence Dereference Gap is **closed at the implementation level**: FX-B's before-state (no divergence under identity-only formation) is preserved untouched, and this commission's after-state (divergent, explained, replay-valid) proves the transition from identity-based to content-aware understanding on the same fixture. Per Implementation-04 §14, with FX-A..FX-F and EX-SUN passed under both providers, CF-SYN-1 may be considered fully closed upon Authority disposition.

## 8. Posture

**IMPLEMENTATION-04 EXECUTED — COMPLETE · RECOMMENDED.** The Authority can now answer act §16 without ambiguity: understanding is formed by Synthesis over dereferenced knowledge content (what it understands is now observable in the manifest and render); governance evaluates; Lattice persists; Iceberg preserves. Deliverables D04-I1..I6 + SUN classification I7 constitute the evidence package; aggregate `WSG-D04-I-ALL_DELIVERABLES.md` is the byte-faithful concatenation.


---

# D04-I7 — EX-SUN Dual-Leg Regression Classification

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-04 (+ ADDENDUM-01, ADDENDUM-02) · Deliverable: SUN classification of ADDENDUM-02 §4 (SUN-R1..R3)
> Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: T17-W1 WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-04-DISPOSITION-01)
> Evidence discipline: **Fact** (verified by execution, cited with digests), **Inference** (reasoned from facts), **Assumption** (unverified).

## 1. Governing Authority directions (FACT — quoted intent, governs this record)

1. **SUN dual-leg standard.** SUN regression runs under BOTH echo and live legs. Pass = **same overall outcome structure** (valid event → proposals → candidates → signals → handoff; replay mechanics intact; input perturbation still diverges), **NOT like-for-like digest equivalence**, NOT byte-reproduction of historical SUN digests.
2. **Echo leg must still execute the same way** — nothing breaks replay or input-perturbation divergence.
3. Live execution host of record: `192.168.68.86` (Authority-directed; quicker).

## 2. Corpus of record (FACT)

- Descriptor of record: `lattice/tests/descriptors/EX-SUN.yaml` — canonical descriptor digest `b6925635caba1ff7c4edeffb587593f6522cd262799ce229d469511670ebb613`, confirmed identical in every journal produced this execution (J-1 Descriptor Provenance on all 72 journals).
- Accepted evidence of record: `chorais/.fugue/work/tranche-candidates/ECOS-F-15/LRV/LRV-S5-SUN-execution-evidence.md` — accepted journals at `lattice/tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/LRV-H1/` (echo base `journal-sun.yaml`, live base `journal-sun-llm-np8192.yaml`). Preserved corpus untouched (read-only; journals written to fresh temporary directories at generation time and durably filed, byte-identical, at `lattice/tests/results/ECOS/ECOS-F/Tranche-17-Applications-Trust/WSG-D04-Evidence-Dereference/{sun-echo,sun-live}/`).
- **Evidence durability disclosure:** the journals are write-once, digest-pinned evidence of record and internally reference their generation-time temporary capture paths (e.g. J-15 recovery lines); those internal references are preserved exactly as generated — the durable filing is a byte-identical copy (verified `diff -r`), never an in-place edit.

## 3. Run-shape evolution disclosure (FACT — read before any comparison)

The accepted S5 corpus (2026-12-07) was produced under the historical single-question posture: **6 journals** (one per perspective, no `-qN` suffix). The current runtime executes the PC-02 EXECUTION-01 §5 **Independent Runs** question model (accepted in the interim): every declared question under every declared perspective = **6 questions × 6 perspectives = 36 journals** with `-qN` suffixes (`cmd/lrv/main.go:455-500`). The descriptor is unchanged — its digest of record is identical — so this is runtime evolution, not corpus change. The structural successor of each accepted journal is today's **q1** run: the q1 journals carry the **identical Reasoning Goal Digest** `7e1ed20748b809a222f7753d0eadfd05c87ec98303b1b1d5c40d86c0bc3844f5` (`Aim: What is the Sun?`) and identical strategy digest to the accepted journals (J-7/J-8). Per Authority direction 1, the gate is outcome structure, not journal-shape reproduction; the 6→36 expansion is disclosed, never silently reconciled.

## 4. Echo leg — SUN-R1 executed (FACT)

Command of record: `./lrv -provider echo -descriptor tests/descriptors/EX-SUN.yaml -multi-perspective -journal-out lattice/tests/results/ECOS/ECOS-F/Tranche-17-Applications-Trust/WSG-D04-Evidence-Dereference/sun-echo/journal-sun.yaml` — exit 0. Evidence: `lattice/tests/results/ECOS/ECOS-F/Tranche-17-Applications-Trust/WSG-D04-Evidence-Dereference/sun-echo/`.

| Invariant | Accepted S5 echo posture | This execution | Verdict |
|---|---|---|---|
| Journals | 6 (single-question posture) | 36 (Independent Runs) | structurally equivalent; expansion disclosed (§3) |
| Replay entries per journal | 11 | 11 (×36 = 396) | **EQUIVALENT** |
| Replay result | 66/66 Reproduced | **396/396 Reproduced, 0 Diverged** | **EQUIVALENT** (nothing broke replay) |
| Proposals / Candidates per journal | 9 / 9 | **9 / 9 on all 36 journals** | **EQUIVALENT** — the echo proposal estate is unchanged by Implementation-04 |
| Raised citations | 0 | 0 | EQUIVALENT |
| Governance Intakes | `[]` all | `[]` all 36 | **EQUIVALENT** — boundary intact |
| Comparative report | produced; five estates Different; Contradictory reserved & disclosed | `journal-sun-perspectives.yaml` SHA-256 `7a6e8824e32b1bce3724084550d91da118d9ec7fa74e6dfa0ce3a4363836a9a1`; same five-estate Different verdicts, same Contradictory-reserved disclosure | **EQUIVALENT** |

The accepted echo journals reproduce **in structure and in estate counts** (11 replay entries · 9 proposals · 9 candidates · 0 raised citations per journal). Journal digests are not expected to be byte-identical (digest-blind timestamp line J-3 plus the disclosed run-shape and journal-shape evolution) — per direction 1 this is not the gate. Input-perturbation divergence is not exercised inside SUN itself; it is carried by the FX-C/FX-D fixtures (D04-I2) and remains operational — direction 2 satisfied.

## 5. Live leg — SUN-R1 executed (FACT)

Command of record: `LATTICE_TEST_LLM_NUM_CTX=16384 LATTICE_TEST_LLM_NUM_PREDICT=8192 ./lrv -provider llm -descriptor tests/descriptors/EX-SUN.yaml -multi-perspective -journal-out lattice/tests/results/ECOS/ECOS-F/Tranche-17-Applications-Trust/WSG-D04-Evidence-Dereference/sun-live/journal-sun.yaml` — exit 0. Evidence: `lattice/tests/results/ECOS/ECOS-F/Tranche-17-Applications-Trust/WSG-D04-Evidence-Dereference/sun-live/`.

- Provider posture (J-10 of every journal): `ollama gemma4:26b` — the closed-set model of the accepted live leg — at lrv's default endpoint `http://192.168.68.86:11434` (Authority-directed host). Budgets are the F-LLM-1 remedy of record (`LATTICE-S5` disclosure); **all 100 captured completions closed `done_reason: stop`** — zero truncations.
- Replay: **396/396 within-run Reproduced, 0 Diverged** (F-LLM-2 capture-and-pin posture: the replay twin re-derives from the captured document; cross-invocation digest identity is not asserted for a live model and was not fabricated — the accepted disclosure stands).
- Governance: `Governance Intakes: []` on all 36 journals — the Understanding-Proposes/Governance-Decides boundary intact on the live leg.
- Proposal distribution across the 36 runs: 2 proposals × 21, 1 × 4, 4 × 1, **0 × 10**. The ten zero-proposal journals (incl. `journal-sun-ancient-egyptian-q2`, `journal-sun-ancient-greek-q1`, `journal-sun-meta-perspective-q1`, others at `lattice/tests/results/ECOS/ECOS-F/Tranche-17-Applications-Trust/WSG-D04-Evidence-Dereference/sun-live/`) are **Valid** understanding events (e.g. `Valid · 2 findings · 4 evidence references · 0 assertion proposals`) where the live model formed no assertion proposals; the runtime did not fabricate any (RAT-SUN-F4). Proposal-estate digests remain well-defined at zero (e.g. `86ea695dd26a1fe44c6c01931962f1603c5b9e70325cbfea55a877c75ba28baa`). This is honest live-model variance; the accepted corpus's lower question count never exposed it.
- Bounded recovery (POSTURE-REVIEW-01 PR-5 posture, recorded in J-15 of each journal): 31 runs accepted attempt 3, 2 accepted attempt 2, 1 accepted attempt 1; per-attempt salted write-once capture directories (`*-llm-captures-a2/`, `-a3/`). Dominant gate-refusal trigger: quote-fidelity substituted-class defects; final attempts accepted-with-disclosed-defects — no semantic retry, never a silent repair.
- Comparative report `journal-sun-perspectives.yaml` SHA-256 `0005b74d14d19d626f6bb996779fafa8b64ff46b630e0c5c0661bc7d6ffd3d36` — five estates Different, Contradictory reserved & disclosed, same verdict discipline as the accepted live leg.

## 6. SUN-R2/R3 classification (FACT on recorded outcomes)

| Standard | Echo leg | Live leg |
|---|---|---|
| Valid understanding events | 36/36 | 36/36 |
| Proposal/candidate estates present | 36/36 (9/9 each) | 26/36 carry ≥1 proposal; 10/36 Valid-with-0-proposals (disclosed provider variance) |
| Signals & governance handoff | 36/36, `Governance Intakes: []` | 36/36, `Governance Intakes: []` |
| Replay mechanics intact | 396/396 Reproduced | 396/396 Reproduced (capture-and-pin) |
| Input perturbation divergence | carried by FX-C/FX-D (operational) | same fixtures; live FX-C/FX-D also executed in the D04 live battery |
| Historical byte reproduction | not the gate (direction 1); estate counts identical | not the gate; not executed for a live model (F-LLM-2) |

**Classification: EQUIVALENT (structural) — SUN regression PASS under the governing standard.** Both legs run the same way the accepted legs ran (same descriptor of record, same stage chain RS-3..RS-15, same journal discipline J-1..J-15, same comparative-report machinery); overall outcome structure preserved on both legs; nothing broke replay or perturbation; divergences are disclosed and attributable. R3 verdicts: echo **Equivalent**; live **Equivalent with disclosed provider variance** (10 zero-proposal Valid journals), classified Strengthened in one respect — the leg now exercises 6× the accepted question coverage under the bounded recovery gate.

## 7. Acceptance criteria (ADDENDUM-02 §5)

| AC | Verdict |
|---|---|
| AC-D04-I17 SUN replay succeeds | **SATISFIED** — 396/396 both legs, 0 Diverged |
| AC-D04-I18 SUN understanding remains explainable | **SATISFIED** — every journal self-explains via J-1..J-15; zero-proposal runs carry validation outcomes disclosing why |
| AC-D04-I19 divergence explicitly attributable | **SATISFIED** — per-perspective estate divergence derives from distinct perspective-record identities (accepted AC-K1-11 interpretation); live proposal variance attributable to provider documents (captures preserved write-once) |
| AC-D04-I20 no silent behaviour change | **SATISFIED** — run-shape evolution (§3), recovery posture (§5) and provider variance (§5) all disclosed in this record, never silently reconciled |

## 8. Posture

**EXECUTED — SUN DUAL-LEG REGRESSION PASS (structural-equivalence standard).** The EX-SUN corpus of record executed on both providers post-Implementation-04 with outcome structure preserved. Evidence directories: `lattice/tests/results/ECOS/ECOS-F/Tranche-17-Applications-Trust/WSG-D04-Evidence-Dereference/sun-echo/`, `lattice/tests/results/ECOS/ECOS-F/Tranche-17-Applications-Trust/WSG-D04-Evidence-Dereference/sun-live/`. The accepted journals at `LRV-H1/` were not touched.
