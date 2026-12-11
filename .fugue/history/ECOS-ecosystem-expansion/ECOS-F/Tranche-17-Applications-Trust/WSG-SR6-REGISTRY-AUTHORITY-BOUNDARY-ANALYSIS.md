# WSG-SR6 — Registry Authority Boundary Analysis

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-01 (§12 dissemination analysis; §13 WSG-SR6; §15 authority observation)
> Workstream: T17-W1 WS-G · Date: 2026-12-10 · Status: EXECUTED — ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-01-DISPOSITION-01)
> Evidence discipline: Fact = verified; Inference = derived from accepted doctrine; confidence HIGH (~88%).

## 1. The distinction the commission requires kept explicit

**Authority → Dissemination** is a one-directional flow of record. Meaning
originates at the authoritative registry estate; everything downstream —
copies, caches, exports, exchange deliveries — is dissemination and remains
subordinate. Nothing downstream ever flows authority back upstream.

## 2. Store-role classification (commission §12 — classified independently)

| Role | Registry realisation | Authority? | Governing discipline |
|---|---|---|---|
| **Authoritative store** | The accepted registry estate(s), consumed through the repository layer in Registry Mode (RM-1 register-revision conformance at RegisterRevision 18; RM-2 declared classes) | **Yes — the only authority** | ADR-0151..0159 architecture; F:10.3 single authoritative ownership per boundary |
| **Disseminated store** | `registry export` payloads; exchange-mode registry deliveries (F:11 §14); estate mirrors (bounded copies, trust/provenance travelling with them — F:11 §10) | **No** | Copies disclose register revision; staleness refuses, never silently serves (RC-05 posture applied) |
| **Cache** | Local definition caches serving read-plane speed (F:12.4 posture) | **No** | Speed-only; no governance participation; promotion into governed participation only via placement policy — never silently (WSG-D2 §2) |
| **Replica** | Purposeful copies of registry exchange artefacts to replica targets (F:10.5/§10) | **No** | Subordinate; reconcile via primary truth on divergence |
| **Exchange copy** | Registry material crossing a steward boundary under exchange governance | **No** | Governance-first (F:11.2); lineage and trust records carried per entry |

**Fact:** the classes are independent — the same payload bytes can play
different roles in different places, and the role, not the bytes, determines
authority. A copy on postgres is not authoritative *because* it is postgres;
the authoritative store is authoritative because it is the boundary behind the
RM-gated admission path.

## 3. Where RegistryHub sits

**RegistryHub is downstream of authority and upstream of consumption — a
stewardship service plane, never an authority plane.**

- **Fact (serving side):** every read resolves against primary repository truth
  at read time (SI-1); RegistryHub *serves* the authority of the estate and
  holds no competing state.
- **Fact (write side):** definition writes cross Registry Mode admission at the
  authoritative boundary; RegistryHub's stewardship of writes is *gatekeeping*
  (admission wrap), not *authorship*. Registry posture constrains, never
  empowers (RM-5, REG-10): no operation returns or persists an authority grant.
- **Fact (family side):** families own nothing, grant nothing and transfer
  nothing (REG-6/7); family scoping constrains classes, never authority.

## 4. The §15 failure mode, made structurally impossible (inference)

The commission's prohibited outcome — *a Registry Service that silently becomes
the Registry* — is prevented by four structural properties of record:

1. **Statelessness (SI-1):** the service plane holds no mutable registry state;
   there is nothing in it that could *become* an estate.
2. **Single admission boundary (RM-1/RM-2 + F:10.3):** all writes cross one
   governed gate at the authoritative boundary; a service copy that accepted a
   write would be refusing the doctrine, not implementing it.
3. **Revision disclosure everywhere:** every disseminated artefact stamps its
   register revision; a trailing copy is stale by definition and must refuse —
   the silent-fallback elimination of ADR-0153 (RC-05) applied to
   dissemination (WSG-SR4 §4).
4. **Read-only service surface (Phase 1):** the six Phase-1 commands classify
   Read-Only (WSG-SR3); the service literally lacks the capability to
   accumulate authority.

**Residual watch-item of record (honest limitation):** if a future commission
realises Registry Write APIs as service surfaces (OUTCOME-C), properties 1 and 4
lapse *by commission*; at that point the authority boundary must be re-asserted
explicitly — writes remain at the authoritative boundary behind governance
(AG-4/WS-S posture), and this document's §2 table becomes the checklist against
which that future design is audited.

## 5. AR-5 answered

**The Registry remains authoritative.** RegistryHub is:

```
Registry (architecture: ADR-0151..0159 + accepted estates)  =  AUTHORITY
        │  RM-gated admission · read-time resolution
        ▼
RegistryHub (runtime realisation · stewardship service)     =  STEWARD
        │  revision-disclosed dissemination
        ▼
Readers · caches · replicas · exchange copies               =  DISSEMINATION
```

Authority never flows right-to-left. A cache or copy that behaves as if it did
is not a registry participant — it is a second registry, and the programme's
own doctrine (F:10.3; RC-05; RM-5) refuses it.

## 6. Boundary summary for the determination report

| Boundary question | Verdict of record |
|---|---|
| AC-WSG-SR3 — authority boundaries explicit | Yes — §2 role table + §3 steward placement |
| AC-WSG-SR6 — authority vs dissemination split explained | Yes — §1–§4 |
| AC-WSG-SR7 — why RegistryHub exists | Serving/stewarding registry capability to operators, developers and services without coupling consumers to registry implementation (Phase-1 core question, answered in WSG-SR7 §2) |
| AC-WSG-SR8 — how RegistryHub differs from the Registry | §3 + §4: steward vs authority; stateless service plane vs authoritative estate; gatekeeping vs authorship |
