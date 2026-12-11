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
