# OSSD-RA-D5 — Trust Interface Assessment: Hooks, Stub Taxonomy and SP-5

> Commission: AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01 — Reanalysis · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01-DISPOSITION-01)

## 1. Question of record

May future service contracts expose Authentication, Authorization, Audit and Principal interfaces as Stub / Permissive / Pass-Through / No-Op implementations during WS-G, while actual trust enforcement is reserved to WS-S?

## 2. Stub taxonomy adjudication

The four stub classes commissioned by the addendum are not equivalent. Adjudicated against SP-5 Fail Closed (binding RegistryHub guidance), OSSD-D5 (write contracts TR-3 even locally), and the governance boundary:

| Class | Meaning | Verdict | Basis |
|---|---|---|---|
| **Permissive** | Allow-all authorisation; accept-all authentication | **REJECTED** | An allow-all stub is an open lock. It manufactures Risk A (unauthorised access, governance exposure) at the exact seam designed to prevent it, and contradicts SP-5. A permissive seam that later "becomes strict" is the definition of retrofitting trust. |
| **Pass-Through** | Claims accepted unverified; identity forwarded as-is | **REJECTED** | Same exposure class as permissive, with the added defect that unverified claims would flow into audit surfaces — poisoning future evidence chains. |
| **No-Op** | Interface present; implementation does nothing | **QUALIFIED — admissible only as no-op-DENY** | A no-op authorisation that denies, a no-op authentication that rejects: this is the absence of trust policy, explicitly typed and explicitly fail-closed. A no-op that *allows* is permissive by another name and is rejected under that class. |
| **Stub** | Typed interface + minimal reference implementation | **QUALIFIED — admissible as fail-closed reference default** | Permitted as: interface + DenyAll/RejectAll reference implementation + explicit design-version status. Forbidden as: a behavioural shortcut that skips the seam or simulates trust presence. |

Governing rule of record:

```text
Every trust seam shipped before WS-S must fail closed.
A seam that cannot fail closed must not exist.
```

This rule is not new doctrine — it is SP-5 extended to a surface class that did not previously exist (future service boundaries) and is exactly the discipline the runtime already applies to unknown references, invalid identifiers and ambiguous resolution.

## 3. Trust seam inventory of record (Layer-2 entry points)

Four seams, exactly as commissioned by the addendum — no more:

```text
TS-1  Principal seam
      PrincipalContext / PrincipalResolver — WHERE a principal identity enters
      a service call. Fail-closed default: anonymous/unresolved principal is
      unusable for any gated operation.

TS-2  Authentication seam
      Authenticator — verifies credential evidence to a principal.
      Fail-closed default: RejectAllAuthenticator.

TS-3  Authorization seam
      Authorizer — principal × operation × resource → allow/deny decision.
      Fail-closed default: DenyAllAuthorizer.

TS-4  Audit seam
      AuditSink — receives decision + evidence events at the boundary.
      Fail-closed posture in WS-G: nothing emits (nothing listens, nothing
      decides). The seam reserves the audit obligation for Governance
      Stewardship realisation (WS-S-routed per RESCOPING).
```

Deliberately **excluded** from the WS-G seam inventory:

```text
Federation seam   — federated trust is WS-S-owned doctrine (routed to the
                    future tranche structure). Designing a federation hook now
                    would pre-empt WS-S doctrine before WS-S exists. The
                    Authenticator/Authorizer seams are the extension points a
                    future federation layer would sit behind; no separate
                    federation interface is defined in WS-G.

Identity provider — providers are WS-S realisations; the Principal seam is the
                    entry point, not the provider.
```

## 4. Interaction with accepted doctrine — verified preserved

```text
SP-5 Fail Closed            strengthened: the fail-closed rule extends to the
                            seam layer (§2 governing rule).
SP-2 Stateless Read Plane   unaffected: seams sit at future service
                            boundaries, not in the read plane.
C-3 Governance Boundary     preserved: no governance outcome is coupled to any
                            seam (nothing listens, nothing decides in WS-G).
ADR-0160 / Tension          untouched: no tension seam exists — Tension is not
                            a service surface and never becomes one (S-6
                            rejection stands; RM-F Layer-2 examples contain
                            no tension service).
Discovery Influence         untouched: no Pathfinder behaviour is defined or
                            implied by any seam; CF-PFR-2 reopening conditions
                            continue to bind any discovery contract.
C-4 LRV Protection          untouched: no LRV surface is created or modified.
```

## 5. Placement and authority boundary of P5-D artefacts

This reanalysis is analysis-only: **no code is created, no package created, no interface compiled.** Determination of record:

```text
OSSD-RA-D5-A  The seam set of record is TS-1..TS-4 with the §2 governing rule
              (fail-closed or absent).

OSSD-RA-D5-B  Federation and identity-provider interfaces are NOT defined in
              WS-G; they are WS-S realisations behind TS-1/TS-2.

OSSD-RA-D5-C  If the Authority accepts the P5-D design layer (OSSD-RA-D6,
              OSSD-RA-2), the realisation of TS-1..TS-4 as typed design
              artefacts requires its own commission with its own placement
              determination — placement is not decided here, and this
              reanalysis creates no package.
```

## 6. Traceability

```text
Finding:      Permissive and pass-through trust stubs are incompatible with
              SP-5 and manufacture Risk A; no-op-DENY and fail-closed stub
              defaults are admissible; four seams (Principal, Authentication,
              Authorization, Audit) constitute the complete Layer-2 trust
              entry-point set; federation is deliberately deferred.
Evidence:     SP-1..SP-6 RegistryHub guidance; OSSD-D5 TR-3 write contracts;
              OSSD-D8 governance interaction; ADR-0160; CF-PFR-2 conditions;
              zero-listener verification.
Determination: Trust entry points CAN be established before trust
              implementation — as fail-closed typed seams only. Trust entry
              points CANNOT be established as permissive/pass-through surfaces
              under any authorised outcome.
Implication:  The Authority's Outcome C is admissible in exactly one form:
              fail-closed seams. This is the concrete trust-interface answer
              behind the Doorway determination of OSSD-RA-D4.
```
