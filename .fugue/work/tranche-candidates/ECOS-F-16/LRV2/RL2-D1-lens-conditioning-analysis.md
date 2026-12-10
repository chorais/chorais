# RL2-D1 — Lens Conditioning Analysis

**Programme:** ECOS-F:16 — Operationalisation, Applications & Successor Validation (Tranche-16)
**Workstream:** T16-W2 — LRV2, Operational Understanding Validation
**Commission of record:** AUTHORITY-ECOS-F-16-LRV2-LENS-REALISATION-02 (§3 Core Question; §4 LC-1..LC-5 Mandatory Investigation; §8 RL2-D1)
**Addendum of record:** AUTHORITY-ECOS-F-16-LRV2-LENS-REALISATION-02-ADDENDUM-01 (§3 RL2-P1 first phase; §4 RL2-X1 Boundary Analysis — "explain where influence currently terminates")
**Status: CANDIDATE — awaiting Authority disposition. Executor deliverable; never self-ACCEPTED.**
**Date:** 2026-12-10
**Investigation posture:** read-only, executed before any Go modification (RL-2 ADDENDUM-01 §2 fixed order — RL2-P1 precedes P2 realisation). Lattice HEAD at investigation time: `c071e980` (uncommitted working tree carries the accepted RL-1 realisation — disclosure of record: modified `cmd/lattice/main.go`, `cmd/lrv/main.go`, `internal/generation/echo.go`, `internal/generation/provider.go`; untracked `cmd/lattice/understand.go`, `internal/generation/lens_vocab_test.go`, `internal/lens/vocabulary.go`, `internal/lens/vocabulary_test.go`, `tests/descriptors/EX-LV1-{NOLENS,GOV,OP,PRES}.yaml` — the D-L3 realisation-boundary state accepted by DISPOSITION-01).

---

## 1. Purpose

RL-2 §4 directs five mandatory investigation areas before realisation:

- **LC-1** — the current conditioning pathway;
- **LC-2** — lens influence boundaries (where influence currently terminates);
- **LC-3** — lens influence opportunities;
- **LC-4** — perspective/lens interaction points;
- **LC-5** — governance visibility points.

This document records those findings with exact citations. RL2-D2 (companion
deliverable) records the placement determination over the same evidence. No
Go code was read into or modified by this analysis.

## 2. LC-1 — Current Conditioning Pathway

### 2.1 Construction (descriptor binding — harness surface)

`cmd/lrv/main.go:873–916` constructs the conditioned execution posture for
descriptor runs:

- **Confidence families** (`:860–872`): descriptor evidence records with a
  declared family are validated against the confidence-family vocabulary and
  keyed `FA-ASSERTION/asrt-lrv-<id>` — an unknown family is a typed CONFIDENCE
  FAILURE refusal.
- **Conditioning bundle** (`:887–895`): `DeclaredPerspective` (PI-1),
  `LensChain` (PI-2, the declared lens ids), `ReasoningQuestion` (PI-3),
  `PerspectiveExplanation` (PI-5), `EvidencePrioritisation` (PI-4, from the
  perspective binding's declared evidence or the full corpus),
  `ConfidenceFamilies`.
- **LV-1 vocabulary resolution** (`:899–916`): each declared lens id is loaded
  via `lens.Load` and the chain resolves through `lens.ResolveVocabulary`
  (`internal/lens/vocabulary.go:75`, the RL-1 D-L1 runtime placement); the
  resolved carriage is assigned `conditioning.LensVocabularies = vocab`
  (`:916`).

The operational surface `cmd/lattice/understand.go:137–171` constructs an
equivalent bundle directly over the declared estate (no descriptor:
prioritisation is the declared corpus in declared order; no confidence
families declared), resolving vocabulary through the identical runtime call
(`:158`).

### 2.2 Runtime carriage (internal/generation)

`generation.Conditioning` (`internal/generation/provider.go:77–122`) carries
PI-1..PI-5, `LensChain` (`:92`) and `LensVocabularies []lens.LensVocabulary`
(`:111–122`, the RL-1 LV-1 addition). `conditioned()` (`:128–131`) requires a
non-empty `DeclaredPerspective` — a present-but-perspective-less bundle is
refused by both providers. **Boundary note of record:** a lens-only
execution (lens chain without a driving perspective) cannot be constructed
today; lens conditioning rides perspective conditioning structurally.

### 2.3 Consumption (echo provider — deterministic path)

`EchoProvider.executeConditioned` (`internal/generation/echo.go:145–293`)
consumes the bundle:

- **PI-4 floors** (`:153–182`): the declared prioritisation is consumed
  exactly as declared; unadmitted or duplicated references are typed
  SELECTION FAILURE refusals.
- **Carriage disclosure** (`:202–208`): one `ReasoningTrace` line
  `"LV-1 lens vocabulary carriage: <lens> (terms…); …"` when any vocabulary
  is present.
- **Vocabulary notices** (`:227–241`): per admitted item, the declared basis
  of record (compound reference + declared selection explanation) is matched
  case-insensitively against the declared terms in declared order
  (`lensVocabularyNotices`, `:270–313`); the notice text is appended into
  `Finding.Statement` and `ProviderAssertionProposal.Statement`
  (`:243–259`, `" through lens vocabulary notice lens-X:term…"`, with the
  no-match absence disclosed `" with no declared lens vocabulary match"`).

### 2.4 Consumption (live LLM provider — transport path)

`cmd/lrv/provider_llm.go` `renderPrompt` (`:419–520`) appends the PC-02
conditioning block (PI-1, PI-2 lens chain, PI-3 question, PI-5 explanation,
family instruction; `:484–520`) and the salt line (`:522–528`).

**Finding of record (LV-LLM-1):** the live prompt **never renders
`cond.LensVocabularies`** — the field is referenced nowhere in
`provider_llm.go`. In live LLM executions the resolved lens vocabulary
carriage reaches the prompt at zero depth; lens influence in live runs is
currently confined to the lens-chain *names* inside the PI-2 line. This is a
superset of the disclosed RL-1 P-4 exception (live-transport prompt
rendering is harness code, `cmd/lrv/provider_llm.go`, echo path
runtime-clean): the vocabulary exists in the runtime carriage but the
transport never consumes it.

### 2.5 Disclosure surfaces

- **Journal input artefacts** (`cmd/lrv/main.go:1173–1181`): each
  vocabulary-carrying lens is disclosed as a `Lens Vocabulary` input
  artefact with its declared terms (harness surface; journals carry no
  statements — stage digests + J-4 artefacts only).
- **Event carriage:** `understandingevent.WithLensChain`
  (`internal/understandingevent/construct.go:189`) exists as a ratified
  constructor carrying `LensEntry` records (lens, version, position, flow
  type). **No runtime path calls it** (sole non-test reference is the
  constructor itself); `NewEvent` initialises `LensChain:
  []map[string]any{}` (`construct.go:119`). Goal carriage
  (`internal/generation/goal.go:76–88`) and strategy carriage
  (`internal/generation/strategy.go:115–143`) carry no lens field of any
  kind.

## 3. LC-2 — Where Lens Influence Currently Terminates

**Statement of record (RL2-X1 required):** lens vocabulary influence
currently **terminates at the provider result statement surface**.

- **Reached today:** `ReasoningTrace` (one carriage line), `Findings`
  (statement text), `ProposedAssertions` (statement text). All are strings
  inside `ProviderOutput`.
- **Not reached today (exhaustive):**
  - Finding/Proposal **Class** — derived from `req.Strategy.Vocabularies`
    (`echo.go:244`, `:251`), lens-independent;
  - Proposal **StatusRecommendation** — strategy vocabulary
    (`echo.go:252`), lens-independent;
  - Proposal **ConfidenceFamily** — declared confidence families
    (`echo.go:261–263`), lens-independent;
  - **Working set / weighted evaluation** — formed before generation
    (`perspective.FormInitialWorkingSet`, `EvaluateWorkingSet`); lens
    vocabulary never enters them;
  - **Evidence prioritisation / selection** — declared, not lens-derived;
  - **Proposal formation structure** (`GenerateProposals`,
    `internal/generation/proposal.go:164–262`) — the runtime extracts
    provider content verbatim (`:211`: "the provider content flows verbatim
    into the proposal estate") and validates class/status membership against
    the strategy vocabulary (`:221–231`); no lens input exists in the stage;
  - **Candidate formation** (`GenerateCandidates`,
    `internal/generation/candidate.go:258–403`) — `Content` is the proposal
    statement verbatim (`:379`), `Status` is the proposal status
    recommendation (`:380`); no lens input exists in the stage;
  - **Engram / Governance Handoff** (`engram.go`, `handoff.go:111–218`) —
    candidates carried verbatim; the handoff's lens visibility is the
    statement text embedded in candidate content and nothing else;
  - **Governance gates / RS-15 intake** — no lens-keyed surface exists; the
    only lens-adjacent governance floor is the reserved-governance-key
    refusal (`handoff.go:186–194`), which guards *against* provider-side
    governance claims, not lens influence.

**Consequence of record:** downstream stages (proposal → candidate → engram →
governance handoff) inherit lens influence **only as embedded statement
text**. The influence is real (RL1-D4 differential: all ten post-Lens stage
digests differ across arms — statement digests move with the vocabulary) but
it is *typographic*, not *structural*: no proposal field, candidate field,
lineage record, or governance intake field is lens-derived. RL-2's
conditioning-grade bridge must therefore add structured lens influence
reaching Understanding / Proposal / Candidate / Governance Intake formation
as declared inputs, within the ratified floors (AC-RL2-1..4).

## 4. LC-3 — Lens Influence Opportunities

Seam-level opportunities, consistent with the ratified architecture:

1. **Conditioning bundle extension** (`internal/generation/provider.go`):
   alongside `LensVocabularies`, carry lens-resolved conditioning dimensions
   — concept weighting, reasoning emphasis, domain salience, explanation
   emphasis — resolved by `internal/lens` from the declared lens records
   (RL-2 §6 requirement set), consumed exactly as declared (declared-order,
   fail-closed posture per the LV-1 precedent).
2. **Echo consumption into formation** (`internal/generation/echo.go`):
   convert vocabulary notices from statement suffixes into formation inputs —
   e.g. salience ordering over the declared basis, reasoning-emphasis lines
   in the reasoning trace, explanation-emphasis carriage in the `Explanation`
   field — all within the strategy-vocabulary floors (no re-classification:
   ADDENDUM-08 §4; class/status remain strategy-vocabulary members).
3. **Proposal/candidate lineage carriage**: the conditioning identity (digest
   of the resolved lens conditioning) can ride the ratified proposal /
   candidate carriages as disclosed, non-decision-surface keys — making
   AC-RL2-3/4 evidence structural rather than only digest-differential.
4. **Event lens-chain wiring**: populate the existing ratified
   `WithLensChain` constructor from runtime lens execution (position + flow
   type of record), restoring the handoff carriage's claimed
   `Event → Perspective → Lens → Result → …` reconstruction (AC-RS15-12)
   which is currently vacuous for the Lens leg (§2.5).
5. **Live transport carriage** (`cmd/lrv/provider_llm.go`): render the
   resolved lens vocabulary/conditioning into the PC-02 conditioning block so
   the LLV-1..LLV-5 live programme (ADDENDUM-01 §5) can demonstrate
   lens-driven meaning shifts at the provider (harness transport surface;
   placement per RL2-D2, D-L3 precedent disclosed).

## 5. LC-4 — Perspective / Lens Interaction Points

- **Chain input seam** (`internal/lens/execute.go:243–263`):
  `lens.Execute(provider, req, ws, exec, ev)` consumes the perspective
  stage outputs — Working Set, Execution, Weighted Evaluation — as
  read-only inputs; `lens.Synthesise(le, ev)` (`synthesis.go:158`) closes
  the chain over the eligibility estate and the weighted evaluation. Lens
  execution never writes back into perspective state ("condition, never a
  record", synthesis.go header).
- **Lineage pin** (`internal/generation/goal.go:76–88`): the goal carriage
  pins `Synthesis Digest` + `Execution Digest` + `Working Set Digest` —
  lens-chain lineage is pinned *into* goal lineage (RAT-RS11-F1 floors), so
  replay already distinguishes lens-armed executions at the digest level.
- **Conditioning declaration**: perspective (PI-1/PI-4/PI-5, families) and
  lens (PI-2 chain + LV-1 vocabularies) enter the same `Conditioning` bundle
  but from independent declaration sites; no lens input alters a perspective
  field and no perspective input alters a lens field.
- **Statement attribution**: in the echo path, finding/proposal statements
  interleave the declared perspective name and the lens vocabulary notice —
  both labelled (`under perspective X`, `through lens vocabulary notice
  lens-Y:term`), preserving AC-RL2-8 distinguishability.
- **Known disclosed artefact**: the perspective-naming delta in
  WorkingSet/WeightedEval digests (`workingset.go:463–474`) remains a
  perspective-side artefact, previously disclosed in RL1-D4; it does not
  interact with lens vocabulary (RL1-O1's pure differential — identical
  Goal/Strategy/WorkingSet across lens arms — is the method of record to
  keep lens influence separable).

## 6. LC-5 — Governance Visibility Points

| Surface | Lens visibility today | Mechanism |
|---|---|---|
| Understanding Event | Lens chain lineage **absent** | `WithLensChain` ratified but never invoked (construct.go:189; NewEvent default empty, :119) |
| Goal / Strategy carriage | none | goal.go:76–88, strategy.go:115–143 carry no lens field |
| Proposal estate | statement text only | proposal.go:211 verbatim extraction |
| Candidate estate | statement text only (Content), Status lens-independent | candidate.go:379–380 |
| Engram / Governance Handoff | statement text embedded in candidate content | handoff.go:26–64 (Engram verbatim, GI-3/GI-4) |
| Governance gates / RS-15 intake | none (no lens-keyed surface) | handoff.go:111–218 floors; reserved-key refusal :186–194 |
| Journal | LV-1 disclosure artefacts | cmd/lrv/main.go:1173–1181 (harness surface) |

**Finding of record:** governance intake currently receives lens influence
only through candidate statement text; the ratified lens-chain event carriage
exists but is unwired, so the handoff carriage's
`Event → Perspective → Lens → …` reconstruction claim (AC-RS15-12) has an
empty Lens leg in every recorded runtime event. RL-2's governance-visibility
opportunity (AC-RL2-4) is therefore partly a *wiring* gap, not only a
*semantics* gap.

## 7. Determination

1. The current conditioning pathway is **perspective-shaped with a
   vocabulary bolt-on**: lens vocabulary rides the PC-02 bundle as declared
   input but influences only statement text at the provider result surface
   (LC-2 terminus), and not at all in live transport prompts (§2.4).
2. The ratified floors already admit a conditioning-grade bridge without
   doctrine change: declared inputs, fail-closed consumption, verbatim
   carriage, no re-classification, no governance-side decision surfaces.
3. RL2-P2 shall realise the bridge per the placement determination of
   RL2-D2, with AC-RL2-1..4 evidenced as structured (not merely textual)
   influence, AC-RL2-8 preserved through the labelling and pure-differential
   method of record, and AC-RL2-5..7 (replayable/auditable/traceable)
   through the existing replay-pin and carriage machinery.

## 8. Stop-Condition Screen

RL-2 §9 stop conditions: influence indistinguishable from perspective
influence — **not triggered** (distinguishability machinery of record,
§5); influence untraceable — **not triggered** (goal-lineage pin + carriage
machinery exist); influence visible only inside cmd/lrv — **not triggered
for the runtime path** (internal/lens + internal/generation own the
semantics; the live-transport gap is disclosed as LV-LLM-1 and is a P2/P4
realisation item, not a hidden failure).

---

*Candidate of record for AUTHORITY-ECOS-F-16-LRV2-LENS-REALISATION-02 §8
RL2-D1. Never self-ACCEPTED; awaits Authority disposition.*
