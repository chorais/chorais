# WS-E-8-D5 — Discovery Explanation Model

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-8-COMMISSION-01 (COMMISSIONED) §6 (a human-readable explanation: "Why was this discovered?"); §7 deliverable D5; §14 review questions -->
<!-- Architectural basis: DI-5 (discovery may suggest, may never conclude); WS-E8-X1; RAT-E8-I5 -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation · **Milestone:** WS-E-8 Discovery Behaviour
- **Status:** CANDIDATE — implementation evidence attached, awaiting Authority review and disposition
- **Realisation:** `lattice/internal/stimulus/behaviour/discovery.go` (`DiscoveryNomination.Explanation`, explanation floor in `discoveryViolations`) + `candidate.go` (verbatim carriage and replay)
- **Architectural basis:** commission §6 mandatory candidate field; §14 — "Why did it think it discovered it? Can the rationale replay?"

---

## 1. The explanation floor

Every discovery nomination carries a mandatory, non-empty, human-readable `Explanation` — the answer to "Why was this discovered?". A whitespace-only explanation refuses at production (`WS-E8-X1`) before any candidacy is recorded; nothing is recorded on refusal.

## 2. Verbatim carriage and replay

The explanation is handler-supplied context: it never influences the candidate identity (RC-1), but it does bind the replay identity — the digest covers `discovery-explanation` (plus category, basis and every evidence item). The recorded candidate carries the explanation verbatim; replay reproduces it verbatim; a nomination stripped of its explanation refuses as fabrication (`WS-E8-X1`; RAT-E8-F6).

## 3. Governance can challenge the rationale

Because the explanation binds the digest, the rationale of record is immutable: governance auditing a discovery candidate reads exactly the rationale the producing handler recorded, and any post-hoc alteration is a detectable fabrication refusal. The rationale cannot be silently rewritten by the runtime, the handler, or a later replay.

## 4. Evidence

- `TestRATE8G7ExplanationReconstructsRationale` — proposed explanation carried verbatim at production and reproduced verbatim at replay. **PASS**
- `TestRATE8I5CandidateExplanation` — rationale reconstructable from proposal → record → replay. **PASS**
- `TestWSER8GuardExplanationRequired` — blank explanation refused at production, `WS-E8-X1`, nothing recorded. **PASS**
- `TestRATE8F6ReplayFabricatesDiscovery` — stripped explanation refused at replay, `WS-E8-X1`. **PASS**

*End of WS-E-8-D5.*
