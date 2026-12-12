# OSSD-D5 — Trust Dependency Matrix

> Commission: AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01-DISPOSITION-01)

## 1. Classification of record (OSSD-5 / Addendum TR-1..TR-3)

- **TR-1 Trust Independent** — may be realised before WS-S: read-only, non-authoritative, local.
- **TR-2 Trust Assisted** — can exist before WS-S; improves with WS-S: authenticated access desirable, not required.
- **TR-3 Trust Dependent** — shall not be realised before WS-S: identity-sensitive, authorisation-sensitive, service-trust-sensitive.

## 2. Matrix — candidate service interfaces

| Candidate interface | Local (process/IPC) | Network | Classification basis |
|---|---|---|---|
| `Resolve` (Registry Resolve) | **TR-1** (read-only, deterministic, non-authoritative posture disclosure over local estate) | **TR-3** (authoritative registry-truth disclosure to potentially unauthenticated callers) | SP-2/SP-5; RR-PD-2/3 |
| `Discover` (Pathfinder) | **TR-2** (already consults authority + B-7 visibility; local boundary acceptable, auth desirable) | **TR-3** (governance-filter outcomes crossing a network boundary are identity-sensitive) | rrv7 governance-filter stage; AG-4 |
| `Query` / `Enumerate` (RegistryHub read) | **TR-1** | **TR-2** (read-plane, but revision-disclosed dissemination of registry truth; auth desirable) | SP-2, SP-4 |
| `Explain` / `Trace` (Synaptic, operator, Pathfinder explain) | **TR-1** (diagnostic, read-only, non-authoritative) | **TR-2** (lineage disclosure is sensitive to provenance expectations; auth desirable) | P3 diagnostic doctrine |
| `Formulate` (Synthesis understand) | **TR-2** (perspective invocation is authorisation-relevant in principle; local embedding acceptable pre-WS-S) | **TR-3** (which perspectives a caller may invoke, and conditioning provenance, are trust questions) | C-2 Synthesis boundary; conditioning doctrine |
| `Assess Tension` (derivation surface) | **TR-1** (derived, advisory-only, no persistence — TI-5A posture) | **Rejected, not merely TR-3** (a networked tension contract invites governance coupling and ownership reification) | ADR-0160; TDI-PD-5; PT-1..PT-6 |
| `Persist` / write contracts | **TR-3** even locally (governed write plane is admission-governed; identity/authorisation belong to WS-S) | **TR-3** | SP-3; AG-4 |
| `Exchange` (export/import) | **TR-2** (manifest integrity verified; auth desirable) | **TR-3** (record movement across boundaries is trust-sensitive) | exchange import report discipline |

## 3. What can exist before WS-S

```text
TR-1 set:  all current P3 CLI/SDK surfaces (already realised); local read-plane
           disclosure of every realised capability; tension derivation surfacing.
TR-2 set:  local service shells *if* a future Authority act wanted them — but
           none is justified by a current consumer (OSSD-D3); exchange flows.
```

The programme's honest finding: **nothing that can exist before WS-S is missing.** The TR-1/TR-2 needs are already met by CLI + SDK.

## 4. What requires WS-S

```text
Every network-exposed surface (TR-3 set): Resolve, Discover, Formulate,
Persist, Exchange-over-network, and any P5 contract catalogue entry.
These correspond exactly to the AG-4 gate on P5 (TRANCHE-BOUNDARY-DISPOSITION-01:
P5 Service Interfaces remain blocked by AG-4 until Trust Fabric posture exists).
```

## 5. Determinations

```text
OSSD-D5-A  No candidate service interface is TR-1 or TR-2 at network scope;
           every network posture is TR-3.
OSSD-D5-B  The pre-WS-S realisable set (TR-1/TR-2) is already fully realised
           through CLI + SDK — there is no pre-WS-S surface gap.
OSSD-D5-C  Tension is classified beyond TR-3: networked tension exposure is
           doctrine-rejected, not merely trust-gated.
OSSD-D5-D  Write-plane service contracts are TR-3 even at local scope.
```

## 6. Traceability

```text
Finding:      The AG-4 gate on P5 and the TR-3 classification coincide exactly.
Evidence:     TRANCHE-BOUNDARY-DISPOSITION-01 P5 clause; matrix §2.
Determination: The trust boundary and the programme planning boundary are the same line.
Implication:  No realisation sequencing can move a TR-3 surface before WS-S without
              an explicit Authority act overriding AG-4 — none is recommended.
```
