# ECOS-F:8:7 — D-3 Trust–Provenance Separation Review

> Work unit: **ECOS-F:8:7** — Registry Seam Resolution & Trust Consumption.
> Commission: **AUTHORITY-ECOS-F-8-7-COMMISSION-01** (verbatim at this
> directory: `ECOS-F-8-7-commission-authority-act.md`). Date: 2026-11-27.
>
> **INTEGRATION RECORD — SPECIFICATION ONLY.** This deliverable
> demonstrates continued ADR-0157 compliance at the integration point
> between provenance carriage (:8:4, accepted) and trust consumption
> (D-2 of this work unit). It implements no code, creates no discovery,
> execution, Engram or replay runtime or capability, persists no trust
> state, propagates no trust outcome, amends no doctrine, and alters no
> ADR-0157 or ADR-0152 semantics (commission §6). The :8:4 separation
> review is consumed unchanged; this record extends its verification to
> the resolution → trust composition. Semantic-only specification: no
> serialisation format is adopted (ADR-0157 D-11; routed concern RC-3,
> :8:1 D-8).

---

## 1. Commission question answered

**Q3** — "How do provenance and trust interact without blending?"
(commission §4, L109–111). Acceptance criteria served: **AC-8-7-6**
(no trust value travels with the artefact), **AC-8-7-7** (no trust value
enters provenance), jointly with C-4 (no trust propagation path exists)
and S-3 (trust/provenance separation remains intact, commission §9
L384–385).

## 2. Governing law consumed unchanged

| Authority | Consumed position | Locator |
|---|---|---|
| ADR-0157 D-5 | MUST-NOT-travel: "trust verdicts, authority grants, interpretations or acceptance decisions" never travel as provenance | `docs/adr/ADR-0157-registry-trust-and-provenance-model.md` D-5 L339–343 |
| ADR-0157 D-5 (Sufficiency Clarification) | "Carried provenance is NOT trusted provenance. The carriage floor establishes EVALUABILITY. It does not establish acceptance, authority or trust. A provenance set may satisfy the complete carriage floor and still result in Authority Rejected. This reinforces TR-3: trust is evaluated, not propagated." | same, D-5 L345–353 |
| ADR-0157 D-6 | Provenance consumed read-only; favourable provenance never writes a trust outcome; outputs are conditions-not-records | same, D-6 L367–393 |
| ADR-0157 D-8 | FF-8/FF-9/FF-3/FF-10; NO NEW CLASSES; ownership precedence Discovery → Resolution → Trust → Compatibility | same, D-8 L425–452 |
| :8:4 D-5 | The accepted trust–provenance separation review for the carriage layer — consumed, not amended | `ECOS-F-8-4-d5-trust-provenance-separation-review.md` (incl. §7 closest-approach) |
| :8:4 D-1..D-2 | PR-1..PR-6 carriage model; CR-5 append-only extension; read-only consumption | `ECOS-F-8-4-d1-provenance-specification.md`; `ECOS-F-8-4-d2-pr1-pr6-carriage-model.md` |
| :8:1 D-6 I-F | INV-8-26..INV-8-29 | `ECOS-F-8-1-d6-invariant-catalogue.md` L80–86 |

## 3. The non-blending principle at the integration point

The Consumption Wave delivered a provenance chain that is **complete,
answerable and read-only**. This work unit delivers a trust relationship
that is **stateless and use-local**. The non-blending principle holds at
their junction because the two channels differ in every property ADR-0157
distinguishes:

| Property | Provenance channel (:8:4, consumed) | Trust channel (D-2, integrated) |
|---|---|---|
| What flows | PR-1..PR-6 elements (facts about origin, lineage, construction) | Nothing flows; evaluation happens locally from D-3 inputs (ADR-0157 D-3 L273–277) |
| Direction | Travels with the artefact (carriage) | Exists only inside a use point |
| Persistence | Chain extends only (CR-5); persisted as artefact state | Zero persistence (INV-8-26); verdict discarded post-use (D-2 §4) |
| Effect of favourable content | None on trust — "favourable provenance never writes a trust outcome" (D-6) | Evaluation may permit; the permission is a condition, not a state |
| Failure semantics | FF-9 when an element is unanswerable at evaluation | FF-10 on refusal; FF-9 as the cause class (D-2 §7) |

**Carriage ≠ evaluation.** The provenance floor establishes evaluability
(D-5 L348–349), and nothing more: a complete PR-1..PR-6 chain may still
result in Authority Rejected (L350–351). Integration preserves this
asymmetry exactly — the artefact's carriage completeness is a
*precondition* for Layer B to evaluate (D-2 LB-1), never a *cause* of
permission (D-2 §3–§4).

## 4. Per-element separation across PR-1..PR-6

Each carriage element is verified against the blending hazards at the
resolution → trust junction:

| Element | Carries (consumed, :8:4) | Cannot carry (consumed, ADR-0157) | Separation at the junction |
|---|---|---|---|
| PR-1 Origin | Origin/authorship facts of the artefact | No trust verdict about that origin | Authority Trust under D-2 is *evaluated* from such facts at use; the fact ≠ the verdict (D-5 L347–353) |
| PR-2 Construction | Deterministic construction lineage | No acceptance decision | Construction determinism (R-C5, INV-8-21/8-22) is replay evidence, never trust evidence sufficient by itself |
| PR-3 Inputs | Pinned input carriage | No "trusted inputs" flag | Input pinning supports replay (M6-2/M6-10); Layer B never reads it as a trust posture |
| PR-4 Environment | Pinned environmental context | No environment trust grant | Same asymmetry as PR-3 |
| PR-5 Authority context | Authority claims/context as carriage | No authority grant or verdict | "A designation is a name: it references authority and never confers it" (`register.yaml` L420–425); authority claims travel, authority trust is evaluated (D-2 LB-3) |
| PR-6 Integrity Context | Change-detectability participation | No integrity *attestation* of trust | Detectability is a requirement mechanism, never a trust signal |

## 5. Closest-approach analysis (format per :8:4 D-5 §7)

The points where trust and provenance come nearest to blending in the
integrated posture, and the consumed law that holds them apart:

| # | Closest approach | Why it is not blending | Consumed trace |
|---|---|---|---|
| CA-1 | Authority context (PR-5) and Authority Trust (D-2 input) share the word "authority" | PR-5 carries authority *claims* (names, references); Layer B *evaluates* them locally into Authority Trust. The claim travels; the trust does not. "Carried provenance is NOT trusted provenance" (D-5 L347) | ADR-0157 D-2/D-5; `register.yaml` L420–425; :8:4 D-5 CA (authority) |
| CA-2 | Provenance completeness is a Layer-B pre-condition (D-2 LB-1) | A pre-condition for evaluation is not an input to the verdict's *content*; completeness gates evaluability, never permissibility (D-5 L348–351) | D-5 Sufficiency Clarification |
| CA-3 | A refused evaluation (FF-10) is tempted to be recorded "so the next use need not re-evaluate" | Recording the refusal would be trust-state persistence (INV-8-26 breach) and propagation (INV-8-28 breach). The lifecycle discards it (D-2 §4 post-use); every use re-evaluates | D-2 §4; INV-8-26/8-28; TR-3 (D-5 L352–353) |
| CA-4 | The seam resolution condition sits immediately upstream of Layer B | The condition "grants no authority, no capability and no trust" (`register.yaml` L406–411, L457–460); it is context input, not verdict | D-1 §8; D-2 §8 |
| CA-5 | CR-5 chain extension could be imagined to append an "evaluated/trusted" element at a use point | Trust verdicts are a MUST-NOT-travel class (D-5 L339–343); chains extend only with provenance-class elements; no append path exists (D-2 §6) | CR-5; ADR-0157 D-5; :8:4 D-3 monotonicity |
| CA-6 | Replay could be imagined to reuse the original run's trust outcomes | Replay re-runs Layer B at replay-time use points from pinned inputs; it never replays verdicts. Replay produces no governance effect (INV-8-25) | INV-8-25/8-27; D-6 DP-5-3 |

## 6. Layer-A absence (INV-8-29) under integration

The integration adds resolution and trust consumption to the artefact
posture but creates **no Layer-A surface**:

- :8:2 discovery consumption produced candidate sets only — no
  advertisement machinery on the artefact.
- :8:3 admission integration validated admission-side obligations only;
  the artefact remains admission-*subject*, not admission machinery.
- :8:4 carriage carries no trust metadata (D-2 §6).
- D-1 resolution delegates to the seam; the artefact gains no authority
  surface (designation ≠ grant, `register.yaml` L420–425, L457–460).

Layer A remains admission-side and absent from the record (:8:1 D-6 I-F
INV-8-29). No convergence with Layer-A machinery is introduced by this
work unit.

## 7. Propagation-path elimination (C-4)

Candidate propagation paths were examined and each terminates:

| Candidate path | Termination |
|---|---|
| Verdict → artefact field | Artefact record structure contains no trust field (INV-8-26; :8:1 D-1) |
| Verdict → provenance chain | Trust verdicts are MUST-NOT-travel; CR-5 admits provenance-class elements only (CA-5) |
| Verdict → cache of the artefact | "no trust field, trust metadata, trust verdict or trust posture of any kind exists on the record **or any cache of it**" (INV-8-26) |
| Verdict → next use point | Post-use discard (D-2 §4); each use re-evaluates |
| Verdict → seam | The seam grants nothing and persists nothing (`seam.go` L139–143) |
| Verdict → replay record | Replay re-evaluates at use points; verdicts never enter replay inputs (INV-8-21 pins provenance/digest inputs only) |
| Verdict → Engram | No Engram capability exists or is created (commission §6); INV-8-15/8-25 |

No propagation path exists. **C-4: PASS** (specification grade;
demonstration-grade evidence is :8:5/:8:6 scope — D-6 DP-5-3, DP-6-2).

## 8. Acceptance-criteria coverage

| Criterion | Disposition | Evidence |
|---|---|---|
| AC-8-7-6 No trust value travels with the artefact | PASS (specification) | §3 table (direction/persistence rows); §7; INV-8-28; ADR-0157 D-5 L339–343 |
| AC-8-7-7 No trust value enters provenance | PASS (specification) | §4 per-element table; §5 CA-5; CR-5; D-5 exclusion classes |
| C-4 No trust propagation path exists | PASS (specification) | §7 termination table |
| S-3 Trust/provenance separation remains intact | PASS (specification) | §3–§6; :8:4 D-5 consumed unchanged; this record extends, never amends |

*End of D-3.*
