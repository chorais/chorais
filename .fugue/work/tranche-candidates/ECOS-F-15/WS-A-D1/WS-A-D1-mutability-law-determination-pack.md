# WS-A-D1 — Mutability Law Determination Pack

<!-- RETIREMENT METADATA (ADDENDUM-03 §5 — additive only, content unaltered) -->
<!-- Status: HISTORICAL-CANDIDATE (CA-15-3: ACTIVE-CANDIDATE → HISTORICAL-CANDIDATE) -->
<!-- Superseded By: Tranche-15-Understanding-Realisation/WS-A-D1-mutability-law-determination-pack.md (Authoritative Mutability Baseline) -->
<!-- Authority Act: AUTHORITY-ECOS-F-15-OPENING-COMMISSION-ADDENDUM-03; dispositioned by AUTHORITY-ECOS-F-15-D1-DISPOSITION-01 (DG-02 CLOSED) -->
<!-- Ratification Date: 2026-12-03 -->
<!-- Authority status: PROVENANCE ONLY — do not use as authoritative reference -->

**Parent Act:** AUTHORITY-ECOS-F-15-WS-A-D1-COMMISSION-01
**Gate:** DG-02 Mutability Law Gate (AUTHORITY-ECOS-F-15-OPENING-COMMISSION-ADDENDUM-01)
**Status:** DISPOSITIONED — DG-02 CLOSED by AUTHORITY-ECOS-F-15-D1-DISPOSITION-01 (DP-A=A, DP-B=A, DP-C=B, DP-D=A, DP-E=A, DP-F=A, DP-G=A ratified, DP-H=A; MUT-8 Interpretive Artefact Preservation Principle issued; Register Revision Act directed for FA-PERSPECTIVE/FA-LENS Supersedes bindings; FA-ENGRAM receives no binding — evolution-by-event permanent). Work product remains uncommitted pending its own grant.
**Date:** 2026-12-03
**Evidence classification:** All findings carry citations (file + locator). Where the corpus is silent this is stated as SILENT — never inferred into existence. Analyst recommendations are labelled RECOMMENDED and remain subject to Authority determination.

**Scope cautions carried from the surveys:**

- **UPS-9 exists only in the F:11 repository-operations estate and the F:14 matrices/demonstrations.** It has zero occurrences in the ADR corpus and the shared-understanding corpus (verified twice). All UPS citations in this pack resolve to `ECOS-F-11-2-d1-repository-operations-specification.md` §4/§5/§8 and the F:14 demonstration estate — never to an ADR.
- **Two distinct "G-6" namespaces exist.** The mutability gap is the DS-corpus honest-gap register entry G-6 ("Knowledge evolution realised for assertions only"). A different, unrelated G-6 exists in the F14-4-d1 namespace (discovery-chain composition). They are never conflated in this pack.
- **D13 interaction.** AUTHORITY-ECOS-F-15-D13-DISPOSITION-01 has closed DG-01 (CONF-1..CONF-10; DP-1=B, DP-3=B, DP-5=B among others). Several D1 decision points inherit D13 outcomes directly; the interactions are flagged inline.

---

## D1-D1 — Mutability Doctrine Review

### D1.1 The law in force — the F:11 repository-operations estate

The realised mutation law of the repository is specified, not doctrinally ratified in the ADR corpus. It is exhaustive, fail-closed and supersession-based.

**Exhaustive posture — OC-0 and AUP-2, `ECOS-F-11-2-d1-repository-operations-specification.md` (Tranche-11) §1 L71–76, §8 L159–169:**

> "The repository operation surface is exhaustively enumerated by this specification estate. **Any operation not specified here is refused** — deny-by-default at the surface (fail-closed structural refusal, ET-1)."
> "**AUP-2 — Exhaustive surface.** The repository mutation surface is exactly: validated admission (`Persist`), specified update (§4), specified delete (§5). No other mutation path exists or may be added without Authority commission and CR-8 versioned contract change."

**Update model — §4 L80–84 (VERBATIM):**

> "**Model: supersession-based monotonic update.** The repository is a provenance-monotonic estate (CR-5). In-place mutation of an admitted record would rewrite history and is **refused**. Update is realised as the validated admission of a successor record that supersedes its predecessor."

The ten update requirements (§4 L86–97, VERBATIM):

| Req | Requirement | Normative content |
|---|---|---|
| UPS-1 | Supersession model | Update is the validated admission of a successor document bound to a predecessor `RecordRef`. The successor and predecessor are distinct admitted records; the predecessor is never modified or removed by an update. |
| UPS-2 | Successor validation | The successor document passes the full admission contract before any supersession state is written. Failed validation is ET-1 fail closed. |
| UPS-3 | Predecessor existence | Updating a non-existent predecessor is ET-2 explicit degradation (absence), never an implicit create. |
| UPS-4 | Provenance monotonicity | The successor's provenance chain **extends** the predecessor's chain; no provenance element is rewritten, reordered or deleted. |
| UPS-5 | Single-current invariant | At most one record per record identity is *current*. Supersession is a total order per identity. |
| UPS-6 | Retrievability of history | Superseded records remain retrievable with their admitted bytes. |
| UPS-7 | Current-view semantics | Current-view reads resolve deterministically to the latest record in the supersession order. |
| UPS-8 | Idempotent refusal | Competing successors for one predecessor are refused ET-1 fail closed. |
| UPS-9 | Class discipline | Update applies only to contract classes whose owning contract declares update semantics. Classes whose owning determination admits no successor model are update-refused (ET-1) — **capability posture is declared, never implied** (IA-01 §14). |
| UPS-10 | Fixtures not providers | Update semantics are provider-neutral; realised once on the seam, exercised through fixtures. |

**Delete model — §5 L101–116:** delete is recorded retirement (tombstone); **DEL-3 — "Retirement is terminal: a retired identity accepts no further update successor (UPS chain closed; attempt is ET-1 fail closed)."** No physical purge is specified (DEL-6) — purge routes to lifecycle/preservation governance under separate Authority commission.

**Consequence:** the law in force gives every class exactly three possible postures under UPS-9: (a) a declared Supersedes binding → succession update operational; (b) no declared successor model → update-refused ET-1; (c) declared retirement semantics → tombstone path. **There is no fourth posture. Any interpretive-layer mutability law must be expressed within (a)–(c) or as a CR-8 versioned contract change under Authority commission.**

### D1.2 The realised estate posture (Register Revision 14)

- **Only FA-ASSERTION carries a Supersedes binding.** Assertion succession is fully operational: `assertion update` produces a SUPERSEDED successor, predecessor history retained, registry is tip authority, lineage is first-class document content (`ECOS-F-14-4-d8-knowledge-evolution-demonstration.md` §1, VERBATIM steps 1–5).
- **Perspective, lens and engram updates typed-refuse UPS-9.** `ECOS-F-14-4-d8` §2 (VERBATIM):

  > "`perspective update d2-perspective …` → `PERSPECTIVE: FAIL (update): operator: class FA-PERSPECTIVE does not declare a Supersedes binding (UPS-9)` — exit 1." (same for FA-LENS, FA-ENGRAM)
  > "These are doctrine-conformant typed failures (UPS-9), not defects… The consequence is that perspectives, lenses and engrams are **immutable once admitted** in the realised estate."

- **FA-UNDERSTANDING-EVENT is declared but never materialised.** `lattice/contracts/families/fa-knowledge.yaml` L1067–1089: `id: FA-UNDERSTANDING-EVENT`, `status: field-level-implemented`, `owning_adr: ADR-0123 … with ADR-0122`, generation deferred past field level. `F14-RC-D6` row 20: "FA-UNDERSTANDING-EVENT declared (`fa-knowledge.yaml:1067`), never materialised; engrams reference the placeholder."

### D1.3 Ratified ADR mutability law, per class

The ADR corpus supplies the *declared* mutability positions. The realised estate supplies the *executable* posture. The divergence between them is the subject of this determination.

#### D1.3.1 Assertion — immutable in content; change only via succession + governed status lifecycle

- ADR-0132 Determination 5 immutability posture (`docs/adr/ADR-0132-mesh-re-evaluation-and-contradiction-model.md` L779–785, VERBATIM): "**Immutability posture.** Assertions are immutable in content per ADR-0116; contradiction relationships are lifecycle artefacts, mutable through the ratified lifecycle. In both cases history is preserved."
- ADR-0132 Determination 12 boundary-preservation record (L1233–1243): "ADR-0116 — Assertions are canonical and immutable in content; … all change travels the ratified assertion lifecycle."
- Change mechanism: Supersedes succession (UPS-2 chain, realised) plus governed Fact Status evolution (ADR-0117 Determination 4 — status changes only through governed, evidence-driven review; status history preserved).
- **Note (corpus honesty):** the word "immutable" does not appear in ADR-0116's own decision text; the immutability ruling is carried by ADR-0132's consuming citations and the UPS-9 estate. The posture is nonetheless ratified and corroborated.

#### D1.3.2 Relationship — mutable with lineage events

- `PSU-007-reference-resolution-knowledge-lifecycle.md` "Relationship Lifecycle" L698–699 (VERBATIM): "**Relationships are not immutable.**"
- Lifecycle operations (`PSU-007` L706–720; ADR-0118 Determination 3 L316–319): Strengthen · Weaken · Decay · Contradict · Merge · Split · Be Superseded · Be Archived.
- **Lineage events** — ADR-0118 Determination 8 (L454–456, VERBATIM): "with lifecycle events Merge, Split and Supersede operating at any active stage (F:3 §6). Merge, split and supersede are relationship-lineage events whose lineage is expressed through the supersession model (Determination 9)."
- **Decay** — ADR-0118 Determination 7 (L430–437, VERBATIM): "Decay is Synaptic-owned. It interacts with Relationship Confidence and Strength (both may reduce under decay)… Decay is reversible: renewed evidence, traversal relevance or corroboration may strengthen a decayed relationship."
- Relationship evolution binds to owning-record succession in the realised estate; no executable strengthen/decay/merge machinery exists (F:14 posture — relationship classes sit outside the F14-RC-D6 interpretive boundary, which is the correct scoping; relationship mutability law itself is complete).

#### D1.3.3 Perspective and Lens — versioned succession, immutable versions, separate tracks

**ADR-0121 Determination 2.2** (`docs/adr/ADR-0121-perspective-and-lens-registry-model.md` L272–275, VERBATIM):

> "**Versioning.** Every change to a Lens or Perspective produces a new version; versions are immutable once superseded from Active and are retained for replay, audit and historical reproducibility (F:4.15, F:4.20)."

**ADR-0121 Determination 7** (L454–456, VERBATIM):

> "**Immutable versions.** Every change — configuration, thresholds, preferences, vocabulary references, composition order, purpose — produces a new version. Active versions are immutable in place."

Supporting positions (all VERBATIM):

- **Mutable configuration explicitly rejected** — OC-4 (L184–188): "Rejected: violates F:4.15 — Lens Behaviour is Understanding Behaviour; mutable configuration destroys historical reproducibility of Engrams and makes replay and audit impossible. **Immutable versions are the ratified discipline.**"
- **Six-state lifecycle** — D7.1 (L447–453): `Draft → Review → Approved → Active → Superseded → Archived` applies to Lenses and Perspectives; "Transitions are governance acts (Determination 9)."
- **No-auto-invalidation of engrams** — D7.4 (L461–465): "A lens version change never auto-invalidates existing Engrams. Reconstructable engrams may be marked Stale, Requires Review or Eligible For Rebuild per governance policy (F:4.15) — the marking *policy* is CAND-0126's; the no-auto-invalidation rule is ratified here."
- **Separate evolution tracks** — D2.4 (L280–284) and D7.6 (L470–471): perspective versions and lens versions "evolve and are governed independently."
- **Historical reproducibility** — D7.3 (L457–460): the lens and perspective versions in effect "are recorded in any Engram an interpretation produces."
- **Structural perspective inheritance barred** — D1.6 (L247–253): "perspectives do not inherit from parent perspectives, and no override semantics exist."

**Declared model: versioned succession with full retention. This is already the UPS-1..UPS-8 shape. What is missing is only the Supersedes binding declaration on FA-PERSPECTIVE / FA-LENS (UPS-9) — see DP-A/DP-B.**

#### D1.3.4 Engram — evolution through Understanding Events; no-removal invariant; preservation-mode spectrum

**ADR-0122 Determination 6** (`docs/adr/ADR-0122-engram-model.md`, VERBATIM):

- L594–605: "Engrams are created by Understanding Events. Their evolution follows the same rule: **Engram evolution = an Understanding Event — not structural aggregation**."
- L607–611: "Composition of Engrams produces a single resulting Engram through an Understanding Event (F:5.7) — there is no combinatorial explosion of merged artefacts, and **`Merged From` is intentionally replaced by `Evolved From`** in the lineage model because composition is an act of understanding, not a structural merge."
- L664–673 — preservation modes ratified at responsibility grade: `Mutable / Immutable / Historical / Snapshot / Transient / Reconstructable`.
- L678–680: "**History is retained even for Mutable Engrams.**"
- Lifecycle states (L616–622): Draft, Active, Materialised, Stale, Reconstructed, Archived. Validity/staleness states (L627–632): Valid, Stale, Review Required, Rebuild Eligible, Affected.
- Challenge separation (L638–648): "A challenge to Knowledge does not directly challenge the Engram. A challenge to an Engram never challenges the source Assertions. Engram staleness marks understanding for review or rebuild."
- F5-OQ3 (L698–704): reconstitution *policy* routed to governance (CAND-0126 → ADR-0124); Reconstructed is a lifecycle state, Rebuild Eligible a validity state, lineage records Reconstructed From.
- F5-OQ4 (L706–710): evolution governance actors routed to ADR-0124 D7.

**ADR-0123 Determination 8** (`docs/adr/ADR-0123-understanding-model.md` L1012–1030, VERBATIM):

> "A Completed event record is immutable as history; corrections occur through new events, never by editing the record — consistent with ADR-0122's historical-integrity principle.
> Engram evolution is event-driven: every engram evolution, including rebuild, occurs through a new Understanding Event whose lineage records its predecessor (Evolved From / Reconstructed From).
> Rebuild participation: an Engram marked Rebuild Eligible (ADR-0122) is re-understood by a new Event referencing the original event in its lineage; the original event and engram are preserved."

**ADR-0124 Determination 7 — evolution actor model** (`docs/adr/ADR-0124-governance-stewardship-model.md` L962–986, VERBATIM): "Evolution actor classes: **Understanding Engine** — initiates evolution through Understanding Events — **the only evolution mechanism** (ADR-0122); Collection Owner — initiates review-driven evolution within their collection scope; Human Curator — proposes evolution candidates for review." (Actor-to-role materialisation deferred with RBAC, F7-OQ3.)

**ADR-0124 Determination 5 — replay governance** (L825–850, VERBATIM):

- Replacement: "Governance action: supersession approval under Evolution Authority (Determination 7). **The replaced Engram is retained — never removed — per the ADR-0122 no-removal invariant.**"
- Branched: "Governance action: branch authorisation. **Both lineages are retained and attributed**; branch authorisation is recorded in governance provenance."
- Updated: "Governance action: review-governed update under Evolution Authority; **prior understanding preserved** and the update recorded."

**Declared model: evolution-by-new-artefact (Understanding Event) with governance-gated supersession/branching and total retention. The engram is never edited in place; the realised UPS-9 refusal on FA-ENGRAM is therefore *aligned with the declared law for direct updates* — what is missing is the authorised evolution channel (WS-D runtime), not a Supersedes binding. See DP-C.**

#### D1.3.5 Understanding Event — execution artefact; Completed record immutable as history

- **Not a Registry Artefact.** ADR-0123 (OC-3 rejection L251–254; AR-3 L1519–1525): without first-class event identity and traceability "replay becomes impossible and historical understanding unreconstructable"; the Event is "the unit of provenance and replay" (D2 L449–453). IA-05 §2.3 confirms the Event is outside the Registry Artefact / Knowledge Artefact / Governance Artefact families (execution artefact).
- **Lifecycle** — ADR-0123 D8 (L983–1007, VERBATIM): Created → Executing → Completed ("the record is complete and immutable as a historical record") → Failed → Superseded ("a later event lineage replaces this event's standing as the current understanding of its subject; the superseded event remains a valid lineage source") → Archived → Retired.
- **Record model posture:** immutability of the Completed record is declared (D8 rules); **record versioning/succession is SILENT** — no corpus text declares a Supersedes binding or version scheme for event records. The declared correction mechanism is "corrections occur through new events" — i.e. lineage-forward, not record-succession. **DP-D.**

#### D1.3.6 Understanding Result — transient, execution-scoped, no record model

- IA-05 §6.2 (L360–364, VERBATIM): the understanding working set "is temporary / is execution-scoped / is non-authoritative / is reconstructable."
- IA-05 §14 (L743–754): "An Understanding Result is not an Engram"; the Result is consumed into Engram Candidates (§13.1).
- **No record model exists.** IA-05-O1: "Formal Understanding Result schema remains implementation-defined." **Persistence posture is SILENT** — and now interacts with D13 DP-5=B (Understanding Confidence carried on understanding results/candidates/event outcomes): if results are transient, Understanding Confidence must be *copied into* engram candidates and the event record at construction; if results persist, they need their own mutability law. **DP-E.**

#### D1.3.7 Re-Evaluation mutation model — already fixed; D1 ratifies it

- IA-09 + ADR-0132: re-evaluation produces candidates, impact assessments and recorded outcomes — never direct mutation. ADR-0132 Determination 4 (L705–719, VERBATIM): "**No deletion outcome exists.** … Where knowledge is genuinely replaced, replacement is expressed through the ratified supersession lineage (`supersedes`, ADR-0118 Determination 9) under governance policy — a lineage event, never a deletion." Outcomes "carry no authority: recording an outcome is not accepting, demoting or deciding anything" (L712–719).
- D13 DP-3=B (AUTHORITY-ECOS-F-15-D13-DISPOSITION-01 §5): confidence change may create **Re-Evaluation Candidates** when governed thresholds are exceeded; never triggers automatic re-evaluation execution; governance remains required.
- IA-08-AC9/AC10 (L1474–1500): maturity/dissonance changes apply only through Transition Candidates with full traceability (Transition → Transition Candidate → …).
- **The re-evaluation mutation model is therefore: candidates-only, applied exclusively through existing governance and lifecycle processes. No new mutation channel is created or needed. DP-G ratifies this as the tranche-wide model.**

### D1.4 The inferred pattern law (analyst synthesis — labelled, not cited as doctrine)

Across every verified source, one consistent pattern holds. It is *inferred*, not quoted from any single text, but it has zero counter-examples in the surveyed corpus:

> **Recorded state is immutable by default. Mutation of an admitted artefact occurs only through:**
> **(a) successor-based supersession with full predecessor retention (UPS-1..UPS-8; ADR-0121 versioning; ADR-0118 D9 supersession lineage);**
> **(b) governed status/lifecycle transitions through recorded acts (ADR-0117 D4; ADR-0121 D7.1 six-state lifecycle; ADR-0122 D6 lifecycle/validity states; IA-08 AC9/AC10 transition candidates; ADR-0123 D8 event lifecycle);**
> **(c) treatment-only changes that never touch truth (ADR-0136 Determination 2, L435–453 + L480–484: tier transitions "never change identity, authority, governance state, visibility classification or participation rights" — identity, canonical content, authority, governance state, provenance, Fact Status, visibility classification and participation rights are invariant).**
>
> **Ambiguity resolves toward preservation and fail-closed refusal: "uncertainty resolves toward preservation" (ADR-0136 D3, L637–644 — silence defaults to contract-grade, never ephemeral); OC-0/AUP-8 refuse every unspecified operation (F:11-2-d1 §1, §8).**

### D1.5 Doctrine posture at F:14 close — the declared-vs-executable divergence

The operative gap is recorded, not silent:

- **G-6 (DS-corpus honest-gap register): "Knowledge evolution realised for assertions only"** — OPEN, Authority-routed to F:15 as WS-A-D1 (F:14 closure review §9; COND-CLOSE-1 keeps G-6 active).
- **F14-RC-D6 row 19** (`F14-RC-D6-f15-boundary-matrix.md` L34–42, VERBATIM): "Perspective/lens/engram mutability law (UPS-9 disposition) | D11/D12 evolution columns; G-6 | Typed refusals on update; evolution beyond assertions undeclared in law."
- **F14-RC-D6 row 7** (L10–20, VERBATIM): "Preservation Mode declares Mutable-with-history; no executable maturity/decay machinery" — the crux: ADR-0122 declares a preservation spectrum including Mutable, but no executable machinery exists to exercise it, and the realised UPS-9 refusal makes even declared-mutable engrams update-immutable in place.
- **F14-D8 §3 honest disclosure** (VERBATIM): "**No end-to-end knowledge evolution**: the corpus understanding chain (Assertion V1 → V2 → updated Perspective → updated Understanding → updated Engram) cannot execute because the downstream classes cannot evolve (UPS-9) and understanding→engram production is a placeholder (SM-14-D-4)."
- WTW-10-B adoption (AUTHORITY-ECOS-F-14-4-ADDENDUM-03, adopted by the 14-4 Review Disposition and Closure Disposition §9): knowledge-evolution behaviour is a ratified F:15 capability domain — the gap is routed, not forgotten.

### D1.6 Explicitly open doctrine questions carried into D1

| Open item | Where recorded | Disposition state |
|---|---|---|
| Supersedes binding declarations for FA-PERSPECTIVE / FA-LENS | UPS-9 silence in the register (F14-RC-D6 row 19) | **OPEN — decision points DP-A/DP-B; requires Register Revision Act** |
| Engram evolution record shape (successor-binding vs Evolved-From lineage vs hybrid) | ADR-0122 D6 declares Evolved-From lineage; register declares no engram successor model | **OPEN — DP-C** |
| Understanding Event record persistence model | ADR-0123 D8 declares Completed-immutability; persistence mechanics routed to CAND-0144 (D10 L1186–1190); record versioning SILENT | **OPEN — DP-D** |
| Understanding Result persistence | IA-05-O1 implementation-defined; interacts with D13 DP-5=B | **OPEN — DP-E** |
| Structural merge of understanding artefacts | ADR-0122 D6 rejects aggregation for engrams; no tranche-wide statement exists | **OPEN — DP-F (ratification)** |
| Re-evaluation mutation model (candidates-only) | Fixed by IA-09 + ADR-0132 + D13 DP-3=B | **Ratified in parts — DP-G consolidates** |
| No-removal invariant scope beyond engrams | ADR-0122/0124 state it for engrams; ADR-0121 states retention for versions; UPS-1/UPS-6 state it for succession generally | **OPEN — DP-H (scope ratification)** |
| Engram maturity/decay executable machinery | F14-RC-D6 row 7; IA-08 candidate model | OPEN — WS-E realisation (not a mutability-law question beyond DP-G) |

---

## D1-D2 — Existing Lifecycle Matrix

Declared mutability vs executable posture, per class. Legend: **ALIGNED** = declared law and executable posture agree · **DIVERGENT** = declared law authorises evolution the estate cannot execute · **UNMATERIALISED** = class declared, never instantiated.

| Class | Declared mutability (source) | Executable state (source) | Posture |
|---|---|---|---|
| **FA-ASSERTION** | Immutable in content; change via Supersedes succession + governed status lifecycle (ADR-0132 D5 L779–785; ADR-0117 D4) | Supersedes binding declared; UPS-2 chain operational; registry tip authority; lineage in document content (ECOS-F-14-4-d8 §1) | **ALIGNED** |
| **FA-RELATIONSHIP** | "Relationships are not immutable" — lifecycle ops incl. Merge/Split/Supersede lineage events; decay Synaptic-owned, reversible (PSU-007 L698–720; ADR-0118 D3/D7/D8) | Evolution binds to owning-record succession only; no executable strengthen/decay/merge machinery | **DIVERGENT** (declared lifecycle richer than execution; relationship classes outside F:15 interpretive boundary — law complete, machinery future scope) |
| **FA-PERSPECTIVE** | Versioned succession; versions immutable once superseded from Active; six-state lifecycle; separate track from lenses (ADR-0121 D2.2, D7) | No Supersedes binding; `perspective update` typed-refuses UPS-9; immutable once admitted (ECOS-F-14-4-d8 §2) | **DIVERGENT — declared law is already UPS-shaped; missing register binding (DP-A)** |
| **FA-LENS** | Identical to FA-PERSPECTIVE (ADR-0121 D2.2, D7; AR-4 "Immutable versions are the ratified discipline") | No Supersedes binding; `lens update` typed-refuses UPS-9 (ECOS-F-14-4-d8 §2) | **DIVERGENT — missing register binding (DP-B)** |
| **FA-ENGRAM** | Preservation-mode spectrum incl. Mutable-with-history; evolution = Understanding Event, never aggregation or in-place edit; no-removal invariant; history retained even for Mutable (ADR-0122 D6; ADR-0124 D5/D7) | No Supersedes binding; `engram update` typed-refuses UPS-9; no executable maturity/decay machinery (ECOS-F-14-4-d8 §2; F14-RC-D6 row 7) | **DIVERGENT — declared law requires an evolution *channel* (Understanding Events), not a succession binding (DP-C)** |
| **FA-UNDERSTANDING-EVENT** | Execution artefact; lifecycle Created→Executing→Completed→Failed→Superseded→Archived→Retired; Completed record immutable as history; corrections via new events (ADR-0123 D8 L983–1035) | Declared field-level-implemented (`fa-knowledge.yaml:1067`), never materialised; engrams reference the placeholder (F14-RC-D6 row 20) | **UNMATERIALISED (DP-D)** |
| **Understanding Result** | No declared record model; transient/execution-scoped/non-authoritative/reconstructable (IA-05 §6.2, §14) | Consumed into Engram Candidates; schema implementation-defined (IA-05-O1) | **SILENT on persistence (DP-E)** |

---

## D1-D3 — Evolution Scenarios

Seven scenarios exercising every mutation surface the F:15 runtime will encounter. Each states the corpus position, the applicable law, and the decision the scenario forces. **Per commission amendment A-5 / COND-DS-C:** any scenario whose execution would change Scenario Corpus behaviour (LS-1..LS-7, G-1..G-10) requires an explicit reviewable corpus-change act — none of the recommendations below silently alter corpus behaviour.

### S-1 — Lens threshold change

- **Situation:** a lens's Confidence Thresholds change (e.g. 0.50 → 0.75).
- **Corpus position:** "Every change — configuration, thresholds, preferences, vocabulary references, composition order, purpose — produces a new version. Active versions are immutable in place" (ADR-0121 D7.2). The old version is retained; engrams record the version that produced them (D7.3); no engram auto-invalidates (D7.4).
- **Applicable law:** versioned succession (UPS-1..UPS-8 shape) once FA-LENS declares a Supersedes binding.
- **Forces:** **DP-B** + a Register Revision Act. Without the binding, the scenario is unexecutable and lens execution (WS-C) inherits frozen thresholds.

### S-2 — Perspective purpose change

- **Situation:** a perspective's stated purpose or lens chain is amended.
- **Corpus position:** same succession law (ADR-0121 D7.2 includes "purpose"); separate evolution tracks from lenses (D2.4/D7.6); composition ordering is part of the deterministic definition of understanding, so the change is version-recorded, never in-place.
- **Forces:** **DP-A** + Register Revision Act. Also confirms the no-inheritance bar (D1.6) — perspective evolution is succession, never derived-from-parent mutation.

### S-3 — Assertion supersession propagating into understanding (the F14-D8 impossible chain)

- **Situation:** Assertion V1 → V2 via Supersedes; engrams derived from V1 must eventually refresh.
- **Corpus position:** assertion succession is operational (ECOS-F-14-4-d8 §1); engram staleness states exist as declarations (ADR-0122 D6 validity states: Stale, Review Required, Rebuild Eligible, Affected); refresh requires a **new Understanding Event** whose lineage records the predecessor (ADR-0123 D8 rebuild-participation rule, L1025–1030 VERBATIM: "an Engram marked Rebuild Eligible … is re-understood by a new Event referencing the original event in its lineage; the original event and engram are preserved").
- **Applicable law:** engram evolution channel — new engram artefacts with Evolved From / Reconstructed From lineage under Evolution Authority; **no engram Supersedes binding is required for this path** because the engram is never updated in place.
- **Forces:** **DP-C** (record shape of evolved engrams) and unblocks the F14-D8 disclosed impossible chain as the target end-to-end demonstration (also a WS-D dependency).

### S-4 — Maturity transition

- **Situation:** an engram's maturity assessment changes (e.g. exploratory → corroborated).
- **Corpus position:** transitions apply only through **Maturity Transition Candidates / Dissonance Transition Candidates** prior to any assessment change (IA-08-AC9, L1474–1484 VERBATIM), fully traceable (AC10, L1488–1500); "No assessment may occur without traceable supporting evidence" (IA-08.14).
- **Applicable law:** channel (b) — governed lifecycle transition via recorded candidate acts. No record succession, no in-place edit.
- **Forces:** **DP-G** (consolidates the candidates-only model); machinery realisation is WS-E.

### S-5 — Confidence Re-Evaluation Candidate application (D13 DP-3=B flow)

- **Situation:** confidence drifts past a governed threshold; per D13 DP-3=B a Re-Evaluation Candidate is created; a session recomposes; outcomes apply.
- **Corpus position:** re-evaluation "shall not directly mutate authoritative artefacts. All mutations shall occur through existing governance and lifecycle processes" (IA-09; IA-09.16); outcomes are lineage events or review outcomes, never deletions (ADR-0132 D4 L705–719); Confidence Review is one of four ratified passes producing candidates.
- **Applicable law:** channel (b) via candidates; the mutation model is already fixed — D1 ratifies it tranche-wide.
- **Forces:** **DP-G**.

### S-6 — Replay producing a branched lineage

- **Situation:** a replay of a historical Understanding Event under a non-determinism-tolerant profile produces a divergent understanding.
- **Corpus position:** replay is an Event with provenance class Replay, "not an edit of the replayed event" (ADR-0123 D8 L1032–1035); Branched outcome: "Both lineages are retained and attributed; branch authorisation is recorded in governance provenance" (ADR-0124 D5 L836–840); Replacement: "The replaced Engram is retained — never removed" (L825–834).
- **Applicable law:** channel (a)+(b) hybrid — new artefacts, governance-gated outcome selection, total retention.
- **Forces:** **DP-C/DP-H** (lineage retention scope).

### S-7 — Understanding Event correction

- **Situation:** a Completed event record contains a provenance error.
- **Corpus position:** "A Completed event record is immutable as history; corrections occur through new events, never by editing the record" (ADR-0123 D8 L1012–1016). Superseded events remain valid lineage sources (L997–1001).
- **Applicable law:** lineage-forward correction. But the *record model* (persisted vs transient vs versioned) is undeclared.
- **Forces:** **DP-D** (and DG-03 Understanding Event Gate adjacency — the two gates share this decision surface).

---

## D1-D4 — Mutability Proposal

**RECOMMENDED — advisory; Authority determination remains external.** The proposal preserves the fail-closed immutable-by-default law exactly as realised, and authorises precisely the evolution channels the ratified corpus already declares. It deliberately recommends the narrowest posture consistent with the corpus, per the planning-reconciliation instruction to optimise for correctness and implementation realism.

### D4.1 Proposed law (single sentence)

> **Every interpretive-layer artefact is immutable once admitted. Change occurs only through: (a) declared Supersedes succession with full predecessor retention (UPS-1..UPS-8); (b) governed lifecycle/status transitions through recorded candidate acts; or (c) evolution-by-new-artefact through Understanding Events with governance-gated outcome selection and total retention of prior artefacts. No in-place edit, no structural merge, and no removal of any admitted artefact exists in F:15.**

### D4.2 Proposed evolution channels

| Channel | Classes | Mechanism | Prerequisite |
|---|---|---|---|
| **(a) Succession** | FA-PERSPECTIVE, FA-LENS | New version record bound to predecessor per UPS-1..UPS-8; Active versions immutable in place; superseded versions retained (ADR-0121 D2.2/D7.2) | **Register Revision Act** declaring the Supersedes bindings (DP-A/DP-B) |
| **(a) Succession (existing)** | FA-ASSERTION | Operational since F:14 (ECOS-F-14-4-d8 §1) | None |
| **(b) Governed transitions** | FA-ENGRAM (lifecycle/validity/acceptance/maturity), FA-ASSERTION (status), FA-RELATIONSHIP (acceptance) | Transition/Review/Re-Evaluation Candidates applied by governance/lifecycle (IA-08 AC9/AC10; ADR-0117 D4; ADR-0132 D4; D13 DP-3=B) | None — model ratified |
| **(c) Evolution-by-new-artefact** | FA-ENGRAM | New Understanding Event → new/replacement/branched engram; Evolved From / Reconstructed From lineage; Evolution Authority gates supersession/branching (ADR-0122 D6; ADR-0123 D8; ADR-0124 D5/D7) | WS-D Understanding Generation runtime; **no engram Supersedes binding required** |
| **(c) Event lineage** | FA-UNDERSTANDING-EVENT | Corrections and supersession through new events; Completed records immutable (ADR-0123 D8) | Event materialisation (DP-D) |

### D4.3 Why the engram gets no Supersedes binding (proposed)

A Supersedes binding on FA-ENGRAM would make `engram update` a *direct succession* operation — admitting successor engram records outside the Understanding Event mechanism. That would contradict the ratified law that "every engram evolution, including rebuild, occurs through a new Understanding Event" (ADR-0123 D8) and would bypass Evolution Authority (ADR-0124 D7: Understanding Engine is "the only evolution mechanism"). The UPS-9 refusal on FA-ENGRAM is therefore proposed to be **retained permanently**, with engram evolution expressed through channel (c) at the runtime layer. *(This is the substance of DP-C option (b)/(c) — see D4.5.)*

### D4.4 Register-revision obligation (stated explicitly, not buried)

Adoption of DP-A/DP-B (recommended) requires a **Register Revision Act** — a formal register-maintenance change under the repository-operations estate ("Register Revision changes only through the recorded register-maintenance pathway", ECOS-F-11-2-d1 §9 SSI-2, VERBATIM; register changes require Authority disposition per the register-maintenance requirements, RM-5/RM-6/RM-12). The Register Revision Act is an **Authority act, not an implementation artefact**: WS-B/WS-C may implement the succession mechanics only after the binding declarations are recorded. F14-RC-D6 row 8 precedent ("New record class requires Register revision by Authority disposition") applies by analogy to binding declarations.

### D4.5 Isolated Authority decision points

| # | Decision point | Options | Binding |
|---|---|---|---|
| **DP-A** | **Perspective Supersedes binding** — declare succession update semantics on FA-PERSPECTIVE | (a) YES — declare binding, enable versioned succession (aligns with ADR-0121 D2.2/D7.2 declared law); (b) NO — perspectives remain update-immutable, evolution deferred beyond F:15 | WS-C Perspective Execution; Register Revision Act |
| **DP-B** | **Lens Supersedes binding** — declare succession update semantics on FA-LENS | (a) YES — declare binding (aligns with ADR-0121); (b) NO — lens execution inherits frozen thresholds | WS-C Lens Execution; Register Revision Act |
| **DP-C** | **Engram evolution record shape** | (a) engram Supersedes binding (direct succession — *contradicts ADR-0123 D8, not recommended*); (b) independent new engrams with Evolved From / Reconstructed From lineage, no Supersedes binding, UPS-9 refusal retained (strict ratified posture); (c) hybrid — successor binding plus lineage fields | WS-D Engram Production; WS-E Re-Evaluation; DG-02 |
| **DP-D** | **Understanding Event record model** | (a) persisted-immutable records per ADR-0123 D8 posture (Completed immutable; Superseded/Archived/Retired states meaningful only if persisted); (b) transient event records (lifecycle states collapse; replay/audit obligations weaken — conflicts with AR-3 reasoning); (c) versioned event records (record succession — corpus SILENT, no declared basis) | WS-B Understanding Event Materialisation; WS-D Understanding Generation; DG-03 |
| **DP-E** | **Understanding Result persistence** | (a) results remain transient/execution-scoped (IA-05 §6.2 strict posture); Understanding Confidence (D13 DP-5=B) copies into engram candidates and event record at construction; (b) results persist as retained operational records (requires a new record-family grade declaration per ADR-0136 D3) | WS-D Understanding Generation; DG-03 adjacency; interacts with D13 DP-5 |
| **DP-F** | **Tranche-wide no-merge ratification** — extend ADR-0122 D6's engram-level rejection of structural aggregation to all interpretive-layer artefacts | (a) ratify tranche-wide (no `Merged From` anywhere; composition is always an Understanding Event); (b) leave engram-scoped only | WS-D Engram Production; WS-E |
| **DP-G** | **Re-evaluation mutation model ratification** — consolidate the already-fixed candidates-only model as the tranche-wide re-evaluation mutation law | (a) ratify candidates-only (IA-09; ADR-0132 D4; IA-08 AC9/AC10; D13 DP-3=B); (b) reopen (not recommended — would contradict ratified text) | WS-E Re-Evaluation; WS-E Engram Maturity |
| **DP-H** | **No-removal invariant scope** — the ADR-0122/0124 engram no-removal invariant + UPS-1/UPS-6 retention: does it bind all F:15 interpretive artefacts (perspective/lens versions, events, engrams, derived-assertion lineage)? | (a) ratify tranche-wide (preservation-default, consistent with ADR-0136 D3 and DEL-6); (b) per-class declaration only | WS-D; WS-E Derived Assertions; WS-F Retired Content Plane adjacency |

### D4.6 What this proposal deliberately does NOT do

- Does not lift G-6 by assertion — G-6 closes only when the declared channels are executable (WS-C/WS-D/WS-E realisation); this pack fixes the law those workstreams must implement.
- Does not authorise any new mutation operation — the mutation surface remains exactly Persist / Update(§4) / Delete(§5) (AUP-2); channel (c) composes existing operations.
- Does not touch relationship mutability law — complete and correct as ratified (ADR-0118); executable machinery is outside the F:15 interpretive boundary.
- Does not amend any ADR — every channel above is assembled from existing ratified text; where the register must change, the change is directed as an Authority act (D4.4).
- Does not alter Scenario Corpus behaviour (COND-DS-C / commission amendment A-5).

---

## D1-D5 — Recommended Authority Determination

**RECOMMENDED determination text for AUTHORITY-ECOS-F-15-D1-DISPOSITION-01.** The Authority may adopt, amend, or reject each clause independently. MUT-1..MUT-5 are corpus-grounded and low-risk; DP-A..DP-H require explicit Authority choice.

### Recommended determination clauses

**MUT-1 — Immutable-by-default law.** Every interpretive-layer artefact (Perspective, Lens, Engram, Understanding Event record, Derived Assertion lineage) is immutable once admitted. In-place mutation of an admitted record is refused (F:11-2-d1 §4 model; OC-0/AUP-2/AUP-8). The realised UPS-9 typed refusals on FA-PERSPECTIVE, FA-LENS and FA-ENGRAM are doctrine-conformant and remain in force except where a determination below authorises a declared change.

**MUT-2 — Three evolution channels.** Mutation of interpretive-layer state occurs only through: (a) declared Supersedes succession with full predecessor retention (UPS-1..UPS-8); (b) governed lifecycle/status transitions through recorded candidate acts; (c) evolution-by-new-artefact through Understanding Events under Evolution Authority with governance-gated outcome selection. No fourth channel exists (AUP-2).

**MUT-3 — Perspective and Lens versioned succession.** Per ADR-0121 D2.2/D7.2 (ratified): every change produces a new version; Active versions are immutable in place; superseded versions are retained for replay, audit and historical reproducibility; perspective and lens evolution tracks remain separate (D2.4/D7.6); lens changes never auto-invalidate engrams (D7.4).

**MUT-4 — Engram evolution model.** Engram evolution occurs exclusively through Understanding Events (ADR-0122 D6; ADR-0123 D8). Engrams are never structurally merged (`Merged From` is replaced by `Evolved From`, ADR-0122 D6); replaced and branched lineages are retained and attributed under Evolution Authority (ADR-0124 D5); history is retained even for Mutable preservation mode (ADR-0122 D6). *(Substance of DP-C: the Authority is directed to adopt option (b) — lineage without succession binding — or record its alternative.)*

**MUT-5 — Re-Evaluation mutation model.** Re-evaluation never directly mutates authoritative artefacts (IA-09; ADR-0132 D4). All application occurs through candidates — Re-Evaluation Candidates, Maturity/Dissonance Transition Candidates (IA-08 AC9), review outcomes (ADR-0117 D4) — applied by existing governance and lifecycle processes. Confidence change creates Re-Evaluation Candidates only per D13 DP-3=B. *(Consolidates DP-G.)*

**MUT-6 — Register Revision direction.** Should the Authority adopt DP-A/DP-B, the Authority directs a Register Revision Act declaring Supersedes bindings on FA-PERSPECTIVE and FA-LENS per ADR-0121's ratified versioned-succession law. WS-B/WS-C implement succession mechanics only after the bindings are recorded. FA-ENGRAM receives **no** Supersedes binding (MUT-4; ADR-0123 D8).

**MUT-7 — Decision points.** The Authority dispositions DP-A through DP-H (§D4.5) explicitly. *(Determination pack presents options only; Authority selection recorded in the disposition.)*

### Success criteria check (commission)

| Commission requirement | Pack coverage |
|---|---|
| D1-D1 Mutability Doctrine Review | §D1-D1 — law in force, realised estate, per-class ratified law, inferred pattern, F:14 posture, open items |
| D1-D2 Existing Lifecycle Matrix | §D1-D2 — declared-vs-executable per class with ALIGNED/DIVERGENT/UNMATERIALISED posture |
| D1-D3 Evolution Scenarios | §D1-D3 — seven scenarios (S-1..S-7) each forcing an explicit decision |
| D1-D4 Mutability Proposal | §D1-D4 — law statement, channel table, engram-binding rationale, register obligation, DP-A..DP-H |
| D1-D5 Recommended Authority Determination | §D1-D5 — clauses MUT-1..MUT-7 ready for disposition |
| "The Authority can determine UPS-9 future posture without ambiguity" | UPS-9 future posture is resolved per class: FA-ASSERTION unchanged; FA-PERSPECTIVE/FA-LENS gain bindings via Register Revision Act (if DP-A/DP-B adopted); FA-ENGRAM retains its refusal permanently (MUT-4); all other classes unchanged |
| "The Authority can issue AUTHORITY-ECOS-F-15-D1-DISPOSITION-01 without ambiguity" | All DG-02 questions answered per class; no silent assumptions; every clause cited; corpus silences stated as SILENT |

### DG-02 gate closure assessment

| DG-02 Authority question | Pack answer |
|---|---|
| Are Perspectives immutable? | In-place: YES (MUT-1; D7.2 "Active versions are immutable in place"). Evolvable: YES via versioned succession (MUT-3) subject to DP-A |
| Are Lenses immutable? | Same as Perspectives (ADR-0121 D2.2/D7.2; AR-4) subject to DP-B |
| Are Engrams immutable? | In-place: YES permanently (MUT-4 — no succession binding proposed). Evolvable: YES via Understanding Events only (channel c) |
| Are Understanding Events immutable? | Completed records: YES as history (ADR-0123 D8). Record model: DP-D |
| Versioned? | Perspectives/Lenses: YES (declared). Engrams: NO — lineage-based, not versioned. Events: SILENT → DP-D |
| Mutable-with-history? | YES as the universal shape — every channel retains full history (UPS-1/UPS-6; ADR-0121 D2.2; ADR-0122 D6 "History is retained even for Mutable Engrams"; ADR-0124 D5) |
| Successor-based? | FA-ASSERTION: YES (operational). FA-PERSPECTIVE/FA-LENS: proposed YES (DP-A/DP-B). FA-ENGRAM: NO (MUT-4). Events: SILENT → DP-D |
| Branchable? | YES for engram lineages under governance branch authorisation (ADR-0124 D5 Branched; both lineages retained) |
| Mergeable? | Proposed NO — DP-F ratifies ADR-0122 D6's aggregation rejection tranche-wide; composition is always an Understanding Event |
| What parts are evolvable / fixed? | Fixed: admitted record content, predecessor history, provenance chains (UPS-4), identity. Evolvable: version succession (perspective/lens), lifecycle/validity/acceptance/maturity states (candidates), lineage extension (engram/event), governance-gated supersession/branching |
| Blocks | DG-02 blocks WS-C (Perspective Execution, Lens Execution), WS-D (Engram Production), WS-E (Engram Maturity, Derived Assertions, Re-Evaluation) — per Addendum-01. Unblocked for WS-B on closure, subject to DP-D for event materialisation |

---

## Appendix — Evidence source index

| Estate | Files surveyed | Authority grade |
|---|---|---|
| F:11 repository-operations estate | `Tranche-11-Advanced-Repository-Capabilities/ECOS-F-11-2-d1-repository-operations-specification.md` §1 (OC-0), §4 (UPS-1..UPS-10), §5 (DEL-1..DEL-9), §8 (AUP-1..AUP-8), §9 (SSI-2) | Programme estate (operational law in force) |
| Shared understanding (13 models) | engram-model (F:5), perspective-model (F:4), understanding-model (F:6), synaptic-model, operational-model (F:12), governance-model (F:7) — at `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/` | Programme corpus (READ-protected) |
| Implementation architecture | IA-05 Understanding & Evaluation Contract (§2.3, §6.2, §9, §13, §14; IA-05-O1), IA-08 Engram Lifecycle & Maturity Contract (AC9, AC10, §15A), IA-09 Re-Evaluation | IA contracts |
| Platform decisions | PSU-007 Reference Resolution & Knowledge Lifecycle (§ PSU-007.18, Relationship Lifecycle L698–720) | Platform contracts |
| Ratified ADRs | ADR-0116 (via 0132 citations), 0117, 0118 (D3/D7/D8/D9), 0121 (D1/D2/D7, OC-4), 0122 (D5/D6/D7/D8), 0123 (D2/D7/D8, OC-3/AR-3), 0124 (D2/D5/D7), 0132 (D4/D5/D12), 0136 (D2/D3) at `docs/adr/` | ADR-RATIFIED |
| Contracts register | `lattice/contracts/families/fa-knowledge.yaml` L1067–1089 (FA-UNDERSTANDING-EVENT declaration) | Register Revision 14 |
| F:14 deliverables | F14-RC-D6 (rows 7, 8, 19, 20), ECOS-F-14-4-d8 Knowledge Evolution Demonstration (§1–§4) at `.../ECOS-F/Tranche-14-Lattice-1-0-Implementation-Realisation/` | ACCEPTED-DELIVERABLE |
| Authority dispositions | AUTHORITY-ECOS-F-15-D13-DISPOSITION-01 (DP-1=B, DP-3=B, DP-5=B interactions); F:14 closure review §9 (G-6 routing); WTW-10-B adoption chain | AUTHORITY-DISPOSITION |
| Design concerns | `design-concerns/candidates/chorais-foundations-01/` | CANDIDATE-GRADE — **SILENT on artefact mutability** (verified in the D13-adjacent survey); contributes nothing to this determination |
