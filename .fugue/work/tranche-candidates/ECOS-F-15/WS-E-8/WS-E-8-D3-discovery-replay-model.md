# WS-E-8-D3 — Discovery Replay Model

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-8-COMMISSION-01 (COMMISSIONED) §3 Scope (Discovery Replay); §6 Replay Identity; §7 deliverable D3; §7 invariants DI-2, DI-3 -->
<!-- Architectural basis: WS-E-3 ReplayCandidate re-derivation posture (accepted by disposition); RAT-E8-F6; WS-E8-R1; RC-1 -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation · **Milestone:** WS-E-8 Discovery Behaviour
- **Status:** CANDIDATE — implementation evidence attached, awaiting Authority review and disposition
- **Realisation:** `lattice/internal/stimulus/behaviour/candidate.go` (`ReplayCandidate` discovery fabrication checks) + `discovery.go` (`discoveryDigestViolation`, `discoveryViolations`) — rule of record `WS-E8-R1`
- **Architectural basis:** commission §6 — replay identity carried by every candidate; DI-2 — discovery must be replayable

---

## 1. Replay is a re-derivation, never a re-authorisation

`ReplayCandidate` re-derives a recorded discovery candidate from its own recorded lineage exactly as in WS-E-3: the trigger digest, candidate identity, intake identity and governance-intake disposition are all recomputed and any mismatch refuses. The replayed copy is an equivalent reconstruction with independently owned slices (`cloneDiscoveryNomination` deep-copies the evidence collection), so recorded and replayed candidates never alias handler state (RAT-E8-G5).

## 2. Fabrication refusals — the discovery battery

After the WS-E-3/WS-E-4/WS-E-5 checks, `ReplayCandidate` runs the discovery checks of record. A recorded nomination that no longer satisfies the discovery rules refuses as fabrication (RAT-E8-F6), in order:

1. **Category of record** — unknown category (`WS-E8-T1`), NotPermitted category (`WS-E8-P1`), basis-type mismatch (`WS-E8-T1`).
2. **Evidence floor** — no evidence, empty observation, missing source, or self-sourced evidence (`WS-E8-E1`).
3. **Explanation floor** — missing rationale (`WS-E8-X1`).
4. **Replay identity** — `discoveryDigestViolation`: empty or non-re-deriving digest (`WS-E8-R1`).

Every refusal is a typed ET-1 with the rule of record named and the detail citing RAT-E8-F6 — replay would fabricate the discovery. No refusal silently repairs, expands or re-authorises the nomination.

## 3. Lawful-expansion posture — deliberately absent

Unlike WS-E-5 (where lawful evidence expansion replays because identity is invariant to evidence content), discovery nominations have **no expansion carve-out**: the digest binds the full nomination content, so any post-recording content change — even the addition of lawful evidence — breaks the replay identity and refuses. Discovery evidence is a discovery of record; expansion is governance's act, not the runtime's.

## 4. Evidence

- `TestRATE8G5ReplayReproducesCandidate` — DeepEqual equivalent reconstruction; evidence slice independently owned. **PASS**
- `TestRATE8D3HistoricalReplay` — replay after later ledger activity reproduces the historical candidate exactly. **PASS**
- `TestRATE8D2ConflictingIndicators` — a candidate carrying unresolved conflicting indicators replays. **PASS**
- `TestRATE8F6ReplayFabricatesDiscovery` — full fabrication battery: unknown category `DC-9` → `WS-E8-T1`; lineage-consistent synthetic candidate with correct digest carrying NotPermitted DC-5 → `WS-E8-P1`; stripped evidence → `WS-E8-E1`; self-sourced evidence → `WS-E8-E1`; stripped explanation → `WS-E8-X1`; empty digest → `WS-E8-R1`; tampered digest → `WS-E8-R1`. **PASS**
- `TestWSER8GuardDigestStamping` — stamped nomination replays. **PASS**

## 5. Posture note for the review

The WS-E5 review recorded "lawful expansion" as an **implementation behaviour** rather than architecture. WS-E-8 deliberately does not inherit that posture: the discovery digest makes nomination content immutable at replay. If the Authority prefers the WS-E-5 posture for discovery, that is an Authority determination to record — the current implementation refuses, which is the conservative direction and satisfies DI-2 without expansion semantics.

*End of WS-E-8-D3.*
