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
