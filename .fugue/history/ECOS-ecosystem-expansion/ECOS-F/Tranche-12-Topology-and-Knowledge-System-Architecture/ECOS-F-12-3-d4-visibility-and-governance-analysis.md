# ECOS-F-12-3-d4 — Visibility and Governance Analysis

**Work Unit:** ECOS-F:12:3 — Addressing and Discovery Determination
**Record class:** Architectural determination record (review-ready; ineffective until AUTHORITY-ECOS-F-12-3-REVIEW-01 accepts — charter §5.3; AD-12-0-R2 closure discipline applies to the C-8 disposition herein).
**Consumes:** VD-1..VD-3 (consumed per SD-12-2-R3), AD-12-2-R4..R6, DT-1..DT-7, N-1/N-2/N-5, TD-1..TD-7R, C-8 (contradiction register, :12:0-d1 §C-8), TR-10, TR-13; ADR-0133 (ratified; Det.7, ACA-10 D-5/D-6), ADR-0129 (ratified), ADR-0152 (D-A..D-K), IA-02/IA-03 (candidate grade), PSU-007.2, Registry-Owns-Meaning doctrine, :12:0 classification T-5/T-6 for C-8.
**Authority-axis rule (RF-12-0-6 / AD-12-C-4):** every determination states where authority does not live and where authority does live.

---

## 1. Three Separate Concerns (VG-1 — answers AQ-5)

```text
VG-1  VISIBILITY, ADDRESSABILITY and GOVERNANCE remain SEPARATE
      CONCERNS. No merged architectural construct is created
      (VD-3; AD-12-2-R4 — reaffirmed at the addressing layer).

      - VISIBILITY: the governance evaluation determining what
        may be seen (ADR-0133). Governed by the ratified
        visibility model; not a permission mechanism, not a
        pipeline stage (ADR-0133 negations).
      - ADDRESSABILITY: the ability to name and reach an
        artefact (L1..L3 layers; d1 AM-1..AM-8). Governed by
        ADR-0152. Visibility ≠ addressability (ADR-0152 D-J):
        an artefact may be addressable in principle while not
        visible to a given evaluator, and visible without ever
        being addressed.
      - GOVERNANCE: the recorded-act estate by which authority
        is exercised in authority domains. Visibility and
        addressability EXECUTE governance; neither HOLDS it.

      Where they interact, the interaction is governed by the
      ratified instruments (DM-1 chain; ADR-0152 D-J handoff) —
      not by a merged object.
```

**Authority statement (TR-10):** where authority does not live: in visibility evaluation, addressability layers or their interactions. Where authority does live: in authority domains via recorded acts; visibility and addressability are the mechanism planes through which recorded authority is executed.

## 2. Ordering and Failure Posture (VG-2)

```text
VG-2  The governing ORDER of evaluation is:

      GOVERNANCE (recorded acts)
        → VISIBILITY (ADR-0133 evaluation; fail-closed)
          → DISCOVERY (within Discovery Scopes; d2 DM-1)
            → ADDRESSING / RESOLUTION (L3 → L2; ADR-0152 D-D
              identity-first procedure)
              → RETRIEVAL / MATERIALISATION

      Failure posture follows the ACA-10 plane split
      (ADR-0133 D-5/D-6, ratified):

      FAIL-CLOSED plane     — authority, visibility,
                              discovery-scope, governance,
                              access, authorisation failures.
                              No candidate, no degraded answer.
      GRACEFUL-DEGRADATION  — resolution, retrieval, location,
      plane                   materialisation, availability
                              failures; degrade per contract.
      Degradation NEVER implies visibility admission
      (ADR-0133 D-6).

      A reference that resolves to an artefact the evaluator
      cannot see fails CLOSED at the visibility/authority
      evaluation — IA-02's AccessDenied-at-resolution behaviour
      is the candidate-grade expression of this ratified posture.
```

**Authority statement:** the ordering executes authority decided in authority domains; no stage in the ordering is an authority holder.

## 3. C-8 Disposition — Weak References and Canonical Meaning (VG-3 — answers AC-12-3-5)

```text
VG-3  C-8 (weak references vs one-canonical-entry-per-meaning) —
      disposition: RESOLVED-BY-LAYER-SEPARATION.

      - A WEAK REFERENCE is a VERIFICATION-STATE ATTRIBUTE of an
        L2 REFERENCE, not a second class of reference and not a
        second meaning. IA-02/IA-03 already define the reference
        resolution outcomes (Unresolved / Ambiguous): a weak
        reference is a reference whose verification state records
        that resolution has not (yet) succeeded confidently. Its
        IDENTITY is unchanged (ADR-0151 D-3 Declared-Tuple
        Stability); only its verification posture differs.

      - MEANING MULTIPlicity never arises: the REGISTRY remains
        the ARBITER OF CANONICAL MEANING with ONE CANONICAL ENTRY
        PER MEANING (Registry-Owns-Meaning doctrine; PSU-007.2).
        A weak reference resolves THROUGH the registry; it never
        bypasses it and never introduces a competing meaning.

      - CANDIDATE SETS (L4, d2 DM-7) are evaluation outcomes,
        never persisted references and never meanings. A weak
        reference pointing into a candidate set is a locator-layer
        operational state, dissolving on resolution.

      - FAILURE POSTURE: a weak reference that fails resolution
        fails LOUD, per the ratified typed failure classes
        (FR-CAN-1 family; ADR-0152 D-H). FF/OC-class loud-failing
        behaviour applies; silent degradation of meaning is
        prohibited.

      :12:0 classification check: the T-5 component (perspective
      difference — different estates describing the same reference
      lifecycle from verification-state vs registry-curation
      perspectives) DISSOLVES under this separation. The T-6
      residual (design tension: how verification-state semantics
      coexist with canonical-meaning arbitration) is ANSWERED by
      the explicit resolution-semantics statement above: weak
      references carry verification state; the registry carries
      meaning; the two never compete.
```

Register note: the entry closes only via the accepting review act (AD-12-0-R2); this record recommends closure as RESOLVED-BY-LAYER-SEPARATION.

**Authority statement (TR-10):** where authority does not live: in verification states, weak-reference postures or candidate sets. Where authority does live: in authority domains via recorded acts; canonical meaning is arbitrated by the registry under recorded governance — the registry executes curation authority decided in authority domains, it does not originate it.

## 4. VD Convergence and Elevation (VG-4)

```text
VG-4  VD-1..VD-3 (the :12:2 addendum's visibility-domain findings)
      are CONSUMED and CONFIRMED at the addressing layer:

      - VD-1: bounded knowledge spaces can support VISIBILITY
        without becoming topology nodes (authority-boundary
        sense) — realised by collection-derived visibility
        filters within a space (AKS-1 (e); ADR-0125 D-9).
      - VD-2: bounded knowledge spaces can support
        ADDRESSABILITY without becoming topology nodes —
        realised by designation + namespace-path composition
        (AKS-1 (a)+(c); ADR-0152 D-F).
      - VD-3: bounded knowledge spaces can support GOVERNANCE
        SCOPE without becoming topology nodes — realised by the
        containing Authority Domain's recorded acts applying
        within the space's naming context (VG-1); the space
        exercises no authority of its own.

      CONVERGENCE: the three concerns converge on EXISTING
      objects — the Authority Domain (governance), the locator
      composition (addressability) and the ratified visibility
      mechanisms (visibility). No new construct is required at
      the :12:3 layer.

      ELEVATION of a "Governed Knowledge Space" to a first-class
      construct remains FUTURE WORK routed to :12:5
      (AD-12-2-R5; AD-12-2-R10; AKS-5) — :12:3 records no
      addressing need requiring elevation.
```

**Authority statement:** convergence on existing objects preserves the authority posture unchanged; authority lives in authority domains, and the space inherits rather than holds it.

## 5. TR-13 Carried Obligation (VG-5)

```text
VG-5  TR-13 (digest-depth obligation, FL-C-1) is CARRIED and
      DISCHARGED for this record:

      Evidence was reviewed at full-record grade for all ratified
      instruments and governing determinations cited; candidate-
      grade items were reviewed at full-record grade where cited.
      Digest enumerations anywhere in the programme record are
      lossy summaries, never authoritative evidence. No
      determination in this record relies on digest content.

      The obligation remains a standing discipline for :12:4
      onward; it is not closed by :12:3.
```

**Authority statement:** none required (procedural obligation; no authority implication).

---

## 6. Inputs Consumed and Grade Notes

- **Governing determinations:** VD-1..VD-3, AD-12-2-R4..R6, DT-1..DT-7, N-1/N-2/N-5, TD-1..TD-7R.
- **Contradiction register:** C-8 (:12:0-d1 §C-8) — dispositioned at VG-3 (review-ready; closure only via accepting act per AD-12-0-R2).
- **Ratified:** ADR-0129, ADR-0133 (Det.7; ACA-10 D-5/D-6; negations), ADR-0152 (D-A..D-K; D-J; D-H).
- **Candidate-grade (consumed, not doctrine):** IA-02 (AccessDenied at resolution), IA-03 (resolution outcomes; verification posture), PSU-007.2 (Registry-Owns-Meaning context).
- **Authority-axis test (AD-12-C-4/RF-12-0-6): SATISFIED** — TR-10 statements delivered in VG-1..VG-4.

## 7. TR-13 Digest-Depth Statement

See VG-5 — the full statement is recorded there and applies to this entire record.
