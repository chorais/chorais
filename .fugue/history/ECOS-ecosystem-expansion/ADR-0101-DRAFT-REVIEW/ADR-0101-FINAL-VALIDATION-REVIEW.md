# ADR-0101 Final Validation Review

**Subject:** `docs/adr/ADR-0101-plugin-distribution-manifest-identity.md` — amendment application and final validation
**Commission:** Authority chat direction (amendment application authorised); no AD- disposition ID minted (gap recorded, per established handling)
**Date:** 2026-10-27
**Executor:** Current Fugue Executor
**Prior artefacts:** `ADR-0101-DRAFT-REVIEW.md` (PASS WITH AMENDMENTS) · `ADR-0101-AMENDMENT-REVIEW.md` (amendments absent from artefact)
**Authorised by commission:** amendment application, final validation, ratification readiness determination
**Not authorised / not done:** architectural redesign, ADR scope expansion, implementation work, successor-boundary changes, ratification, status change, README amendment

---

## Executive Summary

Phase 1 applied the full accepted amendment package — A-1 through A-15 plus
the two authority clarifications (Identity vs Compatibility; Registry
Relationship) — to `docs/adr/ADR-0101-plugin-distribution-manifest-identity.md`.
The ADR grew from 738 to 860 lines. Every application was additive or a
targeted replacement; the core model, section structure, and normative spine
are unchanged. Status remains Draft; `docs/adr/README.md` was not touched.

Phase 2 validates: all agreed amendments are applied; no material
contradiction exists with ADR-0006 or ADR-0095–0100; boundaries against
planned ADR-0102–0106 are clean; the FB-3/fabrication posture remains
appropriately flexible; and no ratification-blocking issue remains.

**Verdict: PASS.**

---

## Amendments Applied

Line locators verified by full re-read of the amended file (860 lines).

| Item | Amendment | Applied at |
|---|---|---|
| A-14 | Date resolved (2026-10-27); Status unchanged (Draft) | L5 |
| A-8 | Manifest declaration-carrying reserved; no schemas defined | L228–230 |
| Clar-2 | Registry Relationship: not all Registry Objects derive from Plugins; ADR-0101 defines the Plugin-originated path; other origins out of scope | L260–268 |
| A-9 | No additional runtime lookup layer; RegistryHub operates on Registry Objects; ADR-0097 consumed | L270–274 |
| A-13 | Vocabulary note: Plugin Identity enters vocabulary via this ADR (ADR-0099); distinct from loose estate "plugin" usage | L290–294 |
| A-3 (syntax) | Fully qualified addressing shows namespace prefix (`example.chorais.qdrant@2.0`) | L316–320 |
| Clar-1 | Identity vs Compatibility separation; ADR-0101 identity, ADR-0006 compatibility; no compatibility redefinition | L348–354 |
| A-5 | Identity Persistence: survives registration changes | L366–370 (§6.5) |
| A-1 | Shorthand Addressing: `name`/`name@latest` are not identities; resolve to concrete identity before execution | L374–388 (§6.6) |
| A-4 | Deployment Version: plugin version is the deployment version; no independent deployment versions | L392–396 (§6.7) |
| A-3 (scope) | §7 composition scoped to Plugin-originated Registry Objects | L416 |
| A-3 (scheme) | §7.1 Addressability: composed form (`example.chorais.qdrant.qdrant-db@2.0`); stdlib/workspace versioning unaffected | L420–430 |
| A-10 | §8.2 replay re-derivation treats frozen Plugin Identity as a validation constraint; composes with ADR-0096 and ADR-0100 | L468–470 |
| B-3 | §9 enforcement semantics deferred to future provenance/trust/integrity concern | L492 |
| A-2 | Namespace requirement: manifest without namespace fails admissibility | L540 |
| A-6 | Namespace authority and sub-namespace semantics deferred to governance | L542 |
| A-15 | §12.3 Admission Mechanics deferred to future resolution/admission architecture; placement respects ADR-0097 (hub does not host registration) | L574–578 |
| A-11 | §13.4 rewritten to authority wording: fabricated registry-object identities must not become architecturally indistinguishable from resolved identities | L632 |
| A-12 | Web/editor plugin systems: shared vocabulary only, no shared runtime | L720–722 |
| A-7 | RA-6: Deployment Unit is Identity — rejected | L780–788 |

Unchanged by design: §13.2 (no Resolve-or-Fail mandate), §13.3 (outcome
taxonomy deferred, no preference), OQ-5 (fabrication policies → ADR-0104),
OQ-1 (category question deferred), §18 Outcome, Status block.

---

## Validation Against Ratified Baselines

**ADR-0006** — no contradiction. §6.3 now states the ownership split
explicitly (identity = ADR-0101; compatibility = ADR-0006) and disclaims
compatibility redefinition. The major-match compatibility model (ADR-0006
L19–22, admissibility checks L37, INV-10/11/16 L44–46) operates on version
strings of registry entries and presupposes distinct version identities —
exactly §6.3's model. Observed note: ADR-0006's Status field reads
"Proposed"; the authority designation in this commission governs ownership
regardless.

**ADR-0095** — no contradiction. No resolution-domain content was added; §6.6
requires shorthands to resolve before execution, consistent with the domains
model.

**ADR-0096** — no contradiction. §8.2's new composition sentence treats the
frozen Plugin Identity as a constraint against which replay re-derivation is
validated — composing with, not overriding, the re-derivation posture and
AF-6. §11's namespace admissibility requirement feeds the existing
admissibility stage of the ratified chain. §12.3 defers admission mechanics
rather than redefining the chain.

**ADR-0097** — no contradiction; reinforced. §5.5 records ADR-0097
consumption and the no-additional-lookup-layer guard; §12.3's placement
constraint (RegistryHub does not host registration) mirrors the F-list.

**ADR-0098** — no contradiction. No participation-machinery content was
added.

**ADR-0099** — no contradiction; enforced. §6.1's vocabulary note implements
binding rule 3 (new terms enter through their own ADR). §6.6's
shorthand-is-not-identity is consistent with identity being produced by
selection and freeze.

**ADR-0100** — no contradiction. §8.2 composes with AF-6; OQ-1 remains
deferred (no category created); §6.1's note creates no category.

---

## Remaining Concerns

Non-blocking, recorded for the authority's ratification act:

1. **ADR-0006 status field** reads "Proposed" while §6.3 designates it the
   compatibility owner. The commission's authority designation governs; any
   regularisation of ADR-0006's status is separate programme business.
2. **§6.2 dual examples** (unqualified `qdrant@2.1.0` alongside the qualified
   `example.chorais.qdrant@2.0`) are intentional — identity core versus fully
   qualified addressing — recorded here so the pairing is not later read as
   ambiguity.
3. **Estate migration distance** stands as catalogued in the draft review
   (version hardcodes, FB-3 marker loss, plugin-origin carrier, manifest
   absence, incremental ingestion, INV-1 plugin dimension, ExecutionContext
   carrier). These are successor implementation concerns; the ADR is
   target-state and none is a ratification blocker.
4. **The ADR file remains untracked in git.** Committing it (post-ratification
   housekeeping) would make the ratification act diffable.
5. **Post-ratification acts pending with authority disposition:** status
   Draft → Ratified; `docs/adr/README.md` index entry. The prior
   record-trail gap (no ADR programme record) is now closed —
   `PLUGIN-ARCHITECTURE-ADR-PROGRAMME-RECORD-01.md` exists and was consumed
   as a commission input.

---

## Boundary Validation

**ADR-0102 (planned, Capability & Trait)** — clean. §15 Neutral intact; §10
mentions Capabilities only as hydration examples (pre-existing wording); no
capability model, vocabulary, or matching semantics introduced.

**ADR-0103 (planned, Resource)** — clean. Same posture as ADR-0102; no
resource model introduced.

**ADR-0104 (planned, Resolution, Selection, Admission & Candidate Sets)** —
clean, with explicit deferrals now recorded: §12.3 (admission mechanics),
§13.2 (resolution behaviour), OQ-5 (fabrication policies). §13.4 constrains
distinguishability only — it does not own or pre-select policy. §8.2's
replay composition correctly stays with ratified ADR-0096 rather than
leaking replay mechanics into ADR-0104.

**ADR-0105 (planned, Provenance, Trust & Integrity)** — clean. §9 keeps its
normative requirement and now explicitly defers enforcement semantics (L492).
No trust or integrity machinery defined.

**ADR-0106 (planned, Chord Query Surfaces & Collection Semantics)** — clean.
No query, collection, or grammar content; §15 Neutral intact.

Programme-record boundary principles BR-1…BR-5 are respected: identity
remains separate from capabilities, resources, and queries; no collapse of
provenance/trust/integrity/governance; runtime/language separation untouched.

Scope discipline: every addition sits within the programme record's ADR-A
definition (Plugin, Distribution, Manifest, Identity, Version, Deployment,
Registry Relationship, Hydration). No scope expansion occurred.

---

## Ratification Readiness

**Verdict: PASS.**

Basis:

- All accepted amendments (A-1…A-15) and both authority clarifications are
  applied and line-verified.
- No material contradiction with ADR-0006 or ADR-0095–0100.
- Boundaries with planned ADR-0102–0106 are clean; deferrals to ADR-0104 and
  ADR-0105 are explicit.
- The FB-3/fabrication posture remains appropriately flexible: future
  fabrication models are permitted, future failure models are permitted,
  outcome ownership is deferred to ADR-0104, no outcome is pre-selected, and
  fabricated registry-object identities must remain distinguishable from
  resolved identities (§13.4, authority wording).
- No ratification-blocking issue remains. The ADR is suitable for authority
  ratification.

Per commission: ratification has NOT been performed; Status remains Draft;
`docs/adr/README.md` was not amended. Those acts belong to the authority's
separate ratification disposition.