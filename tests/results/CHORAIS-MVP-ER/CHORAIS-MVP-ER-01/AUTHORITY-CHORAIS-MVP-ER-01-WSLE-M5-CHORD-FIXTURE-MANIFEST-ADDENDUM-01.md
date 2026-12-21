# AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M5-CHORD-FIXTURE-MANIFEST-ADDENDUM-01

> Recorded verbatim by Zed (FM-M7 Fugue-Fast) at HEAD 6ca145a5, 2026-12-21. Drafted-for-authority text below transcribed without amendment.

---

INSTRUMENT
AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M5-CHORD-FIXTURE-MANIFEST-ADDENDUM-01
Canonical Fixture Inventory, Descriptions, Expected Outcomes and Documentation Discoverability

Authority: figurativelycthulhu
Executor: Zed (FM-M7 Fugue-Fast)
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS-LE
Milestone: LE-M5
Parent: AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M5-LANGUAGE-FEATURE-CHORD-FIXTURE-CORPUS-ADDENDUM-01
Classification: Additive fixture-catalogue and documentation authority
Status: DRAFT FOR AUTHORITY ISSUE

1. Purpose

The Authority commissions a canonical, human-readable and machine-readable inventory of Chord fixtures maintained under:

tests/fixtures/

The manifest SHALL describe:

What each fixture demonstrates.
Which language or runtime capability it exercises.
Whether it is expected to succeed or fail.
How it is executed.
Which tests verify it.
Whether it is suitable for documentation or tutorials.

The manifest is a fixture-discovery instrument, not a replacement for executable tests.

2. Required Location

Preferred canonical manifest:

tests/fixtures/chord-fixtures-manifest.json

Companion human-readable index:

tests/fixtures/CHORD-FIXTURES.md

Zed SHALL first inspect existing manifest and catalogue conventions.

If an authoritative equivalent already exists, extend it rather than create a competing inventory.

The existing XM8 lockdown manifest SHALL remain separate and unchanged.

3. Manifest Fields

Each fixture entry SHALL contain:

Field	Description
id	Stable fixture identifier
path	Repository-relative fixture path
title	Human-readable name
description	What the fixture demonstrates
category	Golden, dark, integration, historical or diagnostic
features	Language/runtime capabilities exercised
origin	Workstream or milestone
expected_outcome	Success, typed failure or governed refusal
expected_error	Canonical error code, if applicable
execution_surface	CLI, runtime, parser-only or test-only
test_refs	Verifying test identifiers
documentation_refs	Related examples/walkthrough/tutorial requirements
status	Accepted, deferred, historical or diagnostic

Optional fields MAY include configuration requirements, provider/tool dependencies, fixture digest and provenance reference.

4. Inventory Scope

Zed SHALL:

Discover existing .chord fixtures under tests/fixtures/.
Identify the LE-M5 golden, dark and integration corpus.
Preserve existing fixture identities.
Avoid duplicate entries.
Distinguish executable from parser-only fixtures.
Identify intentionally invalid fixtures.
Identify historical fixtures that must remain unchanged.
Record unverified or ambiguous entries honestly.

No fixture SHALL be labelled production-conformant solely because it parses.

5. Acceptance Criteria
CFM-AC01..AC10
Gate	Requirement
AC01	Existing fixture conventions inspected
AC02	Canonical manifest location selected
AC03	All in-scope .chord fixtures inventoried
AC04	Each entry has a meaningful description
AC05	Expected success/failure correctly classified
AC06	Test references verified where available
AC07	LE-M5 fixture IDs and paths reconciled
AC08	Human-readable index consistent with manifest
AC09	No XM8 or historical fixture modification
AC10	Manifest validation and inventory report complete

10/10 PASS required.

6. Required Deliverables

CFM-D01: Fixture Inventory and Existing-Convention Assessment.

CFM-D02: Canonical JSON Manifest.

CFM-D03: Human-Readable Fixture Index.

CFM-D04: LE-M5 Corpus Cross-Reference.

CFM-D05: Manifest Validation Evidence.

CFM-D06: CFM-AC01..AC10 Acceptance Matrix.

7. Scope Restrictions

This addendum SHALL NOT authorise:

Existing fixture rewriting.
New runtime behaviour.
Grammar/parser changes.
Test-assertion modification.
XM8 manifest modification.
M7 re-pin.
FCQR mutation.
Standing-pause changes.
General documentation generation.
Remote push.

The manifest and companion index SHALL remain additive.

8. Recording Direction

Zed SHALL:

Record this addendum verbatim.
Inspect existing fixture catalogues.
Select the canonical manifest location.
Inventory in-scope Chord fixtures.
Create or extend the JSON manifest.
Create or update the human-readable index.
Validate paths, identifiers and test references.
Complete CFM-AC01..AC10.
Produce CFM-D01..D06.
Commit only authorised manifest, index and evidence changes locally.
Append the session log and active tranche additively.
Return GREEN / AMBER / RED.
STOP before WS-LE closure.
9. Authority Determinations

D-1: A canonical Chord fixture manifest is COMMISSIONED.

D-2: Existing authoritative fixture catalogues SHALL be reused where appropriate.

D-3: The manifest SHALL include meaningful descriptions and expected outcomes.

D-4: LE-M5 fixtures SHALL be cross-referenced.

D-5: A human-readable index SHALL accompany the machine-readable inventory.

D-6: Existing fixtures and XM8 preservation contracts remain unchanged.

D-7: No product-source or test modification is authorised.

D-8: No remote push is authorised.

Authority Sign-off

Authority: figurativelycthulhu

Disposition: AUTHORISE CANONICAL CHORD FIXTURE MANIFEST AND HUMAN-READABLE INDEX

Fixture manifest: AUTHORISED
Fixture descriptions: MANDATORY
LE-M5 cross-reference: MANDATORY
XM8: LOCKED
WS-LE closure: RESERVED
Remote push: NOT AUTHORISED

End of Addendum.

---

AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M5-CHORD-FIXTURE-MANIFEST-ADDENDUM-01

Drafting rationale

This creates one authoritative discovery point for Chord fixtures without confusing it with the XM8 preservation manifest.

It also makes the LE-M5 corpus useful beyond regression testing: developers and documentation authors can locate examples by capability, understand their expected behaviour and identify the tests that prove them.
