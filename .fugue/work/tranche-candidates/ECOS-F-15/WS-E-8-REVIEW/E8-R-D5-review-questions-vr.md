# E8-R-D5 — Review Questions & Specific Review Requirements (E8-RQ-1..10, VR-1..VR-5)

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Act: AUTHORITY-ECOS-F-15-WS-E-8-REVIEW-01 (REVIEW EXECUTION AUTHORISED) §2, §5 -->
<!-- Review executor session; no authority act is created by this pack. The disposition remains the Authority's alone. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Review:** WS-E-8 Discovery Behaviour
- **Status:** CANDIDATE — review evidence attached, awaiting Authority disposition
- **Realisation reviewed:** `lattice/internal/stimulus/behaviour/discovery.go` + additive `candidate.go` wiring; all WS-E-8 packs; test battery 35/35 PASS (fresh run 2026-12-07)

---

## 1. Review questions (act §2)

- **E8-RQ-1 — Can discoveries be classified lawfully? YES.** The category vocabulary is closed over DC-1..DC-6 (commission §5) with doctrine-derived determinations computed once from `family.AdoptedRegistry()` — never runtime configuration. The production gate returns a determination only for a commissioned Permitted category whose bases include the delivered signal type; unknown categories refuse `WS-E8-T1` (`TestWSER8GuardUnknownCategoryRefused`, PASS), NotPermitted categories refuse `WS-E8-P1` (`TestRATE8I7ReplayDiscoveryCrossFamily`, PASS), and both drift directions refuse with architecture defects (`TestWSER8DriftRoutingReauthorisationRefused`, `TestWSER8DriftPermissionUndershootRefused`, PASS). Evidence: WS-E-8-D1 §2–4; rules `WS-E8-T1`, `WS-E8-P1`.
- **E8-RQ-2 — Can discoveries be generated lawfully? YES.** Candidacy is produced only through the commissioned production gate over the WS-E-3 derivation path, with the evidence floor (`WS-E8-E1` — F1, PASS), the explanation floor (`WS-E8-X1` — `TestWSER8GuardExplanationRequired`, PASS), the self-sourcing refusal (`TestWSER8GuardNoSelfAuthorisingSource`, PASS), single-nomination discipline (`WS-E5-M1` — `TestWSER8GuardSingleNominationPerProposal`, PASS) and the runtime-stamped replay identity (RC-1 — `TestWSER8GuardDigestStamping`, PASS) all enforced before any candidacy is recorded. All four commissioned Permitted categories produce lawful candidates (G1–G4, PASS); every refusal leaves nothing recorded.
- **E8-RQ-3 — Can discoveries explain themselves? YES.** The human-readable rationale is mandatory, non-empty, digest-bound and carried verbatim from proposal to record to replay (`TestRATE8G7ExplanationReconstructsRationale`, `TestRATE8I5CandidateExplanation`, PASS); a stripped explanation refuses as fabrication (F6, PASS). The rationale cannot be silently rewritten by the runtime, the handler, or a later replay (WS-E-8-D5 §3).
- **E8-RQ-4 — Can discoveries replay? YES.** `ReplayCandidate` re-derives the trigger digest, candidate identity, intake identity and governance-intake disposition from the recorded lineage; the replayed copy is a DeepEqual equivalent reconstruction with independently owned evidence slices (`TestRATE8G5ReplayReproducesCandidate`, PASS); historical replay after later ledger activity reproduces the candidate exactly (`TestRATE8D3HistoricalReplay`, PASS); conflicting-indicator candidacies replay (D2, PASS); the full fabrication battery refuses by name (F6, PASS).
- **E8-RQ-5 — Can discoveries audit? YES.** `AuditDiscovery` composes per-candidate conformance, doctrine-drift and catalogue findings in deterministic order; a lawful estate audits with zero defects (`TestRATE8G6AuditReconstructsCandidate`, `TestRATE8I4AuditCandidate`, PASS); sparse evidence and unresolved conflicting indicators are declared disclosures, never defects (D1/D2, PASS); registry drift surfaces as architecture defects (both drift tests, PASS).
- **E8-RQ-6 — Can discovery rationale be reconstructed? YES.** The rationale of record binds the replay digest (`discovery-explanation` within `deriveDiscoveryDigest`) and is reconstructable across the full chain — proposed explanation → recorded candidate → replayed candidate, all verbatim (`TestRATE8I5CandidateExplanation`, PASS; `TestRATE8G7ExplanationReconstructsRationale`, PASS). Post-hoc alteration is a detectable fabrication refusal (`WS-E8-R1`/`WS-E8-X1`; F6, PASS).
- **E8-RQ-7 — Can discovery candidates be governed without becoming governance? YES.** Candidacy terminates at governance intake: the intake identity derives from the candidate identity (RC-3 — `TestRATE8G8GovernanceIntakeProduced`, PASS), the intake disposition is `Recorded` with no decision of any kind (`TestRATE8I2CandidateGovernanceIntake`, PASS), and the candidate ledger refuses every state beyond GovernanceIntake/Recorded — including Promoted/Adopted for commissioned discovery nominations (`TestRATE8I6EvolutionConsumptionBoundary`, PASS). Governance decides; discovery only proposes.
- **E8-RQ-8 — Has lineage been preserved? YES.** RL-1 is enforced at dispatch (the triggering envelope carries the durable witness), at production (a lineage-free record refuses at the ledger — `TestRATE8F2CandidateWithoutLineage`, PASS) and the recorded candidate embeds the RL-1 witness with the full dispatch trace verified (`TestRATE8I1StimulusSignalHandlerCandidate`, PASS).
- **E8-RQ-9 — Have evidence boundaries been preserved? YES.** Evidence is mandatory (`WS-E8-E1` — F1, PASS), never self-authorising (self-cited sources refuse — `TestWSER8GuardNoSelfAuthorisingSource`, PASS), and polarity remains handler-observed and recorded: both polarities are lawful evidence, conflicting indicators are recorded verbatim and never resolved (D2, PASS), and sparse evidence is disclosed, never corrected (D1, PASS) — DI-1 and DI-5 held.
- **E8-RQ-10 — Has discovery remained subordinate to governance? YES.** Discovery never becomes knowledge (F3/F4/F5/I6 — the Review-only kind allow-list, the closed lifecycle and the refusal of governance metadata all PASS), never self-authorises doctrine (both drift tests and the cross-family refusal PASS), and Gate E (Governance Separation) blocks on boundary-rule defects by construction and reads READY (`TestWSER8ReadinessGates`, PASS). The runtime may discover and propose; it may never conclude (commission §2).

## 2. Specific review requirements (act §5)

### VR-1 — Does Nomination Carriage remain an acceptable architectural posture for Discovery? — **YES (acceptable, of record)**

The adopted F-7 Discovery Family prohibits Candidate outcomes (doctrine of record). Discovery candidacy therefore rides the candidacy-permitting families (F-2/F-4) via **nomination carriage** — exactly the WS-E-4/WS-E-5 precedent, both accepted by disposition. Three properties make the posture acceptable:

1. **Doctrine-disclosed, not hidden**: the posture is declared as the first scope disclosure of every `VerifyDiscovery` report (subject `Nomination Carriage`, rule `WS-E-1`) — visible to the Authority in every verification run, not buried in code.
2. **Runtime-inert**: the runtime observes and records the doctrine prohibition (DC-5/DC-6 remain NotPermitted and are never self-candidated); it cannot amend the registry — the amendment remains the Authority's act alone (AC-E4-9 posture; both drift tests refuse).
3. **Precedent of record**: WS-E-4 and WS-E-5 used the identical carriage and were accepted with the posture disclosed; discovery changes nothing structural about it.

If the Authority wishes F-7 to carry Candidate outcomes directly, that is a registry amendment — the Authority's act, never the runtime's.

### VR-2 — Is No Lawful Expansion the correct replay posture for Discovery? — **YES (correct — the conservative direction)**

The discovery digest binds the full nomination content (category, basis, explanation, every evidence item), so any post-recording content change — even the addition of lawful evidence — breaks the replay identity and refuses (`WS-E8-R1`; F6 battery, PASS). The posture is correct for three reasons:

1. **Discovery evidence is a discovery of record, not an accumulating posture.** WS-E-5's lawful expansion exists because maturity evidence accumulates over time and candidate identity is invariant to evidence content. A discovery is a point-in-time noticed observation: expanding it post-recording would change what the runtime claims to have discovered — which is governance's act (e.g. through re-evaluation), never the runtime's.
2. **The WS-E-5 review's own classification**: the WS-E-5 disposition recorded lawful expansion as an *implementation behaviour* rather than architecture (posture note WS-E-8-D3 §5). WS-E-8 deliberately does not inherit an implementation convenience into a domain where it would change the semantics of the artefact.
3. **Conservative direction**: the refusal posture satisfies DI-2 (discovery must be replayable — G5/D3, PASS) without expansion semantics; nothing replayable is lost. If the Authority prefers the WS-E-5 posture for discovery, that is an Authority determination to record — the current implementation refuses, and no evidence of record is degraded by refusing.

Recorded as finding F-1 (DISCLOSED ACCEPTABLE DIFFERENCE) in E8-R-D6 §1, with the posture note of record at WS-E-8-D3 §3/§5.

### VR-3 — Is the Discovery Explanation sufficiently strong for audit and governance review? — **YES (sufficient)**

The explanation satisfies every strength property the commission demands:

1. **Mandatory and enforced at both ends**: production refuses an empty rationale (`WS-E8-X1`; `TestWSER8GuardExplanationRequired`, PASS) and replay refuses a stripped one (F6, PASS) — no rationale-free discovery can ever exist or persist.
2. **Immutable of record**: the explanation binds the replay digest, so the rationale governance audits is exactly the rationale the producing handler recorded; any post-hoc alteration is a detectable fabrication refusal (F6, PASS).
3. **Reconstructable and attributable**: the rationale replays verbatim across proposal → record → replay (G7/I5, PASS) while never influencing candidate identity (RC-1; `TestWSER8GuardDigestStamping`, PASS) — governance can challenge the rationale of a candidate whose identity is independently derived.
4. **Audit-visible**: the per-candidate conformance pass re-checks the explanation floor on every recorded nomination; a lawful estate audits clean (G6/I4, PASS).

The commission's question — *can governance challenge the rationale?* — is answered affirmatively: governance reads the immutable rationale of record and challenges it through the intake, not through mutation.

### VR-4 — Do DC-5 and DC-6 remain correctly classified as NotPermitted? — **YES (correct, doctrine-determined)**

The classifications follow directly from the doctrine of record: DC-5 Trend Discovery's bases {KnowledgeAccessed, KnowledgeUtilised} route to **F-1**, and DC-6 Replay Discovery's bases {ReplayOutcomeAssigned, SignalReplayCompleted} route to **F-8** — both families prohibit Candidate outcomes in their adopted registries, and the determination rule (one prohibited basis makes the whole category NotPermitted) is applied uniformly. Three verifications hold:

1. The determinations are computed from `family.AdoptedRegistry()` — doctrine, not runtime preference; drift cannot re-authorise them (both drift tests, PASS).
2. The categories are observed and recorded, never self-candidated: the `VerifyDiscovery` scope disclosure "DC-5 / DC-6 Determinations" (`WS-E8-P1`) carries the prohibition into every verification report, and a DC-6 nomination over a lawful delivery refuses (`TestRATE8I7ReplayDiscoveryCrossFamily`, PASS).
3. Replay enforces the same boundary — a synthetic, lineage-consistent, correctly-digested DC-5 candidate still refuses as fabrication (F6, PASS).

If future doctrine amends F-1 or F-8 to permit Candidate outcomes, the determinations recompute from the amended registry — the classification machinery is already doctrine-following.

### VR-5 — Does the runtime prove Discovery ≠ Knowledge? — **YES (proven structurally, not by assertion)**

Three structural exclusions compose, each independently evidenced:

1. **Closed lifecycle**: the candidate status space is closed at two values beyond refusal — GovernanceIntake and Recorded — and the ledger refuses every further state outright, including for commissioned discovery nominations (RC-3; `TestRATE8I6EvolutionConsumptionBoundary`, PASS). There is no promotion path to mutate.
2. **Closed kind vocabulary**: the proposal kind allow-list admits `Review` only — a `Promote` kind refuses (RC-4; `TestRATE8F3CandidateSelfPromotes`, PASS) and assertion metadata refuses at production with the ledger refusing asserted lifecycle states (`TestRATE8F4DiscoveryBecomesAssertion`, PASS).
3. **No governance carriage**: governance metadata injected through any proposal path refuses (RC-4; `TestRATE8F5GovernanceMetadataInjected`, PASS) and the intake of record carries disposition `Recorded` with no decision (G8/I2, PASS).

Discovery terminates at candidacy; only governance moves a candidate beyond it (DI-4, DI-5, DI-6 all held).

*End of E8-R-D5.*
