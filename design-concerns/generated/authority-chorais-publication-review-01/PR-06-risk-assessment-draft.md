# PR-06 Risk Assessment

**AUTHORITY-CHORAIS-PUBLICATION-REVIEW-01 | DRAFT - PENDING REVIEW**  
**Review only. No authority decision.**

## Method

Prospective publication risks, not new platform defects or findings of
exploitable vulnerabilities. Likelihood is qualitative: Demonstrated means
the source condition exists, not that reader harm was observed; Plausible
means a supported failure mode without reader-frequency evidence; Unknown
means the candidate/evidence is absent. Severity uses this commission's
Critical/Major/Moderate/Minor/Observation model, not IA-07's editorial scale.

Residual risk is an estimate **after** the proposed mitigation; no mitigation
is represented as completed by this review. All rows inherit current input
scope and findings from [PR-02](PR-02-publication-blocker-assessment-draft.md).
Evidence keys resolve to [FR-02][R2], [IA-07][I7], [IA-08][I8],
[KG-09][K9] and [LX-02][X2].

| Risk ID / Category | Risk | Severity | Likelihood | Impact | Evidence References / Related Findings | Mitigation | Residual Risk |
|---|---|---|---|---|---|---|---|
| PRR-01 / Publication | Release declared ready using passed Markdown checks or KG averages | Major | Plausible | Public assurance exceeds demonstrated output | IA-07 IAR-06/19; KG-09 KGF-10; RSV-10 | Keep report-integrity status separate; require actual candidate acceptance evidence | Moderate: review remains bounded and non-independent |
| PRR-02 / Publication | Repository evidence targets copied or exposed without an authorised treatment | Major | Unknown | Unauthorised disclosure or apparent provenance without usable evidence | RSV-02; IA-08 disclosure model; PRB-04 | Establish approved destination/notice mapping; hold affected claims if even metadata lacks permission | Moderate: explicit unavailable-evidence limits may remain |
| PRR-03 / Navigation | Older Narrative/LX deep links isolate readers from review and current status | Major | Demonstrated source condition | Reader cannot complete required review chain | KGF-01/02; PRB-02/03 | Current bridge, shared status/review panel and tested return paths at all entries | Minor after route checks; comprehension remains unmeasured |
| PRR-04 / Navigation | Logical IA routes copied as root URLs or search-only navigation | Major | Unknown | Project-prefix or offline users cannot reach major content | IAR-16/17/20; KGF-10; RSV-09 | Validate actual root/project-prefix/file navigation and plain HTML lookup; distinguish unavailable search from no results | Minor after tests on recorded targets |
| PRR-05 / Interpretation | Conceptual orientation marketed as install/contract/recovery guidance | Moderate | Plausible | Readers infer unsupported operational capability | KGF-06/07/08/13; RSV-04/06 | Persistent scope limits and authorised deeper links only; no invented procedures | Moderate: operational depth remains intentionally absent |
| PRR-06 / Interpretation | Process/stage Resolution or context-free Memory receives speculative expansion | Moderate | Demonstrated explanation limit | Wrong pipeline or policy inferred | KGF-03/04; FND-03; TG-06 | Preserve scope/uncertainty; seek source-grounded examples/clarification as recommended work | Minor if ambiguity is explicitly bounded, not silently solved |
| PRR-07 / Authority | Review title, recommendation, upstream Ratified label or AM closure appears to approve derived drafts | Major | Plausible | Draft explanation mistaken for authority act or operational permission | AC-09/10/52; RSV-10; PRB-06 | Separate content/source/publication statuses on pages/results/print and retain review limitations | Moderate: cannot guarantee all reader interpretation |
| PRR-08 / Anti-Collapse | Search aliases merge RegistryHub/Registry, Boundary/Memory Boundary or replay/restart | Major | Unknown | Materially different responsibilities become synonyms | IAR-09/10/14/15; AC-18/26/27/38 | Same-concept normalisation only; comparison/scope choices; actual query/snippet tests | Minor after acceptance; new queries need regression checks |
| PRR-09 / Anti-Collapse | Extracted diagrams imply a governance hierarchy or topology-based federation | Major | Plausible | Unqualified rendering reverses source distinctions | FND-02; KGF-05; AC-06-08/41/42/61 | Keep captions, scoped catalogue access and independent-authority-crossing explanation | Minor with qualified alternatives; no enforcement claim added |
| PRR-10 / Governance | Historical Open AM-01 deleted or displayed as current; old manifest silently refreshed | Moderate | Demonstrated historical-status split | Review history and current disposition become misleading | KGF-02; IAR-13/19; PRB-03 | Dated subsequent-disposition overlay, preserved snapshots and fresh candidate hashes | Minor after chronology/route checks |
| PRR-11 / Evidence | Reported source provenance or same-assistant review presented as independent validation | Moderate | Demonstrated assurance limit | Readers overestimate evidence strength | RSV-01; TG-18; KG-10 method | State carried provenance and authorship limits; obtain claim-specific evidence for stronger claims | Moderate: no fresh primary-source assurance created |
| PRR-12 / Evidence | Audience, ROI, history or recurrence statements promoted from recommendations/Unknown to observations | Moderate | Plausible | Unsupported empirical certainty | RSV-03/07/08; KGF-09/11; LX-04 U/star cells | Retain intended/illustrative/interview labels, 218 U and 63 starred mappings; no quantitative success claim | Minor if labels survive every projection |

## Treatment

Major risks related to open PR blockers require evidence before a release
recommendation. Moderate and Minor risks can remain visible reservations when
the narrow conceptual scope is preserved. No Critical publication defect is
established by current source evidence; absence of a Critical finding is not
a general safety certification.

Recommended mitigations are tied to
[PR-08 conditions](PR-08-publication-conditions-draft.md). The risk register
does not convert every incomplete technical or empirical question into a
mandatory content programme.

[R2]: ../../../docs/foundations/reviews/AUTHORITY-CHORAIS-FOUNDATIONS-REVIEW-01/FR-02-reservations-register.md
[I7]: ../chorais-website-information-architecture-01/IA-07-website-risk-register-draft.md
[I8]: ../chorais-website-information-architecture-01/IA-08-traceability-architecture-draft.md
[K9]: ../chorais-knowledge-graph-validation-01/KG-09-findings-register-draft.md
[X2]: ../../../website/chorais/generated/foundations-lexicon/LX-02-anti-collapse-index-draft.md
