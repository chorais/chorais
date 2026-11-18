# ECOS-E:8D — Expiration & Reclamation Report

**Work Unit:** ECOS-E:8D — Memory Lifecycle, Persistence & Recovery Model
**Deliverable:** Expiration & Reclamation Report (D-7; DEL-3, DEL-4)
**Tranche:** ECOS-E
**Classification:** Design Assessment — advisory; adoption decisions reserved to authority
**Authority:** figurativelycthulhu (closure reserved)

Design basis: E:8C topology (owner-declared policy; anti-ambient
principles), Revocation & Deletion Report (expiration = automatic
policy maturation), Retention Model Report (owner-declared retention
classes per space), ADR-0109 (providers governance-neutral), code
evidence: **zero TTL/expiry/eviction/retention machinery in
`chorais/memory/**`** (repo-wide regex negative — the only `ttl` hits
are chaos-simulation literals; the only retention hits are scena
lifecycle operation gates unrelated to memory entries);
`MemoryBackend` protocol has no expiry surface; the governance
enforcer's retention rule is a single write-time payload-key check
(`runtime/memory_governance.py` L96–98); inert
`retention_hint (short|medium|long)` (`runtime/scena_invocation.py`
L754–758).

---

## The policy/mechanics split (D-7)

**Expiration policy lives at the declaration/boundary level; expiration
mechanics live at the substrate level. This split is normative:**

- **Policy (boundary/declaration):** what may expire, when, into which
  state (Deleted or Archived), per space retention class (Retention
  Model Report) and record-level `retention_hint` resolution. The
  boundary evaluates declared policy; providers never decide meaning.
- **Mechanics (substrate):** how expiry is physically enacted — TTL
  settings, index-based eviction, purge jobs, archive moves. Providers
  may implement mechanics **only as configured enactments of declared
  policy**; a substrate TTL that no declaration requested is an
  unauthorised semantic act and must not exist (providers are
  lifecycle-semantics-free per ADR-0109, extended here: they are
  retention-policy-executors, never retention-policy-authors).

## The five mechanisms assessed

| Mechanism | Determination | Level |
|---|---|---|
| **TTL** | Valid as a *substrate mechanism* for enacting declared expiry; **rejected as a semantic model** — no ambient TTL; every TTL traces to a declared retention policy | Mechanics (providers), configured by policy (boundary) |
| **Eviction** | Valid as capacity-driven mechanics under declared bounds (e.g. ring/max-entries semantics already exist in miniature: the Family A `max_entries` newest-wins trim, `memory/runtime.py` L154–155 — the only trim in the codebase). Eviction of semantically-live records must be declared, never ambient (ambient eviction would silently violate retention declarations) | Mechanics within declared bounds |
| **Archive** | Adopted as the Persistent → Archived transition (Lifecycle Taxonomy); archival restore returns a record to Persistent retrieval (Recovery Model Assessment) | Policy (boundary), mechanics (substrate/boundary) |
| **Retention** | Owner-declared per space; record-level resolution via `retention_hint` within owner bounds (Retention Model Report) | Declaration |
| **Reclamation** | Storage-level purge of Deleted/Expired/Archived-per-policy records; no semantic visibility; substrate mechanics or boundary-orchestrated | Mechanics |

## Who controls expiry

- **The space owner controls expiry** — by declaring the space's
  retention class and any record-level bounds. No principal acquires
  expiry authority through write access (Retention Model Report).
- **The boundary executes** the declared policy; **the substrate
  enacts** configured mechanics.

## Can expiry be inherited?

**Yes — inheritance is the default direction.** Records inherit their
space's declared retention class at promotion; composition membership
does not alter retention (a record's retention follows its *home*
space, never a composing view — composition is a view over spaces per
E:8C, and views confer no lifecycle authority). The scena/assembly
lifecycle declarations may anchor space retention (S-2/S-3, Retention
Model Report), which is inheritance from the owning construct's
lifecycle.

## Can expiry be overridden?

**Yes, within owner-declared bounds.** Record-level
`retention_hint (short|medium|long)` resolves within the space's
declared class; the override hierarchy is:

1. Space-declared retention class (owner, declaration time) — the
   envelope;
2. Record-level `retention_hint` resolution — within the envelope;
3. Owner extension — only an owner act may extend beyond the declared
   envelope; write access alone never extends retention.

**Are lifecycle policies space-specific?** Yes by default — policy
attaches to spaces (S-1…S-5) because ownership is singular per space
(E:8C). Execution-private persisted facilities carry their own
execution-scoped retention (execution persistence facility), outside
space policy.

## Honest findings

1. **No lifecycle machinery exists in code** — no TTL, eviction,
   expiry, retention, or reclamation anywhere in the memory package
   (negative evidence). Every mechanism above is a design target;
   implementation belongs to post-E:8D planning and E:8E realisation.
2. **The inert `retention_hint` surface becomes load-bearing** under
   this model (declaration carrier at record level); its disposition
   route (consume vs retire) is confirmed as consume-as-carrier in
   this design, with implementation to follow.
3. `datetime.now()` writeback timestamps (`memory/runtime.py` L136)
   are unsuitable as expiry-policy evaluation inputs for
   replay-sensitive surfaces (nondeterministic); expiry evaluation
   should use the record's persisted attribution metadata and declared
   policy epochs, with wall-clock time confined to operational
   mechanisms.

## Disposition

| Acceptance | Outcome |
|---|---|
| DEL-3 Expiration model assessed | Policy/mechanics split; TTL as mechanism not semantics; owner-controlled; inheritance and bounded override determined |
| DEL-4 Reclamation model assessed | Storage-level purge of policy-matured records; no semantic visibility; no ambient reclaim of live records |
