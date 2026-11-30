# ECOS-F:10:2 — D-1: Configuration Specification (PS-2)

> Deliverable of ECOS-F:10:2 — Platform Surface Specification
> (Authority execution directive following AUTHORITY-ECOS-F-10-1-REVIEW-01
> SD-1; specification only — no implementation, no tooling, no surface
> realisation).
> Executor: Fugue agent · Date: 2026-11-30 · Read-only: no lattice writes.
> Sequence position: 1 of 5 (PS-2 Configuration first, per directive).
> Binding estate consumed: PS-1..PS-8; PB-1..PB-12 (cornerstones PB-2..PB-5);
> C/S/X; X-1..X-9; F10-R-1..F10-R-10; M-8 (ratified); M8-1..M8-12;
> operator model (OP-DEPLOY/OP-CONFIG/OP-OPS, A-1..A-14, OC-1..OC-7,
> OB-1..OB-6); SI-1; REQ-9-05; REQ-9-08; RI-5 posture; the thirteen
> standing pauses.

## 1. Scope

This specification is the normative definition of the **PS-2
Configuration Surface**: the formal, declarative, auditable model by
which operational parameters are supplied to a deployed estate instance.

It specifies: the schema model, the validation model, the deny-by-default
behaviour, configuration provenance, and the prohibited configuration
semantics. It realises no behaviour; it binds future :10:3 implementation
and :10:4 verification.

Governing constraints: **PB-8** (configuration is not governance state),
**PB-10** (fail-closed operations), **PB-11** (evidence-class
separation), **PB-4** (administrative access never invalidates
governance), **OC-2**, **OC-7**, **OB-1**..**OB-6**, risk **F10-R-6**.

## 2. Interaction classification (C/S/X)

| Interaction | Class | Justification |
|---|---|---|
| Supply of operational parameters (store seam location, registry state reference, operational paths) to estate instances | **S** | Supplies inputs; changes no capability semantics (PB-1, PB-8). |
| Read of schema/validation state by OP-CONFIG (A-5) | **C** | Read-only against the configuration plane. |
| Configuration keys altering admissibility, replay pinning, fail-closed posture, progression rules, or pause-gated territory | **X** | Prohibited by construction (X-2; PB-8, PB-10). A Class-X configuration element is a specification violation, never a design option. |

Every configuration element introduced at :10:3 shall be classifiable
into exactly one of these classes. Unclassified elements are
specification findings, never implementations.

## 3. Configuration element inventory (closed)

The configuration schema recognises **exactly three key families**:

| Family | Example keys (illustrative, not exhaustive) | Class | Estate consumed |
|---|---|---|---|
| CF-E — Estate seam endpoints | store location; registry state path; evidence-estate read path | S | all three estates |
| CF-O — Operational parameters | log output target; operational record directory; health-check interval | S | PS-7/PS-8 plane |
| CF-V — Schema-plane parameters | schema version identifier; validation strictness (schema-internal only) | S | PS-2 itself |

**CF-F — Frozen kernel (MUST NOT appear in any schema).** The following
concerns are constitutionally non-configurable. No key in these domains
may exist at any schema version:

1. Admissibility behaviour (RI-5 posture; stimulus admission).
2. Fail-closed postures, including the nil-resolver posture (F:9 estate).
3. Replay pinning and replay digests (REQ-9-08).
4. Progression rules and progression audit behaviour (F:9 estate).
5. Grant or authority semantics of any kind (REQ-9-05; PB-9).
6. Trust evaluation mode (trust is use-time only; PB-2).
7. Pause-gated territory (OB-6; the thirteen standing pauses).
8. Register Revision identity or REGENERATION GATE behaviour (PB-12).

Rationale: these domains are governance or certified-doctrine state.
Configuring them would create a shadow authority channel (F10-R-6) and
violate PB-8 in practice.

## 4. Schema model

| ID | Requirement | Anchor |
|---|---|---|
| CFG-1 | The configuration model is **declarative**: configuration is a versioned document validated against a schema, never imperative state. | PB-8 |
| CFG-2 | The schema carries a **schema version identity**; validation refuses documents whose schema version is unknown or unsupported. | PB-10 |
| CFG-3 | Every schema key is **typed** with a declared value domain; values outside the domain are unrepresentable, not merely rejected. | PB-10 |
| CFG-4 | Keys are **required or optional**; optional keys have declared defaults that are themselves schema-resident (no implicit behaviour). | PB-8 |
| CFG-5 | The schema itself is an **Authority-reviewed artefact**: any schema change (additive or otherwise) is a specification change routed to Authority disposition — never an implementation opportunity. | F10-R-6; closed-catalogue posture |
| CFG-6 | Schema evolution is **additive-by-default**: adding a key with a default is permitted at a new schema version; removing or re-typing a key requires a new major schema version and Authority disposition. | PB-10; PB-12 lineage posture |
| CFG-7 | No schema key may reference, embed or fingerprint **secret or credential material** (X-3 boundary; PB-2). | PB-2 |
| CFG-8 | No schema key may carry **identity semantics** (portable, attested operator identity): operator configuration identifies role legitimacy inputs only (PB-3; F10-R-3). | PB-3 |

## 5. Validation model

| ID | Requirement | Anchor |
|---|---|---|
| CFG-9 | Validation (OC-2) is **fail-closed and typed**: an invalid document produces a typed refusal naming the offending key and reason class. Out-of-schema keys and out-of-domain values are **typed-refused**, not warned. | PB-10; X-2 |
| CFG-10 | Validation is **all-or-nothing**: a document that fails any rule is never partially applied. No configuration document takes effect unless it validates whole. | PB-10 |
| CFG-11 | Validation (A-5) is **read-only** and produces no estate effect. | PB-8 |
| CFG-12 | A configuration document without a valid provenance record (§6) is **refused** at application time: unprovenanced configuration cannot take effect. | OC-7; PB-8 |

## 6. Deny-by-default behaviour

**CFG-13 — Deny-by-default (binding).** Any of the following is denied
with a typed refusal:

- a key not present in the schema (unknown key);
- a value outside its declared domain;
- an unknown or unsupported schema version;
- a document lacking schema version identity;
- a document referencing an F-kernel concern (§3 frozen kernel);
- application of a validated document whose provenance record is absent,
  incomplete or unverifiable.

Denial is the default; permission exists only where the schema explicitly
declares it. This is the structural response to F10-R-6 and the dark-test
surface for **X-2**.

## 7. Configuration provenance

| ID | Requirement | Anchor |
|---|---|---|
| CFG-14 | Every applied configuration document produces a **configuration provenance record** (O-2): who (authenticated role), what (key set + value fingerprints), when, under which authority record, and which schema version. | OC-7; M8-2 |
| CFG-15 | Provenance records are **operational-plane records** (PB-8, PB-11): they never merge into lineage, progression, certification or validation estates. | PB-8, PB-11 |
| CFG-16 | Value fingerprints are computed over **non-secret projections** of values; secret material must be absent from provenance content and fingerprint inputs (PB-2; X-3). | PB-2 |
| CFG-17 | Provenance records are append-only within the operational plane; correction of a provenance record is impossible — a superseding record is appended (AppendOnlyLineage posture carried by analogy, without touching capability lineage). | PB-6 posture |
| CFG-18 | Setting configuration (A-4) requires authenticated **OP-CONFIG** legitimacy (OC-1); the resulting audit record (O-1) names the provenance record. | OC-1, OC-7 |

## 8. Prohibited semantics (Class-X binding)

1. **X-2** — configuration enabling a refused behaviour: no configuration
   document, key or value may cause any estate to perform behaviour that
   the certified estate refuses (including admissibility refusals,
   zero-grant posture and fail-closed admission).
2. **PB-8** — no configuration key creates governance state; the
   configuration plane never becomes a quasi-register.
3. **OB-6** — no configuration key observes, references or affects
   standing-pause territory.
4. **PB-9 / M8-11** — no configuration path produces `executed=true`,
   `grants=true` or any equivalent authority mutation.

## 9. Verification and evidence linkage

| Obligation | Source | Served by this specification |
|---|---|---|
| G-2 configuration validation corpus | EV-10-B | §4–§6 define accept/refuse behaviour demonstrated by G-2 (M8-2). |
| DX-2 configuration-enables-refused-behaviour dark test | EV-10-X | §8 binds the fail-closed expectation (M8-2; M8-11 via PB-9). |
| O-2 configuration provenance records | EV-10-O | §7 defines the record contract. |
| I-4 audit-provenance chain | EV-10-I | §7 + OC-7 give every A-4/A-5 action a traceable provenance chain. |
| VT-10-1 (grant propagation) / VT-10-4 (governance preservation) | validation targets | §8 provides the structural grounds; §3 frozen kernel closes the configuration flank. |

## 10. Exclusions

- No implementation, schema file or tooling is produced here (:10:3 work).
- No identity semantics (PB-3; F:12 F12-A territory — handoff note only).
- No trust semantics (PB-2).
- No capability behaviour is defined or altered (PB-1); the estates are
  consumed, never redefined.
- No namespace registration is made; `ecos/platform` remains a candidate
  deferred to :10:4/:10:5 evidence.

*End of D-1.*
