# ECOS-F-12-0-d3 — Authority Boundary Analysis
## Architectural Reconciliation Commission · ECOS-F:12:0

Tranche: ECOS-F:12 — Topology, Authority and Knowledge-System Architecture

Deliverable: D-3 of 7

Record class: **Commission analysis record — classification and analysis only.** No authority is determined, assigned, delegated or amended. Findings are analysis-grade input for AUTHORITY-ECOS-F-12-0-REVIEW-01 and for the authority-carrying work units (:12:1, :12:3, :12:4, :12:5, :12:6, :12:7).

---

## 1. Why This Analysis Exists

AD-12-C-4 adopts Authority as a first-class review axis: **no topology determination shall be considered complete unless its authority implications are simultaneously determined.** This deliverable maps the authority estate that constraint operates on: where authority is recorded as living, where it is recorded as *not* living, where it is undetermined, and where the estate's authority records are weakest.

---

## 2. The Authority-Locus Contradiction (C-3) in Depth

The estate's single primary authority conflict (D-1 §3, C-3):

- **IA-01 §1.1:** "Lattice is Record Authoritative."
- **IA-09 §1.4:** "Authority belongs to the Fabric… The Mesh remains authoritative."

**What the corpus contributes.**

*Negative doctrine (strong, ratified, consistent):*

- RM-5 — "registry posture never grants authority."
- ADR-0141 AF-04 — "Records carry state. Records never confer authority."
- Nested-lattice analysis C-3 — "topology PRESENTS the nesting; it must not INVENT authority by nesting."
- ADR-0155 — "Authority boundaries are the only architectural topology; hub, mesh, bridge and proxy are implementation-class shapes"; Not-Federation Clarification — federation is determined by authority-boundary crossing, not topology, transport, runtime shape or storage arrangement.
- ADR-0151 D-2 — "Ownership never enters identity."

*Positive attribution (weak, scattered, partially unresolved):*

- IA-01 asserts record-authoritativeness for the single-lattice posture.
- IA-09 asserts fabric/mesh authoritativeness for the distributed posture — and is the only record making so strong a positive claim for the mesh plane.
- The foundations interview supplies a runtime-plane attribution with explicit revision discipline: **"Host decides; Boundary translates/validates; Engine performs"** (CHF-R004 revising CHF-R003; authority ownership "is not delegated" — B09/B10 lineage). This is candidate interview evidence, not doctrine, but it is the only recorded *positive* authority-attribution model in the recently-added estates.
- The authority interview (auth-01) records that accountable ownership by asset/scope, review responsibility, general approval responsibility and dispute routing are **Partially Answered or Unresolved** across AUTH-01..AUTH-05, under an active managed hold (AUTH-HOLD-01). For AUTH-01/AUTH-05 a historical contract-register ownership assertion has been located, but "verifying its authority basis remains open."

**Analysis.** The estate has an unusually strong **apophatic** authority doctrine — an extensive, ratified, mutually consistent body of "X never confers authority" records — and a comparatively weak **cataphatic** record: few positive statements of where authority *does* live, and the ones that exist conflict at the distributed-plane boundary (C-3) or are candidate-grade (interview corpus). The negative doctrine constrains any :12:7 determination (no mesh shape, registry posture, federation mechanism or topology construct may be granted authority by construction), but it does not adjudicate between IA-01 and IA-09. That adjudication is genuine determination work, correctly routed to :12:7, with :12:1 supplying the topology frame under AD-12-C-4.

---

## 3. Authority Fences Already on the Record

Fences that bound F:12's own authority and any determination it produces:

| Fence | Content | Source lineage |
|---|---|---|
| ED-29/ED-30 | PSU-estate edge fences: federation, mesh, cross-family identity and trust are outside PSU decisions' settled scope | PSU estate; charter Annex B-4 |
| F10-OQ1/FC8, F11-FC12 | Registry-family and fabric-trust deferral lineages | F:10/F:11 routed concerns (D-2 estate) |
| RM-12 | No Register mutation without Authority act | Registry Mode doctrine |
| AD-12-OPEN-4 | Opening F:12 approved nothing: no federation, topology, sub-lattice, mesh, registry families or registry federation | F:12 opening act |
| Commission §7 | :12:0 may not determine topology, federation, mesh, sub-lattices, approve architecture, close contradictions or amend the charter | AUTHORITY-ECOS-F-12-0-COMMISSION-01 |
| Programme standing pauses | Thirteen pauses UNLIFTED throughout | Programme governance state |

**Analysis finding:** the fences are coherent and mutually reinforcing; no fence conflict was found. The PSU estate is uniformly settled *inside* its self-declared single-instance boundary and uniformly silent *at* the edges F:12 exists to determine — the fences are the shape of that silence, not defects in it.

---

## 4. Trust Models as Authority-Adjacent Records

Two trust vocabularies exist (C-10; D-1 §3):

- **ADR-0134** — Trust Posture Records; object: fabric-level capability confidence (mesh-participation adjacent → :12:7 under the ratified split).
- **ADR-0157** — local evaluation of authority claims / capability exercise; object: registry-trust (federation adjacent → :12:6).

Both are records about *evaluating* claims, not about *holding* authority. Classified as a terminology collision over different trust objects (D-1); mapped jointly across :12:6/:12:7 with the route recorded in both (charter §5.4). The charter risk F12-CR-8 (trust-model conflation into one pseudo-doctrine) remains the operative guard.

**Analysis finding:** trust is the thinnest raw material in the PSU estate — "the entire PSU estate defers it" (charter Annex B-4). The two ADR vocabularies are the estate's only mature trust records; everything else is fenced. This is recorded as tension TR-6 (D-5).

---

## 5. Family, Delegation and Identity Authority Questions

- **Families:** ADR-0159 D-2 — "a Family forms NEITHER a lattice NOR a sub-lattice." Families are governance constructs, not topology constructs; family membership is the third membership model (with ADR-0143 node membership and ADR-0155 authority-domain membership) and the three must not be conflated (D-4 §3).
- **Delegation:** delegation *models* are recorded (PSU-005 governance/core boundary lineage; governance framework ADR-0141), but **actual applicable assignments and routing values remain unestablished** (auth-01 unresolved register). No delegation act binds the F:12 estate.
- **Identity authority:** ADR-0151 D-2 — ownership never enters identity; ADR-0159 lineage — registry identity confers nothing (foundations B06). The open posture questions are C-6 (identity posture) and C-7 (identity issuance reserved vs required), both routed :12:3; the issuance question is classified T-4-primary/T-1-secondary (D-1 §3) — the later ADR reserves what the earlier PSU decision requires, pending chronology confirmation.

---

## 6. Programme-Authority Layer (governance layer, distinct from platform authority)

The authority axis operates at two layers that must not be conflated (Annex D discipline):

1. **Platform authority** — where authority lives inside Lattice's architecture (the C-3 subject; :12:7's determination).
2. **Programme governance authority** — who holds determination authority over the programme record estate (Programme Authority acts; this tranche's review chain; AD-12-C-4's constraint itself is an act of this layer).

**Analysis finding:** the strongest authority-attribution records in the entire estate are at layer 2 (the authority chain itself — every F:11 milestone was achieved through explicit authority acts, and the charter, commission and this analysis are all layer-2 records). At layer 1, positive attribution is weak (§2). A consequence for later work units: determinations that need *new* positive authority attribution (e.g. who issues identities, who owns taxonomy across the estate boundary, whether any surface holds mesh authority) may require **authority acts at layer 2** — i.e. the work units can determine the architecture, but binding attribution of platform authority to specific actors/constructs may itself need Programme Authority action. This is recorded as tension TR-10 (D-5) and as an OQ candidate in D-6 §4.

---

## 7. Findings Register

| ID | Finding | Grade |
|---|---|---|
| AF-1 | The estate's authority doctrine is strong apophatically ("confers nothing" lineage) and weak cataphatically (positive attribution) | Analysis |
| AF-2 | C-3 is the only genuine authority-plane conflict; adjudication belongs to :12:7 with the :12:1 topology frame | Analysis |
| AF-3 | The runtime-plane positive attribution (Host/Boundary/Engine) is candidate interview evidence with recorded revision discipline; usable as input, not doctrine | Analysis |
| AF-4 | All PSU-estate authority fences are coherent; the PSU silence at F:12's edges is deliberate and fenced, not contradictory | Analysis |
| AF-5 | Trust is the thinnest raw material; two parallel non-interchangeable vocabularies must be mapped jointly across :12:6/:12:7 | Analysis |
| AF-6 | Delegation and ownership-assignment records exist as models; no applicable assignments are established (auth-01 hold) | Analysis |
| AF-7 | Positive authority attribution may require layer-2 (Programme Authority) acts beyond work-unit determinations | Analysis (flag for Authority) |

No authority has been determined, assigned or amended by this record.

---

## 8. Website-Surface Addendum (2026-12-01)

At Programme Authority direction the `website` repository's Lattice surface was inspected (`website/lattice/`; website HEAD `e0da87e`, clean). One corroboration finding is recorded; the findings register above is unchanged.

- **WA-D3-1.** The deployed Lattice documentation subsite (`website/lattice/generated/`, generator `docs-v1.1`, generated 2026-11-30, controlled by `website/lattice/publication-policy.json`) **implements** the apophatic authority posture this analysis identified as design posture: every page carries `owner` / `steward` / `review_owner` / `approval_authority` as distinct **nullable** fields with unestablished assignments remaining null (acceptance test AT-09), `authority_status: Unknown`, and the policy rule *"publication never promotes source authority."* The same surface publishes an authority-evidence finding consistent with AF-6: ADR-0141 resolves authority representation at implementation-form grade, while actual appointments, permission bindings, delegation grants and operational routing values remain unestablished.

**Bearing.** AF-1 (apophatic-strong / cataphatic-weak) and AF-6 (models recorded, assignments unestablished) are corroborated at published-surface grade. No finding is regraded; no authority is determined, assigned or amended by this addendum. Full inspection context: D-1 §7 (WA-1..WA-8). Zero code change; Lattice `56e0536`; Register Revision 14; thirteen standing pauses UNLIFTED.
