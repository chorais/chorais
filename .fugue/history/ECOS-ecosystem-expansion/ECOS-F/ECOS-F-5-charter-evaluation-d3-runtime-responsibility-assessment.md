# ECOS-F:5 Charter Evaluation — D-3
# Runtime Responsibility Assessment (CE-3)

## Status

Inter-tranche evaluation deliverable, produced under the ECOS-F:5
Charter Evaluation commission. Read-only: no charter approved, no
tranche opened, no pause lifted. Evidence-backed only.

---

## Ownership Evaluation

| Runtime Concern | Candidate Charter Treatment | Ownership Correctly Assigned? | Basis |
|---|---|---|---|
| Semantic enforcement | Routed items in scope (OBS-4:3-C, OBS-4:4-C, TemporalInstant); no owner named; no layer-2 engine defined | **NO — unresolved.** The ratified posture assigns semantics to a layer-2 runtime above the structural layer-1; ADR-0140 D-5 records that layer-1 never evaluates meaning, and P-01 sequencing note 2 requires the G-7 authority act to amend that interpretation before behaviour work. The candidate names neither the layer nor the gate | ADR-0140 D-5; P-01 D-5 sequencing note 2; roadmap M-3 |
| Reference resolution | Ghost-identifier boundary review in scope (OBS-V-01-D) as awareness input | **PARTIAL.** Review intent recorded; no owner assigned for runtime resolution behaviour, and the identity-fallback surface (OBS-V-01-E — 5 classes, exactly-one `Identifier`, fail-closed) is unaddressed | V-01 observations D/E |
| Graph traversal | Not addressed | **NO.** OBS-V-01-A establishes a 4-component typed-reference graph with FB bridge classes connected only via untyped Identifier-bearing references — any traversal work must know this; the candidate is silent | V-01 V-2; OBS-V-01-A |
| Runtime validation | Not addressed as such | **PARTIAL.** Layer-1 validation exists and is certified; layer-2 validation ownership is undefined | CP-1; ADR-0140 D-5 |
| Discovery execution | "In scope (projected)" only as separately commissioned work units | **NO — misplaced.** The ratified roadmap places the discovery pipeline and query contract in ECOS-F:6 with M-4; ECOS-F:5 scope should not pre-claim it | P-01 D-5/D-6 |
| Orchestration | Not in candidate scope | **CORRECTLY UNASSIGNED at F:5** — the ratified roadmap places platform runtime, scheduling and lifecycle services in ECOS-F:9 (M-7); the lattice binary remains excluded | P-01 D-5 |
| Policy application | X-12 re-examination in scope | **PARTIAL.** The obligation is present, but ownership of estate-policy consumption (vitality/retention/decay) remains conditional on the X-12 disposition that is due at this evaluation | OG-4 determination |
| Lifecycle execution | Not addressed | **CORRECTLY UNASSIGNED at F:5** — ratified roadmap places lifecycle state machines in ECOS-F:9 | P-01 D-5 |

## Structural Finding

The candidate charter operates entirely at the level of *routed
obligations* and records no runtime architecture of ownership at
all — no layer-2 engine, no behaviour suites, no work-unit ownership
matrix. Under the ratified definition, ECOS-F:5's distinctive
responsibility is precisely the layer-2 semantic runtime; a charter
for ECOS-F:5 that leaves semantic-enforcement ownership unresolved
leaves the tranche's core responsibility unassigned.

Correctly handled: the candidate does not let layer-1 absorb any
semantic responsibility, and correctly leaves orchestration and
lifecycle execution to later tranches.

## CE-3 Output

```text
Semantic enforcement   ownership UNRESOLVED (layer-2/G-7 absent)
Reference resolution   PARTIAL (review intent only)
Graph traversal        NOT ADDRESSED
Runtime validation     PARTIAL (layer-1 only)
Discovery execution    MISPLACED (belongs to ratified ECOS-F:6)
Orchestration          correctly deferred (ECOS-F:9)
Policy application     PARTIAL (X-12 disposition due)
Lifecycle execution    correctly deferred (ECOS-F:9)
```

Ownership is partially and inconsistently assigned; the tranche's
core runtime responsibility (layer-2 semantics) is unowned in the
candidate as written.

## End Of D-3
