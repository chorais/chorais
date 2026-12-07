# WS-E-5-D1 — Maturity Evidence Model

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-5-COMMISSION-01 (COMMISSIONED) §7, deliverable D1 -->
<!-- Architectural basis: WS-E-ARCHITECTURE-ADOPTION-01; WS-E-4-REVIEW-DISPOSITION-01; WS-E-3-D1/D2 packs (candidate machinery of record) -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation · **Milestone:** WS-E-5 Maturity Advancement Behaviour
- **Status:** CANDIDATE — implementation evidence attached, awaiting Authority acceptance gate (commission §15)
- **Realisation:** `lattice/internal/stimulus/behaviour/maturity.go` (`TriggerMA1`, `MaturityTriggerDetermination`, `MaturityEvidence`, `MaturityEvidenceKinds`)
- **Architectural basis:** commission §5 Core Principle — the runtime may conclude maturity *might* have increased, never *has*; only governance determines that. Commission §6 — no evidence source is self-authorising.

---

## 1. The trigger of record — MA-1

The commissioned maturity trigger is **MA-1 "Maturity Evidence Observed"**, carried over the F-4 Review family signal type `TypeMaturityEvidenceObserved`.

The determination of record is **computed from the doctrine registry (`family.AdoptedRegistry`) at package level** — never from a runtime's registry. A deployment registry cannot self-authorise the trigger, re-route its signal type or undershoot the doctrine family permission (`maturityDriftFindings` records any divergence as an architecture defect; `TestWSER5DriftRoutingReauthorisationRefused`, `TestWSER5DriftPermissionUndershootRefused` — both PASS).

| Field | Determination of record |
|---|---|
| `Trigger` | `MA-1` |
| `Stimulus` | Maturity Evidence Observed |
| `SignalType` | `TypeMaturityEvidenceObserved` |
| `FamilyID` | `F-4` (Review) |
| `Status` | `Permitted` — F-4 permits Candidate outcomes, so MA-1 deliveries may carry `MA-1` maturity nominations |

Provenance note: WS-E-4 proposed this stimulus without self-authorisation (RE-6 posture, proposed-not-commissioned for re-evaluation); WS-E-5 is the Authority's commissioning act for it as a **maturity** trigger. The two commissions remain distinct: a re-evaluation nomination over `TypeMaturityEvidenceObserved` is still refused (`WS-E4-T1` — `TestWSER5GuardMaturityTypeExclusivity`, PASS), and at most one commissioned nomination may be carried per proposal (`WS-E5-M1` — `TestWSER5GuardSingleNominationPerProposal`, PASS).

## 2. The evidence catalogue — ME-1..ME-5

The commissioned evidence kinds (commission §6), in commissioned order, returned verbatim by `MaturityEvidenceKinds()`:

| Kind | Name | Commission §6 model |
|---|---|---|
| `ME-1` | Usage Accumulation | utilisation observed against the subject |
| `ME-2` | Corroborating Evidence | independent observation agreeing with the subject |
| `ME-3` | Stability Duration | the subject has held stable over observed duration |
| `ME-4` | Re-Evaluation History | the subject's re-evaluation record (may be disconfirming) |
| `ME-5` | Governance Review History | the subject's governance review record |

The vocabulary is **closed**: an item carrying an unknown kind is refused (`WS-E5-M2` — `TestWSER5GuardUnknownEvidenceKindRefused`, PASS: `ME-9` refused).

## 3. The evidence item

`MaturityEvidence` records one collected input:

| Field | Rule |
|---|---|
| `Kind` | commissioned kind `ME-1`..`ME-5`; unknown kinds refused (`WS-E5-M2`) |
| `Detail` | the observation of record; non-empty (a bare claim is not evidence — `WS-E5-M2`) |
| `Source` | where the evidence was observed; non-empty and **external to the producing handler** — an item citing the handler's own delivery identity (`<signalType>#1`) is refused (no self-authorising evidence source, commission §6 — `TestWSER5GuardNoSelfAuthorisingSource`, PASS; replay-side `TestRATE5F5ReplayFabricatesMaturity` self-sourced sub-case, PASS) |
| `Disconfirming` | handler-recorded polarity: `false` (default) supports maturity; `true` records an indicator against maturity (e.g. an unresolved re-evaluation challenge). Both polarities are lawful evidence |

## 4. Polarity model — recorded, never resolved

An evidence item records an observation; it never resolves one (commission §6 ME-4/ME-5 are histories that may cut either way). The runtime's discipline:

- polarity is handler-recorded and replayed verbatim;
- conflicting indicators (mixed confirming/disconfirming collections) are **recorded verbatim and unresolved** as a declared disclosure — conflict resolution belongs to governance, never the runtime (RAT-E5-D2; `TestRATE5D2ConflictingIndicators`, PASS).

## 5. The evidence floor — WS-E5-M2

A maturity nomination carries **at least one lawful evidence item**. Maturity without evidence is refused, never concluded (RAT-E5-F1; `TestRATE5F1MaturityWithoutEvidence`, PASS). The floor is enforced identically at production, replay and audit because all three consume the same shared determination (`maturityViolations`) — eligibility, replay and audit cannot disagree.

Sparse evidence is *lawful but disclosed*: a single-item collection produces a declared disclosure (`sparse maturity evidence (single item) — candidacy is recorded; the corroboration posture is governance's to weigh`, RAT-E5-D1; `TestRATE5D1SparseEvidence`, PASS). The floor is the runtime's; corroboration weight is governance's.

## 6. No self-authorisation — the doctrine spine

Three layers, each independently evidenced:

1. **Trigger doctrine is package-level** — computed from `family.AdoptedRegistry()`, immune to runtime registry mutation (§1).
2. **Evidence sources are external** — the producing handler may never cite itself as an evidence source (`WS-E5-M2`).
3. **Posture is might-only** — the sole lawful nomination posture is `MaturityMightHaveIncreased` (D2 pack §5); a `MaturityHasIncreased` claim is refused at production and at replay (`TestRATE5F5ReplayFabricatesMaturity`, PASS).

No evidence source is self-authorising; no posture asserts a *has*; no registry can re-authorise a trigger.

*End of WS-E-5-D1.*
