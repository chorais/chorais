p = '.fugue/programmes/INDEX.md'
s = open(p).read()
orig_len = len(s)

lines = s.split('\n')
rows = [l for l in lines if l.startswith('| **ECOS**') and not l.startswith('  ')]
assert len(rows) == 1, len(rows)
old_row = rows[0]
assert len(old_row) == 16933, len(old_row)
assert old_row.count('AUTHORITY-ECOS-F-8-7-REVIEW-01') == 0
assert old_row.count('submission-review') == 1  # pre-existing wave narrative
assert old_row.count('AUTHORITY-ECOS-F-8-7-REVIEW-01') == 0
assert old_row.count('DP-5-1..DP-5-5') == 1
assert old_row.count('CCC-8-2') == 1

def rep1(text, old, new, label):
    assert text.count(old) == 1, f"{label}: anchor count {text.count(old)}"
    return text.replace(old, new, 1)

# --- Row edit 1: acceptance narrative before Entry preconditions ---
anchor_a = ('register confirmation (RC-1 CLOSED, RC-2..RC-6 unchanged); '
            ':8:5..:8:8 + :8:V-01 remain PROPOSED — NONE OPENED. Entry preconditions 5/5 MET')
insert_a = ('register confirmation (RC-1 CLOSED, RC-2..RC-6 unchanged). '
            '**AUTHORITY-ECOS-F-8-7-REVIEW-01 issued — ECOS-F:8:7 COMPLETE · ACCEPTED** '
            '(RF-1..RF-9: scope compliance; seam consumption accepted with the '
            'FF-3-structurally-unreachable finding ratified; stateless Layer-B trust '
            'lifecycle accepted — no trust state survives evaluation; trust–provenance '
            'separation intact; integrated failure model accepted, FF-4/FF-9 unweakened; '
            'AC-8-7-1..11 and C-1..C-7 satisfied; DP-5/DP-6 dependency matrix accepted; '
            'architecture unmodified; integration-substrate scoping ratified). '
            'AD-2..AD-5 adopt the seam-consumption/trust-consumption/'
            'trust–provenance-separation/integrated-failure baselines as governing for '
            'successor work; AD-6 accepts the integration evidence as authoritative '
            'M6-4/M6-5/M6-6/M6-8 preparatory evidence; AD-7/AD-8 adopt DP-5-1..DP-5-5 and '
            'DP-6-1..DP-6-5 as the governing dependency chains for :8:5/:8:6 — no '
            'successor commission may redefine them without Authority approval; AD-9 '
            'records RC-1 closed, RC-2..RC-6 unchanged, no new routed concern. Programme '
            'position: :8:0..:8:4 and :8:7 all COMPLETE · ACCEPTED. Next eligible '
            'authority actions **AUTHORITY-ECOS-F-8-5-COMMISSION-01** and '
            '**AUTHORITY-ECOS-F-8-6-COMMISSION-01** consuming the adopted dependency '
            'mappings, expected to feed :8:8 Certification Evidence Assembly and '
            ':8:V-01 Independent Validation; :8:5..:8:8 + :8:V-01 remain PROPOSED — '
            'NONE OPENED. Entry preconditions 5/5 MET')

# --- Row edit 2: records cell ---
anchor_b = 'seven deliverables + execution record); results namespace'
insert_b = ('seven deliverables + execution record · '
            '`AUTHORITY-ECOS-F-8-7-REVIEW-01.md` :8:7 submission-review acceptance '
            'determination act); results namespace')

# --- Row edit 3: session-log sections ---
anchor_c = '§1–§20'
new_c = '§1–§21'

# --- Row edit 4: tranche-map descriptor ---
anchor_d = 'consumption-wave, wave-acceptance and integration-bridge updates)'
new_d = ('consumption-wave, wave-acceptance, integration-bridge and '
         'submission-review-acceptance updates)')

new_row = old_row
new_row = rep1(new_row, anchor_a, insert_a, 'row-a')
new_row = rep1(new_row, anchor_b, insert_b, 'row-b')
new_row = rep1(new_row, anchor_c, new_c, 'row-c')
new_row = rep1(new_row, anchor_d, new_d, 'row-d')
assert len(new_row) > len(old_row)
assert new_row.count('NONE OPENED.') == old_row.count('NONE OPENED.')

assert s.count(old_row) == 1, s.count(old_row)
s = s.replace(old_row, new_row, 1)

# --- L201 verification bullet clause ---
tail_anchor = '; refresh-61 row preserved verbatim in the refresh-62 log entry)'
tail_new = ('; refresh-61 row preserved verbatim in the refresh-62 log entry); '
            'ECOS row updated 2026-11-27 (refresh 63 — AUTHORITY-ECOS-F-8-7-REVIEW-01 '
            'issued, ECOS-F:8:7 COMPLETE · ACCEPTED, AD-2..AD-8 baselines and DP-5/DP-6 '
            'dependency chains adopted as governing for successor work, AD-9 RC-1 '
            'closed/RC-2..RC-6 unchanged; next eligible acts '
            'AUTHORITY-ECOS-F-8-5/8-6-COMMISSION-01; programme remains OPEN · '
            'ACTIVE-TRANCHE — no state transition; refresh-62 row preserved verbatim '
            'in the refresh-63 log entry)')
s = rep1(s, tail_anchor, tail_new, 'bullet')

# --- Log entry (newest-first, before refresh-62 entry) ---
log_anchor = '- **2026-11-27 (refresh 62 — AUTHORITY-ECOS-F-8-7-COMMISSION-01; ECOS-F:8:7'
entry = (
    '- **2026-11-27 (refresh 63 — AUTHORITY-ECOS-F-8-7-REVIEW-01; ECOS-F:8:7\n'
    '  COMPLETE · ACCEPTED; programme remains OPEN · ACTIVE-TRANCHE — no state\n'
    '  transition).**\n'
    '  **AUTHORITY-ECOS-F-8-7-REVIEW-01** was received verbatim (EFFECTUAL UPON\n'
    '  ISSUE — no date placeholder, none added) and filed unmodified at\n'
    '  `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/`\n'
    '  `Tranche-8-Understanding-Services/AUTHORITY-ECOS-F-8-7-REVIEW-01.md`\n'
    '  (submission review and acceptance determination for the :8:7 integration\n'
    '  bridge). Findings RF-1..RF-9: scope compliance (integration commission;\n'
    '  no replay, Engram, runtime, discovery-runtime, trust-persistence/\n'
    '  propagation, doctrine or ADR activity); Registry Seam consumption\n'
    '  accepted with the **FF-3-structurally-unreachable finding ratified**\n'
    '  (revision divergence is a construction concern, not a runtime resolution\n'
    '  outcome); the stateless Layer-B trust lifecycle accepted — no trust\n'
    '  state survives evaluation; trust–provenance separation intact; integrated\n'
    '  failure model accepted with FF-4/FF-9 unweakened and no new failure\n'
    '  class; **AC-8-7-1..11 and C-1..C-7 satisfied**; DP-5/DP-6 dependency\n'
    '  matrix accepted; ADR-0152/0157 and the Registry Architecture unmodified;\n'
    '  integration-substrate scoping ratified (behavioural replay/boundary\n'
    '  demonstration deferred to the closure-critical sequence). Determinations\n'
    '  AD-1..AD-9: **AD-1 ECOS-F:8:7 COMPLETE · ACCEPTED**; AD-2..AD-5 adopt the\n'
    '  seam-consumption, trust-consumption, trust–provenance-separation and\n'
    '  integrated-failure baselines as governing for successor ECOS-F:8 work;\n'
    '  AD-6 accepts the Integration Evidence Package as authoritative\n'
    '  preparatory evidence for M6-4/M6-5/M6-6/M6-8; AD-7/AD-8 adopt\n'
    '  **DP-5-1..DP-5-5** and **DP-6-1..DP-6-5** as the governing dependency\n'
    '  chains for :8:5/:8:6 — no successor commission may redefine them without\n'
    '  Authority approval; AD-9 records RC-1 closed and RC-2..RC-6 unchanged,\n'
    '  no new routed concern. Programme position: :8:0..:8:4 and :8:7 all\n'
    '  COMPLETE · ACCEPTED; thirteen pauses UNLIFTED. Successor direction: the\n'
    '  architectural and integration prerequisites of the closure-critical\n'
    '  sequence are met — next eligible authority actions\n'
    '  **AUTHORITY-ECOS-F-8-5-COMMISSION-01** and\n'
    '  **AUTHORITY-ECOS-F-8-6-COMMISSION-01** consuming the adopted dependency\n'
    '  mappings, expected to feed :8:8 (Certification Evidence Assembly) and\n'
    '  :8:V-01 (Independent Validation); no work package opened;\n'
    '  :8:5..:8:8 + :8:V-01 remain PROPOSED — NONE OPENED. Programme count\n'
    '  unchanged (10). This row written by the state-changing act per R-2; the\n'
    '  refresh-62 row is preserved verbatim below — no content lost.\n'
    '\n'
    '  > Preserved verbatim — ECOS refresh-62 active-tranche row (updated at\n'
    '  > refresh 63):\n'
    '\n'
    '  ```text\n'
    '  ' + old_row + '\n'
    '\n'
    '  ```\n'
    '\n'
)
assert s.count(log_anchor) == 1, s.count(log_anchor)
s = s.replace(log_anchor, entry + log_anchor, 1)

open(p, 'w').write(s)

# --- Post-write verification ---
s2 = open(p).read()
exp = orig_len - len(old_row) + len(new_row) + len(entry) + len(tail_new) - len(tail_anchor)
assert len(s2) == exp, f"len {len(s2)} vs expected {exp}"
rows2 = [l for l in s2.split('\n') if l.startswith('| **ECOS**') and not l.startswith('  ')]
assert len(rows2) == 1 and rows2[0] == new_row
print('new row len:', len(new_row))
print('refresh 63 count:', s2.count('refresh 63'))
assert s2.count('refresh 63') == 3, s2.count('refresh 63')
assert '<REFRESH' not in s2
t = s2.find('## Refresh log')
ft = s2.find('```text', t)
rs = s2.find('\n', ft) + 1
re_ = s2.find('\n\n  ```', rs)
fence_line = s2[rs:re_]
assert fence_line == '  ' + old_row, 'preserved fence mismatch'
assert len(fence_line) == 16935, len(fence_line)
assert 'CCC-8-2' in fence_line
assert 'DP-5-1..DP-5-5' in fence_line
assert fence_line.count('submission-review') == 1
assert 'AUTHORITY-ECOS-F-8-7-REVIEW-01' not in fence_line
assert 'integration-bridge and submission-review-acceptance' not in fence_line
assert s2[re_:re_ + 60] == '\n\n  ```\n\n- **2026-11-27 (refresh 62', repr(s2[re_:re_ + 60])
assert '§1–§21' in new_row and '§1–§20' not in new_row
print('post-write checks: ALL PASS')
