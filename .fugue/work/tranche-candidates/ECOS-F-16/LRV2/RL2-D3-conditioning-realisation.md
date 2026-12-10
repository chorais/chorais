# RL2-D3 — Conditioning Realisation

**Programme:** ECOS-F:16 — Operationalisation, Applications & Successor Validation (Tranche-16)
**Workstream:** T16-W2 — LRV2, Operational Understanding Validation
**Commission of record:** AUTHORITY-ECOS-F-16-LRV2-LENS-REALISATION-02 (§3 Scope, §5 Design Constraint, §6 Conditioning Requirements, §7 Traceability, §11 Architecture Protection)
**Addendum of record:** AUTHORITY-ECOS-F-16-LRV2-LENS-REALISATION-02-ADDENDUM-01 (§2 fixed order — RL2-P2 after P1; §3 RL2-X2 Conditioning Mapping; §4 RL2-X4 Runtime Neutrality; §10 deliverable list)
**Status: CANDIDATE — awaiting Authority disposition. Executor deliverable; never self-ACCEPTED.**
**Date:** 2026-12-10
**Evidence posture:** P2 realisation executed per the RL2-D2 placement determination D-LC1..D-LC6. Lattice HEAD remains `c071e980` (G-11/G-12: no commits); the working tree now carries the RL-2 realisation on top of the accepted RL-1 realisation — both disclosed. RB-2 leg 1 complete: all modifications finished before any evidence capture; `go vet ./...` and `go test ./...` clean (48 packages ok, zero failures). All differential arms (DV-1..DV-5) will re-run from this modified tree under fresh write-once journal paths (RL2-D4).

---

## 1. Purpose

RL2-P2 realises the Lens Conditioning Bridge: the lens equivalent of PC-02 perspective conditioning. RL-1 proved lens *vocabulary* influences understanding (AC-RL-1..14, ACCEPTED); RL-2 proves the runtime can explain *what the lens changed and why* by carrying a declared conditioning projection from the FA-LENS records of record into understanding formation, proposal formation, candidate formation and governance intake, with the restored event Lens leg closing the LC-5 gap of record.

## 2. Realisation Inventory (what was implemented, where — per RL2-D2 D-LC1..D-LC6)

| Placement | Surface | Implementation of record |
|---|---|---|
| D-LC1 — lens semantics (runtime) | `internal/lens/conditioning.go` (**new file**) | `LensConditioning` (canonical projection struct, :61), `ResolveConditioning` (:96), `mappingKeys` (canonical mapping-key rendering), `ConditioningDigest` (:155 — pure, error-free SHA-256 via `writeDigestLine`) |
| D-LC2 — carriage extension (runtime) | `internal/generation/provider.go` | `Conditioning.LensConditionings` (:134, after `LensVocabularies`); `ProviderExecution.LensConditioningDigest` (:184, after `KnowledgeState`); `ExecuteProvider` resolves the digest only when `req.Conditioning` carries conditionings (:282–284); `providerExecutionDigest` conditional `lens-conditioning-digest` line immediately after `result-digest` (:320) |
| D-LC3 — consumption into formation (runtime) | `internal/generation/echo.go` | LV-2 trace block (:211–226): `"LV-2 lens conditioning carriage: "` per-lens `lensID (reasoning emphasis: …; domain salience: …; explanation emphasis: …)`; per-item `condNote` — `under lens conditioning salience …` / `with no lens conditioning salience match (absence disclosed)`; salience helper `lensConditioningSalience` (:349) — declared-concept match over the declared basis, ranked matched-count descending with declared-order stable tie-break; finding and proposal statement formats gain one `%s` immediately after the LV-1 `vocabNote` (empty note ⇒ byte-identical statements); LV-2 explanation disclosure (:305) |
| D-LC3 — structured carriage (runtime) | `internal/generation/proposal.go` | `DerivedAssertionProposal.LensConditioningDigest` (:76); literal wiring from the execution (:239); `proposalDigest` conditional `lens-conditioning-digest` line after `confidence-family`, before `evidence-ordinals` (:308) |
| D-LC3 — structured carriage (runtime) | `internal/generation/candidate.go` | `DerivedAssertionCandidate.LensConditioningDigest` (:114); literal wiring from the consumed proposal (:378); `candidateDigest` conditional `lens-conditioning-digest` line after `confidence-family`, before `understanding-event` (:452); `Carriage()` conditional `"Lens Conditioning Digest"` key (:180) |
| D-LC4 — binding (harness, lawful) | `cmd/lrv/main.go` | `loadedLenses` hoisted to function scope (:919–926): resolved whenever a lens chain is declared (read-only); vocab **and** conditioning resolved only when the run is conditioned and the chain is non-empty (:927–936) |
| D-LC4 — binding (operational surface) | `cmd/lattice/understand.go` | `lcond` resolution with fail-closed stderr branch (:163–166); conditioning literal gains `LensConditionings` (:172–179); stdout discloses `lens conditioning digest:` when carried (:196) |
| D-LC5 — live transport (harness, disclosed) | `cmd/lrv/provider_llm.go` | **LV-LLM-1 closed**: conditioning block renders `LV-1 Lens vocabulary carriage: {LV1_VOCABULARIES}` and `LV-2 Lens conditioning carriage: {LV2_CONDITIONINGS}` (:165–166); replacement loop renders the runtime-resolved carriages or a disclosed absence (:517–544) |
| D-LC6 — event carriage (runtime invocation of ratified constructor) | `cmd/lrv/main.go` | `WithLensChain` invoked (:1007–1029) for every run with a declared non-empty lens chain — `LensEntry{Lens, Version, Position, FlowType: "Serial"}` per stage, before `Complete` |

No `internal/understandingevent` code was modified: LC-5 closes by *invoking* the ratified `WithLensChain` constructor (register revision 18 standing rule: no new contract classes).

## 3. Canonical Projection Design (RL2-X2 Conditioning Mapping)

`LensConditioning` is a **canonical projection over the declared FA-LENS record**, vocabulary-gated:

| Carriage field | Declared source | Order discipline |
|---|---|---|
| `LensID` / `Version` | `Record.Id` / `Record.Version` | identity + version-pinned provenance (DG-07 DP-L10 posture) |
| `ReasoningEmphasis` | declared `Purpose`, verbatim (trimmed) | declared |
| `DomainSalience` | declared `Scope` mapping keys | canonically sorted |
| `ExplanationEmphasis` | declared `GovernanceRules` mapping keys | canonically sorted |
| `Concepts` | declared `Vocabulary` term identifiers | declared order, never re-ordered or de-duplicated |

**Vocabulary gating (binding rationale).** An entry is resolved **only** for a lens record carrying a declared `Vocabulary`. Rationale of record: the declared Vocabulary is the only per-lens varying declared surface in the corpus that evidences *intent to condition understanding*; a no-vocabulary lens (e.g. `lens-iv-elevate`, the structural posture of every recorded pre-RL-1 run) keeps that posture byte-identically (RL1 §11 architecture protection). Gating also preserves every recorded conditioned run: present conditioning without lens conditioning resolves an empty carriage ⇒ no LV-2 trace line, no `condNote`, no conditioning digest, no carriage key — asserted by `TestLV2_VocabularyOnlyByteIdentity` and `TestLV1_AbsentCarriageByteIdentity`.

**Declared-mapping disclosure.** The harness-crafted lens records (`craftLens`, `cmd/lrv/main.go:1419–1451`, untouched) declare `Scope = {"note": "Scope"}` and `GovernanceRules = {"note": "Governance Rules"}` for every lens in the corpus. The canonical projection therefore resolves `DomainSalience = ["note"]` and `ExplanationEmphasis = ["note"]` for every corpus lens. This is disclosed rather than filtered: filtering the `note` key would be an undeclared repair of the declared surface. Per-lens conditioning variation in the corpus arises from `Purpose` (ReasoningEmphasis) and `Vocabulary` (Concepts) — the declared surfaces that actually vary. The LV-2 trace and live prompts render these declared keys verbatim, so the disclosure is visible in every evidence artefact.

**Fail-closed posture.** Nil record, empty declared Purpose on a conditioning-carrying lens, a vocabulary reference typed outside `FA-LENS-VOCABULARY`, or an empty declared term is a **CONDITIONING FAILURE** (RL1 §13 wording pattern carried forward) — never repaired, defaulted or silently dropped. Vocabulary references are re-validated inside `ResolveConditioning` so the resolution is self-contained over the declared records alone.

**Digest.** `ConditioningDigest` digests every entry in declared order with lines `lens-conditioning-entry` (id␀version), `reasoning-emphasis`, `domain-salience` (␀-joined), `explanation-emphasis` (␀-joined), `concepts` (␀-joined). Pure and error-free; deterministic (UR-F3).

## 4. Digest-Line Placement & Byte-Identity Discipline

The digest functions are whitelist-style; every new field follows the ConfidenceFamily **"only when present"** pattern exactly:

| Digest | Line | Position | Conditional |
|---|---|---|---|
| `providerExecutionDigest` | `lens-conditioning-digest` | immediately after `result-digest` | only when `x.LensConditioningDigest != ""` |
| `proposalDigest` | `lens-conditioning-digest` | after `confidence-family`, before `evidence-ordinals` | only when carried |
| `candidateDigest` | `lens-conditioning-digest` | after `confidence-family`, before `understanding-event` | only when carried |
| `ProviderExecution.Carriage()` | `"Lens Conditioning Digest"` key | map built then conditionally keyed | only when carried |
| `DerivedAssertionCandidate.Carriage()` | `"Lens Conditioning Digest"` key | after the ConfidenceFamily conditional | only when carried |

The `Carriage()` maps were restructured from literals to build-then-conditional-key **specifically so the key is absent for unconditioned and vocabulary-only runs** — an always-present key would have shifted the event digests of the NoLens arms and broken the byte-identity posture of record. `proposalEstateDigest`/`candidateEstateDigest` are untouched (they digest per-item digests, which already carry the conditional line). **NoLens posture**: `lensIDs` empty ⇒ `loadedLenses` empty ⇒ no conditioning resolution, no event wiring ⇒ event and execution digests byte-identical to the recorded no-lens posture.

## 5. Event Wiring Scope (LC-5 Closure — disclosed scope boundary)

The restored Lens leg fires for **any** `lrv` run declaring a non-empty lens chain — not only conditioned runs — because the applied-lens chain of record is provenance independent of the conditioned posture. Consequences, disclosed:

- Conditioned lens arms' Understanding Event digests change versus every recorded lens run (expected and lawful: the ratified constructor was previously never invoked; this is the LC-5 gap closing, not an invariant break);
- NoLens arms (`lensIDs` empty) carry no chain and stay byte-identical;
- `craftLens` and `craftPerspective` are untouched; `LensEntry` validation (non-empty Lens+Version, `Position ≥ 0`, `FlowType` in the closed six-type set — `"Serial"` declared) is enforced by the ratified constructor;
- `cmd/lattice/understand.go` stops at RS-10 by design and does not construct events — no change there.

## 6. LV-LLM-1 Closure (live-transport disclosure)

The conditioning block now renders both runtime-resolved carriages verbatim, each as declared or as a disclosed absence (`(none declared — disclosed absence, never derived)`; empty declared Concepts render `(none declared)`). **Byte posture, disclosed:** conditioned prompts change bytes (new LV-1/LV-2 lines) — lawful only because every P4 live run executes under fresh capture-and-pin directories with a declared EXECUTION SALT; **unconditioned prompts never reach the conditioning block and remain byte-identical to every recorded run**.

## 7. Settled LV-2 Wording (of record for RL2-D4/D5 evidence)

- Trace line: `LV-2 lens conditioning carriage: <lensID> (reasoning emphasis: <Purpose>; domain salience: <keys, ", "-joined>; explanation emphasis: <keys, ", "-joined>)[; …]`
- Per-item matched note: ` under lens conditioning salience <lensID>:<matched concepts, "|"-joined>[; …]` — lenses ranked matched-count descending, declared order tie-break.
- Per-item absent note: ` with no lens conditioning salience match (absence disclosed)`.
- Explanation disclosure (verbatim): ` Lens conditioning carriage (LV-2): reasoning emphasis, domain salience, explanation emphasis and concept salience ranking entered generation as declared inputs — a conditioning, never a governance surface.`
- Statement formats: one `%s` inserted after the LV-1 `vocabNote` slot in both the finding and proposal statements; the note is `""` when no conditionings are carried, so the recorded statements are byte-identical.

## 8. Runtime-Neutrality Screen (RL2-X4 — code-level assertion; operational assertion follows in RL2-D4)

| Doctrine | Screen | Status at P2 close |
|---|---|---|
| Replay | Replay-path reconstruction untouched; new digest lines are conditional additions to digest **content**, not replay logic; `ReplayProposals`/`ReplayCandidates` reproduce conditioned estates (asserted by `TestLV2_CarriedThroughProposalAndCandidateEstates`) | Asserted at code level; DV confirmation in RL2-D4 |
| Recovery | No recovery surface touched; no file outside the inventory of §2 modified | Asserted (working-tree diff of record) |
| Governance | No governance-decision surface gains a lens key; the conditioning digest rides provenance-grade carriage keys; reserved-governance-key refusal untouched; Provider ≠ Authority preserved | Asserted at code level |
| Evidence lineage | No contract classes introduced (register revision 18); `WithLensChain` invoked, not extended; evidence-record shapes untouched | Asserted |

## 9. Verification Record (RB-2 leg 1)

- `go vet ./...` — clean.
- `go test ./...` — 48 packages ok, zero failures, including the new suites `internal/lens/conditioning_test.go` (determinism, canonical projection, vocabulary gating, fail-closed refusals, digest stability/divergence) and `internal/generation/lens_conditioning_test.go` (vocabulary-only byte-identity, LV-2 digest divergence + trace/explanation disclosure, salience ranking, carriage key, estate carry + replay).
- HEAD unchanged: `c071e980301bc976b4f409ac5c6687bd75deff5f` (no commits — G-11/G-12). All P3 arms will re-run from this tree; no arm mixes pre-/post-modification digests.

## 10. Traceability

Feeds RL2-D4 (DV-1..DV-5 differential evidence under the RB-2 protocol — fresh write-once journal paths under `tests/results/ECOS/…/LRV2-RL2/run-01/`), RL2-D5 (LLV-1..LLV-5), RL2-D6 (AC-RL2-1..11 assessment), RTM-LRV2-8 + LRV2-D9 Row 6 + CEM proposed rows (D5/D6 cycle). Architecture protection holds: no Replay/Recovery/Governance/Evidence-Lineage doctrine surface touched (RL-2 §11); no contract classes introduced.

---

*Candidate of record for AUTHORITY-ECOS-F-16-LRV2-LENS-REALISATION-02-ADDENDUM-01 §10 RL2-D3. Never self-ACCEPTED; awaits Authority disposition.*
