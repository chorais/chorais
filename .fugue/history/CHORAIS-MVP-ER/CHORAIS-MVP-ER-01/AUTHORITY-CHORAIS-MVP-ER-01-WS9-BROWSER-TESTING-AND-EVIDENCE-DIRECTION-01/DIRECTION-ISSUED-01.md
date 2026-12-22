# Instrument B: WS-9 Browser Testing and Acceptance Direction

Instrument: AUTHORITY-CHORAIS-MVP-ER-01-WS9-BROWSER-TESTING-AND-EVIDENCE-DIRECTION-01

Authority: figurativelycthulhu
Executor: Zed (FM-M7 Fugue-Fast)
Status: ISSUED
Disposition: AUTHORISE BOUNDED BROWSER-TEST ENABLEMENT / REQUIRE EXECUTABLE END-TO-END EVIDENCE

## B1. Testing determination

The Authority determines that manual browser checklists alone are insufficient to establish final WS-9 acceptance.

WS-9 exists specifically to demonstrate the MVP through a browser-accessible experience.

Accordingly, acceptance must include an executable browser-to-backend-to-runtime test.

The preferred runner is Playwright, using the existing Presence test structure.

## B2. Bounded Playwright enablement

Zed is authorised to:

Add @playwright/test as a development dependency in presence/package.json.
Update the corresponding lockfile.
Add or correct the Presence test script.
Correct the existing Playwright webServer.command and baseURL mismatch.
Reuse the existing presence/tests/e2e/ structure.
Add focused WS-9 browser specifications.
Install the required browser runtime in the local test environment.
Record exact dependency versions and test commands.

These changes are test-infrastructure enablement only.

They do not authorise a general frontend tooling upgrade.

### Environment limitation

If package or browser installation is unavailable, Zed must:

Record the precise environmental limitation.
Preserve the proposed executable tests.
Execute all available backend and static checks.
Return AMBER with the browser evidence outstanding.

Manual testing may supplement but must not replace executable browser evidence for GREEN acceptance.

No unrelated dependency upgrades are authorised.

## B3. Browser test environment

The test environment shall use:

The existing Presence SvelteKit application.
The existing Sutarti FastAPI service.
The existing Chorais execution core.
The existing authenticated API and CSRF path.
Existing known-good and dark Chord fixtures.
The existing live execution channel.

No fake Chorais execution engine may be substituted for the flagship browser integration test.

Deterministic test doubles may be used for isolated component tests, but not as the sole evidence for the full execution path.

## B4. Required browser evidence

The executable browser suite must demonstrate:

| Test | Required result |
| --- | --- |
| BT-01 | Authenticated browser opens /demo |
| BT-02 | Fixture picker displays only server-allow-listed Chord files |
| BT-03 | Browser submits a selected Chord fixture through Sutarti |
| BT-04 | Real Chorais execution completes and renders output |
| BT-05 | Execution started/completed events are visible |
| BT-06 | Post-hoc stage timeline renders from actual trace data |
| BT-07 | Governance refusal is visibly distinct from success |
| BT-08 | Canonical typed error fields render accurately |
| BT-09 | Execution identity and evidence links are available |
| BT-10 | Existing /personas functionality remains intact |
| BT-11 | Invalid fixture selection is rejected |
| BT-12 | Authentication and CSRF protections remain effective |

### Evidence requirements

For each test, record:

Test identity.
Exact command.
Pass/fail result.
Relevant fixture.
Browser/runtime environment.
Failure evidence where applicable.

Screenshots and traces may supplement executable assertions.

## B5. Regression obligations

The implementation must also execute the relevant backend suites covering:

Sutarti execution delegation.
Sutarti dark execution.
Operator authorisation.
Live bridge.
DPI provenance.
Chord bootstrap.
Existing Presence browser tests.
Existing persona/cluster behaviour.
Frozen API contracts.

The previous design-assessment test results are baselines, not substitutes for implementation acceptance runs.

## B6. Acceptance rule

GREEN requires:

All mandatory browser tests passing.
All WS-9 backend acceptance tests passing.
No unexplained regression.
No unauthorised protected-surface change.
No fabricated execution evidence.
No bypass of Sutarti admission or governance.

If the browser runner cannot execute, return AMBER rather than substituting a manual-only acceptance.

Signed: figurativelycthulhu
