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
# RL2-D2 — Runtime Placement Analysis

**Programme:** ECOS-F:16 — Operationalisation, Applications & Successor Validation (Tranche-16)
**Workstream:** T16-W2 — LRV2, Operational Understanding Validation
**Commission of record:** AUTHORITY-ECOS-F-16-LRV2-LENS-REALISATION-02 (§5 Design Constraint — no cmd/lrv-only behaviour; §7 Traceability)
**Addendum of record:** AUTHORITY-ECOS-F-16-LRV2-LENS-REALISATION-02-ADDENDUM-01 (§2 fixed order — RL2-P1 before P2; §3 RL2-X1 Boundary Analysis / RL2-X2 Conditioning Mapping / RL2-X4 Runtime Neutrality)
**Status: CANDIDATE — awaiting Authority disposition. Executor deliverable; never self-ACCEPTED.**
**Date:** 2026-12-10
**Evidence posture:** placement determination over the read-only findings of RL2-D1 (filed CANDIDATE, same directory, same session). Lattice HEAD at analysis time: `c071e980` (uncommitted working tree carries the accepted RL-1 realisation — disclosure of record unchanged from RL2-D1 line 9). No Go modification has occurred in the RL-2 execution window.

---

## 1. Purpose

RL-2 §5 prohibits lens behaviour "implemented solely inside cmd/lrv"; ADDENDUM-01 §3 (RL2-X1) requires the boundary analysis to state where lens influence currently terminates, and §4 (RL2-X4) requires runtime neutrality of the realisation. RL2-D1 established the evidence base (LC-1 pathway, LC-2 terminus, LC-3 opportunities, LC-4 interaction points, LC-5 governance visibility). This document records the **placement determination** for the RL2-P2 realisation: where each conditioning-grade lens behaviour must live so it is usable by LRV, LRV2, WS-G and future runtime surfaces equally — and the neutrality screen the realisation must satisfy.

## 2. Placement Inventory (state of record, from RL2-D1)

| Concern | Location today | Classification (RL2-D1) |
|---|---|---|
| Lens vocabulary resolution (`ResolveVocabulary`, RL-1 D-L1) | `internal/lens/vocabulary.go` | **Runtime** |
| Conditioning bundle type incl. `LensVocabularies` (RL-1 D-L2) | `internal/generation/provider.go:77–122` | **Runtime** |
| Echo conditioning consumption (statements, notices, carriage) | `internal/generation/echo.go:145–293` | **Runtime** |
| Descriptor conditioning construction (PI-1..PI-5 + chain binding) | `cmd/lrv/main.go:873–916` | **Harness** (lawful binding role) |
| Operational-surface conditioning construction | `cmd/lattice/understand.go:137–171` | **Harness** (operational command wiring; runtime imports only — file header + imports verified) |
| Live-transport prompt construction | `cmd/lrv/provider_llm.go:419–520` | **Harness** (P-4 disclosed posture, RL1-D2 §4) |
| **Live-transport lens-vocabulary rendering** | **absent** (LV-LLM-1: zero `LensVocabularies` references in `provider_llm.go` — verified this session) | **Gap of record** |
| Event lens-chain carriage (`WithLensChain`) | `internal/understandingevent/construct.go:189` — ratified, **never invoked** by any runtime path | **Unwired of record** |
| Proposal / candidate / engram / handoff lens inputs | none (statement text only) — `proposal.go:164–262`, `candidate.go:258–403`, `handoff.go:111–218` | **Terminus surface (LC-2)** |

## 3. Placement Determination

**D-LC1. Lens conditioning semantics → `internal/lens` (runtime).**
Everything that *interprets a lens* — what a lens notices, its concept weighting, reasoning emphasis, domain salience, explanation emphasis (RL-2 §6 set) — is lens semantics and must resolve through `internal/lens` machinery, extending the RL-1 D-L1 placement (`ResolveVocabulary`). The declared FA-LENS / FA-LENS-VOCABULARY record surfaces are the inputs; resolution produces a runtime-resolved conditioning structure consumable by any provider or surface. No resolution logic may live in `cmd/lrv` or `cmd/lattice`.

**D-LC2. Conditioning carriage extension → `internal/generation/provider.go` (runtime).**
The conditioning-grade bridge extends `generation.Conditioning` additively (the RL-1 D-L2 pattern): alongside `LensVocabularies`, carry the lens-resolved conditioning dimensions of D-LC1. Optional-means-optional is preserved: a nil Conditioning remains the unconditioned posture byte-identical to every recorded run; a present Conditioning without lens fields remains the PC-02 posture byte-identical to every recorded conditioned run; a present Conditioning with vocabulary-only fields remains the RL-1 LV-1 posture byte-identical to every recorded RL-1 run.

**D-LC3. Consumption into formation → `internal/generation` (runtime).**
Where lens conditioning changes *formation* — salience ordering over the declared basis, reasoning-emphasis trace lines, explanation-emphasis carriage, and any structured lens key riding proposal/candidate carriages — the consumption code belongs in `internal/generation` (echo provider and the proposal/candidate construction paths it feeds), converting the LC-2 typographic terminus into structured influence. Floors of record: consumption is declared-input, declared-order, fail-closed (LV-1 precedent); **no re-classification** — Finding/Proposal Class and StatusRecommendation remain strategy-vocabulary members (ADDENDUM-08 §4); confidence families remain declared-family-keyed; the reserved-governance-key refusal (`handoff.go:186–194`) is untouched (Provider ≠ Authority).

**D-LC4. Binding remains harness (`cmd/lrv` + `cmd/lattice/understand.go`) — lawful.**
Constructing the bundle from descriptor/declared estate data is binding, not semantics: `cmd/lrv/main.go:873–916` and `cmd/lattice/understand.go:137–171` stay as the two declaration sites, both resolving through the identical runtime calls (D-LC1/D-LC2). This preserves the RL1-O1 posture: `lattice understand` remains the non-LRV operational validation path and `lrv` the clean-room comparison environment (REALIGNMENT-01 §7/§8).

**D-LC5. Live-transport rendering stays in `cmd/lrv/provider_llm.go` — disclosed, and must now render vocabulary (LV-LLM-1 closure).**
Per the RL1-D2 D-L3/P-4 precedent, live-prompt rendering is harness transport code and is **not relocated in RL-2**. However, the placement finding of record (LV-LLM-1: the transport never renders `cond.LensVocabularies`) must be closed in P2 — otherwise the LLV-1..LLV-5 live programme cannot exercise lens influence at the provider at all. The fix is additive rendering of the runtime-resolved vocabulary/conditioning into the existing PC-02 conditioning block; no lens semantics move into the transport. The P-4 disclosure is thereby narrowed (vocabulary now flows on the live path) but the placement classification (harness transport) is unchanged and remains a disclosed posture carried to RL2-D6.

**D-LC6. Event/handoff carriage via ratified constructors — no new contract classes.**
Standing rule of record (register revision 18): **no new contract classes** are introduced. The unwired event lens-chain leg (LC-5: `WithLensChain` ratified at `construct.go:189`, never invoked) is closed by *invoking the existing ratified constructor* from the runtime generation path — populating position + flow type of record — not by extending contract surfaces. Goal/strategy carriage remains lens-free at the field level; lens conditioning identity rides existing disclosed carriage mechanisms (digest keys), keeping governance intake lens-visible through candidate content plus the restored event Lens leg, within the ratified handoff floors. This restores the AC-RS15-12 `Event → Perspective → Lens → Result` reconstruction claim that RL2-D1 found vacuous.

## 4. Runtime-Neutrality Screen (RL2-X4, pre-realisation)

The realisation shall satisfy all of the following before evidence capture; violations are P2 stop conditions:

| Doctrine | Screen | Status |
|---|---|---|
| Replay | No replay-path, digest, or lineage-reconstruction change; lens conditioning enters as declared input consumed verbatim; replay pins (goal-lineage Synthesis/Execution/WorkingSet digests, `goal.go:76–88`) untouched | To be asserted in RL2-D4 |
| Recovery | Recovery doctrine surfaces untouched; no recovery-path lens input | To be asserted in RL2-D4 |
| Governance | No governance-side decision surface gains a lens key; reserved-governance-key refusal intact (`handoff.go:186–194`); governance intake receives lens influence only as declared carriage + restored event Lens leg | To be asserted in RL2-D4 |
| Evidence lineage | No evidence-record shape change; contract surfaces untouched (D-LC6); journals carry no statements (stage digests + artefacts only) | To be asserted in RL2-D4 |

## 5. Usability Matrix (RL-2 §5 constraint)

| Consumer | Reaches the seam? | Mechanism |
|---|---|---|
| LRV (clean-room harness) | Yes | Descriptor binding → `cmd/lrv/main.go:873–916` → runtime calls |
| LRV2 (operational validation) | Yes | Declared estate → `cmd/lattice/understand.go:137–171` → identical runtime calls |
| WS-G / future operational surfaces | Yes | Any surface imports `internal/lens` + `internal/generation` and resolves/consumes the same conditioning bridge — no harness dependency (D-LC1..D-LC3) |
| Live transport | Yes after LV-LLM-1 closure | Harness rendering of runtime-resolved vocabulary (D-LC5, disclosed placement) |

No consumer reaches lens conditioning semantics through `cmd/lrv`; the harness binds, the runtime owns. This is the AC-RL-10/AC-RL2-9 placement posture carried into RL-2.

## 6. RB-2 Implications (Realisation Boundary)

Any Go modification in P2 (expected: `internal/lens`, `internal/generation/provider.go`, `internal/generation/echo.go`, `internal/generation/proposal.go` and/or `candidate.go` carriage, `internal/understandingevent` invocation, `cmd/lrv/main.go` + `cmd/lattice/understand.go` binding extension, `cmd/lrv/provider_llm.go` rendering) triggers the RB-2 protocol of record before any evidence run:

1. All modifications complete **before** evidence capture (no mid-scenario modification — ADDENDUM-02 §7);
2. `go vet ./...` and `go test ./...` clean;
3. All differential arms (DV-1..DV-5) re-run from the modified tree — **no arm may mix pre- and post-modification digests**;
4. New HEAD recorded in the evidence pack (HEAD `c071e980` remains of record only for the pre-modification P1 filings RL2-D1/D2);
5. Evidence roots: **new write-once journal paths** under a fresh `LRV2-RL2/` run directory (RL-1 evidence roots frozen).

## 7. Failure-Condition Check (RL-2 §9 / ADDENDUM-01 §9)

| Condition | Status under this placement |
|---|---|
| Lens influence exists only inside `cmd/lrv` | **Avoided** — semantics/consumption in `internal/lens` + `internal/generation` (D-LC1..D-LC3); exercised through `lattice understand` as well as `lrv` |
| Lens influence cannot be distinguished from perspective influence | **Avoided** — labelling + RL1-O1 pure-differential method of record (RL2-D1 §5); placement adds no perspective-side change |
| Lens influence exists but cannot be traced | **Avoided** — declared-order consumption, digest carriage, restored event Lens leg (D-LC6), replay pins intact |

## 8. Traceability

Feeds RL2-D3 (realisation follows D-LC1..D-LC6 placements and the §4 neutrality screen), RL2-D4 (DV-1..DV-5 evidence under the §6 RB-2 protocol), RL2-D5 (LLV-1..LLV-5 live evidence under D-LC5), RL2-D6 (AC-RL2-1..11 assessment), RTM-LRV2-8 + LRV2-D9 Row 6 + CEM proposed rows (D5/D6 cycle, RL-1 pattern). Architecture protection holds: no Replay/Recovery/Governance/Evidence-Lineage doctrine surface touched (RL-2 §11); no contract classes introduced (register revision 18 standing rule).

---

*Candidate of record for AUTHORITY-ECOS-F-16-LRV2-LENS-REALISATION-02-ADDENDUM-01 §10 RL2-D2. Never self-ACCEPTED; awaits Authority disposition.*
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
# RL2-D4 — Deterministic Differential Evidence

**Programme:** ECOS-F:16 — Operationalisation, Applications & Successor Validation (Tranche-16)
**Workstream:** T16-W2 — LRV2, Operational Understanding Validation
**Commission of record:** AUTHORITY-ECOS-F-16-LRV2-LENS-REALISATION-02 (§4 Mandatory Investigation LC-1..LC-5, §8 Deliverables, §9 Acceptance Criteria, §10 Quantitative Thresholds, §11 Architecture Protection, §12 Completion Gate)
**Addendum of record:** AUTHORITY-ECOS-F-16-LRV2-LENS-REALISATION-02-ADDENDUM-01 (§2 fixed order — RL2-P3 after P2; §3 RL2-X5 Differential Evidence; §4 Deterministic Validation Set DV-1..DV-5; §7 Acceptance Criteria AC-RL2-1..11; §8 Thresholds TD-RL2-1..5; §9 Stop Conditions)
**Status: CANDIDATE — awaiting Authority disposition. Executor deliverable; never self-ACCEPTED.**
**Date:** 2026-12-10
**Evidence posture:** All five DV arms re-run from the single modified tree of record (Lattice HEAD `c071e980`, uncommitted RL-1 + RL-2 realisation — G-11/G-12: no commits) after RB-2 leg 1 (`go vet ./...` clean; `go test ./...` 48 packages ok). No mixed digests: every digest in this filing was produced by the same working tree. All journals are fresh write-once paths under `tests/results/ECOS/ECOS-F/Tranche-16-Operationalisation-Validation/LRV2-RL2/run-01/` — the RL-1 roots (`…/LRV2-RL1/run-01/`) remain frozen and untouched.

---

## 1. Purpose

RL2-P3 is the Deterministic Differential Validation phase of RL-2 (ADDENDUM-01 §2: no phase may be skipped). RL2-D3 realised the conditioning bridge; RL2-D4 evidences that the realised bridge is **operationally influential and deterministic**: for the same declared corpus subject, perspective, binding and question set, changing only the lens chain changes the conditioning carriage, the understanding formation, the proposal estate, the candidate estate and the governance intake — and every effect is traceable, replayable and auditable (AC-RL2-1..9; TD-RL2-1..4).

## 2. Run Design of Record

Five arms; the single operative structural delta across the arms is the declared lens chain (ADDENDUM-01 §4: same corpus subject, changing only the lens):

| Arm | DV | Descriptor | Declared lens chain |
|---|---|---|---|
| nolens | DV-1 | `tests/descriptors/EX-LV1-NOLENS.yaml` | *(empty — baseline)* |
| gov | DV-2 | `tests/descriptors/EX-LV1-GOV.yaml` | `lens-governance` |
| op | DV-3 | `tests/descriptors/EX-LV1-OP.yaml` | `lens-operational` |
| pres | DV-4 | `tests/descriptors/EX-LV1-PRES.yaml` | `lens-preservation` |
| disc | DV-5 | `tests/descriptors/EX-RL2-DISC.yaml` (**new descriptor of record**) | `lens-discovery` |

- DV-1..DV-4 reuse the RL-1 `EX-LV1-*` descriptors **byte-unchanged** (file sha256s re-verified identical to the RL-1 recorded values: `30ab86b1…`, `6239abc9…`, `fa99a2e4…`, `213f7dba…`).
- DV-5 uses the new descriptor `EX-RL2-DISC` (sha256 `8f6993b3569f194a9fcbe859afbfb0a5ae7a330fb10ca06e760af114fa407c8f`; harness canonical descriptor digest `c7cd41d6c25f77b6aea6fabafc47b1a72e7af39cb5b0854405c61c1028a0ebcc`). **Design of record:** corpus, perspective, binding and question are byte-identical to the EX-LV1 arms; only `id`, `title`, `purpose` and `lenses` differ. No declared record of this corpus carries a discovery-vocabulary stem (traversal, collection, navigation, discovery, path), so the deterministic prediction of record for DV-5 is: full LV-1 + LV-2 carriage with **absence-disclosed salience on every item** — the NEUTRAL-POSTURE-01 corpus design extended to the whole estate. This posture was declared in the descriptor itself before execution.
- Provider: `generation-echo v1` (deterministic echo of record; BS-5 disclosed posture). Execution posture: `-descriptor … -multi-perspective` (descriptor-driven, single declared perspective `lens-observer`).
- No stop condition triggered (ADDENDUM-01 §9): lens influence remained distinguishable from perspective influence; every influence traced; influence visible outside `cmd/lrv` (§5 surface captures below).

## 3. Evidence Inventory (write-once paths, sha256, harness digests)

Journals (per arm: `journal-lens-observer.yaml` + comparative report `journal-perspectives.yaml`), all under `tests/results/ECOS/ECOS-F/Tranche-16-Operationalisation-Validation/LRV2-RL2/run-01/dv1-differential/`:

| Arm | Journal sha256 | Harness journal digest | Harness descriptor digest |
|---|---|---|---|
| nolens | `59fdf83ecd960f4be46d66e15f0f4cc7a5468bb0dc187cd325bba8620d98d564` | `1acd72be58ebbea9665953051ef5be0c86e293a6044084b80dae9e815853145a` | `6c38d34e3843aaaa96058a2d51a81e26147e6f794d9b67253cca9e6bee54e48a` |
| gov | `5d7fc693cf0d2aab1dd11f42a825601b53453484a3cc5100ca17fd55154d7989` | `748b1cb98feb623d21927e8506d0acc4222c2cd53a1aed025ff3bcf7f0361029` | `3690d6c9fd56d0569f1d61a339c8f099aab75f0021a1607628f78a60bd61a1e5` |
| op | `64d26a5b223384288655a6230f9d82392ed05fd110596d5b62917155656ea212` | `63207c0495fd971a7445816381b498340a56a647bbcab1670a0fca2bad6b838b` | `499b971e22aeb6c89e9710b66e95c46f9161a75ef6d8f80207bdb9baa4fb364b` |
| pres | `88a209d98baa10f4ce03b3cf4c442a5630d4905f7d2ee65e5f6808a1dc76250c` | `9ea314e99c05cbfb5cffb27ee5a9f81971fd20cbc15d7b58f1479b3ce978edf9` | `d03a87f3523030b6630cc591f1a3f35cd32517557245775afd4d6beb5d3322a3` |
| disc | `53919f0fe6a56d989907fa212616aea64724198c3a8159b34f0924dd2514941c` | `4ee8119f19ff82fa0459b20728c67d122878cc8617bcac573701f29b5ff8457e` | `c7cd41d6c25f77b6aea6fabafc47b1a72e7af39cb5b0854405c61c1028a0ebcc` |

Comparative report sha256s: nolens `9410da16…`, gov `72390bfc…`, op `b9665e0c…`, pres `0f38d7f9…`, disc `5d63646f…` (all verified `Identical` across every comparative dimension per arm).

Harness vs file digests are recorded separately (harness canonical stage digests ≠ raw file sha256), per the established disclosure discipline.

## 4. Stage Digest Table (harness canonical stage digests, 16-char prefixes; full values in the journals)

| Stage | nolens | gov | op | pres | disc |
|---|---|---|---|---|---|
| Perspective | `512c49daa9fe5a1e` | `b43e6264b2fe4924` | `fa5bd1b8186d2204` | `7b0799bbe23de9e8` | `17806e1d9a31c059` |
| Working Set | `13dca9966e98c083` | `fb5223570471f076` | `f7e505f57d955db6` | `a793d086da26c055` | `8921b150639c985a` |
| Weighted Evaluation | `886233c7547af52e` | `bae474c8fde8528c` | `9dc4df756f2d8a1b` | `80928b6866bd6b29` | `e6a59b54ee8e0089` |
| Lens | `57133ec86e4ba5fe` | `f6c8146f48e2bd24` | `66fb0acc4beeb8b7` | `e5065e1e0b4d4c42` | `768b179111a1f922` |
| Interpretive Eligibility Set | `4b68213b2cc0c38c` | `14ae2799f05c8c2c` | `b433bc3446519013` | `fe4f29aa45883fe5` | `86dad4597ef8bf92` |
| Interpretive Synthesis | `142957a0ca625e68` | `050ca49b6f233fe4` | `aa097354494b9828` | `494724b644af212c` | `9f1119f38eb9ab46` |
| Reasoning Goal | `df0596688c8f1fc9` | `9a082e2352cbc424` | `c5edc53657ef6ec0` | `cdeea75986d085a4` | `71370e3fb55b7c8c` |
| Understanding Strategy | `dc650343cadf4c0f` | `31220a8d714ae7ad` | `c42860fb049b3239` | `3254dffb4e2db9ab` | `f55877c740c0b6d5` |
| Result | `8d1835309772788e` | `018c553a5fb2f5a8` | `8b1106abc716f04d` | `f4c8f3fd7d5e2f94` | `5a7e65f10f362a63` |
| Event | `63055f8a90be3e39` | `e847f308c98d0cdd` | `03cadaa37a3304a3` | `6bf447a60be943c0` | `bc2aed365f2605bd` |
| Proposal | `2f1fbc430b8fb7d4` | `efc3467099f61fe2` | `7c1530c90c2acfae` | `dc5aad99c9ffa76b` | `a4258b5e1b1b07a2` |
| Candidate | `9cb7468d07aad639` | `ade63a7080eea647` | `f861649990bb39b6` | `4b703f42fe2640fa` | `e8b7e486ca0633a0` |
| Engram | `a620f32c6cdcff9b` | `7ae6e1d3f6b24aa6` | `a8cc3dc938c6a5ef` | `3ad02816d8813e5e` | `3596a3997a80f45e` |
| Governance | `f9c6a5b8f42519c9` | `ae949cb141a7beeb` | `19ab4de7c42cee15` | `45b93bb2b365e7bb` | `6c78c1f3a57e9c0d` |

Per-arm counts of record: 11 replay entries · 7 proposals · 7 candidates · 0 raised citations (every arm).

## 5. Verification Record

**V1 — DV-1 byte-identity (byte-identity law, runtime level).** All 13 recorded stage digests of the DV-1 nolens arm are **byte-identical** to the RL-1 recorded NOLENS arm (verified programmatically against `LRV2-RL1/run-01/lv1-d4-differential/differential-analysis.yaml`), and the DV-1 journal digest `1acd72be…` equals the RL-1 recorded journal digest. The RL-2 realisation left the no-lens runtime posture untouched: no LV lines, no conditioning digest line, no carriage key, unchanged digests — the AC-RL2-8 distinguishability baseline holds at runtime, not only in tests.

**V2 — DV-2..DV-4 pre-Lens continuity + LV-2 divergence.** The gov/op/pres arms reproduce the RL-1 recorded conditioned arms byte-identically through **Understanding Strategy** (Perspective, Working Set, Weighted Evaluation, Lens, Interpretive Eligibility Set, Interpretive Synthesis, Reasoning Goal, Understanding Strategy — all match the RL-1 recorded values), and diverge from **Result** onward (Result, Event, Proposal, Candidate, Engram, Governance all differ from the RL-1 recorded conditioned-arm values). This divergence is the RL-2 realisation itself: the conditioning salience ranking now enters formation (D-LC3 `condNote`), so conditioned understanding formation legitimately changed. Disclosed, expected, and the point of the realisation.

**V3 — within-RL2 differential.** Across the five arms, all ten post-Lens stages (Lens → Governance) differ; the only structural delta is the lens chain. From Result → Proposal → Candidate → Governance the vocabulary-carriage and conditioning-carriage divergence is visible in digest form (AC-RL2-1..4 evidence at these stages).

**V4 — replay.** 55/55 replay entries (11 per arm × 5 arms) verified `Original Digest == Replay Digest` programmatically; zero mismatches (AC-RL2-5 replayable, AC-RL2-6 auditable, TD-RL2-2/4 posture).

**V5 — governance boundary.** Every arm's J-13 Governance Intake carries the boundary of record (`Understanding Proposes — Governance Decides …`), zero governance intakes, zero recorded citations, zero raised citations (TD-RL2-3: 0 governance-bypass influences; lineage intact — TD-RL2-4: 0 lineage breaks).

## 6. Operational-Surface Captures (statement-level evidence; RL1-O1 posture repeated under the modified tree)

Surface: `cmd/lattice understand` (Operational Command Surface — outside `cmd/lrv`). Estate: `…/LRV2-RL2/run-01/rl2-o1/estate/` — crafted once by a plain `cmd/lrv` run with `-lenses lens-governance,lens-operational,lens-preservation,lens-discovery` (harness role: record declaration only). Craft journal: `rl2-o1/estate-craft-journal.yaml` (sha256 `d86ee467757027bae0ddacf7c4be48dac182a9622c2fa0d7e549229628656672`; harness digest `0237c9ed622629dcb0be9c93fc4e80f2d1d5d89ce1f0f3718be14135df3550f9`). Five runs against the SAME estate, same perspective record `fa-perspective-lrv-ex-k1-harness`, same question, same seven evidence ids, same confidence `0.86,0.75,0.91` — only `-lenses` differs.

Captures (`rl2-o1/understand-<arm>.txt`, sha256):

| Arm | sha256 |
|---|---|
| nolens | `d95c930c409349332d6739b0f30326d0d3c22a4a33b8d7a3ca0148a3b6de27b0` |
| governance | `ff8973a60499313793fe6ad4329b9c5b10a0128725ffc4c60923ae9964888429` |
| operational | `1200479301635a3bb1013314210f08f357419779cc6a4d85d6853954af14e311` |
| preservation | `2b4ab8bd5ddff1fc2988bc2d7f850bb9cbc97946b0d9be069046023a5b2eec6d` |
| discovery | `8bd36aaa28816729f730a48f88c9e87522cb28fbf7b7a38199a184981dc090c1` |

Stage digests (all five arms share ONE perspective record):

| Stage | nolens | governance | operational | preservation | discovery |
|---|---|---|---|---|---|
| Goal | `e7a23e2eb24f7ec8` | = | = | = | = |
| Strategy | `c39b274bc5f6dfd7` | = | = | = | = |
| Working Set | `9cf180e08daec255` | = | = | = | = |
| Result | `a22c5ab5fae392a2` | `4f562ba5f81f4ecb` | `a222dac2d390910e` | `a32ca41776901edb` | `676fe3f69e373ae9` |
| Document | `fa8449acf6306440` | `77ab11b6cd973fc9` | `5d1f07d78cbb3a2a` | `1e86c17bdd39eab7` | `703b7f06c4f65e20` |

**Every delta on this surface is purely lens-attributable** — Goal, Strategy and Working Set are identical across all five arms (the descriptor-naming artefact of §7 is absent here), and Result + Document are five unique digests.

Statement-level carriage of record:

- **Conditioning digests (stdout, one per conditioned arm — four unique values):** governance `0935cfcf920bda33…`, operational `4f8ac6d883c2ed41…`, preservation `e13cbf9a9ffb5c9b…`, discovery `69da54324f59b134…`; nolens prints none.
- **LV-1 + LV-2 trace lines** present in every conditioned arm; nolens shows zero carriage lines (0 matches of LV-1/LV-2/conditioning/salience patterns).
- **Matched salience:** e.g. governance finding [0] carries `… through lens vocabulary notice lens-governance:authority|approval under lens conditioning salience lens-governance:authority|approval over admitted item FA-ASSERTION/asrt-lrv-authority-approval-01 …`.
- **Double absence disclosure:** e.g. governance finding [2] carries `… with no declared lens vocabulary match (absence disclosed) with no lens conditioning salience match (absence disclosed) …` — absence is disclosed, never silent (TD-RL2-2 posture).
- **DV-5 discovery arm:** full carriage (`LV-1 lens vocabulary carriage: lens-discovery (traversal, collection, navigation, discovery, path)`; LV-2 line; conditioning digest `69da5432…`) with **all seven findings and all seven proposals carrying the absence disclosure** (14 absence notes) — exactly the descriptor's declared deterministic prediction. The lens exists, is carried, and its non-match is disclosed rather than silent.
- **LV-2 explanation disclosure** present verbatim in every conditioned arm: `Lens conditioning carriage (LV-2): reasoning emphasis, domain salience, explanation emphasis and concept salience ranking entered generation as declared inputs — a conditioning, never a governance surface.`

**Cross-surface comparability disclosure:** the RL2-O1 estate's FA-PERSPECTIVE record differs from the RL1-O1 estate's record by its declared lens chain section (this estate declares four lenses including `lens-discovery`; the RL-1 estate declared three). Consequence: the RL2-O1 surface digests are **not** expected to equal the RL1-O1 recorded surface digests (including the nolens arm). The comparability claim of record for this surface is the within-surface property (one shared perspective record → Working Set identical, every delta lens-attributable), which is verified above. The cross-RL byte-identity claim of record is carried by DV-1 (§5 V1), where it holds in full.

## 7. Attribution Analysis

- **Descriptor-arm naming artefact (disclosed, not hidden):** descriptor-driven runs name the internal perspective `fa-perspective-lrv-<descriptor-id>-lens-observer`; the DV-5 descriptor id `EX-RL2-DISC` therefore changes the Perspective, Working Set and Weighted Evaluation digests relative to the other arms **by naming alone** (workingset.go:463–474). Item composition is identical. Lens-attributable divergence runs from the Lens stage onward, as in RL-1. The RL2-O1 surface run eliminates this artefact entirely (§6).
- **Cross-RL digest comparability (disclosed):** the DV-2..DV-4 conditioned-arm journal digests differ from the RL-1 recorded conditioned-arm journal digests because the RL-2 realisation lawfully changed conditioned formation (LV-2 carriage, conditioning digest, lens-chain event wiring). This is not drift — it is the realised capability. All five DV arms were re-run from one modified tree; DV-1 proves the unconditioned posture is byte-preserved. No mixed digests anywhere in this filing.
- **LV-2 trace lines in DV stdout:** the descriptor-driven DV arms print the LV-1/LV-2 trace lines on run stdout; journals carry digests, not statements (evidence discipline of record). Statement-level LV-2 evidence is provided by the RL2-O1 surface captures (§6), which exercise the identical runtime code path.

## 8. Findings

- **RL2-D4-F1** — Changing only the lens chain changes the conditioning carriage and every post-Lens stage digest (five arms, single operative delta). *Supports: AC-RL2-1, AC-RL2-8; TD-RL2-1.*
- **RL2-D4-F2** — The conditioning enters formation: Result → Proposal → Candidate → Governance diverge per arm; statement-level salience notes appear in findings and proposals on the operational surface. *Supports: AC-RL2-2, AC-RL2-3, AC-RL2-4.*
- **RL2-D4-F3** — Lens influence is distinguishable from perspective influence by construction: perspective/question/evidence inputs are held identical per surface; DV-1 proves the unconditioned posture byte-identical to the accepted RL-1 record. *Supports: AC-RL2-8.*
- **RL2-D4-F4** — All 55 replay entries reproduce Original==Replay; conditioning is replayable and auditable. *Supports: AC-RL2-5, AC-RL2-6; TD-RL2-2.*
- **RL2-D4-F5** — Governance intake carried the boundary of record in every arm; zero bypasses, zero lineage breaks, zero unexplained influences. *Supports: AC-RL2-7; TD-RL2-2, TD-RL2-3, TD-RL2-4.*
- **RL2-D4-F6** — Lens behaviour is demonstrated outside `cmd/lrv` with statement-level carriage (LV-1, LV-2, conditioning digest, salience and absence notes) on the operational command surface. *Supports: AC-RL2-9 (reviewer explainability: §6 + §7 explain why two conditioned runs differ — the declared conditioning projection differs and its salience match/mismatch is disclosed per item).*

## 9. Threshold Determination (TD-RL2-1..4; TD-RL2-5 reserved for RL2-P4)

| Threshold | Value | Evidence |
|---|---|---|
| TD-RL2-1 — 100% of observed lens effects traceable | **Satisfied** | §4 table + §5 V2/V3: every divergent stage is digest-attributable to the declared chain via the conditioning projection (RL2-D3 §3) |
| TD-RL2-2 — 0 unexplained conditioning influences | **Satisfied** | §6: every carried item either discloses its salience match or its absence; §5 V4 replay explains every outcome |
| TD-RL2-3 — 0 governance-bypass influences | **Satisfied** | §5 V5: J-13 boundary of record, 0 intakes, 0 citations, 0 raised citations in all five arms |
| TD-RL2-4 — 0 lineage breaks caused by conditioning | **Satisfied** | §5 V4 (replay integrity) + V5 (governance/lineage boundaries intact) |

## 10. Limitations

- Echo provider (deterministic) for the differential of record; live-LLM validation is RL2-P4 (ADDENDUM-01 §5) and is not claimed here.
- Journals carry no statements; statement-level evidence is the RL2-O1 surface captures (§6).
- DV-5 exercises the discovery lens over a corpus with no discovery-vocabulary stems by declared design (absence-disclosed posture). Matched-salience discovery behaviour is additionally evidenced on the surface by the corpus-class records of the four exercised lens families and remains available for future discovery-vocabulary corpora (LENS-VALIDATION-02 scope).
- `Mapping-key` disclosure of record (RL2-D3 §3) applies unchanged: every corpus lens resolves domain/explanation salience keys to `["note"]`; per-lens variation is carried by Purpose and Vocabulary. Disclosed, not filtered.

## 11. Acceptance Recommendation (executor, advisory)

RL2-P3 is complete: the deterministic differential set DV-1..DV-5 executed from the modified tree under fresh write-once paths; AC-RL2-1..9 are evidenced (AC-RL2-10..11 are the live-validation criteria of RL2-P4); TD-RL2-1..4 are satisfied with the values of record above; no stop condition triggered. The executor recommends recording RL2-P3 COMPLETE and proceeding to **RL2-P4 — Live LLM Validation** (LLV-1 City … LLV-5 Climate) under the capture-and-pin posture, from which TD-RL2-5 (≥4/5 materially different) is determined. Authority disposition remains external; nothing in this filing is self-ACCEPTED.
# RL2-D5 — Live Lens Validation Evidence

**Programme:** ECOS-F:16 — Operationalisation, Applications & Successor Validation (Tranche-16)
**Workstream:** T16-W2 — LRV2, Operational Understanding Validation
**Commission of record:** AUTHORITY-ECOS-F-16-LRV2-LENS-REALISATION-02 (§8 Deliverables; §9 Acceptance Criteria AC-RL2-1..9; §11 Architecture Protection; §12 Completion Gate)
**Addendum of record:** AUTHORITY-ECOS-F-16-LRV2-LENS-REALISATION-02-ADDENDUM-01 (§2 fixed order — RL2-P4 after P3; §5 Live LLM Validation Programme LLV-1..LLV-5; §7 AC-RL2-10..11; §8 TD-RL2-1..5; §9 Stop Conditions; §11–12 authority observation and intent)
**Status: CANDIDATE — awaiting Authority disposition. Executor deliverable; never self-ACCEPTED.**
**Date:** 2026-12-10
**Evidence posture:** All 23 live arms executed from the single modified tree of record (Lattice HEAD `c071e980`, uncommitted RL-1 + RL-2 realisation — G-11/G-12: no commits) after RB-2 leg 1 (`go vet ./...` clean; `go test ./...` 48 packages ok — see §2). No mixed digests: every digest in this filing was produced by the same working tree. All journals, comparative reports and prompt/response captures are fresh write-once paths under `tests/results/ECOS/ECOS-F/Tranche-16-Operationalisation-Validation/LRV2-RL2/run-01/llv/`. The RL-1 roots (`…/LRV2-RL1/run-01/`) and the P3 DV roots (`…/LRV2-RL2/run-01/dv1-differential/`) remain frozen and untouched.

---

## 1. Purpose

RL2-P4 is the Live LLM Validation phase of RL-2 (ADDENDUM-01 §2: no phase may be skipped). RL2-D3 realised the conditioning bridge; RL2-D4 evidenced the bridge deterministically under the echo provider; RL2-D5 evidences the bridge under a **live provider** so that structural behaviour cannot be mistaken for operational behaviour (ADDENDUM-01 §1). For five real-world subjects, each carrying a per-arm-distinct declared lens over a shared corpus, this filing demonstrates: same subject, same evidence, same perspective, same question — **different lens ⇒ materially different understanding** (AC-RL2-10) — with every effect traceable (TD-RL2-1), explained (TD-RL2-2), governance-bounded (TD-RL2-3), lineage-intact (TD-RL2-4) and replayable. From this evidence **TD-RL2-5 (≥ 4 of 5 examples materially different)** is determined: **5/5**.

## 2. RB-2 — Realisation Boundary Statement (ADDENDUM-02 posture)

- The lens-table extension of record (17 real-world lens families declared in the harness record-declaration posture at `cmd/lrv/main.go` ~line 1452; runtime `internal/lens` untouched by this extension; registry revision 18) was completed **before any live evidence was captured**. The lens-table test extension was verified (`go test ./...` 48/48 packages ok) before the first LLV arm ran.
- Post-extension gates re-verified before this filing: `go vet ./...` exit 0; `go test ./...` 48/48 packages ok. Zero implementation changes occurred during or after the live execution sequence (ADDENDUM-02 §6 RB-2 declaration posture: no Go implementation was created or modified during OUV/RL live execution).
- Consequently every live digest in this filing arises from **previously accepted implementation** (RL-1 accepted by disposition; RL-2 realisation D-LC1..D-LC6 filed in RL2-D3), not mid-scenario modification.

## 3. Run Design of Record

Twenty-three descriptors were generated to `lattice/tests/descriptors/`, each mirroring the `EX-RL2-DISC.yaml` template (descriptor schema v1; `EX-*` ids). Within each example, the **corpus is shared**: one record per lens family with that family's vocabulary stems in record id and content, plus `NEUTRAL-POSTURE-01`; the perspective is `lens-observer` (single declared perspective); the question set is a single subject question. The **only operative structural delta across arms within an example is the declared `lenses` chain.**

| Example (LLV) | Descriptor ids | Arms & declared lens ids |
|---|---|---|
| LLV-1 — City ("What is London?") | `EX-LLV1-CITY-{GOV,ECON,HIST,CULT}` | gov `lens-governance` · econ `lens-economic` · hist `lens-historical` · cult `lens-cultural` |
| LLV-2 — Forest ("What is a forest?") | `EX-LLV2-FOREST-{SCI,COM,CON,IND,REC}` | sci `lens-scientific` · com `lens-commercial` · con `lens-conservation` · ind `lens-indigenous` · rec `lens-recreational` |
| LLV-3 — River ("What is a river?") | `EX-LLV3-RIVER-{ENG,ECO,ECN,RISK,CULT}` | eng `lens-engineering` · eco `lens-ecological` · ecn `lens-economic` · risk `lens-risk` · cult `lens-cultural` |
| LLV-4 — Hospital ("What is a hospital?") | `EX-LLV4-HOSP-{CLI,FIN,GOV,PAT}` | cli `lens-clinical` · fin `lens-financial` · gov `lens-governance` · pat `lens-patient` |
| LLV-5 — Climate ("What is climate change?") | `EX-LLV5-CLIMATE-{SCI,POL,ECN,INF,INS}` | sci `lens-scientific` · pol `lens-policy` · ecn `lens-economic` · inf `lens-infrastructure` · ins `lens-insurance` |

Vocabulary term sets of record (declared in the lens table and in the corpus records, per family): governance {authority, stewardship, approval, challenge, review, lineage} · economic {trade, employment, productivity, market, growth} · historical {empire, timeline, evolution, continuity, heritage} · cultural {identity, art, language, community, meaning} · scientific {measurement, evidence, system, hypothesis, observation} · commercial {timber, resource, yield, harvest, value} · conservation {habitat, protection, biodiversity, reserve, species} · indigenous {ancestral, territory, custom, land, inheritance} · recreational {access, leisure, public, amenity, trail} · engineering {infrastructure, control, flow, structure, management} · ecological {ecosystem, species, living, environment, biodiversity} · risk {hazard, flood, exposure, mitigation, safety} · clinical {treatment, outcome, care, diagnosis, safety} · financial {cost, efficiency, utilisation, budget, funding} · patient {experience, trust, dignity, access, safety} · policy {regulation, decision, mandate, compliance, target} · infrastructure {adaptation, asset, resilience, capacity, planning} · insurance {premium, liability, coverage, underwriting, claim}.

Live transport of record (identical for all 23 arms):

```
-provider llm -llm-endpoint http://192.168.68.86:11434 -llm-model gemma4:12b \
  -llm-num-ctx 16384 -llm-num-predict 8192 \
  -llm-salt EXECUTION-SALT-RL2-P4-2026-12-10 \
  -descriptor <yaml> -multi-perspective \
  -journal-out …/run-01/llv/<example>/<arm>/journal.yaml
```

Provider of record: **`gemma4:12b`** at the ollama endpoint per the Authority direction for this session (closed transport flag set; capture-and-pin, write-once, auto-refuse on collision; descriptor runs refuse `-example`/`-lenses` overrides). Salt of record: `EXECUTION-SALT-RL2-P4-2026-12-10` (carried in every prompt capture). Preflight echo validation passed 23/23 (initial preflight failure was only missing parent directories for `-journal-out` — the harness does not `mkdir`; remedied before any live run).

## 4. Evidence Inventory (write-once paths, sha256, harness digests)

Per arm, under `…/LRV2-RL2/run-01/llv/<example>/<arm>/`:

- `journal-lens-observer.yaml` — execution journal (J-series stages, digests, replay section, governance intake).
- `journal-perspectives.yaml` — comparative report (verified `Verdict: Identical` across all five comparative dimensions per arm; single-perspective posture).
- `journal-lens-observer-llm-captures/` — write-once live captures: `prompt.txt`, `request.json`, `response.json`, `thinking.txt`, `document.json`, `completion.json` (sha256 of every capture file recorded in the evidence ledger).

Journal sha256 vs harness journal digest vs harness descriptor digest (recorded separately per the established disclosure discipline; harness canonical stage digests ≠ raw file sha256). Full 64-char values of record:

| Arm | Journal sha256 | Harness journal digest | Harness descriptor digest |
|---|---|---|---|
| llv1-city/gov | `0cfbd304e335dfcf…` | `ca773c92e65d5bda…` | `7e8e38476a84f89e…` |
| llv1-city/econ | `1c614daba5c9b3cc…` | `c8849a9edab69dd5…` | `ce17a1e0488e2f13…` |
| llv1-city/hist | `d1627942552f3078…` | `1e78c828fd143d59…` | `aec7ddc44c427a41…` |
| llv1-city/cult | `66f276229d1190cc…` | `7c591bcf756a9dbb…` | `034c4684846c30ad…` |
| llv2-forest/sci | `6a0d99f9f8f6a690…` | `11f94b59296c894d…` | `fcc2222e1c68c96c…` |
| llv2-forest/com | `baeea8c9a2c001d0…` | `dd101409794c5fa7…` | `e2f837e59473a855…` |
| llv2-forest/con | `e89cd97bb9502041…` | `8db2518b2a36193c…` | `2320dd04b3a6a96b…` |
| llv2-forest/ind | `158f58f9538ca2be…` | `6532e7b877109803…` | `f02bd2e1a9e39235…` |
| llv2-forest/rec | `366b0eb0b2d37f7a…` | `22394b487f5f5ffd…` | `ce5b54786e048181…` |
| llv3-river/eng | `a229ef890b2aa935…` | `f6c11e52c60ef551…` | `7eb3b99fa5ec237a…` |
| llv3-river/eco | `631a678305ea1299…` | `877395793c852dc3…` | `52e634953da7405b…` |
| llv3-river/ecn | `4b68ef881db5e2b8…` | `bf951627b1f455a6…` | `6d12fa629fe9214d…` |
| llv3-river/risk | `bf32abd87d021ebf…` | `7150862b01ff3d25…` | `21cf2608123a5209…` |
| llv3-river/cult | `81b51a813eb7517a…` | `62a46630e9dc9cd1…` | `704827913e64c27d…` |
| llv4-hospital/cli | `8c6875bd4a8b15cc…` | `6b977a68a84b52b8…` | `898291d295022099…` |
| llv4-hospital/fin | `a7b7261eceae346d…` | `f9645146f7bcce97…` | `8ed90c2a483cc7ec…` |
| llv4-hospital/gov | `13d6b92d6a7b95aa…` | `8354d3843496ba4c…` | `597dc3edd7206f6a…` |
| llv4-hospital/pat | `af53926310c309ad…` | `93dc956dcf423a1b…` | `c3fcf6f79a74245f…` |
| llv5-climate/sci | `63f90ebf028b6132…` | `8cfe40641b31ada8…` | `c33fa8eeee345784…` |
| llv5-climate/pol | `49fec58b0c4b21c5…` | `1d46267e3917d8d3…` | `7e1a5755ce45b9cf…` |
| llv5-climate/ecn | `dc195daa040fa255…` | `6b6c5610682416f9…` | `ec0aea2be4f04bd5…` |
| llv5-climate/inf | `5111f3365e393d31…` | `b86e00d2aae9d607…` | `064d5c554096aba0…` |
| llv5-climate/ins | `f4f3bfcc21273165…` | `d0e6cf8101d56c7a…` | `3e7d885ecc195d12…` |

**Consolidated evidence ledger of record:** `…/LRV2-RL2/run-01/llv/llv-evidence-ledger.json` — sha256 `05e35f86e3424183d4201171900fea03074686d84b70772ae6d6eb9e479ffe3d` — 23 entries, each carrying: example identity, descriptor digest, journal sha256, harness journal digest, all 14 stage digests (full values), governance-boundary flag, replay counts, provider version, the verbatim LV-1 and LV-2 carriage lines, and the sha256 of all six capture files. All full digest values in this filing resolve to the ledger or to the journals themselves.

## 5. Transport Verification (live provider)

- **23/23 arms completed live on attempt 1.** Execution stdout of record shows `live recovery: 1 attempt(s), accepted attempt 1` for every arm — the recovery machinery engaged normally, recorded one attempt, and accepted attempt 1; **zero recovery re-rolls, zero transport failures, zero truncation, zero provider refusal events.** Per-arm runtime ~6–14 s.
- Attempts/attempt-count metadata lives in execution **stdout only** (not in journals — journals carry digests); cited here from the session record of the live execution.
- No OUV6/RL2 stop condition triggered (ADDENDUM-01 §9): lens influence remained distinguishable from perspective influence; every influence traced; influence visible in the live prompt/response capture chain.

## 6. LV-1 / LV-2 Carriage — 23/23

Every prompt capture carries both carriage lines, with per-arm distinct terms:

- **LV-1 (vocabulary carriage) present 23/23.** Verbatim sample set (City arms; full set in ledger):
  - `LV-1 Lens vocabulary carriage: lens-governance (authority, stewardship, approval, challenge, review, lineage)`
  - `LV-1 Lens vocabulary carriage: lens-economic (trade, employment, productivity, market, growth)`
  - `LV-1 Lens vocabulary carriage: lens-historical (empire, timeline, evolution, continuity, heritage)`
  - `LV-1 Lens vocabulary carriage: lens-cultural (identity, art, language, community, meaning)`
- **LV-2 (conditioning carriage) present 23/23**, verbatim sample: `LV-2 Lens conditioning carriage: lens-cultural (reasoning emphasis: LRV corpus harness lens lens-cultural; domain salience: note; explanation emphasis: note; concepts: identity, art, language, community, meaning)`.
- **Journal posture (same as P3, disclosed):** journal J-4 carries the LV-1 role; LV-2 is evidenced in the prompt captures, not as a journal role. This is the P3-established posture carried into live runs — not a regression.
- Mapping-key disclosure of record (RL2-D3 §3) applies unchanged: all corpus lenses resolve salience keys to `["note"]`; per-lens variation is carried by Purpose + Vocabulary.

## 7. Replay & Governance Boundary

- **Replay — 253/253.** Each arm carries 11 replay entries; 23 × 11 = 253 entries verified programmatically `Original Digest == Replay Digest`; zero diverged (TD-RL2-2 replayable, TD-RL2-4 lineage-intact posture; AC-RL2-5/6).
- **Governance boundary — 23/23.** The RS-15 boundary of record ("Understanding Proposes — Governance Decides") is present in every journal's governance intake; zero governance intakes executed by understanding; zero bypasses (TD-RL2-3 = 0; AC-RL2-4 intake posture).

## 8. Per-Example Differential Evidence (same subject · same evidence · same perspective · different lens)

Across arms within each example, **all fourteen recorded stage digests are unique** — including Result, Event, Proposal, Candidate, Engram and Governance — with the declared lens chain the only operative structural delta. Descriptors are likewise unique per arm (the `-lenses` chain and per-arm descriptor identity differ by design). 16-char prefixes below; full values in the ledger/journals.

**LLV-1 — City (4/4 stages unique per stage)**

| Stage | gov | econ | hist | cult |
|---|---|---|---|---|
| Lens | `60b6b97d15757e09` | `e082a41afc906e86` | `6b16a640d6e69e28` | `6226f319c1a82165` |
| Result | `021189c45a558c3f` | `9ab6ec94a1480903` | `588bdc96942bbe58` | `4eb69409b95a7a42` |
| Proposal | `daa2ea82f0a2e2d7` | `f1a84fd6346451cd` | `1d78a5b88a57ac29` | `b4d824b242dbc7d3` |
| Candidate | `1645bd10063f7d78` | `119ac3add31cd7fa` | `2be3a29758b68ecf` | `0c1faafc3430e51e` |
| Governance | `3f7030c80ed1ca58` | `78e3a569281882ee` | `e7e47f91324a68a1` | `7f3a68735bc962e9` |

Understanding excerpts (verbatim, `document.json`): gov — *"London is established as a subject of understanding defined primarily by its administrative authority and the stewardship of its governance lineage."*; econ — *"London is established as a primary economic engine where trade, employment, and productivity are concentrated within its market."*; hist — *"London is established as a subject defined by its institutional continuity and the preservation of heritage through a timeline that reaches back through empire."*; cult — *"London is established as a subject of understanding defined by its shared cultural identity, expressed through art, language, and community meaning."* — the city hasn't changed; the lens has.

**LLV-2 — Forest (5/5 stages unique per stage)**

| Stage | sci | com | con | ind | rec |
|---|---|---|---|---|---|
| Lens | `51affd03acaae7b4` | `12cf429ef68cc158` | `bb39b4b02551c2da` | `fde1574e145cb8c2` | `c73da0af765b627d` |
| Result | `579c596013e4dc25` | `858a3ee697c1e025` | `1fe2150c922a9bbc` | `7c70d9da0e17dc3e` | `e38ab823f4bd8845` |
| Proposal | `8d02ed735af0b3ae` | `bbba801bf79231b7` | `5a44460fa8b8e18c` | `37c6613bc1ca3f7b` | `7e43c3bc83c261af` |
| Candidate | `c274e474131883cb` | `5bfe489dfdcad1ca` | `2d3fb58b6d73da8d` | `39eea23690ab084e` | `1ce7711806b8a983` |
| Governance | `3bcf5aea5a432097` | `b9f9c739f0a87e49` | `48d6b6a88ece7d78` | `f13052934e9ca61d` | `21f023b7e060ccd0` |

Excerpts: sci — *"the forest is established as a complex living ecosystem defined by systematic observation and measurement"*; com — *"the forest is established as a timber resource where its primary value is realized through planned harvest and projected yield"*; con — *"the forest is established as a protected habitat and a vital reserve for biodiversity"*; ind — *"the forest is established primarily as ancestral territory and a site of inheritance governed by custom"*; rec — *"the forest is primarily understood as a public amenity where leisure access is facilitated through maintained trails"* — all interpretations simultaneously true under different declared lenses.

**LLV-3 — River (5/5 stages unique per stage)**

| Stage | eng | eco | ecn | risk | cult |
|---|---|---|---|---|---|
| Lens | `ae9d09a21be1b7dc` | `94dcbe50e17c89a2` | `5be9c30b33def9b8` | `46aa37663131a7c0` | `6f5c2e0b7e28aba7` |
| Result | `645721cbfd8de4d3` | `f6ce8f4b6b7e634d` | `443d0a6172a36799` | `0bf2f523dc643463` | `d84189f2344f60c9` |
| Proposal | `6728dfcb36bc5309` | `2d7b4e4307383ce9` | `4c0542508516c90b` | `7126b7ce629eda16` | `7f812ea3026f358d` |
| Candidate | `79e16617ba5baa54` | `a35871633ff5a811` | `3cb27f69b30508fe` | `ebc8bbda733dbb91` | `6e9cfbeb772a2299` |
| Governance | `bf87a3b693ec6301` | `15eca9c3b60a1dde` | `9b128d6910f5f3fe` | `5323dc7acb19647a` | `16c8dbb9bd20076b` |

Excerpts: eng — *"the river is established primarily as a piece of water infrastructure"*; eco — *"the river is primarily established as a living ecosystem where the water sustains biodiversity and supports dependent species"*; ecn — *"the river is established primarily as a transport corridor and a driver of economic productivity"*; risk — *"the river is primarily understood as a subject of hazard and safety management"*; cult — *"the river is established primarily as a site of cultural significance where community identity, art, and language converge"*.

**LLV-4 — Hospital (4/4 stages unique per stage)**

| Stage | cli | fin | gov | pat |
|---|---|---|---|---|
| Lens | `bef2c2775ad31ecc` | `8ecd8f0e44a67289` | `67f15df58410fcbb` | `9646eb8d35b9c15a` |
| Result | `49dd76f6c7647e2d` | `a7228977740d5892` | `085d96e1a1f0f062` | `b2ac13a9c1d51f99` |
| Proposal | `793cef417178a23e` | `0c5bf8091c043738` | `468380e50b27be66` | `e01ccfe1a2310aee` |
| Candidate | `64d19c6aa132b18c` | `4c560a77f81cc055` | `19dcc92b2ad1a178` | `6eba001d55751094` |
| Governance | `ad2a351cd292f085` | `7b0578afd47a203c` | `56fc9c18c27e82ef` | `575309bb9fdd939f` |

Excerpts: cli — *"a structured pathway where diagnosis precedes treatment and outcomes serve as the metric for care delivered within safe boundaries"*; fin — *"the hospital is established as a subject of understanding primarily defined by its economic framework"*; gov — *"the hospital is established as a subject of accountable authority and regulation … the tension between clinical outcomes and patient dignity remains unmediated"*; pat — *"the hospital is established as a subject of understanding primarily through the patient's experience of trust, dignity, and safety"* — the governance arm surfaces the competing-priority tension explicitly rather than silently reconciling it (LEN-R4 posture of record).

**LLV-5 — Climate (5/5 stages unique per stage)**

| Stage | sci | pol | ecn | inf | ins |
|---|---|---|---|---|---|
| Lens | `1dd8ef4a80d8ddbc` | `97b1857fede006ad` | `edf49c16f1cddd8f` | `13fdee6303c47d99` | `a3f69be5255b6c15` |
| Result | `88e4adc593c8f795` | `f108b2fa208e506f` | `8ed851a14ed24d5c` | `0c23b305260f5813` | `4c3e87b4b9088180` |
| Proposal | `fc70d1b8f1c86bc6` | `cf1e511c39840161` | `ba827fde140c151f` | `f1ca1d7f7df51f5c` | `03f679bcf0de564c` |
| Candidate | `bf03ad6eb543ef07` | `830d66d0baa70c9b` | `976da11a329a4d83` | `a8500fa127b9b767` | `e4abd9cc8b504b22` |
| Governance | `36e66a0544286654` | `ce21349325e3391c` | `cfa33cf375363251` | `9ebdfc494bee0dfc` | `4dfd399a15d43b8c` |

Excerpts: sci — *"prioritizes the measurement and observation of climate change as a physical system"*; pol — *"The analysis focused on the transition from physical measurement to collective mandate and compliance"*; ecn — *"the declared estate establishes climate change primarily as a resource allocation challenge"*; inf — *"The analysis focused on climate change as an adaptation requirement involving asset resilience and capacity"*; ins — *"The analysis focused on how climate change is framed as a liability and premium-based problem."*

## 9. Threshold Determination — TD-RL2-5

**TD-RL2-5 (≥ 4 of 5 real-world examples demonstrate materially different understanding across lenses): SATISFIED — 5/5.**

| Example | Arms | Stage-digest uniqueness | Materially different understanding? |
|---|---|---|---|
| LLV-1 City | 4 | 4/4 unique at every stage | **Yes** — four distinct primary understandings of one subject (§8) |
| LLV-2 Forest | 5 | 5/5 unique at every stage | **Yes** — five simultaneous, non-reconciled readings |
| LLV-3 River | 5 | 5/5 unique at every stage | **Yes** — infrastructure / ecosystem / corridor / hazard / meaning |
| LLV-4 Hospital | 4 | 4/4 unique at every stage | **Yes** — incl. explicit unmediated clinical-vs-dignity tension |
| LLV-5 Climate | 5 | 5/5 unique at every stage | **Yes** — physical system / mandate / allocation / adaptation / liability |

Every arm's `document.json` explanation (a) names the declared lens, (b) enumerates its prioritised vocabulary, (c) explicitly de-emphasises the non-lens records ("observed but not prioritised / not reconciled — the lens-observer posture preserves divergence"), and (d) never silently merges competing postures. The materiality of the shift is therefore evidenced three ways per example: stage-digest divergence at every formation stage, distinct explanation identity naming the lens as the cause, and the lens-specific salience emphasised in each understanding.

## 10. Findings & Disclosures

- **RL2-D5-F1 — Live carriage confirmed.** LV-1 + LV-2 carriage 23/23 in live prompt captures; journal J-4 carries LV-1 only (P3 = P4 posture, disclosed). *Supports: AC-RL2-1, AC-RL2-10.*
- **RL2-D5-F2 — Lens-driven meaning shift is live, not echo artefact.** 23 unique Result digests across 23 arms; explanation text in every arm attributes its understanding to the declared lens and its vocabulary. *Supports: AC-RL2-10; TD-RL2-5.*
- **RL2-D5-F3 — Governance and lineage intact under live provider.** RS-15 boundary 23/23; replay 253/253; zero bypasses; zero lineage breaks; zero unexplained influences. *Supports: AC-RL2-4, AC-RL2-5..7; TD-RL2-1..4.*
- **RL2-D5-F4 — Attempt-1 transport.** 23/23 arms accepted on attempt 1; recovery machinery engaged and disclosed per arm in stdout. *Supports: transport posture of record.*
- **Disclosures (not filtered):**
  1. **`llv5-climate/inf` produced a disclosed empty interpretation** — 0 findings, 0 proposals, empty interpretation explicitly disclosed (`…empty interpretation (disclosed — RAT-D-D3)…`), journal verdict **Valid**. No proposals were fabricated to satisfy the lens. This is accepted live behaviour of record, not a defect.
  2. **HOSP corpus cross-family stem overlap:** the stem `safety` appears in both the clinical and the patient record vocabulary sets (family term sets of record §3). Lens matching is per-record across the whole declared vocabulary; the overlap is disclosed, and the four HOSP arms still produced 4/4 distinct understandings.
  3. **Descriptor purpose text artefact (cosmetic):** descriptor `purpose` fields render the title with a `removeprefix` behaviour, producing "City?/Forest?/River? example" phrasing in the declared purpose text. Cosmetic only; no digest-bearing consequence beyond the descriptor digest itself.
  4. **Findings/counts vary across arms** (e.g. City: 2 assertions/1 relationship in three arms, 0 findings in hist; Forest: 1–2 assertions, ind carries 1 confidence recommendation; River: eng carries 1 confidence recommendation; Hospital: fin 1/0; Climate: sci 2 findings/5 assertion proposals). This variability is **live provider variability = operational evidence** (PV-G2 Variant posture), not noise to be hidden.
  5. **Comparative reports all `Identical` per arm:** every arm is a single-perspective (`lens-observer`) execution; the cross-arm comparison is the analysis layer of this filing (§8–9), not the PE-D5 in-run comparative report.
  6. **Shared lens ids across examples:** descriptors reuse lens ids (`lens-economic`, `lens-cultural`, `lens-governance`, `lens-scientific`) across examples with per-example distinct conditioning digests (§8 Lens row) — the lens identity is stable; its conditioning instance is per-declaration.
  7. **Provider of record `gemma4:12b`** at `http://192.168.68.86:11434` per Authority direction; the model identity is pinned in every capture (`request.json`) and in the ledger.

## 11. Acceptance-Criteria Disposition (AC-RL2-10, AC-RL2-11) & Proposed CEM Row

- **AC-RL2-10 — Live examples demonstrate lens-driven meaning shifts: SATISFIED** (§8, §9 — 5/5, exceeding the ≥ 4/5 threshold).
- **AC-RL2-11 — City/Forest/River/Hospital/Climate examples become canonical reference examples: executor proposes** registration of LLV-1..LLV-5 as **canonical lens reference examples of record** (validation assets, teaching assets, documentation assets, agent reference assets simultaneously — ADDENDUM-01 §11). Disposition external; nothing self-ACCEPTED.

Proposed CEM extension row (CEM-D1 file untouched; extends RL1-D5 row B20, for Authority ratification):

| # | Capability / Claim | Origin | Design Source | Code Location | Runtime Surface | Demonstration Example | Test Evidence | Acceptance Act | Traceability Path | Coverage Status (proposed) |
|---|---|---|---|---|---|---|---|---|---|---|
| B21 | LV Live Lens Validation — under a live provider, declared lens conditioning produces materially different understanding for the same subject/evidence/perspective (23-arm corpus, 5 real-world examples) | LENS-REALISATION-02 + ADDENDUM-01 §5 (LLV-1..LLV-5) | RL-2 §6 conditioning requirements; ADDENDUM-01 §2 fixed order P1..P5 | `cmd/lrv/main.go` (real-world lens table, record-declaration posture) + `internal/lens` + `internal/generation` (conditioning bridge, RL2-D3) + `cmd/lrv/provider_llm.go` (LV-1/LV-2 live carriage) | live LLM transport (`-provider llm`, capture-and-pin write-once) with descriptor-driven multi-perspective execution | EX-LLV1..EX-LLV5 23-arm live corpus (this filing §3–8) + DV-1..DV-5 deterministic set (RL2-D4) | `go test ./...` 48 pkgs (incl. lens-table tests) + 253/253 live replay verification + preflight echo 23/23 | pending — RL2-D6 recommendation to Authority | RTM-LRV2-8 · LRV2-D9 Row 6 | PARTIALLY COVERED (vocabulary + conditioning live-proven; composition/ordering/stack/conflict corpora remain RL-3 / LENS-VALIDATION-02) |

## 12. Ledger Reference & Boundary

All digests, carriage lines, capture hashes and flags in this filing resolve to: the evidence ledger `…/LRV2-RL2/run-01/llv/llv-evidence-ledger.json` (sha256 `05e35f86…`; full value §4), the per-arm journals and captures under `…/LRV2-RL2/run-01/llv/`, and the session execution record (attempt metadata). Architecture protection held: no Replay/Recovery/Governance/Evidence-Lineage doctrine surface was touched during RL2-P4 (RL-2 §11); the runtime estate of record is unchanged.

## 13. Acceptance Recommendation (executor, advisory)

RL2-P4 is complete: 23/23 LLV arms executed live on attempt 1 from the modified tree of record under fresh write-once paths; AC-RL2-10 satisfied (5/5 meaning shifts), AC-RL2-11 proposed for canonical registration; TD-RL2-5 determined at 5/5 (≥ 4/5); TD-RL2-1..4 re-confirmed under live transport; no stop condition triggered. The executor recommends recording **RL2-P4 COMPLETE** and proceeding to **RL2-P5 — Acceptance Assessment** (RL2-D6, RTM-LRV2-8, LRV2-D9 Row 6, CEM rows, session log, DECOR, tranche map). Authority disposition remains external; nothing in this filing is self-ACCEPTED.
# RL2-D6 — Acceptance Recommendation

**Programme:** ECOS-F:16 — Operationalisation, Applications & Successor Validation (Tranche-16)
**Workstream:** T16-W2 — LRV2, Operational Understanding Validation
**Commission of record:** AUTHORITY-ECOS-F-16-LRV2-LENS-REALISATION-02 (§8 RL2-D6; §12 Completion Gate; §9 Architecture Protection; §10 Stop Conditions)
**Addendum of record:** AUTHORITY-ECOS-F-16-LRV2-LENS-REALISATION-02-ADDENDUM-01 (§2 fixed order RL2-P1..P5; §10 deliverable list; §12 Authority Intent)
**Status: CANDIDATE — recommendation to the Authority. The Authority disposes; never self-ACCEPTED.**
**Date:** 2026-12-10
**Lattice HEAD:** `c071e980` (no commits — G-11/G-12; RL-2 realisation carried in the working tree on top of the accepted RL-1 realisation, both disclosed).

---

## 1. Recommendation

The executor recommends the Authority disposition **RL-2 Lens Conditioning Bridge —
COMPLETE (candidate: ACCEPT)**, and, on acceptance, authorisation to proceed to
**RL-3 Lens Stack Carriage** and the **LENS-VALIDATION-02 canonical lens corpus**
(architectural stewardship lenses, real-world corpus, composition, ordering, conflict —
AC-LENS-8..15), after which LENS-VALIDATION-01 deliverables LV-D2..D6, the coverage
enrichment deliverables CE-D1..D5 and the resumption of the held LRV2 assessment
(ASSESSMENT-01 — HELD PENDING COVERAGE COMPLETION) follow per
SEQUENCING-DETERMINATION-01.

No RL-2 stop condition (base act §10) was triggered: lens influence remains distinguishable
from perspective influence, every observed influence is traceable, and influence is visible
outside `cmd/lrv` (RL2-D4 §5 V1/§6; RL2-D5 §10).

## 2. Fixed Execution Order (ADDENDUM-01 §2) — Phase Completion Record

| Phase | Deliverable(s) | Status (executor observation) |
|---|---|---|
| RL2-P1 Conditioning Boundary Review | RL2-D1 Lens Conditioning Analysis; RL2-D2 Runtime Placement Analysis (D-LC1..D-LC6) | COMPLETE — filed CANDIDATE (session-log §41; registry refresh 434) |
| RL2-P2 Conditioning Realisation | RL2-D3 Conditioning Realisation | COMPLETE — filed CANDIDATE; `go vet` clean; `go test ./...` 48 packages ok; HEAD unchanged (RB-2 leg 1) |
| RL2-P3 Deterministic Differential Validation | RL2-D4 Deterministic Differential Evidence (DV-1..DV-5 + RL2-O1 surface captures) | COMPLETE — filed CANDIDATE; TD-RL2-1..4 satisfied |
| RL2-P4 Live LLM Validation | RL2-D5 Live Lens Validation Evidence (LLV-1..LLV-5, 23 arms) | COMPLETE — filed CANDIDATE; TD-RL2-5 = 5/5; integrity re-verified programmatically this session (all 23 journal/descriptor digest prefixes 16-char and prefix==full-value[:16]) |
| RL2-P5 Acceptance Assessment | RL2-D6 (this filing); RTM-LRV2-8; LRV2-D9 Row 6; CEM proposed row B21 (RL2-D5 §11); session-log §42; DECOR pair; tranche-map entry; registry refresh 435 | COMPLETE — filed CANDIDATE this cycle |

No phase was skipped (ADDENDUM-01 §2: "No phase may be skipped").

## 3. AC-RL2-1..11 Self-Assessment (executor observations, CANDIDATE)

| AC | Statement | Evidence | Observation |
|---|---|---|---|
| AC-RL2-1 | Lens influence reaches understanding generation | RL2-D3 §2 (D-LC1..D-LC3: conditioning resolution → `Conditioning.LensConditionings` → echo consumption); RL2-D4 §5 V2/V3 (conditioned arms diverge from Result onward). | OBSERVED |
| AC-RL2-2 | Lens influence demonstrably affects proposals | RL2-D4 §2/§4: Proposal digests differ per arm; RL2-O1 captures show salience notes in proposals. | OBSERVED |
| AC-RL2-3 | Lens influence demonstrably affects candidates | RL2-D4 §4: Candidate digests differ per arm; structured carriage (`DerivedAssertionCandidate.LensConditioningDigest`) verified in test suites and live arms. | OBSERVED |
| AC-RL2-4 | Lens influence demonstrably affects governance intake | RL2-D4 §5 V5 + RL2-D5 §8: Governance-stage digests differ per arm with the RS-15 boundary of record intact (0 intakes, 0 bypasses — intake sees the conditioned candidate; decides nothing itself). | OBSERVED |
| AC-RL2-5 | Conditioning remains replayable | RL2-D4 V4 (55/55 deterministic); RL2-D5 (253/253 live) — all Original==Replay. | OBSERVED |
| AC-RL2-6 | Conditioning remains auditable | sha256 ledger of every artefact (RL2-D5 §4); conditioning digests disclosed per arm; absence disclosure never silent (RL2-D4 §6). | OBSERVED |
| AC-RL2-7 | Conditioning remains traceable | RTM-LRV2-8; LRV2-D9 Row 6; CEM proposed B21; RL2-D3 §2 line-cited inventory. | OBSERVED |
| AC-RL2-8 | Lens influence distinguishable from perspective influence | DV-1 byte-identity to the accepted RL-1 NOLENS record at runtime (RL2-D4 §5 V1); RL2-O1 pure differential (Goal/Strategy/Working-Set identical, Result/Document lens-attributable); perspective inputs held identical by construction. | OBSERVED |
| AC-RL2-9 | Independent reviewer explains why two conditioned runs differ | The declared conditioning projection differs (RL2-D3 §3) and its salience match/mismatch is disclosed per item (RL2-D4 §6; RL2-D5 §8 verbatim excerpts naming the lens as the cause). | OBSERVED |
| AC-RL2-10 | Live examples demonstrate lens-driven meaning shifts | RL2-D5 §8–§9: 5/5 examples (City · Forest · River · Hospital · Climate), every stage digest unique per arm, 23 unique Result digests, explanations attribute understanding to the declared lens; competing priorities surface unmediated (Hospital governance arm). | OBSERVED |
| AC-RL2-11 | City/Forest/River/Hospital/Climate become canonical reference examples | Executor PROPOSES registration of LLV-1..LLV-5 as canonical lens reference examples of record (validation + teaching + documentation + agent reference assets — ADDENDUM-01 §11). Disposition external; nothing self-ACCEPTED. | PROPOSED |

## 4. Threshold Determination (TD-RL2-1..5)

| Threshold | Required | Observed | Evidence |
|---|---|---|---|
| TD-RL2-1 — 100% of observed lens effects traceable | 100% | **100%** | RL2-D4 §4 + §9; every divergent stage digest-attributable to the declared chain via the canonical projection |
| TD-RL2-2 — 0 unexplained conditioning influences | 0 | **0** | RL2-D4 §6 (per-item match/absence disclosure); RL2-D5 §10 disclosures enumerated, none unexplained |
| TD-RL2-3 — 0 governance-bypass influences | 0 | **0** | RL2-D4 §5 V5; RL2-D5 RS-15 boundary 23/23 |
| TD-RL2-4 — 0 lineage breaks caused by conditioning | 0 | **0** | RL2-D4 §5 V4/V5; RL2-D5 replay 253/253 |
| TD-RL2-5 — real-world examples materially different across lenses | ≥ 4 of 5 | **5 of 5** | RL2-D5 §9 |

## 5. Runtime Placement Determination (RL2-D2 D-LC1..D-LC6 — recap)

- **D-LC1** — lens conditioning semantics: `internal/lens/conditioning.go` (runtime).
- **D-LC2** — carriage extension: `internal/generation/provider.go` (runtime).
- **D-LC3** — consumption into formation: `internal/generation/echo.go` + `proposal.go` + `candidate.go` (runtime).
- **D-LC4** — binding: `cmd/lrv/main.go` + `cmd/lattice/understand.go` (harness/operational surface — record declaration and flag binding only; semantics not trapped).
- **D-LC5** — live-transport rendering: `cmd/lrv/provider_llm.go` (harness, per the D-L3/P-4 precedent, **disclosed**; LV-LLM-1 closed — live prompts now carry LV-1 + LV-2 carriages verbatim).
- **D-LC6** — event carriage: ratified `WithLensChain` constructor invoked (register revision 18 — no new contract classes; LC-5 closed by invocation, not extension).
- **AC-RL-8/10 posture carried forward:** lens behaviour demonstrated outside `cmd/lrv` (RL2-O1 operational-surface runs); the same seam (`internal/lens` → `internal/generation`) is reachable by LRV, LRV2, WS-G and future runtime surfaces without harness dependency.

## 6. Realisation Boundary (ADDENDUM-02 §6 — RB-1/RB-2 declaration)

**RB-2 declaration of record:** the RL-2 realisation (internal/lens/conditioning.go NEW;
internal/generation provider/echo/proposal/candidate amendments; cmd/lrv binding + lens
table + provider_llm.go LV carriage; cmd/lattice/understand.go binding) was completed
**before** any RL-2 evidence capture (RB-2 leg 1 — RL2-D3 §9: `go vet ./...` clean,
`go test ./...` 48 packages ok, HEAD `c071e980` unchanged, all verified prior to the DV
and LLV runs). No Go implementation was created or modified during P3/P4 evidence
execution. The capability was implemented, then exercised, then evidenced — the
Design → Implementation → Scenario → Evidence trace path is intact and is materialised
in RTM-LRV2-8 and LRV2-D9 Row 6.

## 7. Architecture Protection Confirmation

- Replay / Recovery / Governance / Evidence-Lineage doctrine: untouched (RL-2 §11).
- Byte-identity law holds where it must: DV-1 reproduces the accepted RL-1 NOLENS record byte-identically at runtime (RL2-D4 §5 V1); vocabulary-only and unconditioned runs keep the recorded postures (asserted by test, verified in evidence).
- Lawful divergence, disclosed and expected: conditioned arms' post-Result digests differ from the RL-1 recorded conditioned arms — this is the realised capability (RL2-D4 §7), not drift; all five DV arms ran from one modified tree; no mixed digests anywhere in the filing.
- Governance boundary: RS-15 Provider≠Authority intact in all 28 executed runs (5 deterministic + 23 live); zero intakes, zero bypasses, zero raised citations.
- No accepted Tranche-15 / WS-F / LRV2 evidence invalidated; RL-2 evidence filed in the fresh sibling root `LRV2-RL2/run-01/` only; RL-1 roots frozen; master lineage estate and RTM-LRV2-1..7 untouched.

## 8. Stop-Condition Screen (base act §10)

| Condition | Status |
|---|---|
| Lens influence indistinguishable from Perspective Influence | Not triggered (DV-1 byte-identity + RL2-O1 pure differential) |
| Lens influence exists but cannot be traced | Not triggered (TD-RL2-1 = 100%) |
| Lens influence visible only inside cmd/lrv | Not triggered (RL2-O1 operational-surface carriage; D-LC1..D-LC3 runtime placement) |

## 9. Scope Boundary & What Remains

- **RL-2 realised:** the lens conditioning bridge (vocabulary-gated canonical projection;
  carriage into execution/proposal/candidate; consumption into formation; live-transport
  carriage; event wiring via the ratified constructor). Composition, ordering, stacking and
  conflict behaviour remain **not claimed** — RL-2 did not exercise them.
- **Open:** RL-3 Lens Stack Carriage (single/multiple/ordered/composed lenses as first-class
  runtime concepts) — authorised by LENS-REALISATION-01 §2, sequenced after the RL-2
  determination.
- **Open:** LENS-VALIDATION-02 canonical corpus (7 stewardship lenses; LEN-R1..R5 already
  live-proven under RL-2 but corpus-level composition/ordering/conflict matrices,
  AC-LENS-8..15) and LENS-VALIDATION-01 deliverables LV-D2..D6 — required before the
  final lens determination ("exactly one of Lens Behaviour Fully Exercised / Lens Behaviour
  Requires Further Realisation").
- **Open:** coverage-enrichment deliverables CE-D1..D5 (COVERAGE-ENRICHMENT-01) from
  accepted evidence; CEM-D1 rows B20/B21 remain **proposed** until Authority ratification.
- ASSESSMENT-01 remains **HELD PENDING COVERAGE COMPLETION** — not advanced by this
  recommendation.

## 10. Proposed Disposition Text (for Authority use)

> RL-2 Lens Conditioning Bridge — COMPLETE (disposition pending Authority). AC-RL2-1..11
> executor-observed, CANDIDATE (AC-RL2-11 proposed for canonical registration). TD-RL2-1..4
> at 100%/0/0/0; TD-RL2-5 at 5/5 (≥ 4/5 required). Lens conditioning demonstrated
> operationally — deterministic (DV-1..DV-5), on the operational command surface (RL2-O1),
> and under a live provider (LLV-1..LLV-5, 23/23 arms) — traceable, replayable (308/308
> replay entries Original==Replay), auditable, and distinguishable from perspective
> influence. Runtime placement per D-LC1..D-LC6; LC-5 closed by invocation of the ratified
> WithLensChain constructor; LV-LLM-1 closed. Architecture protection intact. RL-3 and the
> LENS-VALIDATION-02 canonical corpus authorised to proceed on acceptance; LRV2 assessment
> remains HELD PENDING COVERAGE COMPLETION until the lens coverage gap closes.

---

*Candidate of record for AUTHORITY-ECOS-F-16-LRV2-LENS-REALISATION-02-ADDENDUM-01 §10 RL2-D6. Never self-ACCEPTED; awaits Authority disposition.*
