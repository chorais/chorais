# WS-E-8-D2 — Discovery Candidate Model

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-8-COMMISSION-01 (COMMISSIONED) §6 Discovery Candidate Model; §7 deliverable D2; §7 invariants DI-1, DI-4, DI-5 -->
<!-- Architectural basis: WS-E-3 candidate production path (accepted by disposition); RC-1/RC-3/RC-4; RL-1; HR-5/HR-6; WS-E-4/WS-E-5 nomination precedent -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation · **Milestone:** WS-E-8 Discovery Behaviour
- **Status:** CANDIDATE — implementation evidence attached, awaiting Authority review and disposition
- **Realisation:** `lattice/internal/stimulus/behaviour/discovery.go` (`DiscoveryNomination`, `DiscoveryEvidence`, `cloneDiscoveryNomination`, `validateDiscoveryNomination`) + `candidate.go` (`Discovery` carriage on `CandidateProposal`/`ReviewCandidate`, digest stamping, already-discovered collapse) — rules of record `WS-E8-E1`, `WS-E8-X1`, `WS-E8-R1`, `WS-E5-M1` (single nomination)
- **Architectural basis:** commission §2 — Discovery → Candidate, never Discovery → Knowledge; §6 mandatory candidate fields (category, basis, lineage, evidence, attribution, replay identity, explanation)

---

## 1. The nomination of record

`DiscoveryNomination` is a handler's declaration that its proposal is a commissioned discovery candidacy. Like the WS-E-4/WS-E-5 nominations it is handler-supplied context: the runtime derives candidacy, lineage and identity exactly as in WS-E-3, so a discovery nomination **can never influence a candidate's identity** (RC-1). Fields of record:

- `Category` — the commissioned category of record (DC-1..DC-6; only Permitted determinations matching the delivered signal type are lawful).
- `Basis` — non-governance context.
- `Explanation` — the mandatory human-readable rationale ("Why was this discovered?"); empty refuses (`WS-E8-X1`), replayed verbatim (RAT-E8-I5).
- `Evidence` — the collected evidence of record; at least one lawful item required (`WS-E8-E1`).
- `Digest` — the replay identity (§3 below).

## 2. Evidence polarity — recorded, never resolved

Each `DiscoveryEvidence` item records an observation (`Detail`), its external source (`Source`), and a handler-observed polarity (`Conflicting`). Both polarities are lawful evidence; conflicting indicators are recorded verbatim and **never resolved** by the runtime (RAT-E8-D2; DI-5). No evidence source is self-authorising: an empty source or a source equal to the producing handler's delivery identity (`type#n`) refuses (`WS-E8-E1`; commission §6).

## 3. Replay identity — runtime-stamped, content-derived

`deriveDiscoveryDigest` derives a sha256 digest over category, basis, explanation and every evidence item; the `Digest` field itself is excluded from its own derivation. At production the runtime stamps the digest over the nomination content — **any handler-supplied value is replaced** — and the digest never influences the candidate identity (RC-1). At replay the digest is re-derived; an empty or mismatched digest is a fabrication refusal (`WS-E8-R1`; RAT-E8-F6). Recorded-nomination content is immutable context: any tampering (including adding even lawful evidence) changes the digest and refuses. There is **no lawful-expansion carve-out** for discovery, unlike WS-E-5 — discovery evidence is a discovery of record, not an accumulating posture.

## 4. Candidate carriage and floors

The `Discovery` field is carried on `CandidateProposal` and `ReviewCandidate`; the recorded candidate embeds the RL-1 durable witness from the transient triggering signal, preserved attribution (HR-5), and the derived governance intake (RC-3). Production refuses the evidence floor (`WS-E8-E1`), the explanation floor (`WS-E8-X1`), and self-promotion or governance-metadata injection (RC-4) before any candidacy is recorded — every refusal leaves nothing recorded.

## 5. Single-nomination discipline

At most one commissioned nomination per proposal — the re-evaluation, maturity and discovery postures are distinct behavioural branches, never a combined claim (`WS-E5-M1`, any-two-of-three guard).

## 6. Already-discovered collapse

A discovery nomination whose category of record already carries a recorded candidate over the same canonical subject set collapses onto it — recorded as a `CandidateSuppressed` dispatch-ledger disposition (Operational, RET-3 Historical) citing the existing candidacy, never a silent drop (RAT-E8-D5).

## 7. Evidence

- `TestRATE8G1RelationshipDiscoveryProducesCandidate` — DC-1 over `TypeRelationshipEstablished` produces a lawful candidate with verbatim evidence and stamped digest. **PASS**
- `TestRATE8G2CorroborationDiscoveryProducesCandidate` — DC-2 over the F-2 route. **PASS**
- `TestRATE8G3AnomalyDiscoveryProducesCandidate` — DC-3. **PASS**
- `TestRATE8G4ConflictDiscoveryProducesCandidate` — DC-4. **PASS**
- `TestRATE8G8GovernanceIntakeProduced` — intake identity derives, disposition `Recorded`, clock-stamped. **PASS**
- `TestWSER8DiscoveryModel` — digest independent of the digest field. **PASS**
- `TestWSER8GuardDigestStamping` — handler-forged digest replaced; identical proposals produce identical candidates; stamped nomination replays. **PASS**
- `TestWSER8GuardSingleNominationPerProposal` — Discovery+ReEvaluation and Discovery+Maturity both refused `WS-E5-M1`. **PASS**
- `TestWSER8GuardNoSelfAuthorisingSource` — self-cited evidence refused at production, `WS-E8-E1`. **PASS**
- `TestWSER8GuardExplanationRequired` — blank explanation refused, `WS-E8-X1`. **PASS**
- `TestRATE8F1DiscoveryWithoutEvidence` — evidence-free nomination refused, nothing recorded. **PASS**
- `TestRATE8D5AlreadyDiscovered` — same category over the same subjects under a different trigger collapses with "already discovered" detail. **PASS**

*End of WS-E-8-D2.*
