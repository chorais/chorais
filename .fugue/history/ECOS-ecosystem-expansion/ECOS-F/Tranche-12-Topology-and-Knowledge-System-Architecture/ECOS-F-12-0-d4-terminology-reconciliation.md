# ECOS-F-12-0-d4 — Terminology Reconciliation
## Architectural Reconciliation Commission · ECOS-F:12:0

Tranche: ECOS-F:12 — Topology, Authority and Knowledge-System Architecture

Deliverable: D-4 of 7

Record class: **Commission analysis record.** Per AD-12-C-8, Annex D of the ratified charter is the governing terminology-disambiguation baseline for the tranche. This deliverable **extends** that baseline with the homonyms and collisions surfaced by the newly inspected estates, and proposes binding usage rules as **recommendation-grade** material for AUTHORITY-ECOS-F-12-0-REVIEW-01. It does not redefine any protected concept and does not amend Annex D unilaterally.

---

## 1. Annex D Baseline (carried forward, unchanged)

The ratified Annex D governs the following, and its rules remain in force:

- **"F:12"** = the ECOS-F:12 tranche; never the operational-model corpus document designation.
- **"topology"** = three senses distinguished (protected concept / infrastructure / authority-boundary), with full-form usage required on first appearance in tranche records.
- **"discovery"** = two mechanisms distinguished (source F:9 candidate-set discovery vs space/node discovery).
- **"family"** = governance sense (ADR-0159) vs taxonomy sense, never conflated.
- **"membership"** = three models distinguished (ADR-0143 node/mesh; ADR-0155 authority-domain; ADR-0158 family).
- Homonym discipline: full formal titles on first use; scope qualifiers where senses meet.

C-13 is dispositioned through this deliverable at classification grade (D-1 §3): a pure T-2 terminology collision.

---

## 2. New Collisions Surfaced by the Newly Inspected Estates

### 2.1 "topology" — sense count raised from three to five

The topology interview corpus independently certifies more senses than the charter baseline recorded. TOP-08 (topology-candidate.md, boundary 5) records: "Evidence investigations identified **deployment, documentation, pattern and understanding uses** of topology that must not be automatically conflated." The topology evidence report reaches the same separation from the corpus side. Extended sense list (analysis-grade; for Authority adoption into Annex D v2):

| Sense | Domain | Controlling posture |
|---|---|---|
| T-sense-1 | **Protected concept (knowledge-semantics):** observable structure of understanding within Lattice; descriptive not predictive | Candidate owner wording only (TOP-01); no canonical definition; lexicon authority and promotion workflow explicitly deferred (TOP-02-C02, TOP-03-C01). **Outside F:12's authority to define.** |
| T-sense-2 | **Deployment/infrastructure topology:** machine/routing arrangement (Fabric Id / Node Id / Mesh / location grades) | ADR-0142 (routing plane; "Fabric routes. Fabric does not decide") |
| T-sense-3 | **Authority-boundary topology:** the architectural sense | ADR-0155 ("Authority boundaries are the only architectural topology"; shapes are implementation class) |
| T-sense-4 | **Documentation/visualisation topology:** graph-layout sense (knowledge topology, clusters, hubs, bridges, topology distortion) | Documentation design concerns; scope-limited to documentation |
| T-sense-5 | **Programme/operational sense:** topology-agnosticism posture | F:10.10 lineage |

**Usage rule (proposed):** tranche records referring to :12:1's subject must write "topology (authority-boundary sense)" or "topology (infrastructure sense)"; the bare word may not carry the architectural meaning in any determination record.

### 2.2 "tension" — three senses

| Sense | Domain |
|---|---|
| Protected concept `concept:tension` | Knowledge-semantics; Level 2 derived-semantic-construct working position; Level 3 deferred; interview closed with recorded unresolved outcomes (INTERVIEW-CLOSURE-TEN-01); future runtime capability explicitly *not* requested (tension-future-capability-observation) |
| Architectural tension | Commission classification class T-6 (D-1 §1) |
| Programme tension | The :12:0 tension register (D-5) — programme-review artefacts, not knowledge artefacts |

**Usage rule (proposed):** in tranche records, "tension" unqualified means the programme sense (D-5 register); the protected concept is always written `concept:tension`.

### 2.3 "signal"

`concept:signal` (protected; sig-01 interview open, closure readiness not established, ten responses pending) vs review-signal usage in design-concerns material (signal families in documentation discovery). The signal concept is **outside F:12 scope**; recorded here only to prevent accidental absorption (see TR-9, D-5).

### 2.4 "authority" — four senses

| Sense | Domain |
|---|---|
| Platform authority | Where authority lives inside Lattice's architecture (C-3 subject; :12:7) |
| Programme governance authority | Determination authority over the programme record estate (Programme Authority acts; this review chain) |
| Record-class authority | Ratified vs Candidate vs Draft status of records (discovery estate status-separation discipline) |
| Interview authority | The confirming role of interview subjects — Unresolved throughout the topology/tension/auth/sig corpora; never inferred |

**Usage rule (proposed):** these four never substitute for one another; a ratified record's authority is record-class authority, not an attribution of platform authority.

### 2.5 Established distinctions reaffirmed by the interview corpus

The foundations boundary register (chorais-foundations-01) independently records, at interview grade, the distinctions the ratified corpus already carries. Reaffirmed with their source anchors:

- Registry ≠ RegistryHub (B03; F17; RA-01/RA-03 fencing; node-test failure).
- Discovery ≠ Selection ≠ Resolution (B04/B05; F07/F08/F09).
- Registry identity confers no authority (B06; ADR-0151 D-2).
- Federation ≠ multiple machines / deployment topology (B11; ADR-0155 Not-Federation Clarification).
- Freeze ≠ Replay ≠ Restart (B07/B08; source-scoped operations, not one universal replay definition).
- Host decides; Boundary translates/validates; Engine performs; authority ownership is not delegated (B09/B10; CHF-R004 revising R003).
- Runtime ≠ architectural ≠ programme governance (B13); Fugue ≠ runtime governance (B14).

These are conflation *hazards* (teaching-surface items), not estate contradictions (D-1 §4 OBS-1). They are recorded here so :12:1..:12:8 records can cite them when the same conflations threaten architectural language.

### 2.6 "Level 2 / Level 3"

The tension investigation's level labels are **comparison alternatives adopted for one interview task**, explicitly "not a newly adopted Lattice classification system" (tension-level-2-level-3-analysis §0). They may be cited only with that qualification; they must not enter Annex D as Lattice vocabulary.

---

## 3. Proposed Annex D v2 Additions (recommendation-grade, for Authority adoption)

| ID | Term | Rule |
|---|---|---|
| TD-1 | topology | Five senses (§2.1); sense-1 quarantine: no F:12 record may define or redefine the protected concept; :12:1 operates on senses 2 and 3 only |
| TD-2 | tension | Three senses (§2.2); bare word = programme sense in tranche records |
| TD-3 | signal | `concept:signal` outside F:12 scope (§2.3) |
| TD-4 | authority | Four senses (§2.4); no substitution across senses |
| TD-5 | level 2/level 3 | Interview-task labels only; never Lattice vocabulary (§2.6) |
| TD-6 | conflation-hazard citations | B-register items citable as named hazards with their F-anchors (§2.5) |

---

## 4. Findings Register

| ID | Finding | Grade |
|---|---|---|
| TMR-1 | Annex D baseline is sufficient for C-13; the new estates raise the "topology" sense count from three to five and add tension/signal/authority/level-label disciplines | Analysis |
| TMR-2 | The protected concept Topology cannot be resolved by F:12 without exercising lexicon authority the tranche does not hold; its promotion workflow is itself an open authority question (TOP-03-C01) | Analysis |
| TMR-3 | The interview corpora's recorded distinctions align with ratified doctrine everywhere they overlap; no interview finding contradicts a ratified ADR position | Analysis |
| TMR-4 | Annex D v2 additions are proposed in §3 for Authority adoption; not self-effectuating | Recommendation |

No protected concept has been redefined. Annex D is not amended by this record.

---

## 5. Website-Surface Addendum (2026-12-01)

At Programme Authority direction the `website` repository's Lattice surface was inspected (`website/lattice/`; website HEAD `e0da87e`, clean). Two vocabulary observations are recorded; the findings register above is unchanged.

- **WA-D4-1.** The deployed subsite (`website/lattice/generated/`, generator `docs-v1.1`, controlled by `website/lattice/publication-policy.json`) carries a publication-grade status vocabulary — `Ratified / WorkingPosition / Draft / Held / MissingEvidence / Unknown` — deliberately separate from both the programme determination vocabulary and the interview lifecycle vocabulary ("publication status and interview lifecycle are separate"), with conservative mapping and no escalation through rendering (AT-15). This is a further instance of the layered-vocabulary pattern already mapped in §2; no substitution hazard arises while vocabularies remain named and separated.
- **WA-D4-2.** The published concept registry comprises 38 concept pages. `concept:topology` is published as Draft / authority Unknown with `lexicon_entry_state: Missing` and meaning = TOP-01 candidate testimony only — confirming at published grade §2.1's sense-1 quarantine and TD-1. Its recorded candidate navigation associations (`cluster`, `knowledge-fabric`) are explicitly "navigation associations, not confirmed semantic edges" and carry no Annex D standing.

**Bearing.** If F:12 determinations later touch the published surface (e.g. under :12:5 Collaboration Boundary), a future Annex D entry naming the publication-status vocabulary and its non-substitution rule may be proposed — recommendation-grade note only, not adopted here. No protected concept has been redefined; Annex D is not amended by this addendum. Full inspection context: D-1 §7 (WA-1..WA-8). Zero code change; Lattice `56e0536`; Register Revision 14; thirteen standing pauses UNLIFTED.
