# ADR-0101 Amendment Review

**Subject:** `docs/adr/ADR-0101-plugin-distribution-manifest-identity.md` — amendment validation per authority commission
**Commission:** Authority chat direction; no AD- disposition ID minted (gap recorded, per established handling)
**Date:** 2026-10-26
**Executor:** Current Fugue Executor
**Prior basis:** `ADR-0101-DRAFT-REVIEW.md` (PASS WITH AMENDMENTS, A-1…A-15)
**Discipline:** read-only w.r.t. `docs/adr/`; no ADR text rewritten; no implementation planning; no successor ADR drafting

---

## 1. Amendment Assessment

### 1.1 Artefact state — the decisive observation (Observed)

The commission asks whether the accepted amendment recommendations have been
adequately addressed in the amended ADR. The artefact under review has **not
been amended**. `docs/adr/ADR-0101-plugin-distribution-manifest-identity.md`
is line-for-line consistent with the draft reviewed this session (738 lines
vs 737 read; the one-line delta is not an amendment — every content marker is
unchanged). Definitive markers, line-verified this session:

| Review item | Expected change | Artefact state |
|---|---|---|
| A-1 shorthand rule | `name`/`name@latest` resolution recorded | Absent — §6.2 (L274–296) unchanged |
| A-2 namespace requirement | Missing namespace = admissibility failure | Absent — §6/§11 unchanged |
| A-3 addressability scheme + family scoping | SU §9.4 scheme and scoping recorded | Absent — §6.2 examples remain namespace-unqualified (L284–290) |
| A-4 version prohibition | No independent deployment versions | Absent — §6 unchanged |
| A-5 identity persistence | Identity survives registration changes | Absent — §6/§7 unchanged |
| A-6 namespace-GOV deferral | §11 defers authority/sub-namespaces | Absent — §11 (L426–444) unchanged |
| A-7 rejection R4 | RA entry for SU R4 (Deployment Unit = Identity) | Absent — §16 (L616–668) still RA-1…RA-5, RA-4 = Partial Admission |
| A-8 declaration reservation | Manifest declaration-carrying reserved | Absent — §5.3 "Declarations" bare (L219) |
| A-9 lookup-layer guard | No additional runtime lookup layer | Absent |
| A-10 AF-6 reconciliation | §8.2 reconciled or OQ named → ADR-0104 | Absent — §8.2 (L364–378) unchanged |
| A-11 §13.4 scope | Extended to fabricated registry-object identities | Absent — §13.4 (L524–528) unchanged |
| A-12 scope dedication | Web/editor note | Absent — §15 (L552–612) unchanged |
| A-13 vocabulary note | Plugin Identity vocabulary-extension note | Absent |
| A-14 Date placeholder | Real date | Absent — L5 still `YYYY-MM-DD` |
| A-15 admission deferral | §12 defers mechanics to ADR-0104, notes ADR-0097 F-list | Absent — §12 (L448–473) unchanged |

Repo-wide search confirms exactly one ADR-0101 exists (plus this review
directory); the file is untracked in git, so no version-control baseline
exists to diff against. If the amendments were applied in another working
copy, the changes did not reach this file.

### 1.2 Authority clarification 1 — Identity vs Compatibility (Validated)

Authority position: ADR-0101 owns identity; compatibility remains owned by
ADR-0006; the version-identity vs semantic-compatibility observation resolves
through ADR referencing and clarification, not a new compatibility model.

Validation (Observed):

- ADR-0006 (Registry Version Compatibility Model, L15–26) adopts semantic
  versioning with the major-match compatibility rule and deprecation/retirement
  semantics; its invariants INV-10/INV-11/INV-16 (L44–46) and its consequence
  that "admissibility must check version compatibility before use" (L37) are
  compatibility-layer concerns. ADR-0006 claims no identity territory — the
  ownership split is coherent.
- No contradiction with ADR-0099: identity is produced by selection and freeze
  (the addressing and freeze substrate); compatibility evaluation is a
  different act at a different lifecycle moment (admissibility, pre-use) and
  does not produce or alter identity.
- No contradiction with ADR-0096/ADR-0100: freeze at selection/resolution
  (identity act) and compatibility checks at admissibility (policy act)
  compose without collision. ADR-0006's compatibility between versions
  presupposes distinct version identities — exactly ADR-0101 §6.3's model.
- Estate consistency: `SemanticVersion` major-match semantics are implemented
  in the canonical contract (`chorais/chorais/execution/canonical_registry_contract.py`
  L57–93, class grep-confirmed this session) — the estate already operates
  compatibility as a separate layer from any identity notion.
- The reference approach correctly routes BR-2 through an existing ratified
  model rather than inventing one. Validation condition recorded: when
  applied, the reference should state the ownership split explicitly
  (identity = ADR-0101; compatibility = ADR-0006), not merely cite ADR-0006.
- Adjacency note (Observed): ADR-0014 is a superseded pointer consolidated
  into ADR-0006; ADR-0015 carries the compatibility invariant set. ADR-0006's
  Status field reads "Proposed" (L7) — recorded as observed; the authority
  designation in this commission governs ownership regardless.

### 1.3 Authority clarification 2 — Registry Relationship (Validated)

Authority position: not "all Registry Objects derive from Plugins", but
rather — plugins are architecturally intended to register artefacts into the
Registry; the Registry is the primary destination for Plugin-originated
registrations; ADR-0101 governs Plugin-originated Registry Objects only;
other Registry Object origins may exist outside ADR-0101's scope.

Validation (Observed):

- This resolves review item H-1 (§5.5/§7 unqualified scope, L256) correctly:
  it scopes the ADR to Plugin-originated Registry Objects without over-claiming
  the whole registry estate, and preserves §5.4's registration chain.
- Estate-confirmed: non-plugin registry origins exist today — the drift
  detection ledger registers `runtime.drift.v1` as a registry object following
  canonical invariants INV-1 through INV-25
  (`chorais/chorais/runtime/drift_detection.py` L1316–1319, grep-confirmed
  this session). The clarification matches the estate rather than idealising it.
- Consistent with ADR-0097 A3 (RegistryHub as access host/carrier, not an
  identity authority — the scope statement adds no hub duty) and with INV-4
  namespace families (stdlib/workspace/scena remain outside plugin scope).
- Consistent with ADR-0100: the scope statement creates no new identity
  category — OQ-1 remains deferred. Consistent with SU §9.4 family scoping.

### 1.4 Amendment package adequacy (Validated as intent)

The amendment package — the two clarifications plus the accepted A-1…A-15
set — is adequate to address the prior review. None of A-1…A-15 is superseded
or made redundant by the clarifications; A-10 (AF-6) and A-15 (admission
mechanics deferral) remain necessary; the BR-2 one-sentence separation is
now properly satisfied by the ADR-0006 referencing mechanism. All fifteen
remain unapplied in the artefact (§1.1).

---

## 2. Remaining Concerns

1. **Amendments not applied to the artefact (Observed — actionable).** The
   file remains the pre-amendment draft. Every A-1…A-15 item is absent. If
   application was believed complete, the edit did not reach
   `docs/adr/ADR-0101-plugin-distribution-manifest-identity.md`.
2. **No version-control baseline (Observed).** The ADR is untracked in git;
   amendment validation cannot diff. Post-application, the file should be
   committed so the amendment trail becomes verifiable.
3. **A-10 remains open (Observed).** §8.2 still asserts replay against frozen
   plugin identities with no reconciliation to the ADR-0096/ADR-0100 AF-6
   re-derivation posture. This is the most consequential unapplied item.
4. **A-11 remains open (Observed).** §13.4 still scopes distinguishability to
   "admitted Plugin identities"; the estate's actual fabrication case (the
   `runtime_hub_fallback` marker dropped at construction) remains outside its
   reach until applied.
5. **Record trail (Observed, non-blocking).** No ADR commissioning/programme
   record exists for ADR-0101's drafting; `docs/adr/README.md` does not index
   ADR-0101. Both should land at ratification time.

---

## 3. Ratification Readiness

**The offered three-way scale presumes an amended artefact; the artefact is
unamended.** Accordingly:

- **PASS** — not certifiable: the accepted amendments are absent from the
  file, including the material items (A-2, A-5, A-10, A-11, A-15).
- **PASS WITH MINOR AMENDMENTS** — not accurate: the outstanding amendment
  set is the full A-1…A-15 package, several items of which are material, not
  minor.
- **REQUIRES REWORK** — not warranted: the existing text is sound (prior
  verdict: core faithful, baseline-consistent); what is missing is
  application of already-accepted amendments, not rework of the model.

**Disposition: AMENDMENTS NOT YET APPLIED — application pending; revalidation
required after application.** The prior verdict (PASS WITH AMENDMENTS)
stands unchanged. Expected post-application posture: **PASS**, conditional on
the package being applied as recorded and on a short confirmation pass
covering §1.1's marker list.

No new contradictions were introduced — the artefact text is unchanged, and
the amendment package itself validates cleanly against ADR-0006 and
ADR-0095–0100 (§1.2, §1.3). Boundaries with planned ADR-0102–0106 remain
clean and are, if anything, reinforced (compatibility routed to ADR-0006,
admission mechanics routed to ADR-0104). The FB-3 posture remains
appropriately flexible: nothing in the package forces or prohibits
fabrication; §13.3 deferral and OQ-5 → ADR-0104 stand; A-11, when applied,
adds a distinguishability constraint only and leaves fabrication policy
ownership with ADR-0104.

---

## 4. Recommended Actions

1. **Apply the amendment package** to
   `docs/adr/ADR-0101-plugin-distribution-manifest-identity.md`: A-1…A-15 as
   recorded in the prior review, plus the two authority clarifications —
   the Registry Relationship scope statement replacing the unqualified §5.5
   reading, and the ADR-0006 compatibility reference stating the ownership
   split explicitly.
2. **Revalidation pass after application** against the §1.1 marker list
   (fifteen markers) and the baseline-consistency checks; expected outcome
   PASS.
3. **Commit the ADR to version control** (currently untracked) so the
   amendment and ratification trail is diffable.
4. **At ratification:** resolve A-14 (Date), add the `docs/adr/README.md`
   index entry, and record the ADR commissioning trail per the governance
   gap noted in the prior review.