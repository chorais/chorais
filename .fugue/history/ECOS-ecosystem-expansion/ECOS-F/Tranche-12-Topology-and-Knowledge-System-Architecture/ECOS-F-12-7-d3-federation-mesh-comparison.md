# ECOS-F-12-7-d3 — Federation–Mesh Comparison

**Work Unit:** ECOS-F:12:7 — Mesh Determination
**Record class:** Architectural determination record (review-ready; ineffective until AUTHORITY-ECOS-F-12-7-REVIEW-01 accepts — charter §5.3).
**Consumes:** Same estate as d1 (see ECOS-F-12-7-d1 header); in particular FD-1..FD-4, FP-1..FP-5, FE-1..FE-4 (:12:6 accepted estate); REG-1/REG-10 (:12:4); ADR-0155, ADR-0142, ADR-0143, ADR-0132 (ratified); IA-09 (candidate — §3.3).
**Decision principles (commission §7):** binding throughout; the TR-10 four-part authority-axis statement (DP-12-5-10) appears in every determination section.
**Terminology (Annex D v2):** bare "topology" qualified throughout.

---

## 1. Plane Comparison (MF-1 — answers MQ-6 first part)

```text
MF-1  MESH AND FEDERATION OCCUPY ADJACENT, NON-OVERLAPPING PLANES:

      MESH: intra-fabric. Operates within one logical fabric
      instance (ADR-0142 D-4), strictly BELOW the authority
      boundary and BELOW the trust boundary. Membership attaches
      per (Fabric Id, Node Id) to the fabric instance (ADR-0143
      D-3); trust relations exist between fabric instances only
      (ADR-0134; ADR-0143 D-7).

      FEDERATION: cross-boundary. Governed interaction among
      independent Authority Domains ACROSS an authority boundary
      via recorded instruments (FD-1), admitted only where the
      FED-4 engagement test is met (FD-3/AD-12-6-R1).

      SEAM CONFIRMATION (both sides): MD-3 (this work unit)
      supplies the no-crossing half — mesh doctrine governs
      wherever no authority boundary is crossed. FD-3 (:12:6)
      supplies the crossing half — federation doctrine governs
      wherever one is. The two doctrines are jointly exhaustive
      and mutually exclusive; neither intrudes on the other.

      CONSEQUENCE (MQ-3, MQ-5): the relationship requires NO new
      concept on either side. Federation was determined without
      mesh (:12:6); mesh is determined without federation
      concepts beyond the seam location (MD-3).
```

**Authority statement:** the seam is an authority-axis statement (MD-3(d)): below it no authority exists at all; above it only the participating Authority Domains' own authority, never transferred (FP-3). Where authority does live is unchanged; the mesh layer exercises none and is prohibited every class.

## 2. Participant Comparison (MF-2 — answers MQ-6 second part)

```text
MF-2  PARTICIPANT MODELS ARE DIFFERENT IN KIND:

      MESH participants: nodes and participants holding membership
      standing (ADR-0143) — a standing-and-lifecycle model.
      Membership confers nothing (D-1/D-6); it is evidence of
      availability and lifecycle position, never permission.

      FEDERATION participants: Authority Domains ONLY (FP-1),
      admitted through the three-gate model — Instrument Gate,
      Alignment Gate, Evaluation Gate (FP-2) — with the Crossing
      Ledger and Never-Transfer Set adopted unchanged (FP-3) and
      participation implying nothing (FP-4/FP-5, fail-closed).

      NO CONVERSION PATH: no amount of membership standing
      aggregates into federation eligibility. Federation admission
      is an act of the participating Authority Domains via
      recorded instruments; mesh standing is not an input to any
      gate. ADR-0155 confirms meshes are implementation-class
      shapes, never participant classes.
```

**Authority statement:** the participant asymmetry is the authority asymmetry — only Authority Domains can hold or exercise authority, so only Authority Domains can be federation participants; the mesh layer's standing model exercises no authority and is prohibited from acquiring any through aggregation.

## 3. Registry Relationship (MF-3 — answers MQ-6 third part)

```text
MF-3  REGISTRIES PARTICIPATE IN MESH AS ARTEFACTS, NEVER AS
      AUTHORITY SOURCES:

      A Registry is the governed meaning-plane surface of an
      Authority Domain (REG-1, :12:4); Registry Authority is an
      Exercise Point, not an Authority Source (AD-12-4-R3);
      registry architecture introduces NO NEW AUTHORITY SURFACE
      (REG-10).

      In the mesh plane, registry artefacts (holdings, entries,
      families) are exactly what MA-3's inventory classifies:
      records of state and capabilities subject to advertisement
      and discovery — participating as mesh-layer artefacts with
      nil authority. Mesh discovery may surface registry
      artefacts (ADR-0143 D-4 four-mode discovery); the surfacing
      confers nothing.

      IA-09 §3.3 (registry ownership authoritative for entry
      semantics) is PRESERVED UNCHANGED: the owning Authority
      Domain's registry governs meaning; the mesh plane neither
      interprets nor re-authorises it. Registry Federation
      remains a composed behaviour, not a mechanism (FE-2), and
      no distinct authority surface (AD-12-6-R2) — unchanged by
      mesh determination.
```

**Authority statement:** meaning authority lives where :12:4 placed it — governed admission at the owning registry of the owning Authority Domain (REG-15/REG-16); the mesh layer exercises no authority over registry artefacts and is prohibited from acquiring interpretive, arbitral or conferral authority over meaning.

## 4. The Crossing Ledger at the Mesh Layer (MF-4 — answers MQ-9)

```text
MF-4  NOTHING CROSSES VIA THE MESH.

      The mesh layer transfers: no authority (MD-2.9, ADR-0132
      D-8), no ownership, no trust (MD-2.5, ADR-0134), no
      acceptance, no visibility grant, no verdicts between mesh
      contexts (ADR-0132 D-8), no membership standing between
      estates (ADR-0143 D-3).

      Everything that crosses an authority boundary crosses under
      federation/exchange doctrine (:12:6) via recorded
      instruments with a Declaring Authority Domain (AD-12-5-R1).
      The mesh plane contains no instrument class and therefore
      no crossing capability.

      MQ-9 ANSWER: YES — mesh exists entirely without introducing
      authority transfer, ownership transfer or trust transfer;
      the Never-Transfer Set (AB-3) is trivially satisfied at the
      mesh layer because nothing is transferable there at all.
```

**Authority statement:** the null crossing inventory is the mesh layer's authority posture in full: where authority does live is unchanged (Authority Domains); nothing is exercised at the mesh layer; every transfer-shaped act is prohibited — and additionally impossible, since no instrument class exists at the plane.

## 5. Notes on Consumed Inputs

- **:12:6 accepted estate** consumed as binding doctrine (FD-1..FD-4, FP-1..FP-5, FE-1..FE-4); ADR-0155/0134/0135 re-verified at the cited clauses.
- **ADR-0142/0143/0132 (ratified)** consumed at ratified grade for the intra-fabric side of each comparison.
- **IA-09 (candidate)** consumed for §3.3 only; preserved unchanged within MF-3.

## 6. TR-13 Digest-Depth Statement

This deliverable was produced at full-record grade: the :12:6 accepted estate was consumed in full from the filed review record; ADR-0142, ADR-0143, ADR-0132, ADR-0155, ADR-0134 and IA-09 were digested in full via the two independent full-record digests cross-checked against the accepted estate. No determination rests on summary-grade consumption of a load-bearing input.
