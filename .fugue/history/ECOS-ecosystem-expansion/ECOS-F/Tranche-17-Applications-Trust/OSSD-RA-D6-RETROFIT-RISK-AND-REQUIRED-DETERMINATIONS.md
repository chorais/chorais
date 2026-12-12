# OSSD-RA-D6 — Retrofit Risk, Required Determinations and Outcome of Record

> Commission: AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01 — Reanalysis · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-DESIGNANALYSIS-01-DISPOSITION-01)

## 1. Competing risks, evidenced

### Risk A — create service surfaces prematurely → weak trust posture

Evidence basis: OSSD-D5 (every networked surface is TR-3), OSSD-D8 (P5 creates all six trust dependencies), SP-5.

Mitigation under the recommended architecture (refined Option B): near-total. No transport is instantiated, nothing listens, every seam fails closed (D5 governing rule). Risk A survives only as **contract-freeze risk** — doors designed now may be designed to the wrong aperture. Mitigation for that residual: P5-D artefacts carry explicit versioned design status, derive from accepted models (RR-D2, OSSD-D6 catalogue), and are amendable until door-hanging. Design freeze is deferred until realisation authorisation.

### Risk B — defer service definitions entirely → retrofit; integration becomes implementation-driven

Evidence basis — Risk B is no longer hypothetical; three concrete instances are on record:

```text
RBE-1  OSSD-D3-B itself: the "Chorais via SDK embedding" assumption was an
       integration pattern assumed from Go-consumer habits and did not survive
       contact with the cross-language reality (D1 §4). This is a retrofit
       event — discovered before it became load-bearing only because the
       Authority requested this reanalysis.

RBE-2  Ratified schedule pressure: ECOS-G (Content Providers), ECOS-H (Data &
       Flow) and ECOS-I (Cross-System Trust Expansion) are ratified successors
       with Chorais↔Lattice consumption as their operating premise. Deferring
       all contract design means those tranches inherit whatever seams the
       WS-S implementation happens to produce, under implementation pressure.

RBE-3  Design anchors already exist and would otherwise be reconstructed
       post-hoc: the accepted Resolution Contract (RR-D2), the S-1..S-9
       catalogue, the TR matrix and the exchange-plane serialisation
       discipline.
```

### Balance of record

Risk A is mitigated to a versioned, amendable residual; Risk B is evidenced, scheduled and currently unmitigated except by this reanalysis. **Refined Option B is the risk-minimising posture.** Raw Option B (permissive stubs) converts the solution into Risk A and is rejected (D5).

## 2. Required determinations — OSSD-RA-1 .. OSSD-RA-5

```text
OSSD-RA-1  Should service contracts remain entirely deferred?
           NO — design deferral is unnecessary and now evidenced as costly
           (Risk B). Realisation deferral STANDS without exception: P5-R
           (transport instantiation, listeners, enforcement) remains
           AG-4/WS-S-gated.

OSSD-RA-2  Should service contracts be defined now and implemented later?
           YES — the P5-D design layer is recommended: versioned contract
           designs (S-1 Resolve and S-2 Query/Enumerate first, per OSSD-D6
           sequencing), transport definitions (WBR-1..3), and the TS-1..TS-4
           fail-closed trust seams, all as design artefacts with no runtime
           exposure. Requires its own commission; nothing is created by this
           reanalysis.

OSSD-RA-3  Should service contracts and transport boundaries be realised now
           with permissive trust placeholders?
           NO as posed — permissive placeholders are rejected (D5 §2). The
           admissible variant is: transport boundaries DEFINED now (WBR-1..3),
           with fail-closed (no-op-DENY) seams, and no instantiation. Realised
           surfaces with permissive trust do not exist under any authorised
           outcome.

OSSD-RA-4  Would the proposed approach reduce future retrofit risk?
           YES — conditionally. It converts Risk B (retrofit) into the
           bounded, amendable contract-freeze residual (§1), provided P5-D
           artefacts derive from accepted contract models and carry versioned
           design status. Unconditional claims are not made: a badly designed
           door is its own retrofit.

OSSD-RA-5  Does the approach preserve AG-4, WS-S ownership, governance
           routing and Trust Fabric ownership?
           YES — verified point by point:
           · AG-4 gates realisation; P5-D is design (Q-1 precedent: RR-D2);
             no listener, no socket, no accepting surface is created.
           · WS-S ownership: WS-S designs nothing here and loses nothing —
             it implements enforcement behind seams it did not have to
             invent, which accelerates rather than pre-empts it.
           · Governance routing: Governance Stewardship remains WS-S-routed
             (RESCOPING); the audit seam (TS-4) reserves the obligation
             without exercising it.
           · Trust Fabric ownership: federation and identity providers are
             explicitly NOT defined in WS-G (D5 §3 exclusions).
```

## 3. Outcome of record

Against the Authority's authorised outcome space:

```text
Outcome A  OSSD conclusions remain unchanged ......... PARTIALLY ADOPTED
           Trust dependency, NR posture, P3/P5 membership, AG-4, and the
           rejection of service-primary postures all stand (D1 §6).

Outcome B  Service contracts may be introduced before WS-S; listeners
           remain gated ..................................... ADOPTED (DESIGN)
           Contracts may be DESIGNED before WS-S (P5-D); listeners remain
           gated without exception.

Outcome C  Trust entry points may be established before trust
           implementation ................................... ADOPTED (RESTRICTED)
           In exactly one form: fail-closed typed seams TS-1..TS-4 as design
           artefacts. Permissive/pass-through forms are rejected.

Outcome D  Cross-runtime integration justifies a revised P3/P5 boundary
           ................................................... NOT ADOPTED
           No surface moves class. What changes is that P5 acquires a
           design sub-layer (P5-D) ahead of its realisation sub-layer
           (P5-R), and Chorais↔Lattice becomes a named primary concern of
           the recommended posture (RM-F structuring, D3).
```

**Composite determination: the viable architecture the Authority asked about EXISTS, and is of record:**

```text
WS-G   designs   contracts (wire-boundary grade, WBR-1..3)
                 transport definitions
                 trust entry points (TS-1..TS-4, fail-closed)
                 versioned design status, no runtime exposure

WS-S   implements  identity, authentication, authorization, RBAC, secrets,
                   keys, encryption, federation, governance enforcement —
                   behind the seams WS-G typed

Between:          nothing listens. Every door is default-locked.
```

## 4. Recommended next activity (not self-executed)

If the Authority accepts the P5-D layer, the natural next commission is a contract-design investigation, suggested shape:

```text
AUTHORITY-ECOS-F-17-WS-G-SERVICE-CONTRACT-DESIGN-01
  Scope:    S-1 Resolve + S-2 Query/Enumerate wire-grade contract designs
            (P5-D), transport definitions per WBR-1..3, TS-1..TS-4 seam
            specifications with fail-closed reference defaults.
  Excluded: transport instantiation, listeners, enforcement, federation,
            identity providers, governance realisation — all WS-S-gated.
  Binding:  ADR-0160 (no tension contract), CF-PFR-2 FR-1..FR-4 (discovery
            contracts), RR-1..RR-8 resolve doctrine, SP-1..SP-6, AG-4,
            C-1..C-4 boundaries.
```

No execution authority is assumed by this reanalysis. The executor awaits the disposition.

## 5. Impact statement on OSSD-01 of record

```text
UNCHANGED : D4 (P3/P5 membership), D5 (trust dependencies), D6 (catalogue
            sequencing), D7 (NR-1), D8 (governance interaction), D9
            (readiness), D10 (phased strategy structure).
REFINED   : D10's RM-D recommendation — now "RM-D phased, structured as RM-F
            dual-layer" with the exchange plane as named cross-runtime channel
            and a P5-D design layer ahead of P5-R.
CORRECTED : D3-B (Chorais served by SDK embedding — unsound; exchange plane is
            the channel of record); D11 DM-17 scoring basis for RM-B/RM-A.
DISCLOSED : D11 §2 arithmetic defect (D1 §5) — totals do not reproduce from
            published cells; ranking implications stated; correction reserved
            to the Authority at disposition.
```

## 6. Traceability

```text
Finding:      Risk B is evidenced (RBE-1..3) and scheduled; Risk A is mitigable
              to a versioned residual; the viable architecture is refined
              Option B with a P5-D layer; Outcomes B and C are admissible in
              restricted form; Outcome D is not adopted.
Evidence:     OSSD-RA-D1..D5; RATIFICATION-01; RR-D2; OSSD-D5/D6/D8/D11; zero-
              listener verification.
Determination: OSSD-RA-1 NO-with-realisation-deferral · OSSD-RA-2 YES ·
              OSSD-RA-3 NO-as-posed/fail-closed-variant-admissible ·
              OSSD-RA-4 YES-conditional · OSSD-RA-5 YES-verified.
Implication:  ECOS-G/H/I inherit typed, versioned, fail-closed seams and
              wire-grade contract designs instead of post-hoc integration
              patterns — the retrofit window is closed by design rather than
              by luck, and every authority boundary of record remains intact.
```
