# OSSD-RA-D4 — Doorway Analysis: Doors vs Locks (Q-1..Q-6 · CRI-1..CRI-6)

> Commission: AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01 — Reanalysis · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01-DISPOSITION-01)

## 1. Definitions of record (Doorway Principle, as commissioned)

```text
DOOR   Contract + transport definition + authentication hook + authorization
       hook + audit hook — without a completed trust implementation behind it.

LOCK   Trust enforcement realisation (identity, authentication, authorization,
       RBAC, secrets, keys, encryption, federation, governance enforcement).

DOOR-HANGING  Transport instantiation: creating the listening/accepting surface
              that makes a door passable.

DEFAULT-LOCKED  A door whose hooks fail closed — deny/reject until locks are
                installed by WS-S.
```

The Authority's question is not whether trust may be bypassed (it may not) but whether the programme may build doors now and install locks during WS-S.

## 2. The three commissioned options, evaluated

### Option A — build neither until WS-S (the implicit OSSD-01 posture)

- Preserves SP-5 trivially; zero surface; zero AG-4 engagement.
- Carries Risk B in full: with ECOS-G/H/I ratified, deferring all contract design means Chorais integration patterns emerge implementation-driven, and trust becomes retrofitted rather than designed-in.
- Verdict: safe but no longer cost-free. The retrofit window is now scheduled, not hypothetical.

### Option B — build the doors now, reserve the lock interfaces, install locks during WS-S

- **Raw Option B (doors passable, permissive stubs) is rejected**: a permissive or pass-through trust stub is an open door — it creates the exact Risk-A exposure (weak trust posture, governance exposure, unauthorised access) and violates SP-5 Fail Closed. A door with no lock is not a door; it is a hole. (Full stub taxonomy: OSSD-RA-D5.)
- **Refined Option B is viable**: build doors as **versioned design artefacts** (typed contracts, transport definitions, hook interfaces) with **fail-closed reference defaults** (default-locked), defer door-hanging (transport instantiation) and lock installation to WS-S. Nothing listens; nothing accepts; every seam denies by default.
- Verdict: **adopted in refined form** — "design doors now; hang doors at WS-S entry; install locks during WS-S; doors default-locked until locks exist."

### Option C — build and harden everything during WS-S

- Carries Risk B with no design lead-time; contracts would be invented under WS-S implementation pressure against already-emerging Chorais integration patterns.
- Verdict: rejected as the sole posture; retained as the posture for transport realisation even under refined Option B.

## 3. Q-1 .. Q-6 (Authority's investigation questions)

```text
Q-1  Can service contracts exist without network listeners?
     YES — verified programme precedent. The Resolution Contract (RR-D2) is an
     accepted contract-as-design artefact with no listener; OSSD-D6 catalogued
     S-1..S-9 as analysis without AG-4 consequence. Contracts are types and
     specifications; listeners are transport realisation. The two are
     separable, and the separation is already accepted doctrine.

Q-2  Can identity hooks exist before identity providers?
     YES — as interfaces with fail-closed defaults (a RejectAll authenticator
     reference implementation). No identity provider is consumed, none is
     simulated as present, and no identity claim is accepted. The hook defines
     WHERE identity will enter; WS-S defines WHAT enters.

Q-3  Can authorization interfaces exist before authorization logic?
     YES — an Authorizer seam with a DenyAll default. Deny-by-default is not a
     stub authorization policy; it is the absence of one, explicitly typed.
     No RBAC is realised or implied.

Q-4  Can service boundaries be formalised before trust boundaries?
     YES — with a binding condition: the formal boundary must INCLUDE the
     trust seams (hooks as part of the contract), or the seam itself becomes
     the retrofit. A boundary designed without a principal/authz/audit seam is
     not door design; it is a door drawn without a frame.

Q-5  Would defining contracts now reduce future WS-S implementation risk?
     YES, conditionally. WS-S would implement enforcement against typed seams
     instead of inventing both enforcement and seam simultaneously. The
     condition: contracts must derive from accepted artefacts (RR-D2 contract
     model, OSSD-D6 catalogue S-1/S-2 first) and carry versioned design status.
     Otherwise the counter-risk (premature contract freeze — designing doors
     to the wrong aperture) replaces the retrofit risk it removes.

Q-6  Does Chorais↔Lattice integration justify a different outcome than
     external-application service exposure?
     YES, with limits. Chorais is a first-party, ratified, scheduled consumer
     (ECOS-G/H/I) — not speculative surface. This justifies designing C-4
     contracts to the wire boundary now (WBR-1..3, D2 §6). It does NOT justify
     early listening, permissive stubs, or AG-4 relief: Chorais's current
     sanctioned channel is the exchange plane (C-1), and its future channel
     realisation waits for WS-S like any other networked surface.
```

## 4. CRI-1 .. CRI-6 (addendum reassessment questions)

```text
CRI-1  Can service contracts be defined before trust implementation?
       YES — as versioned design artefacts (P5-D), derived from accepted
       contract models. Realisation (P5-R) remains post-WS-S.

CRI-2  Can transport boundaries be defined before trust implementation?
       YES — transport DEFINITION (wire form, serialisation, failure states)
       is design; transport INSTANTIATION (listeners, accepting sockets) is
       realisation and remains gated. WBR-1..3 make the definition
       cross-language grade.

CRI-3  Can identity entry points exist before identity providers?
       YES — as typed seams with fail-closed defaults (Q-2).

CRI-4  Can authorization interfaces exist before authorization logic?
       YES — deny-by-default typed seams (Q-3).

CRI-5  Can audit interfaces exist before governance realisation?
       YES — an AuditSink seam is definable as an interface now; nothing
       emits to it in WS-G because nothing listens and nothing decides. The
       seam reserves the audit obligation; Governance Stewardship realisation
       (WS-S-routed) fills it. Note: the in-band governance plane needs no
       principal today (D8 finding stands); the seam exists for the future
       service boundary only.

CRI-6  Does Chorais↔Lattice integration justify a different outcome than
       generic future external consumers?
       YES with limits — see Q-6.
```

## 5. AG-4 compatibility of refined Option B

AG-4 gates P5 service interfaces until Trust Fabric posture exists. Refined Option B creates:

```text
  no listener          (verified: zero network surface added)
  no accepting socket  (nothing instantiated)
  no runtime trust consumption (hooks are interfaces; defaults deny)
  no write path        (P5-D artefacts are design objects)
```

AG-4 gates *realisation*. Contract *design* is already accepted programme practice (RR-D2; OSSD-D6 catalogue; this reanalysis itself). Determination:

```text
OSSD-RA-D4-A  Refined Option B (design doors now, default-locked; hang doors
              and install locks during WS-S) is VIABLE and RECOMMENDED.

OSSD-RA-D4-B  Raw Option B (permissive/pass-through stubs) is REJECTED: it
              violates SP-5 Fail Closed and manufactures Risk A.

OSSD-RA-D4-C  Option C as sole posture is REJECTED for the ratified dual-
              runtime programme; its transport-realisation half is RETAINED
              as the WS-S entry posture.

OSSD-RA-D4-D  AG-4 is preserved without amendment. WS-S ownership of trust
              realisation is preserved without amendment. The Doorway
              Principle operates entirely inside the existing authority
              structure: WS-G may design seams; only WS-S may open them.
```

## 6. Traceability

```text
Finding:      All six Q questions and all six CRI questions answer YES in their
              designed (non-realised) form; the viable architecture is refined
              Option B with fail-closed defaults.
Evidence:     RR-D2 contract-as-design precedent; OSSD-D6 catalogue; SP-5
              doctrine; D5 trust classifications; D2 channel analysis; zero
              listener verification.
Determination: Doors may be designed in WS-G; doors may be hung only at WS-S;
              locks are WS-S property. Default-locked preserves SP-5 at every
              intermediate state.
Implication:  The Authority's requested viability question is answered
              affirmatively with a concrete, doctrine-compliant architecture —
              contract design now, enforcement behind typed seams later,
              nothing listening in between.
```
