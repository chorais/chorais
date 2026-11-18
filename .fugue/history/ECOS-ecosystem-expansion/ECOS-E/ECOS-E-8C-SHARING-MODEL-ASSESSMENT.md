# ECOS-E:8C — Sharing Model Assessment

**Work Unit:** ECOS-E:8C — Memory Composition & Sharing Model
**Deliverable:** Sharing Model Assessment (SHR-1…SHR-5; INV-8C-1)
**Tranche:** ECOS-E
**Classification:** Design Assessment — advisory; adoption decisions reserved to authority
**Authority:** figurativelycthulhu (closure reserved)

Design basis: ADR-0107…0111 (normative); AP-4/AP-5; E:8B Shared Memory
Assessment (P-B5, H-2, H-3), Memory Scope Report (P-B2 cross-execution
overwrite), Topology Recommendations R-3; FC-004 governance vocabulary
(consumed-or-disclosed); code evidence cited by path/line.

---

## INV-8C-1 — Explicit vs Implicit Sharing

**Observation (origin E:8B P-B5):** sharing currently occurs implicitly
through provider surfaces — same backend name via the registry hub ⇒
same adapter instance ⇒ same data (`memory/runtime.py` L42–73,
`hub.py` L1796–1821). No sharing declaration, grant, owner, or
visibility primitive exists in storage. Probe-evidenced: sharing is the
default behaviour (TestPB5ImplicitSharing); deterministic ids from
different executions collide and overwrite on the shared substrate
(TestPB2CrossExecutionOverwrite, SQLite + Redis).

**Determination: Explicit sharing is the correct target model.**
Evidence:

1. **Implicit sharing is unownable.** E:8B recorded sharing owner =
   "nobody / everyone"; the commission's burden (ownership, visibility,
   safety) is unmet under implicit co-tenancy.
2. **Implicit sharing is unsafe by demonstration.** P-B2 shows
   unintended cross-execution mutation with no mechanism distinguishing
   intended from accidental overwrite. Explicit sharing gives intended
   sharing a named surface, making accidental co-tenancy visible.
3. **Implicit sharing defeats attribution.** Records are unattributed
   (FC-005); a declared surface is where attribution obligations and
   provenance expectations attach (ADR-0111 carriage lands at the
   boundary when promotion targets a declared space).
4. **The platform precedent is explicit governance.** The Family A
   governance enforcer (allow/deny, per-scope operations, rate limits —
   `memory_governance.py` L74–110) demonstrates declared-policy
   enforcement works and is the adopted style (ADR-0108
   governance-first). Chorus memory profiles are likewise declared,
   explicit-only propagation (`orchestration_surface.py` L8335–8396).
5. **Programme consistency.** FC-004's consumed-or-disclosed principle
   prohibits silent inertness in configuration; the memory analogue is
   that silent co-tenancy is prohibited in the target topology. H-2's
   evidence case was explicitly inherited by E:8C for determination.

**Transitional honesty:** implicit sharing is the *current* reality and
cannot be switched off by this concern (implementation is not
authorised). The target model therefore classifies today's behaviour as
**disclosed co-tenancy**: it continues to function, is documented as
unowned and unsafe, and is superseded per-space as spaces are declared.
No ratification of implicit sharing as a model is recommended.

## The sharing model (SHR-1…SHR-4)

**Declaration.** Sharing is declared in the space owner's declaration as
a `sharing` block: grants of `{principal, access, space(s)}` where
access ∈ `read | write | observe`. The grant surface is the single
lawful way to expose a space beyond owner-private visibility.

**Granting.** Owner-only act, declaration-time. Grants are named
(principal + space + access), so every shared surface has an owner and
a grant trail. Member-scoped access (S-3) and global-read (S-5) are
declared forms of granting bounded by construct membership.

**Revocation.** Declaration-level — remove the grant and redeploy.
Runtime revocation (evicting already-written data from a substrate) is
lifecycle policy and belongs to E:8D; revocation of *future* access is
immediate on redeployment. Revocation is recorded in the declaration
revision trail.

**Implicit sharing — prohibited in the target model.** Cross-space,
cross-principal access without a declared grant fails governance
(default deny, per the Visibility Model). Within-space operations remain
governed by existing scope policy. No new implicit channels are created
by composition (see Composition Model Assessment).

**What sharing is not:**

- Sharing is not an Execution Memory feature — execution memory stays
  private (AP-4); sharing exists only on Provider Memory surfaces.
- Sharing is not provider behaviour — providers implement storage;
  sharing policy is platform-level (ADR-0109 invalid concerns).
- Sharing is not the boundary's policy — the boundary implements what
  sharing policy decides (ADR-0110 non-responsibilities).

## Disposition

| Acceptance | Outcome |
|---|---|
| SHR-1 Sharing model assessed | Grant-based, owner-declared, access-typed |
| SHR-2 Explicit sharing evaluated | **Adopted as target model** (five-point evidence case) |
| SHR-3 Implicit sharing evaluated | Disclosed co-tenancy; not ratified; superseded per declared space |
| SHR-4 Sharing governance assessed | Default deny cross-space; grants governance-enforced at operation time |
| SHR-5 Sharing recommendation produced | Explicit sharing via owner-declared grants; ADR-0112 consumes |
| INV-8C-1 | Answered: explicit; evidence above |
