# WSG-PF4 — Pathfinder Scaling Analysis

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-02 (§9 scaling questions, §10 WSG-PF4) · ADDENDUM-01 (§2 PF-P3) · ADDENDUM-01 SP-2 posture
> Workstream: T17-W1 WS-G · Date: 2026-12-10 · Status: EXECUTED — COMPLETE · AWAITING AUTHORITY DISPOSITION
> Evidence discipline: **Fact** = verified in code / executed command / test run / accepted record; **Inference** = derived; **Assumption** = unverified posture. Overall confidence: HIGH (~87%). Accepted WSG-D1/WSG-D2 findings are treated as authoritative and are not reopened.

## 1. Posture of record (accepted, not reopened)

**Fact (WSG-D1 row 3, accepted):** Pathfinder is the *cleanest independent scaling* candidate in the
stewardship family — very high read intensity, low write intensity (session/candidate writes only),
Tier-3/Tier-4 state (discovery results are optional-persistence and regenerable per F:12 §4 Tier 3),
**independently scalable** (discovery placement is node-capability driven, F:10 §12), and **low
dependency risk** (Pathfinder depends on Lattice/Synaptic/Synthesis reads; nothing depends on
Pathfinder for integrity).

**Fact (WSG-D2, accepted):** dissemination occurs at the exchange/locality boundary, never in the
authoritative store; read-heavy services scale independently via replication + caches + subscription
delivery; Pathfinder is capability-placed and stateless-friendly; discovery caches and hydrated
collections/perspectives are disseminated store classes.

## 2. Scaling questions answered

| Question | Determination | Evidence |
|---|---|---|
| Many Readers | **Scale independently — no coordination.** Discovery is a deterministic read over the estate; identical inputs produce byte-identical outcomes cross-provider. | Corpus conformance: `internal/discovery/corpus_test.go` executes the real B-8 executor on filesystem, SQLite and PostgreSQL with byte-determinism and non-mutation checks (Fact; all green at session time). SP-2 satisfied. |
| Many Traversals | **Scale independently, bounded.** Traversals are read-only walks over immutable relationship records; Tier-3 regenerable; parallel traversals require no mutual exclusion. Depth bounds (WSG-PF3 §2) keep per-traversal cost bounded. | Inference from realised store semantics (immutable certified records) + proposed traversal model. Gated on traversal realisation. |
| Long Traversals | **Require depth/constraint bounds as a stewardship rule, not a performance hope.** Unbounded walks are refused by design: depth is a required parameter of the traversal contract of record. | Definition of record (WSG-PF3 §2 condition 4). |
| Cross-Collection Traversals | **Class-level: realised and stateless. Membership-level: gated.** DM-8 accelerator narrowing is fail-closed (exercised); membership walking must resolve collection membership through B-4 and refuse unknown collections (PF-E100). | Exercised DM-8 refusal; B-4 membership behaviour (Fact). |
| Cross-Service Traversals | **Permitted only through revision-disclosed dissemination.** A Pathfinder node consuming a disseminated copy must disclose its revision position (SP-4); the authority consultation already pins and discloses register revision (`mode class, revision 18, regime RG-1` — exercised trace). Stale copies refuse, never silently serve — the RegistryHub SR-3 posture carries over. | Exercised chain trace; SP-4; Phase-1 determination of record. |

## 3. Constraint assessment (commission §9)

| Constraint class | Finding |
|---|---|
| Governance | **Consultation per scope class is mandatory** (realised: GOVERNANCE-FILTER stage consults authority per class, B-7 visibility pre-evaluation). Scaling readers does not scale governance load per-read beyond class-level consultations, which are registry-seam lookups. Write-path governance coupling is not applicable — Pathfinder writes only its own Tier-3 result records through the certified, admission-wrapped store. |
| Storage | **All three realised providers already serve discovery** (corpus test on filesystem/SQLite/Postgres). Store choice remains a responsibility-context decision (Phase-1 doctrine; Postgres Everywhere explicitly rejected). Discovery result records are Tier-3: droppable, regenerable. |
| Latency | Bounded enumeration in canonical class order with monotonic narrowing; the chain's narrowing invariant gives an upper bound on work per stage. Long traversals bounded by depth (§2). No unbounded scans exist in the realised plane. |
| Stewardship | The naming model bounds ambition: Pathfinder finds, never creates — no scaling path can turn discovery load into meaning mutation. |

## 4. Scaling posture of record

Mirroring the accepted RegistryHub posture (SERVICE-REALISATION-01-DISPOSITION-01 §5):

- **Readers = Scale Independently** — stateless read plane, register-revision-consistent by
  construction; discovery results Tier-3/regenerable; caches permissible as disseminated,
  revision-disclosed copies that never become authority.
- **Session/candidate writes = Governance Coupled** — discovery record persistence flows through
  the certified store (admission-wrapped); designation handoff renders provenance for downstream
  governance consumption; Pathfinder performs no ungoverned writes.

**Fact (SP-2 evidence, exercised):** `lattice discover` and `lattice discovery` over an empty estate
complete with zero mutations beyond the Tier-3 discovery record; `round_trip_verified: true`;
ordering digest stable (`e3b0c442...` empty-set digest).

**Assumption:** quantitative latency/throughput characterisation is out of scope for this
definition-phase assessment; no benchmark was executed. The scaling determinations above are
architectural, consistent with WSG-D1/WSG-D2, and do not reopen accepted findings.
