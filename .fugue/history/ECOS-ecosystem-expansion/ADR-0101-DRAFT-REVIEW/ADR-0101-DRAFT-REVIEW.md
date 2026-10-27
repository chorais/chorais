# ADR-0101 Draft Review

**Subject:** `docs/adr/ADR-0101-plugin-distribution-manifest-identity.md` (Draft — not ratified, not approved, not implementation authority)
**Commission:** ADR-0101 Review Commission (authority chat direction; no AD- ID minted — gap recorded in `00-COMMISSION-RECORD.md`)
**Date:** 2026-10-26
**Executor:** Current Fugue Executor
**Evidence classes:** Observed / Inferred / Recommended, labelled throughout
**Discipline:** `docs/adr/` untouched; no replacement ADR text drafted; no implementation planning performed

---

## 1. Executive Summary

ADR-0101 establishes the Plugin → Distribution → Manifest → Registrations →
Registry Objects chain, manifest-authoritative admission, version-is-identity
at Distribution level, freeze and replay preservation, plugin-origin
provenance, hydration, namespace families, atomic admission, a rejection set,
and a fabrication posture that defers outcome taxonomy to future ADRs.

**Verdict: PASS WITH AMENDMENTS.**

Headline findings:

- The core model is **faithful** to the Topic 1 Shared Understanding
  (PLUGIN-IDENTITY-SHARED-UNDERSTANDING-01.md) and **contradicts nothing** in
  the ratified baseline ADR-0095 through ADR-0100.
- Two interactions with ratified baselines require **explicit
  reconciliation or deferral**: (a) ADR-0101 §8.2 frozen plugin identity
  versus the ADR-0096/ADR-0100 AF-6 replay re-derivation posture; (b)
  version-is-identity versus the estate's SemanticVersion major-match
  compatibility semantics — identity and compatibility are different
  concerns and the ADR is silent on their separation.
- A set of SU-recorded determinations is **absent from the draft** (shorthand
  resolution, namespace admissibility requirement, addressability scoping,
  independent-deployment-version prohibition, identity-survives-registration
  changes, namespace-GOV deferral, rejected-alternative R4, declaration
  reservation, no-additional-lookup-layer guard). All are additive
  recording amendments.
- One **hidden scoping assumption**: §5.5/§7 read as if all registry objects
  derive from plugins, which is false for the stdlib/workspace/scena
  families. SU §9.4 explicitly scopes this; the ADR must too.
- Estate conflicts exist and are **expected for a foundational target-state
  ADR**; they are catalogued with locators in Section 3 and describe
  migration distance, not design errors.
- FB-3 flexibility is **preserved**: §13 does not mandate Resolve-or-Fail and
  adequately enables future ADR-0104 work, subject to one scope amendment
  (§13.4 covers "admitted Plugin identities" but FB-3 fabricates registry
  entries, and the estate's only fabrication marker is dropped at
  construction).
- Boundaries against the planned ADR-0102–0106 scopes are **clean**; no
  leakage found.
- Record-trail gaps: no ADR commissioning/programme record exists for the
  ADR-0101 drafting, and `docs/adr/README.md` does not yet index ADR-0101.
  Governance gaps, not ratification blockers.

Nothing in this review rewrites the ADR; all amendments are recorded as
intent in Section 6.

---

## 2. Strengths

### 2.1 Faithful core model (Observed)

The following ADR-0101 positions reproduce the Topic 1 Shared Understanding
without drift:

| ADR-0101 | SU T1 basis | Fidelity |
|---|---|---|
| §5 Plugin → Distribution → Manifest → Registrations → Registry Objects chain | SU §2/§5 | Faithful |
| §5.3 manifest as authoritative admission artefact; runtime-derived metadata not authoritative | SU §3 | Faithful |
| §6 identity at Distribution level; `name@version`; version-is-identity; immutability | SU §9.3 | Faithful |
| §7 Registry Object Identity = Plugin Identity + Registration Identity + inherited version | SU §9.4 | Faithful |
| §8 freeze at selection/resolution; replay preservation | SU §9.3 | Faithful |
| §9 plugin-origin provenance as architectural fact | SU §12 | Faithful |
| §10 hydration purposes (audit/trust/provenance/plugin-origin/deactivation/lifecycle) | SU §6 | Faithful |
| §11 namespace families as separate concern | SU §8 | Faithful |
| §12 atomic admission; partial = failure | SU §7 | Faithful |
| §14 aliases neutral, deferred | SU §13 | Faithful |
| §15 Neutral exclusions (does not touch other identity families) | SU scope | Faithful |
| §16 RA-1/2/3/5 | SU R1/R2/R3/R5 | Faithful |

### 2.2 Ratified-baseline consistency (Observed)

- **OQ-1 deferral is legitimate.** Deferring the Plugin identity-category
  question is consistent with ADR-0100 L46–126: A1 makes the category set
  extensible rather than exhaustive, and Future Concerns #3 requires new
  categories to enter through a dedicated ratifying ADR. ADR-0101 does
  exactly that — it routes rather than decides.
- **Manifest-authoritative aligns with ADR-0097 A3.** The RegistryHub is an
  access host and carrier, not an identity authority. Placing admission
  authority in the manifest rather than the hub is the correct polarity and
  keeps the hub's F-list posture (no registration hosting) intact.
- **§11 namespace families align with the estate.** INV-4 family separation
  (`chorais/chorais/execution/canonical_registry_contract.py` L431–436,
  session-chain) and discovery ingestion with `namespace="plugins"`
  (`chorais/chorais/execution/discovery.py` L450–472, session-chain) already
  anticipate a plugins family.
- **§13.3 deferral is compatible with ADR-0099 binding rule 3** — new terms
  enter the resolution vocabulary through their own ADRs. Deferring the
  outcome taxonomy (Resolved/Fabricated/Deferred/Failed) to future ADRs is
  the correct mechanism.
- **§3 refuses to legitimise fabrication.** Consistent with ADR-0099's
  Resolution = identity-then-validate or typed failure posture.

### 2.3 Estate anticipation (Observed)

- `RegistrySecurity.manifest_verified` already exists
  (`chorais/chorais/execution/registry_entry_boundary_adapter.py` L123–129,
  session-chain): the estate anticipated manifest verification as a security
  field before this ADR.
- `RegistrySignature.signer_id` exists (same file, L123–129 region): direct
  adjacency to OQ-2 publisher identity.
- `PluginManifestSnapshot` already carries `manifest_hash` alongside parsed
  manifest data (`chorais/chorais/runtime/fastlane/plugin_metadata.py`
  L17–27 — verified fresh this session): a manifest-hash-carrying pattern
  already operates in the estate. Evidence that ADR-0101's manifest model
  has an existing estate analogue.
- `name@version` addressing is already in the ADR-0099/ADR-0100 vocabulary —
  ADR-0101 introduces no vocabulary rupture at the addressing level.

---

## 3. Estate Conflicts

These conflicts describe the migration distance between ADR-0101's
target-state model and the current estate. They are expected for a
foundational ADR and do not, individually, block ratification — but each
marks work a successor tranche must perform, and two of them (C-2, C-3) bear
directly on §9 and §13.4 obligations the ADR takes on.

### C-1 Version hardcodes versus version-is-identity (Observed)

ADR-0101 §6 makes version a stable identity component with immutability.
The estate fabricates `"1.0.0"` in at least three places:

- `chorais/chorais/execution/discovery.py` L451 and L785–789 (session-chain).
- RegistryHub fallback construction, `chorais/chorais/execution/hub.py`
  L365–425 region (session-chain; fallback marker block grep-confirmed at
  L399–405).

Under §6 these fabrications become identity fabrications. Migration requires
version to become a real, stable property of the distribution.

### C-2 FB-3 fabrication path versus §13.4 distinguishability (Observed)

- The hub fallback passes `BoundaryContext(... namespace="workspace",
  source="runtime_hub_fallback")` (`chorais/chorais/execution/hub.py`
  L399–405, grep-confirmed this session).
- The estate itself records, in the ECOS-D:4 real-wired census, that this
  source marker **is consumed at construction and is NOT carried on the
  synthesised entry** — "the entry is indistinguishable from a
  [normally-constructed entry]" and "fallback-synthesised entries carry no
  runtime_hub_fallback marker (source is dropped at construction)"
  (`chorais/tests/unit/test_ecosd_plugin_substrate_real_wired.py` L22–24 and
  L182–192, grep-confirmed this session).

So the only fabrication distinguishability mechanism in the estate is a
transient `BoundaryContext.source` that does not survive to the entry. There
is no identity-shape distinguishability at all. §13.4's constraint
("fabricated identities shall never be indistinguishable from admitted Plugin
identities") is therefore not merely a future concern — the estate already
violates its spirit for fabricated registry entries, and ADR-0101 §13.4 as
scoped ("admitted Plugin identities") does not reach the fabricated-entry
case. See Amendment A-11 and the flexibility assessment in §5.5.

Continuity note: this path was ratified as FB-3 through U-C4-2 (ECOS-C) and
censused in ECOS-D:4. ADR-0101 must reconcile with it without reopening
ECOS-C findings — the reconciliation belongs in the ADR's fabrication
posture, not in the fallback's history.

### C-3 Plugin-origin structural loss (Observed)

The boundary adapter scratch-builds `RegistryMetadata` with no plugin-identity
slot: `principal_id="boundary-adapter"`, `identity_kind="system"` (L92–96,
grep-confirmed this session), empty extensions (L118), provenance derived
only from `BoundaryContext.source` (L121), and security with
`signature=None`, `manifest_verified=False` (L123–129; L85–130 region,
session-chain). `BoundaryContext` has no plugin-identity field at all.

ADR-0101 §9 makes plugin-origin loss architecturally invalid. In the current
estate, plugin-origin loss is **structural** — there is no place for
plugin-origin to ride. Migration requires a carrier, not a repair.

Secondary observation (Observed): a duplicate adapter exists at
`chorais/chorais/registry_entry_boundary_adapter.py` with its own
`SemanticVersion` (L39–49, grep-confirmed this session) — relevant to future
admission-placement work, not to this verdict.

### C-4 Runtime-derived metadata is the only metadata (Observed state / Inferred implication)

§5.3 demotes runtime-derived metadata to non-authoritative status. Today,
runtime-derived metadata is the **only** metadata: no distribution manifests
exist in the estate. The web `PluginManifest`
(`chorais/chorais/web/plugins/schema.py` L102–112, grep-confirmed this
session) is a UI/live-channel concern, not a distribution manifest. Inferred
implication: ADR-0101 describes a target state, not today's state; the
migration (manifest introduction, hydration) is real successor work.

### C-5 Registrations derive from entry points, not manifests (Observed)

§5.4 requires registrations to come from the manifest. Discovery derives
registrations from Python entry points (`chorais/chorais/execution/discovery.py`
L155–472 region, session-chain). Migration: registration source-of-truth
moves to the manifest.

### C-6 No atomic admission (Observed / Recommended placement note)

§12 requires atomic admission with partial = failure. Ingestion today is
incremental. Placement constraint (Recommended): ADR-0097's F-list forbids
the hub hosting registration — admission machinery cannot be placed in
`hub.py`. The atomicity mechanism must land in a component that respects
ADR-0097. See Amendment A-15.

### C-7 INV-1 lacks a plugin dimension (Observed / Recommended)

INV-1 uniqueness operates on `(category, namespace, id)`
(`chorais/chorais/execution/canonical_registry_contract.py` L662–666,
session-chain). ADR-0101's Registry Object Identity introduces a plugin
dimension. INV-25 category immutability (same file, L775–779,
grep-confirmed this session) forces the plugin dimension to be added
**additively** — existing invariants cannot be mutated. Recommended: the
successor work must extend INV-1 additively.

### C-8 No plugin carrier in ExecutionContext (Observed)

`ExecutionContext` (`chorais/chorais/runtime/context.py` L368–385; class
grep-confirmed this session, identity-field lines session-chain) carries
immutable identity fields (request_id, timestamp, persona_id, cluster_id,
assembly_id) but no plugin carrier. §8's freeze target requires plugin
identity to ride the freeze chain into Trace and Replay. Migration: an
additive immutable field or equivalent carrier.

### Positive alignments (Observed)

- INV-4 namespace families already separate the plugins family
  (`canonical_registry_contract.py` L431–436, session-chain).
- Discovery already ingests with `namespace="plugins"` (discovery.py
  L450–472, session-chain).
- `manifest_verified` and `RegistrySignature.signer_id` already exist
  (registry_entry_boundary_adapter.py L123–129, session-chain).
- `PluginManifestSnapshot.manifest_hash` already exists
  (`runtime/fastlane/plugin_metadata.py` L17–27, fresh this session).
- `name@version` addressing is already in the ratified vocabulary.

### Vocabulary note (Observed)

The estate uses "plugin" loosely — "plugin-injected registries" (ADR-0097 H1,
U-C4-2), fastlane plugin manifests, web plugin manifests. ADR-0101's Plugin
is a stricter, distribution-level concept. Without a vocabulary note, the
loose usage will drift into the ADR's term. See Amendment A-13.

### 3.9 Blast Radius Validation

The ECOS-E Preparatory Evidence Review's blast-radius rows P1–P4 (manifest
introduction, plugin identity, version-is-identity, registry object
relationship) are **VALIDATED** — no rating changes.

Two **new hidden couplings** identified by this review:

**BR-1 — AF-6 re-derivation versus frozen plugin identity (Observed tension /
Recommended reconciliation).** ADR-0101 §8.2 requires replay to operate
against frozen plugin identities. ADR-0096's replay posture (re-derivation
with `selected_*` UNSET) and ADR-0100 AF-6 ("identity equality is the replay
primitive… identity that cannot be deterministically re-derived is not
replayable identity") define replay as deterministic re-derivation. The
interaction is unresolved: if plugin identity is frozen at selection, what
is its re-derivation input? Either the ADR states frozen plugin identity as
a re-derivation input constraint, or it names an open question routed to
ADR-0104. See Amendment A-10.

**BR-2 — SemanticVersion compatibility versus version-is-identity (Observed /
Recommended one-line separation).** The estate's `SemanticVersion` enforces
major-match compatibility semantics
(`chorais/chorais/execution/canonical_registry_contract.py` L57–93, class
grep-confirmed this session). §6 makes version identity. These are different
concerns: identity answers "which artefact", compatibility answers "which
artefacts interoperate". The SU §9.3 example is consistent with this
separation, but the ADR is silent. One sentence separating identity from
compatibility semantics closes the gap. See the note following Amendment
A-15.

**FB-3 nuance (Observed):** fabrication distinguishability in the estate is
weaker than provenance-only — the provenance marker itself is dropped at
construction (C-2). ADR-0101's §13.4 constraint, correctly scoped, becomes
the architectural instrument that eventually closes the gap the ECOS-D:4
census recorded.

---

## 4. Missing Decisions

SU-recorded determinations absent from the draft. Each is a recording gap,
not a design disagreement.

**M-1 — Shorthand resolution (SU §9.2).** `name` / `name@latest` must resolve
to a concrete version before execution. Absent from §6. Without it, the
addressing vocabulary accepts non-identity shorthands into execution paths.

**M-2 — Namespace requirement (SU §10.1).** A manifest without a namespace
is an admissibility failure. Absent. This is the admissibility hook that
makes §11's namespace families enforceable rather than descriptive.

**M-3 — Addressability scheme and family scoping (SU §9.4).** The Registry
Object Identity addressability scheme (`example.chorais.qdrant.qdrant-db@2.0`
shape) and the explicit scoping that plugin versioning **does not affect
versioning of other namespace families** (stdlib/workspace) are absent from
§7. Without the scoping statement, §7 invites the reading that plugin
identity governance reaches into other families.

**M-4 — Independent deployment versions prohibited (SU §9.5).** Plugin
version = deployment version; no independent deployment versions exist.
Absent from §6. This prohibition prevents a whole class of
identity-multiplication questions.

**M-5 — Identity survives registration changes (SU §8).** "Removing an
endpoint does not remove the plugin." Absent from §6/§7. This is the
artefact-versus-deployment-act distinction that stabilises the identity
model.

**M-6 — Namespace governance deferral and sub-namespaces (SU §11.1/§11.2).**
§11 adopts namespace families but defers nothing explicitly. Namespace
authority and sub-namespace semantics are SU-deferred to governance. The
deferral should be recorded so §11 is not read as claiming it.

**M-7 — Rejected alternative R4 absent from §16.** SU R4 (Deployment Unit =
Identity, leaning reject) is missing from the rejection set. §6.1 sits close
to the rejected position without recording the artefact-versus-deployment-act
distinction that justifies the distance. Rejection sets exist to prevent
relitigation; R4 is exactly the alternative most likely to be re-proposed.

**M-8 — Manifest declaration-carrying reservation (SU §4).** SU positions the
manifest as declaration-carrying. ADR-0101 §5.5 references "Declarations"
vaguely without reserving the concept. Future capability (ADR-0102) and
resource (ADR-0103) declarations will hang off the manifest; the reservation
prevents those ADRs from needing to redefine the manifest surface.

**M-9 — No-additional-lookup-layer guard (SU §5).** Registry objects are
independently addressable/searchable/discoverable with **no additional
runtime lookup layer**; RegistryHub continues to operate on registry objects.
This aligns with ADR-0097 A3 but is not stated as a constraint in ADR-0101.
Stating it prevents §7's Registry Object Identity from accidentally
authorising a new lookup tier.

### Hidden assumptions

**H-1 — §5.5/§7 unqualified scope (Observed).** As drafted, §5.5 and §7 read
as if **all** registry objects derive from plugins. False: the stdlib,
workspace, and scena families do not. SU §9.4 explicitly scopes the plugin
model away from other families. Without scoping, §7's Registry Object
Identity composition over-claims and collides with existing families.

**H-2 — §6.2 identity syntax unqualified (Observed).** §6.2 examples omit
the namespace prefix, while SU §9.4 and the ADR-0100 Registry Identity
vocabulary are namespace-qualified. The fully-qualified Plugin Identity
syntax needs resolution (M-3's addressability scheme resolves it).

---

## 5. Boundary Issues

Boundary validation proceeded against the **planned** ADR-0102–0106 scopes
(authority clarification recorded in the commission record); no drafted
sibling ADRs exist to compare against.

**B-1 — Planned 0102–0106 scopes: no leakage (Observed).** §15's Neutral
exclusions explicitly decline to touch capability, resource, resolution, and
query concerns. The Blocks header is a forward declaration consistent with
the ECOS-E Preparatory Review's D5 ADR Recommendation Matrix. Clean.

**B-2 — ADR-0104 boundary (Resolution, Selection, Admission & Candidate
Sets): acceptable (Observed / Recommended).** §12 imposes an atomicity
**requirement** but does not own admission **mechanics** — the right
division. Recommended: one explicit deferral sentence naming ADR-0104 as the
owner of admission mechanics, so the boundary is recorded rather than
implied. Placement constraint: ADR-0097's F-list forbids hub-hosted
registration, so the admission machinery ADR-0104 will own cannot land in
`hub.py`. See Amendment A-15.

**B-3 — ADR-0105 boundary (Provenance, Trust & Integrity): acceptable with a
deferral note (Observed / Recommended).** §9's normative rule ("loss is
architecturally invalid") is an architectural requirement, appropriately
stated here. Its **enforcement semantics** belong to ADR-0105. Recommended:
a deferral note so §9 is not read as self-executing.

**B-4 — Web/editor plugin systems: silent (Observed / Recommended).**
AD-PLUGIN-ARCHITECTURE-DECISION-PACK-01 Decision Group A3 holds
shared-vocabulary-YES / shared-runtime-NO across substrate plugins, web
plugins, and editor extensions. ADR-0101 is silent on the web/editor plugin
systems. Recommended: a scope-dedication note. There is also a concrete name
collision to manage: the web `PluginManifest`
(`chorais/chorais/web/plugins/schema.py` L102–112, grep-confirmed this
session) and the fastlane `PluginManifestSnapshot`
(`runtime/fastlane/plugin_metadata.py` L17–27, fresh this session) both use
"manifest" vocabulary for unrelated concerns.

### 5.5 FB-3 / §13 Flexibility Assessment

- **Flexibility preserved.** §13 does not mandate Resolve-or-Fail; it defers
  the outcome taxonomy (Resolved/Fabricated/Deferred/Failed) to future ADRs
  and records no preference between them. ADR-0104's future work on
  resolution, selection, and admission is adequately enabled — no outcome
  has been pre-decided, and no resolver has been created.
- **Baseline compatibility.** §13.3's constraint is compatible with ADR-0099
  binding rule 3; §13 as a whole refuses to legitimise fabrication, matching
  ADR-0099's identity-then-validate posture.
- **One inadvertent scope assumption.** §13.4 constrains "admitted Plugin
  identities", but FB-3 fabricates **registry entries** (hub.py L399–405),
  not plugin identities — and the estate's fabrication marker is dropped at
  construction (C-2, ECOS-D:4 census evidence). As scoped, §13.4 does not
  reach the case it most needs to reach. Recommended: extend §13.4 to
  fabricated registry-object identities generally. See Amendment A-11.

---

## 6. Recommended Amendments

Intent statements only. No replacement ADR text has been drafted, and none
should be inferred from these summaries.

| # | Amendment | Intent | Source |
|---|---|---|---|
| A-1 | Shorthand rule | Record that `name` / `name@latest` must resolve to a concrete version before execution | M-1 |
| A-2 | Namespace requirement | Record that a manifest without a namespace is an admissibility failure | M-2 |
| A-3 | Addressability scheme | Record the Registry Object Identity addressability scheme, the stdlib/workspace family scoping, and resolve fully-qualified Plugin Identity syntax | M-3, H-2 |
| A-4 | Version prohibition | Record that plugin version = deployment version; no independent deployment versions | M-4 |
| A-5 | Identity persistence | Record that identity survives registration changes (removing an endpoint does not remove the plugin) | M-5 |
| A-6 | Namespace governance deferral | Record namespace authority and sub-namespace semantics as deferred to governance | M-6 |
| A-7 | Rejection set completion | Add an RA entry for SU R4 (Deployment Unit = Identity) to §16 | M-7 |
| A-8 | Declaration reservation | Reserve the manifest's declaration-carrying role in place of the vague "Declarations" reference | M-8 |
| A-9 | Lookup-layer guard | State the no-additional-runtime-lookup-layer constraint and the ADR-0097 consumption posture | M-9 |
| A-10 | AF-6 reconciliation | Reconcile §8.2 frozen plugin identity with ADR-0096/ADR-0100 AF-6 re-derivation — as a re-derivation input constraint, or as a named open question routed to ADR-0104 | BR-1 |
| A-11 | §13.4 scope | Extend §13.4 from "admitted Plugin identities" to fabricated registry-object identities generally, covering FB-3 | C-2 |
| A-12 | Scope dedication | Add a note dedicating web/editor plugin systems to their own concerns (shared vocabulary, no shared runtime) | B-4 |
| A-13 | Vocabulary note | Record that Plugin Identity enters the vocabulary through this ADR (ADR-0099 binding rule 3) and is distinct from the estate's loose "plugin" usage | Vocabulary note |
| A-14 | Header hygiene | Resolve the Date placeholder ("YYYY-MM-DD") in the ADR header | Observed |
| A-15 | Admission deferral | Add an explicit sentence to §12 deferring admission mechanics to ADR-0104, noting the ADR-0097 F-list placement constraint | B-2, C-6 |

Additional single-sentence amendment recommended alongside A-3/A-4 (BR-2):
state in §6 that version-identity does not encode compatibility semantics;
compatibility remains the estate's separate major-match concern.

---

## 7. Ratification Readiness Assessment

### Verdict: PASS WITH AMENDMENTS

**Why PASS WITH AMENDMENTS and not PASS:**

- The nine SU-recorded determinations (M-1 through M-9) are material: several
  of them (namespace admissibility, shorthand resolution, identity survival)
  are load-bearing for the identity model the ADR exists to establish, and
  all are cheap additive recordings.
- Two ratified-baseline interactions (AF-6 re-derivation, version/compatibility
  separation) need explicit reconciliation or deferral before the ADR is
  relied on by successors — BR-1 in particular will otherwise surface as a
  contradiction during ADR-0104 work.
- The §5.5/§7 scoping assumption (H-1) would mislead implementers into
  treating all registry families as plugin-derived.
- §13.4's scope gap (C-2/A-11) leaves the ADR's fabrication constraint not
  reaching the fabrication case the estate actually has.

**Why not REQUIRES REWORK:**

- No contradiction with ADR-0095 through ADR-0100 was found. The two baseline
  interactions are gaps in explicitness, not violations.
- The core model is faithful to the Topic 1 Shared Understanding — the ADR's
  architecture is not in question.
- Every recommended amendment is additive (recording, deferral, scoping, or
  reconciliation). None requires redesign of the ADR's model, and none
  alters its normative spine.
- Boundaries against the planned ADR-0102–0106 scopes are clean.

**Non-blocking governance gaps (recorded):**

- No ADR commissioning or programme record exists for the ADR-0101 drafting
  (verified by grep this session). Per established handling the gap is
  recorded, not invented around.
- `docs/adr/README.md` indexes ADR-0090 through ADR-0100 but not ADR-0101;
  the index entry should be added when the ADR advances.

**Posture:** this review is executor evidence work. Ratification of ADR-0101
remains an authority act, and the amendments above are recommendations for
that act, not enactments of it.