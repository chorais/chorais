# ECOS-E:8C — INV-8C-2 Global Memory Viability

**Work Unit:** ECOS-E:8C — Memory Composition & Sharing Model
**Deliverable:** INV-8C-2 Investigation Report
**Tranche:** ECOS-E
**Classification:** Design Assessment — advisory; adoption decisions reserved to authority
**Authority:** figurativelycthulhu (closure reserved)

Origin: E:8C Commission, INV-8C-2. Prior record: E:8B Memory Scope Report
§B-4 / H-4 ("evidence-supported as a valid concept; not yet a
distinguished surface… a global surface, if adopted, should be a
declared scope with explicit visibility semantics"); nothing marks
today's shared data as "intended global" versus "accidentally shared."

---

## Question

Is Global Memory valid, useful, and governable — or should it be
rejected?

## Evidence

- **Mechanics exist without a surface.** Any provider partition is
  reachable by every execution that resolves its backend (P-B5);
  `chorus_memory_global: True` exists as a declared chorus option
  (`orchestration_surface.py` L8371–8382); `DefaultProfiles.
  DEFAULT_MEMORY_PROVIDERS` (`chord/defaults.py` L69–78) supplies
  deployment-wide defaults. The substrate imposes no obstacle.
- **The obstacle is governance, not mechanism** (E:8B H-3 verdict
  pattern): today's "global" reachability is accidental co-tenancy —
  unowned, undeclared, unattributed, with demonstrated cross-execution
  overwrite (P-B2).

## Determination

**Global Memory: VALID, USEFUL, GOVERNABLE — adopt as S-5 with strict
constraints; reject ambient globality.**

- **Valid:** H-4 evidence-supported; a declared deployment-wide space
  formalises what already happens implicitly, distinguishing intended
  global memory from accidental sharing — the exact distinction E:8B
  recorded as missing.
- **Useful:** deployment-level memory is the natural home for
  cross-scena, cross-assembly operational context (configuration
  knowledge, shared reference data) that no narrower construct owns.
- **Governable — only under these constraints:**
  1. **Declared, never ambient.** A Global Space exists only when the
     deployment declares it (S-5, deployment-owned). Absent a
     declaration, there is no global memory — reachability of undeclared
     partitions is disclosed co-tenancy, not globality.
  2. **Write-restricted.** Write access is by owner grant only; default
     visibility is global-read (the sole space kind with default read
     beyond its owner), write remains explicit.
  3. **Attribution mandatory.** Every record carries ADR-0111 carriage;
     unattributed global writes are a governance failure.
  4. **Governance-surfaced.** Global reads/writes pass the same
     governance enforcement as all space operations (rate limits,
     sensitive-data blocking, redaction — `memory_governance.py`
     precedent).
  5. **Not a hierarchy root by storage.** Global is the hierarchy root
     logically (Composition Model Assessment) but physically it is one
     more declared namespace; no substrate privilege attaches.

**Rejection of ambient globality:** the platform shall not designate
any existing undeclared partition as "global." Globality is a property
of a declared space, not of reachability.

## Disposition

INV-8C-2 answered; S-5 adopted with constraints; consumed by the
Taxonomy Report and ADR-0112 candidate.
