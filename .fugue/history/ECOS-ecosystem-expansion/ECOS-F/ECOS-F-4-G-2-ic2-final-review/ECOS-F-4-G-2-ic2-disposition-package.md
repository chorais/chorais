# ECOS-F:4:G-2
# IC-2 Final Review & Naming Determination
# Disposition Package

## Status

Prepared — submitted for authority disposition. **No self-disposition.**

This package was commissioned by the ECOS-F:4 Charter Approval Review
authority act (OG-2). It presents the complete IC-2 (CC-4 Naming
Flags) observation population — OBS-2, OBS-FF-1, OBS-FF-2 — with
recommended determinations and regeneration consequences. **The IC-2
determination itself remains reserved to the Authority**; WBS G-2
remains open pending that separate review act, and ECOS-F:4 remains
NOT OPENED.

---

# 1. Commission

```text
ECOS-F:4:G-2  IC-2 Final Review & Naming Determination
Commissioned by: ECOS-F:4 Charter Approval Review authority act
                 (OG-2), 2026-11-19
Executed:        2026-11-19
Character:       Disposition-package preparation only — no
                 determination, no register mutation, no rename,
                 no generation, no gate execution, no opening
```

Required coverage (per commission):

```text
D-1  OBS-2 review with recommended determination
D-2  OBS-FF-1 review with recommended determination
D-3  OBS-FF-2 review with recommended determination
D-4  Regeneration consequences of each recommendation
D-5  Confirmation of the complete IC-2 observation population
```

---

# 2. IC-2 Background

IC-2 is the CC-4 Naming Flags item of the ECOS-F inheritance register:
the standing review surface for naming and designation observations
surfaced during derivation and realisation work.

Its routing history across ECOS-F:3:

| Work Unit | IC-2 Surface | Treatment |
|---|---|---|
| ECOS-F:3:1 | OBS-2 (FF-/FABRIC prefix label collision) first recorded | Routed to IC-2 as first review input |
| ECOS-F:3:2 | F-A cohort surfaced no naming observations | CC-4 discipline notes maintained; no lapse |
| ECOS-F:3:3 | F-C cohort surfaced no naming observations | No lapse |
| ECOS-F:3:4 | OBS-2 received mandated explicit treatment (AC17) | Routed to IC-2; **no rename, no resolution attempted** |
| ECOS-F:3:5 | F-D/F-E cohorts surfaced no naming observations | IC-2 discipline preserved; no rename |
| ECOS-F:3:6 | OBS-FF-1, OBS-FF-2 routed to IC-2; OBS-FF-3, OBS-FF-4 routed to recorded non-IC-2 destinations | No rename |

Evidence: Tranche-3 `DECOR.md` IC-2 rows (refreshes 33/37);
`ECOS-F-3-1-register-audit-report.md` F-9; `ECOS-F-3-4-execution-record.md`
AC16/AC17; `ECOS-F-3-4-fabric-derivation-determination-report.md`
§OBS-2; `ECOS-F-3-5-register-amendment-record.md` §Unchanged Surfaces;
`ECOS-F-3-6-clarification-determination-record.md` §Observations.

---

# 3. D-5 — Complete IC-2 Observation Population

The IC-2 population consists of exactly three observations. This is
confirmed by the routing history above and by repository inspection:

```text
OBS-2      FF-/FABRIC prefix label collision (ECOS-F:3:1 audit;
           treated and re-routed at ECOS-F:3:4)
OBS-FF-1   Evolution structure-source designation tension
           (ECOS-F:3:6 clarification)
OBS-FF-2   IA-09 §2.4/§13 plural/singular divergence
           (ECOS-F:3:6 clarification)
```

Non-IC-2 siblings (recorded for boundary clarity — NOT part of this
disposition):

```text
OBS-FF-3   IA-08 ratified schemas discovered at authoring — routed to
           ECOS-F:3:6 execution evidence (correction to the work
           unit's own clarification record); already consumed
OBS-FF-4   Dissonance Candidate Generated-At symmetry — routed to the
           register entry classification.basis as a disclosed derived
           structural choice; already consumed
OBS-1      FA-ASSERTION residual CAND deferrals — routed to owning
           CAND records, outside IC-2
OBS-3      Determination-level pinning — recorded at derivation time,
           outside IC-2
```

No naming observation surfaced in any cohort other than the three
above. **Nothing silently lapses.**

---

# 4. Repository Truth — Current Naming State

All findings below were verified by direct inspection of the Lattice
repository at the current state (Register Revision 6; generation
active for FA-ASSERTION only).

## 4.1 Label Landscape

| Family (register id) | Class-ID prefix | Classes | Example |
|---|---|---|---|
| F-A | `FA-` | 8 | `FA-ASSERTION` |
| F-B | `FB-` | 7 | `FB-GOVERNANCE-RECORDS` |
| F-C | `FC-` | 9 | `FC-LIFECYCLE-STATE-RECORDS` |
| F-D | `FD-` | 6 | `FD-DISCOVERY-RESULT-RECORDS` |
| F-E | `FE-` | 3 | `FE-ANALYTICS-OBSERVATION-RECORDS` |
| F-F | `FF-` | 7 | `FF-EVOLUTION-STATE` |
| FABRIC | `FABRIC-FF-` | 3 | `FABRIC-FF-B` |

Total: 43 classes, matching Register Revision 6.

## 4.2 The OBS-2 Collision — Exact Surface

The shared `FF-` prefix exists between:

```text
ADR-0140 family F-F classes:   FF-EVOLUTION-STATE,
                               FF-EVOLUTION-EVIDENCE,
                               FF-EVOLUTION-CANDIDATE,
                               FF-MATURITY-EVIDENCE,
                               FF-MATURITY-CANDIDATE,
                               FF-DISSONANCE-EVIDENCE,
                               FF-DISSONANCE-CANDIDATE
ADR-0142/0143 fabric classes:  FABRIC-FF-A, FABRIC-FF-B, FABRIC-FF-C
                               (ADR-verbatim labels FF-A/FF-B/FF-C)
```

Repository truth about the collision's actual reach:

```text
1. The qualified form FABRIC-FF-A/B/C is used for every machine
   surface: register class IDs, typed_targets, crosswalk, manifest.
   The qualified form is globally unambiguous today.

2. The unqualified form FF-A/FF-B/FF-C appears ONLY as ADR-0142/0143
   verbatim label citations: the FABRIC family-file header
   label-discipline note (post-ratification-fabric.yaml L1-8), the
   class name parentheticals ("Fabric Family FF-B"), and
   owning_determination/derivation_source prose.

3. Typed references are intra-family on both sides: FABRIC-FF-C
   Advertisement Reference → FABRIC-FF-B (fabric file L224-234);
   all 14 F-F typed-reference fields resolve to F-F targets
   (ff-evolution-maturity-dissonance.yaml). No cross-family typed
   target exists between the F-F and FABRIC families.

4. No Go identifier uses FF-A/FF-B/FF-C. Generation is deferred for
   both families. The only generated type is Assertion (FA-ASSERTION),
   derived from the class name, not the class ID
   (internal/registergen/generate.go engineTemplate; class
   contract carries ClassID and Names separately).

5. The label-discipline note is machine-emitted: generate.go
   emitCrosswalk (L899-909) writes the FF-/FABRIC collision note
   into every generated crosswalk. Any resolution that changes the
   discipline changes this emitted text.
```

## 4.3 OBS-FF-1 — Verified State

ECOS-F:3:6 recorded: ADR-0140 D-6's D2-1 parenthetical names IA-09
§2.4/§13 as the Evolution structure source, while Foundations C-R4
(cited by ADR-0140's own inventory as ownership lineage) assigns
Evolution-class ownership to IA-07 — and IA-07 is the only
architecture record containing ratified Evolution record structures
(§5.3, §7.3, §9.3). ECOS-F:3:6 treated IA-07 as owning per C-R4 with
IA-09 supplying mesh-participation surfaces only, rewrote no prior
authority, and routed the drafting tension to IC-2.

Repository truth: the F-F register entries carry the resolved chain
verbatim — e.g. FF-EVOLUTION-STATE derivation_source: "ownership
lineage IA-07 per Foundations C-R4 — structure surfaces IA-07 §7 …;
IA-09 §2.4/§13, N3/N4 (mesh-participation surfaces)" with
"OBS-FF-1 applies as recorded at FF-EVOLUTION-STATE".

## 4.4 OBS-FF-2 — Verified State

ECOS-F:3:6 recorded: IA-09 §2.4/§13.2 renders Evolution candidates in
the plural while the ADR-0140 D-6 grant is singular. The contracts
carry the grant exactly as granted (singular: one Evolution Candidate
Record class). Routed to IC-2; no content change.

---

# 5. Recommended Determinations

## 5.1 D-1 — OBS-2 (FF-/FABRIC prefix collision)

### Options Analysed

**Option A — Ratify the qualified-label discipline (status quo codified).**
The register IDs and all machine surfaces remain `FABRIC-FF-A/B/C` and
`FF-*`; the disambiguation rule is recorded as the IC-2 determination:
the `FABRIC-` prefix is the namespace qualifier; the unqualified
`FF-A/FF-B/FF-C` forms remain ADR-0142/0143 verbatim labels confined to
owning-record provenance and name parentheticals, and machine surfaces
(Ids, typed_targets, manifests, generated artefacts) always use the
qualified form.

**Option B — Rename the FABRIC classes** (e.g. `FABRIC-IDENTITY`,
`FABRIC-CAPABILITY-ADVERTISEMENT`, `FABRIC-MEMBERSHIP`).

**Option C — Rename the F-F classes** (e.g. breaking the `FF-` prefix
convention shared with FA-/FB-/FC-/FD-/FE-).

### Consequences

| Dimension | A (ratify) | B (rename FABRIC) | C (rename F-F) |
|---|---|---|---|
| Authority lineage | Preserved — ADR-verbatim labels retained in provenance | Broken — verbatim ADR labels no longer visible in IDs | Preserved for fabric; broken for F-F family convention |
| Accepted-record integrity | No accepted entry touched | Rewrites 3 entries promoted by accepted ECOS-F:3:4 (1 determined, 2 derived), contradicting the recorded 3:4 "no rename authorised" discipline | Rewrites 7 entries promoted by accepted ECOS-F:3:6 |
| Register revision | None attributable to naming | Requires revision bump 6→7 attributable to naming | Same |
| Typed targets | No change | Rewrite `typed_targets: [FABRIC-FF-B]` + FF-C derivation prose | Rewrite intra-family typed targets (14 fields) |
| Generated artefacts | Crosswalk note persists verbatim (machine-emitted) | Crosswalk/manifest regeneration + generator note rewrite | Same |
| Certification | No battery re-run attributable to naming | Regeneration + certification battery at 3:4 surfaces | Same at 3:6 surfaces |
| Ambiguity residual | Shared prefix remains; mitigated by mandatory qualified form in machine surfaces + prose rule | Eliminated | Eliminated |
| P-CON-07 (no regression) | Honoured | At risk — accepted-evidence divergence | At risk |
| Programmatic risk | Lowest | High — rename of accepted derivation evidence for zero behavioural gain | High |

### Recommendation

**Option A — RATIFY the qualified-label discipline.** The collision is
real at the prefix level but is already fully disambiguated in every
machine surface by the `FABRIC-` namespace qualifier; the unqualified
forms are authority-verbatim provenance, not identifiers; there is no
Go-identifier collision and none can arise (generated type names derive
from class names, which are distinct). Options B and C would rewrite
accepted derivation evidence — the exact outcome the ECOS-F:3:4..3:6
"no rename authorised" discipline was protecting — for no behavioural
benefit, and would spend a register revision and a certification
battery on a cosmetic change.

Codified rule (recommended determination text for the Authority):

```text
1. Register class IDs are canonical: FABRIC-FF-A/B/C (FABRIC family)
   and FF-* (F-F family) both stand; no rename.

2. The FABRIC- prefix is the namespace qualifier. All machine
   surfaces — class IDs, typed_targets, manifests, crosswalks,
   generated artefacts, fixture envelopes — shall use the qualified
   form. Unqualified FF-A/FF-B/FF-C is reserved for verbatim
   ADR-0142/0143 citations in provenance prose.

3. The existing label-discipline notes (FABRIC family-file header;
   generator-emitted crosswalk note) remain the standing
   documentation of the collision and persist verbatim.

4. ECOS-F:4 generation work (4:3 FABRIC, 4:5 FF) proceeds under this
   rule with no naming-induced register mutation.
```

## 5.2 D-2 — OBS-FF-1 (Evolution structure-source designation tension)

### Recommendation

**RATIFY the ECOS-F:3:6 treatment as the IC-2 determination.** IA-07
is the owning structure source for the Evolution record classes per
Foundations C-R4 (which ADR-0140's own inventory table cites as the
ownership lineage, and which is the only record carrying ratified
Evolution record structures §5.3/§7.3/§9.3); the ADR-0140 D-6 D2-1
parenthetical naming "IA-09 §2.4/§13 for the Evolution family" is
interpreted as designating the **mesh-participation surface source**,
not a competing ownership or structure grant. This matches what the
register already records verbatim and what derivation consumed.

```text
Recommended determination:
  Interpretive designation clarification — IA-07 owns Evolution
  structures (C-R4); IA-09 §2.4/§13 supplies mesh-participation
  surfaces. ADR-0140 D-6 is read, not rewritten. No register change.
```

Consequence: none on regeneration. ECOS-F:4:5 derives from citations
that already reflect this reading. The determination converts a routed
tension into a resolved interpretive record without touching any
authority artefact.

## 5.3 D-3 — OBS-FF-2 (IA-09 §2.4/§13 plural/singular divergence)

### Recommendation

**RATIFY the singular-grant reading.** The contract carries the grant
exactly as granted (singular Evolution Candidate Record); IA-09
§2.4/§13.2's plural rendering is a prose divergence in an
architecture record, not a competing grant, and does not widen the
class surface.

```text
Recommended determination:
  Singular grant governs. The plural rendering in IA-09 §2.4/§13.2
  is recorded as prose divergence; no contract content change; no
  register change.
```

Consequence: none on regeneration now. At ECOS-F:4:5 the generated
Evolution Candidate surface is a single record class — consistent
with the grant as carried.

---

# 6. D-4 — Regeneration Consequences (Summary)

Under the recommended determinations (Option A + ratifications):

```text
Register:        no mutation attributable to IC-2; revision remains 6
Generated:       crosswalk/manifest byte-identical (the emitted
                 label-discipline note persists); regeneration gate
                 continues to run PASS empty-diff
Generator:       generate.go unchanged; its emitted collision note
                 remains correct under the codified rule
Typed targets:   unchanged; IR-4 validation unaffected
Revision
envelope:        [1..6] unaffected
Downstream
4:0 pipeline:    one non-IC-2 note carried to ECOS-F:4:0 — mechanical
                 name→identifier derivation must sanitise name
                 parentheticals (e.g. "Capability Advertisement Record
                 (Fabric Family FF-B)") when FABRIC classes generate
                 at 4:3; this is a pipeline-sanitisation concern, not
                 a naming-collision concern, and is already inside
                 the 4:0 hardening scope
4:3 / 4:5:       proceed under the codified rule with zero
                 naming-induced register mutation
```

Under Option B or C (not recommended), the consequences column of
§5.1 applies: register revision bump, typed-target rewrites, generated
artefact regeneration, and a certification battery attributable to
naming — all avoided by the recommended path.

---

# 7. Package Acceptance Criteria

| AC | Requirement | Disposition |
|---|---|---|
| AC-1 | OBS-2 reviewed with recommended determination | DONE — §5.1 (Option A recommended; options analysed) |
| AC-2 | OBS-FF-1 reviewed with recommended determination | DONE — §5.2 (ratify 3:6 treatment) |
| AC-3 | OBS-FF-2 reviewed with recommended determination | DONE — §5.3 (singular grant governs) |
| AC-4 | Regeneration consequences stated per recommendation | DONE — §5.1 consequence table; §6 |
| AC-5 | Complete IC-2 population confirmed | DONE — §3 (exactly 3 observations; non-IC-2 siblings bounded) |
| AC-6 | Repository truth over assumption | DONE — §4 (all claims tied to file/line inspection) |
| AC-7 | No self-disposition; gate remains authority-owned | DONE — status header; WBS G-2 remains open |
| AC-8 | Nothing silently lapses | DONE — routing history §2; population §3 |

---

# 8. Downstream Effect of the Recommended Path

If the Authority adopts the recommended determinations:

```text
IC-2 (CC-4 Naming Flags) can be CLOSED with all three observations
explicitly dispositioned.

WBS G-2 can then be discharged by the Authority's separate review
act.

The sole remaining opening blocker for ECOS-F:4 is removed, and the
Authority expects to proceed directly to:

  ECOS-F:4 Opening Determination
  → ECOS-F:4:0 Pipeline Extension & Regeneration Hardening
    Commission
```

If the Authority selects a rename option instead, the disposition act
should also direct the register-amendment and certification pathway
for that rename before ECOS-F:4:0 is commissioned.

## End Of Disposition Package
