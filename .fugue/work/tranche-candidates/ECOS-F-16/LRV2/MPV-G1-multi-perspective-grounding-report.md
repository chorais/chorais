# MPV-G1 — Multi-Perspective Grounding Report

**Commission:** AUTHORITY-ECOS-F-16-MPV-01 (Multi-Perspective Validation — Operational Conditioning Coverage Programme)
**Programme:** ECOS-F:16 Operationalisation, Applications & Successor Validation
**Artefact class:** Grounding & Realisation-Gap Determination — **CANDIDATE**
**Executor posture:** recommendation of record only — the executor does not self-ACCEPT; the MPV-01 outcome determination and any realisation commission remain the Authority's acts.
**Date:** 2026-12-10
**Lattice HEAD:** `559619a` (unchanged throughout — read-only grounding; G-11/G-12 intact; no Go code created or modified)

---

## 1. Question of Record

MPV-01 §3/§4: for a fixed evidence estate, question set and lens set, can **multiple perspectives simultaneously condition a single understanding formation** — traceably, replayably, governed, explainably?

The act explicitly excludes (§4): multiple records, multiple runs, and **perspective comparison** — already well exercised.

## 2. Grounding Method

Read-only inspection of the runtime of record (no execution, no modification).

**Working-tree disclosure:** the lattice working tree carries uncommitted, not-of-record modifications (+356 lines across 5 files) comprising the RL-1/RL-2 lens conditioning carriage (`LensVocabularies`, `LensConditionings`, `LensConditioningDigest` in provider.go; lens realisation wiring in cmd/lrv/main.go). Grounding was performed against the working tree, and **verified identical at HEAD `559619a` for the entire perspective plane**: HEAD's `Conditioning` carries the same singular `DeclaredPerspective string` (§87–89), HEAD contains the same `runMultiPerspective` semantics (§105 flag doc, §364, §487 `perCfg.perspectiveName = pl.perspective`), and **zero diff lines** between HEAD and the working tree touch `DeclaredPerspective`, `perspectiveName` or `runMultiPerspective`. The findings below therefore hold for both the committed runtime and the working tree:

- `internal/generation/provider.go` — the `Conditioning` carriage (PI-1..PI-5 + LV-1/LV-2)
- `cmd/lrv/main.go` — `runMultiPerspective` (§364), `run` (§661+), conditioning construction (§874+)
- `internal/perspective/` — runtime surfaces and test goldens
- Prior evidence of record: PC-02 chain, RL1-D1..D6, RL2-D1..D6, OA-D7 boundary #3, LV-02 quarantine disclosure (`LRV2-LV02/run-01/invalid-single-mode-leg/DISCLOSURE.md`)

## 3. Findings of Record

### F-1 — The conditioning carriage is singular by design

`generation.Conditioning` (provider.go §87) carries:

- `DeclaredPerspective string` — PI-1, *"the perspective the execution reasons from within"* (singular by contract; ADDENDUM-02 §7)
- `PerspectiveExplanation string` — PI-5, one explanation
- plus `LensChain`, `ReasoningQuestion`, `EvidencePrioritisation`, `ConfidenceFamilies`, `LensVocabularies` (RL-1), `LensConditionings` (RL-2)

`conditioned()` requires a non-empty `DeclaredPerspective`; the struct documentation states *"a non-nil Conditioning with no declared perspective is refused by providers"*. There is **no field, slice or map for a perspective set**. No plural-perspective carriage exists anywhere in `internal/generation`.

### F-2 — `-multi-perspective` is perspective comparison, not simultaneous conditioning

`runMultiPerspective` (cmd/lrv/main.go §364):

1. Builds an execution plan of **one independent run per declared perspective × question** (Independent Runs question model, EXECUTION-01 §5).
2. Binds a **single** `perCfg.perspectiveName` per planned run (§487) and invokes the **unchanged single-run path** — the in-code non-goal states *"the execution body is untouched"*.
3. Emits the PE-D5 **comparative difference report** across the per-perspective journals.

Flag documentation of record: *"execute one independent run per declared perspective of the descriptor of record, with per-perspective journals and a comparative difference report (PERSPECTIVE-EXECUTION-01 §3)"*.

**Classification:** this is Perspective Comparison — precisely the category MPV-01 §4 excludes from the test. It is real, operational and well exercised (PERSPECTIVE-EXECUTION-01; the RL2 llv corpus ran through it), but it produces **N formations each conditioned by one perspective**, never **one formation conditioned by N perspectives**.

### F-3 — No composition, ordering, conflict, weighting or simultaneous-attribution mechanics exist

Searched across `internal/generation`, `internal/perspective`, `internal/lens`, `cmd/lrv`:

- **Composition** — no mechanism merges two or more perspectives into one conditioning carriage or one formation.
- **Ordering** — no perspective ordering surface exists (contrast lens ordering, realised in RL-3 via order-sensitive conditioning digests).
- **Conflict** — `internal/perspective` contains "competing perspectives — differences explicit" language **in test goldens only** (D2 divergence tests: different perspectives must produce different working sets). There is no runtime competition, reconciliation or conflict-visibility mechanism over simultaneous perspectives.
- **Weighting** — no perspective weighting surface exists anywhere.
- **Visibility/Attribution** — attribution exists per-run (PI-1/PI-5 carry the single declared perspective into the journal and prompt), but there is no simultaneous multi-perspective attribution surface.

### F-4 — Consistency with the boundary of record

This grounding confirms OA-D7 #3 exactly: *"Multi-perspective conditioning under operation — single-perspective scope disclosed; not exercised."* The LV-02 quarantine disclosure additionally established that the conditioning carriage requires the `-multi-perspective` invocation path (GAP-7) — even single-perspective conditioning is multiplex-bridged.

## 4. Consequence for the MPV-01 Corpus

**The MPV-1..5 scenario corpus is not executable as commissioned.**

- MPV-1 (Scientific + Historical → one formation): no pathway.
- MPV-2 (Scientific + Religious, competing truth models visible): no simultaneous-carriage mechanism; the multiplex would run two separate formations and compare.
- MPV-3 (Governance + Operational): same.
- MPV-4 (Preservation + Evolution): same.
- MPV-5 (three-way composition without collapse): no composition mechanics exist to collapse or preserve.

Executing the corpus via the existing multiplex would:

1. Test the act's **excluded category** (perspective comparison), violating §4; and
2. Produce outputs that **cannot satisfy AC-MPV-2/3/10 or TD-MPV-2** — a composite-perspective workaround (e.g. a single declared perspective whose explanation names two viewpoints) would render influence attributable only to one synthetic label, not to distinguishable perspectives.

Per the act's own discipline (§11: *"those outcomes become evidence; they are not to be hidden"*), the honest execution outcome is recorded here rather than a silent substitution.

## 5. Determination Recommendation

Per the LENS-VALIDATION-01 precedent (Lens Structure present → Lens Influence unproven → RL-1 realisation commission → RL-2/RL-3 → LENS-VALIDATION-02 corpus → FULLY EXERCISED), the executor recommends the Authority determine:

> **MULTI-PERSPECTIVE CONDITIONING REQUIRES FURTHER REALISATION.**

and, if accepted, commission the realisation analogue of RL-1:

- **MPV-RL-1 (proposed scope):** multi-perspective conditioning carriage — extend the conditioning surface to carry a perspective set (composition), with declared ordering, conflict-visibility semantics (CR-4 visibility resolution is the natural precedent from RL-3), weighting, and a simultaneous-attribution surface; runtime placement per the RL-1 placement doctrine (semantics in runtime, binding in harness; nothing trapped in `cmd/lrv`).
- **Then** the MPV-1..5 corpus executes under E0–E5 evidence standards with TD-MPV-1..5 assessable.

## 6. Deliverable Status of Record (honest deferral)

| Deliverable | Status | Reason |
|---|---|---|
| MPV-D1 Perspective Composition Matrix | NOT PRODUCIBLE — deferred | Requires simultaneous-conditioning execution; no runtime pathway (F-1/F-2/F-3) |
| MPV-D2 Perspective Conflict Analysis | NOT PRODUCIBLE — deferred | No conflict mechanics exist to observe (F-3) |
| MPV-D3 Perspective Attribution Analysis | NOT PRODUCIBLE — deferred | Attribution surface is single-perspective per formation (F-1) |
| MPV-D4 Replay & Governance Analysis | NOT PRODUCIBLE — deferred | No multi-perspective formation exists to replay |
| MPV-D5 Coverage Closure Recommendation | **PRODUCED — this report §5** | Realisation gap determination with commission recommendation |
| MPV-D6 Final Multi-Perspective Determination | AWAITING AUTHORITY | Executor recommendation: Requires Further Realisation; determination is the Authority's act |

No deliverable is silently substituted by multiplex comparison output. No MPV acceptance criterion is claimed. TD-MPV-1..5 are not assessable this cycle.

## 7. Architecture Protection

- No Go code created or modified (G-11 intact; lattice HEAD `559619a` unchanged; working-tree modifications remain the user's, disclosed as not-of-record).
- No commits, merges, tags (G-12 intact).
- Replay, Recovery, Governance and Evidence Lineage doctrines untouched.
- No accepted Tranche-15 / WS-F / LRV2 evidence invalidated.
- The LV-02 quarantine material remains retained verbatim.

## 8. Traceability

- Boundary of record confirmed: OA-D7 #3 (multi-perspective conditioning under operation — not exercised).
- Invocation warning of record: CE-D5 GAP-7 / CF-WSG-5 (conditioning requires `-multi-perspective`; single-run mode silently produces no carriage).
- Precedent chain: PC-02 (perspective influence) → LENS-VALIDATION-01 → RL-1..RL-3 (lens influence → conditioning → interaction) → LV-02 (lens coverage). MPV-01 grounding finds the perspective plane at its own LENS-VALIDATION-01-equivalent stage.
- Proposed RTM/CEM/LRV2-D9 rows deferred to the realisation commission (per RL-1 §12 discipline — rows follow realised capability).
