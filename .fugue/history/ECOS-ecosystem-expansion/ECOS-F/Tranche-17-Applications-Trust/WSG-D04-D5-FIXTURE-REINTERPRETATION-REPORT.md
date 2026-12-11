# D04-D5 — Fixture Reinterpretation Report

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-04 · Deliverable of §15 (D04-D5)
> Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: T17-W1 WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-04-DISPOSITION-01)
> Preservation rule honoured: the fixtures of record (Disposition-01 §11 — Canonical Before State) are **reinterpreted, never regenerated, never replaced**. Evidence citations are to the preserved session records (`/tmp/syn-evidence/`, `/tmp/authority-q/`) and the accepted deliverables (SYN-I4, SYN-EC2, SYN-EC3). Nothing was re-run in this design commission (act §2).

## 1. FX-A — Equivalent Replay (ENG-EQ-1)

**Of record (Fact):** pristine-estate re-execution with identical declared inputs reproduces the formation byte-identically (`40-replay-identity.txt`; `TestFixtureA`/runs 01→20). Equivalence holds with the permitted-difference set empty by construction (no timestamp/salt in the model).

**Under the proposed model:** equivalence **remains required and remains achievable** on the deterministic surface. The equivalence identity extends: Candidate A ≈ Candidate B now additionally requires identical DereferencedEvidenceBlocks — which, over a pristine estate, are identical by construction. The stated rule of record: *FX-A must remain equivalent — it does.* On a live provider the equivalence claim is scoped to the request identity (Tier R2, D04-D4 §2), not the response.

## 2. FX-B — Blue → Red source mutation (ENG-EQ-2; the Canonical Before State)

**Of record (Fact):** one-line estate diff, identical identifiers — runs 01 vs 10 byte-identical; no understanding divergence (`41-fixture-b-echo-posture.txt`; SYN-EC3 Fixture B row). Preserved unchanged per Disposition-01 §8/§11 as the Canonical Before State.

**Under the proposed model — the Authority's required explanation:** **divergence is expected, and its absence today is precisely the gap.** The content-resolving provider reads the Red statement (RevisionPin + ContentDigest pinned); the assertion block projected to the provider differs in `Statement` and `ContentDigest`; a competent reasoner over "Bob's favourite colour is Red" vs "…Blue" (corpus context unchanged) produces a materially different understanding; U1 ≠ U2 with the divergence attributable to `asrt-bob-001`'s pinned content mutation — which is exactly the AC-SYN-17/18/19/32 demonstration the disposition routed here (Disposition-01 §4 exception, §10).

The comparison contract of record (Disposition-01 §11) is preserved: Before (dereference absent → no divergence, evidenced) vs After (dereference present → expected divergence, to be evidenced at Implementation-04) — same scenario, same fixtures, no re-creation.

## 3. FX-C — Relationship mutation

**Of record (Fact + honest scope note):** the divergence demonstrated at record is the **declared-membership channel** — understanding diverges when the relationship enters or leaves the declared corpus/evidence set, because declared corpus membership is a formation input (SYN-I4 §5, "Fixtures C and D — divergence demonstrated where formation inputs exist"). The **relationship-content mutation** variant (same Id, `Type`/`AcceptanceState`/`Strength` changed — e.g. `Supports` → `Contradicts`) was **not exercised** at the session surface (code audit: `fa-relationship-901` created once, never mutated; no relationship-mutation fixture in `scripts-syn/`, tests, or `/tmp/syn-evidence/`). This is disclosed as an evidence absence, not silently folded into the membership result.

**Under the proposed model:** the membership channel's demonstrated influence is preserved and unchanged (declared inputs still drive formation). The content variant becomes **exercisable for the first time**: with RelationshipBlocks projected (PCG-8), a `Supports` → `Contradicts` mutation at the same Id changes the projected typed triple, and conflict-aware formation must respond differently (PC-02 posture: contradiction surfaced, never silently reconciled). Expected outcome: divergence with the mutation attributable to the pinned relationship digest. Implementation-04 shall demonstrate this against the preserved estate pair — new evidence for genuinely new behaviour, consistent with the journal-evidence-reuse doctrine (Disposition-01 §12).

## 4. FX-D — Conditioning mutation

**Of record (Fact):** lens record content mutation at constant Id produces divergent result/conditioning digests, event identity and candidate (`/tmp/authority-q/run-A/B.txt`: `f2d4058a…267066` vs `610051de…c13eb`); perspective record content mutation likewise (`run-pA/pB.txt`). Conditioning is the one channel where record *content* already demonstrably reaches formation (the lens precedent, GAP1 W4).

**Under the proposed model:** unchanged in kind, extended in company. FX-D remains a valid divergence proof; the proposed model adds the corpus-content channels alongside it so that *source knowledge* joins *conditioning* as content-sensitive formation input. The asymmetry the programme documented — content-sensitive to formation-constitutive records, content-insensitive to corpus references — is resolved in the direction the doctrine already intended (IA-05 §7–8 Selected Knowledge).

## 5. Fixtures of record after reinterpretation

| Fixture | Of record | Under the model | Requirement (act §13) |
|---|---|---|---|
| FX-A | byte-identical re-execution | equivalence preserved; identity function extends to content digests | Must remain equivalent — **satisfied** |
| FX-B | no divergence (Canonical Before State) | divergence expected and attributable | Must explain why divergence is or is not expected — **explained: expected After, absent Before, same scenario** |
| FX-C | membership-channel divergence demonstrated; content-channel not exercised | content-channel divergence expected and attributable | Must explain influence — **explained, with the evidence absence disclosed** |
| FX-D | conditioning divergence demonstrated | unchanged; joined by corpus channels | Must explain influence — **satisfied (existing)** |

## 6. Disclosed absences

- No fixture was re-run and no new evidence was generated in this design commission; all After-state expectations are design predictions to be evidenced at Implementation-04 (act §18 gates them).
- The FX-C content-variant expectation rests on the ratified RELATIONSHIP INFLUENCE = DEMONSTRATED determination and the PC-02 posture; the demonstration itself is Implementation-04 evidence.
