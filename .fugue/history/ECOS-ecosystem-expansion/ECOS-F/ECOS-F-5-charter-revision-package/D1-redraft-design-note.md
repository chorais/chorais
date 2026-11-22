# ECOS-F:5:R-01 Charter Redraft — D-1
# Redraft Design Note

## Status

Pre-opening charter deliverable, produced under the ECOS-F:5:R-01
Charter Redraft commission. Documentation only: no charter approved,
no tranche opened, no execution authority granted, no pause lifted.

---

## Design Intent

The redraft does not invent a tranche. It expresses the tranche
already implied by the ratified programme definition (P-01 D-5/D-6),
the accepted ECOS-F findings, the successor obligations and the
adopted redraft requirements R-1..R-7.

## Key Design Decisions

### 1. Tranche identity (R-1)

The charter defines ECOS-F:5 as **Behaviour & Invariants** — the
ratified identity — with the Layer-1/Layer-2 relationship stated
explicitly from ADR-0140 Determination 5 (quoted verbatim in the
charter): layer-1 is schema validation, structural only; layer-2 is
semantic validation, "owned by the semantic services and the semantic
ADRs", never performed by schema validation. ECOS-F:5 builds the
layer-2 semantic-evaluation capability over the realised layer-1
model. The candidate's "Runtime Knowledge Capability" working title
is superseded.

### 2. Milestone (R-2)

The charter formally defines **M-3 Semantics Executable** with
achievement criteria and success conditions, positioned as the
successor of the achieved M-2 position (43/43 dispositioned-or-better,
Register Revision 11). The ratified M-3 wording — "recorded semantics
execute — layer-2 invariant engine + family behaviours (fact status,
relationships, collections, lifecycle states, trust, visibility)" —
is adopted verbatim as the milestone core.

### 3. Certification boundary (R-3)

**CP-2** is adopted as the boundary name — it is already recorded in
the ratified roadmap (P-01 D-6: "Certification point CP-2: behaviour
suites PASS; corpus extended with behavioural fixtures"). The
evaluation record's phrasing ("no CP-2-equivalent recorded anywhere")
is hereby refined: the *name* CP-2 exists in the ratified roadmap;
what exists nowhere is a **defined boundary** — no components, no
acceptance evidence, no certification expectations. The redraft
defines CP-2's components (C-1..C-8) mirroring the CP-1 C-1..C-7
discipline, adding the semantic-evaluation and layer-boundary
components CP-1 could not carry.

### 4. Routed obligations (R-4)

OBS-4:3-C, OBS-4:4-C, TemporalInstant enforcement and OBS-V-01-D are
incorporated as explicitly chartered obligations and design inputs —
as layer-2 engine scope, never as register or layer-1 modifications.

### 5. X-12 (R-5)

The charter carries an explicit disposition **proposal** (inclusion,
with dependency and sequencing). Final disposition remains the
Authority's at the X-12 Disposition Review / charter approval — the
charter does not dispose by itself.

### 6. Work-unit structure (R-6)

A six-unit serial structure (ECOS-F:5:0..5:5) is proposed, mirroring
the ECOS-F:4 family-cohort + certification-closure pattern, built
from the ratified work packages B-1..B-7 and B-12 with the G-7 gate
staged as an opening-gate precondition. Placeholder sequencing is
avoided: every unit carries scope, dependency and acceptance
boundary.

### 7. Required analyses (RA-1..RA-5)

OBS-V-01-A, OBS-V-01-B, OBS-V-01-C, WBS gate G-7 and ADR-0140 D-5
each receive an explicit analysis with a disposition class (scope /
assumption / constraint / exclusion) recorded in the charter's
Analysis Register. None is ignored; none is resolved beyond the
redraft's authority (the OBS-V-01-B Derivation Authority Review
destination is preserved).

### 8. Roadmap overlap finding (B-2)

The ratified tranche table lists B-2 (fact-status ladder behaviour)
in both ECOS-F:5 ("B-1..B-7") and ECOS-F:7 ("B-2, B-11, R-6"). The
redraft resolves this by M-3's verbatim wording, which places fact
status among the ECOS-F:5 family behaviours: ECOS-F:5 delivers the
**ladder evaluation semantics** over realised records; the
**evolution pipeline and mesh re-evaluation** (B-11, R-6) remain
ECOS-F:7. This reconciliation is flagged for Authority confirmation
at charter approval.

## Boundary of This Package

The redraft package is approval-review material. It approves nothing,
opens nothing, commissions nothing, and presumes no opening
determination. The charter's own Status section carries the same
discipline.

## End Of D-1
