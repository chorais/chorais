# LRV-H1-D4 — Independent Reviewer Walkthrough

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Acts: AUTHORITY-ECOS-F-15-LRV-ADDENDUM-03 (§6 IR-1..IR-10 checklist, §2 governing principle) + AUTHORITY-ECOS-F-15-LRV-S3B-COMMISSION-01 (§8 walkthrough standard, §11 AC-H1-4) -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 LRV · **Stage:** S3b — deliverable LRV-H1-D4
- **Status:** CANDIDATE — executed 2026-12-07; commission receipt at session-log §191; execution receipt at §192
- **Standard applied (commission §8):** every IR question is answered **from the journal alone** — no runtime access, no source-code access required. The walkthrough is executed against the actual emitted journal: `[L]tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/LRV-H1/journal-exk1-harness.yaml` (base run), quoting real recorded values.

---

## IR-1 — What was asked?

J-1 records Example Identity `EX-K1-HARNESS` under corpus version `lrv-corpus-v1`; J-7 records the Reasoning Goal (aim + digest); J-8 records the Understanding Strategy (`lrv-harness-strategy` v1 + digest). The reviewer can state both the ask and the declared approach without the runtime.

## IR-2 — What evidence was supplied?

J-4 lists the input artefacts — the `FA-PERSPECTIVE` driving record and the Working Set Digest — each through the admission path of record. Every input is recorded (AC-H1-1).

## IR-3 — What Perspective was used?

J-5 records the executed Perspective ID and version, the Perspective Digest, the Working Set Digest and the Weighted Evaluation Digest — e.g. `fa-perspective-lrv-ex-k1-harness` v1 with digest `a8308d41…` in the lens run.

## IR-4 — What Lens was used?

J-6 records flow type (`Serial`), status (`Completed`), the Lens Digest, the Interpretive Eligibility Set and Interpretive Synthesis digests, and per-stage tuples `Position/Lens/Version/Participation` (lens run: stage 0, `lens-iv-elevate`, v1, Production). The base run's empty stage list is an empty chain, not an omission — the chain carriage itself is recorded.

## IR-5 — What Understanding emerged?

J-9 records the provider identity and posture, the Result Digest and Event Digest, the validation outcome, and the counts tuple (3 findings · 3 evidence · 3 assertion proposals · 0 relationship proposals · 0 confidence recommendations). Disclosed optional stages state the confidence posture explicitly (base run: **Absent**, with reason; lens run: **Present** 0.86, with reason).

## IR-6 — What Candidate emerged?

J-10 records the Proposal Digest and count; J-11 the Candidate Digest and count. In the live run: 3 proposals, 3 candidates — digests recorded, nothing narrated.

## IR-7 — What Engram emerged?

J-12 records the Engram Candidate Digest (RS-14 estate) — present even where the run produced no engram candidates, because the section itself is mandatory (RAT-H1-F1/D2 posture: absence is disclosed, sections are never dropped).

## IR-8 — What Governance received?

J-13 records the Governance Digest, the boundary statement, and the intake tuples (`IntakeID | CandidateID | Disposition`) for every candidate delivered to governance intake. Runtime-recorded citations (with criticality flags) are also carried here; critical citations to unfiled sources are raised (RAT-H1-F5) — the live run carries 0 raised citations.

## IR-9 — Can the result replay?

J-14 records, for each of the 11 replayable stages, the triple **Original Digest · Replay Digest · Replay Result**. The live run records 11/11 entries, all `Reproduced`. The reviewer can verify the replay posture from the transcript alone — no re-execution required.

## IR-10 — Can lineage be reconstructed?

Yes: every lineage edge is a digest edge. The journal digest covers all of the above except the J-3 timestamp (deterministic by design); `journal.Verify` re-derives the journal digest from a rendered document and refuses a tampered one (additional fail-closed test `TestVerifyRefusesTamperedDocument`). Any two runs of the same example at different times produce the same journal digest (AC-H1-6, evidenced live — see LRV-H1-D3 §2).

---

## Verification posture

- The walkthrough demonstrates IR-1..IR-10 answerable from the journal file alone (RAT-H1-G5 golden test asserts the checklist coverage; the walkthrough is the human-auditable version).
- The reviewer never needs the runtime, the source tree, or a re-run — the governing principle "trust is placed in evidence, not in execution" is exercised, not asserted.
- Dark postures exercised in the live evidence: behaviour plane disclosed absent with mandatory reason (base run); understanding confidence disclosed Absent with reason (base run) and Present (lens run).

*End of LRV-H1-D4.*
