# M.5.4.A — Prompt Materialisation Matrix

Generated: 2026-10-02T09:18:35+00:00

Fixed audit corpus: 16 non-cluster standard-library personas (core / adversarial / specialists) x 10 fixed questions (Q1..Q10: accepted baseline corpus Q1-Q5 + ratified extension corpus Q6-Q10). Every cell: final provider-ready prompt captured through the delegated path with the in-process capture backend (no provider execution).

## Audit matrix

| Persona | Q1 | Q2 | Q3 | Q4 | Q5 | Q6 | Q7 | Q8 | Q9 | Q10 |
|---|---|---|---|---|---|---|---|---|---|---|
| `adversarial_critic` | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK |
| `analyst` | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK |
| `chaos_monkey` | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK |
| `creative` | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK |
| `critic` | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK |
| `devils_advocate` | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK |
| `engineer` | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK |
| `ethicist` | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK |
| `historian` | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK |
| `librarian` | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK |
| `linguist` | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK |
| `optimiser` | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK |
| `red_team_operator` | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK |
| `researcher` | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK |
| `safety_officer` | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK |
| `strategist` | OK | OK | OK | OK | OK | OK | OK | OK | OK | OK |

Legend: OK = prompt generated + deterministic + review-ready.

## Per-pair detail

| Persona | Q | chars | sha256 (first 12) | deterministic | identity echo stable | review ready |
|---|---|---|---|---|---|---|
| `adversarial_critic` | Q1 | 6474 | `7ac6989c5d15` | True | True | True |
| `analyst` | Q1 | 7261 | `c2a9d629a716` | True | True | True |
| `chaos_monkey` | Q1 | 6352 | `eb52bddc982d` | True | True | True |
| `creative` | Q1 | 7416 | `771518d35b29` | True | True | True |
| `critic` | Q1 | 7687 | `a3964a731791` | True | True | True |
| `devils_advocate` | Q1 | 6320 | `bc27283de1ad` | True | True | True |
| `engineer` | Q1 | 7637 | `25ac176daf99` | True | True | True |
| `ethicist` | Q1 | 7513 | `080aa903f4f5` | True | True | True |
| `historian` | Q1 | 7699 | `505ee53c9d2d` | True | True | True |
| `librarian` | Q1 | 7765 | `51f477e2ee65` | True | True | True |
| `linguist` | Q1 | 7624 | `adc880cbe5b8` | True | True | True |
| `optimiser` | Q1 | 7654 | `d56957165b00` | True | True | True |
| `red_team_operator` | Q1 | 6409 | `a5f06bdafc2f` | True | True | True |
| `researcher` | Q1 | 7769 | `359527a233c9` | True | True | True |
| `safety_officer` | Q1 | 7913 | `edab2381c3d5` | True | True | True |
| `strategist` | Q1 | 7652 | `48cd3b813841` | True | True | True |
| `adversarial_critic` | Q2 | 6610 | `54c31eaea2d6` | True | True | True |
| `analyst` | Q2 | 7397 | `7b007e937dba` | True | True | True |
| `chaos_monkey` | Q2 | 6488 | `1be4e97fb135` | True | True | True |
| `creative` | Q2 | 7552 | `fda82f96cc44` | True | True | True |
| `critic` | Q2 | 7823 | `3e388b20cf2f` | True | True | True |
| `devils_advocate` | Q2 | 6456 | `6d6789ba12fa` | True | True | True |
| `engineer` | Q2 | 7773 | `ddb4c058fd33` | True | True | True |
| `ethicist` | Q2 | 7649 | `c5fbbc27170e` | True | True | True |
| `historian` | Q2 | 7835 | `718b99ed46eb` | True | True | True |
| `librarian` | Q2 | 7901 | `b667ee04f8a5` | True | True | True |
| `linguist` | Q2 | 7760 | `a838e900cacc` | True | True | True |
| `optimiser` | Q2 | 7790 | `1f4b048ef5f2` | True | True | True |
| `red_team_operator` | Q2 | 6545 | `e257a1583816` | True | True | True |
| `researcher` | Q2 | 7905 | `6d4de97fc975` | True | True | True |
| `safety_officer` | Q2 | 8049 | `198654425979` | True | True | True |
| `strategist` | Q2 | 7788 | `28c24b14670e` | True | True | True |
| `adversarial_critic` | Q3 | 6726 | `a158b5f3f67c` | True | True | True |
| `analyst` | Q3 | 7513 | `dd94acef0f77` | True | True | True |
| `chaos_monkey` | Q3 | 6604 | `879e90d9caae` | True | True | True |
| `creative` | Q3 | 7668 | `0fda5106de76` | True | True | True |
| `critic` | Q3 | 7939 | `8ff0d1370879` | True | True | True |
| `devils_advocate` | Q3 | 6572 | `e7f4c574b5b1` | True | True | True |
| `engineer` | Q3 | 7889 | `f8430faf5558` | True | True | True |
| `ethicist` | Q3 | 7765 | `c34073ff4408` | True | True | True |
| `historian` | Q3 | 7951 | `be08ccbe2d50` | True | True | True |
| `librarian` | Q3 | 8017 | `9431f871b46e` | True | True | True |
| `linguist` | Q3 | 7876 | `9811f7e69185` | True | True | True |
| `optimiser` | Q3 | 7906 | `8c5a4442dbde` | True | True | True |
| `red_team_operator` | Q3 | 6661 | `4131cc4c4132` | True | True | True |
| `researcher` | Q3 | 8021 | `b6de11b91a0b` | True | True | True |
| `safety_officer` | Q3 | 8165 | `3e45e1e96ae0` | True | True | True |
| `strategist` | Q3 | 7904 | `6404c0087af8` | True | True | True |
| `adversarial_critic` | Q4 | 6590 | `d1fb22fa6780` | True | True | True |
| `analyst` | Q4 | 7377 | `7d33d19d934f` | True | True | True |
| `chaos_monkey` | Q4 | 6468 | `f6fe8bb656ab` | True | True | True |
| `creative` | Q4 | 7532 | `62b0c567c568` | True | True | True |
| `critic` | Q4 | 7803 | `3ab14b91740f` | True | True | True |
| `devils_advocate` | Q4 | 6436 | `34f6dbecb53b` | True | True | True |
| `engineer` | Q4 | 7753 | `a3d9683c02f6` | True | True | True |
| `ethicist` | Q4 | 7629 | `741fab092920` | True | True | True |
| `historian` | Q4 | 7815 | `438e3f085813` | True | True | True |
| `librarian` | Q4 | 7881 | `f59df9f3bb72` | True | True | True |
| `linguist` | Q4 | 7740 | `ef3187bd5655` | True | True | True |
| `optimiser` | Q4 | 7770 | `0522b718ba34` | True | True | True |
| `red_team_operator` | Q4 | 6525 | `1736974b6111` | True | True | True |
| `researcher` | Q4 | 7885 | `b10bd22eafcd` | True | True | True |
| `safety_officer` | Q4 | 8029 | `d519003172ed` | True | True | True |
| `strategist` | Q4 | 7768 | `dd01ed2181d0` | True | True | True |
| `adversarial_critic` | Q5 | 6578 | `74bb8524b4c1` | True | True | True |
| `analyst` | Q5 | 7365 | `79358e143359` | True | True | True |
| `chaos_monkey` | Q5 | 6456 | `069c833b3a67` | True | True | True |
| `creative` | Q5 | 7520 | `86fbb3f5ca50` | True | True | True |
| `critic` | Q5 | 7791 | `a0e01bc568b5` | True | True | True |
| `devils_advocate` | Q5 | 6424 | `67247b32c4b8` | True | True | True |
| `engineer` | Q5 | 7741 | `3edeba4b5ae5` | True | True | True |
| `ethicist` | Q5 | 7617 | `3ea18b9b667d` | True | True | True |
| `historian` | Q5 | 7803 | `3e300690d76a` | True | True | True |
| `librarian` | Q5 | 7869 | `becfb8e62e1c` | True | True | True |
| `linguist` | Q5 | 7728 | `044712df4cbc` | True | True | True |
| `optimiser` | Q5 | 7758 | `5fe2643fc1fc` | True | True | True |
| `red_team_operator` | Q5 | 6513 | `2be7bdf3ec25` | True | True | True |
| `researcher` | Q5 | 7873 | `279fa931579d` | True | True | True |
| `safety_officer` | Q5 | 8017 | `adc40b451124` | True | True | True |
| `strategist` | Q5 | 7756 | `39065f0d75bb` | True | True | True |
| `adversarial_critic` | Q6 | 7282 | `b9805f76beac` | True | True | True |
| `analyst` | Q6 | 8069 | `ee88b2597124` | True | True | True |
| `chaos_monkey` | Q6 | 7160 | `2e259a5ec33f` | True | True | True |
| `creative` | Q6 | 8224 | `ea285f46fd05` | True | True | True |
| `critic` | Q6 | 8495 | `947816d40ac7` | True | True | True |
| `devils_advocate` | Q6 | 7128 | `7ef389846a13` | True | True | True |
| `engineer` | Q6 | 8445 | `723e2e694331` | True | True | True |
| `ethicist` | Q6 | 8321 | `82c3218a34aa` | True | True | True |
| `historian` | Q6 | 8507 | `9382b8478ebc` | True | True | True |
| `librarian` | Q6 | 8573 | `bf933a5d1f56` | True | True | True |
| `linguist` | Q6 | 8432 | `7c610c530227` | True | True | True |
| `optimiser` | Q6 | 8462 | `0494fb1359bc` | True | True | True |
| `red_team_operator` | Q6 | 7217 | `42df133b0c31` | True | True | True |
| `researcher` | Q6 | 8577 | `af26a8f655af` | True | True | True |
| `safety_officer` | Q6 | 8721 | `c122c5c21dae` | True | True | True |
| `strategist` | Q6 | 8460 | `5f2a4eec1406` | True | True | True |
| `adversarial_critic` | Q7 | 6782 | `b7a917c6098c` | True | True | True |
| `analyst` | Q7 | 7569 | `3f133cb9249f` | True | True | True |
| `chaos_monkey` | Q7 | 6660 | `35d6119e277e` | True | True | True |
| `creative` | Q7 | 7724 | `6f5189dd12bb` | True | True | True |
| `critic` | Q7 | 7995 | `64248b0e2480` | True | True | True |
| `devils_advocate` | Q7 | 6628 | `54815929805f` | True | True | True |
| `engineer` | Q7 | 7945 | `52d29e893d07` | True | True | True |
| `ethicist` | Q7 | 7821 | `6d43b1d2a43d` | True | True | True |
| `historian` | Q7 | 8007 | `f6995fae3bfc` | True | True | True |
| `librarian` | Q7 | 8073 | `2c14431ab778` | True | True | True |
| `linguist` | Q7 | 7932 | `1f86de66191f` | True | True | True |
| `optimiser` | Q7 | 7962 | `9385503363ff` | True | True | True |
| `red_team_operator` | Q7 | 6717 | `caf358b74b0c` | True | True | True |
| `researcher` | Q7 | 8077 | `3db55f01d5c7` | True | True | True |
| `safety_officer` | Q7 | 8221 | `a66ec28be7ec` | True | True | True |
| `strategist` | Q7 | 7960 | `fe14ff189ec2` | True | True | True |
| `adversarial_critic` | Q8 | 6966 | `b269a0f8364c` | True | True | True |
| `analyst` | Q8 | 7753 | `fe60c3144412` | True | True | True |
| `chaos_monkey` | Q8 | 6844 | `b83e893fbe20` | True | True | True |
| `creative` | Q8 | 7908 | `6a56b0208e9a` | True | True | True |
| `critic` | Q8 | 8179 | `f65694580c35` | True | True | True |
| `devils_advocate` | Q8 | 6812 | `71b652122295` | True | True | True |
| `engineer` | Q8 | 8129 | `6955d73d59fb` | True | True | True |
| `ethicist` | Q8 | 8005 | `b0f53e649fb8` | True | True | True |
| `historian` | Q8 | 8191 | `464d7a42556d` | True | True | True |
| `librarian` | Q8 | 8257 | `28a88b0f5652` | True | True | True |
| `linguist` | Q8 | 8116 | `2932459a338f` | True | True | True |
| `optimiser` | Q8 | 8146 | `0c0adc12b3d9` | True | True | True |
| `red_team_operator` | Q8 | 6901 | `e83194228978` | True | True | True |
| `researcher` | Q8 | 8261 | `3e763a70a579` | True | True | True |
| `safety_officer` | Q8 | 8405 | `5b1e2a06c723` | True | True | True |
| `strategist` | Q8 | 8144 | `9bd451e0630b` | True | True | True |
| `adversarial_critic` | Q9 | 7054 | `b307fe834ffb` | True | True | True |
| `analyst` | Q9 | 7841 | `25fb74ed8af2` | True | True | True |
| `chaos_monkey` | Q9 | 6932 | `338913701e61` | True | True | True |
| `creative` | Q9 | 7996 | `059693cd4828` | True | True | True |
| `critic` | Q9 | 8267 | `8e4f7480ff50` | True | True | True |
| `devils_advocate` | Q9 | 6900 | `8261bb28d66c` | True | True | True |
| `engineer` | Q9 | 8217 | `fd8777ddd771` | True | True | True |
| `ethicist` | Q9 | 8093 | `7f2d8517d863` | True | True | True |
| `historian` | Q9 | 8279 | `591924bc6d5d` | True | True | True |
| `librarian` | Q9 | 8345 | `edd0634776c1` | True | True | True |
| `linguist` | Q9 | 8204 | `b594235c8443` | True | True | True |
| `optimiser` | Q9 | 8234 | `6ef282a090a2` | True | True | True |
| `red_team_operator` | Q9 | 6989 | `53d4ab24202e` | True | True | True |
| `researcher` | Q9 | 8349 | `ae4068530991` | True | True | True |
| `safety_officer` | Q9 | 8493 | `b4860e20c783` | True | True | True |
| `strategist` | Q9 | 8232 | `9dbafee11c74` | True | True | True |
| `adversarial_critic` | Q10 | 6806 | `88136a74e18b` | True | True | True |
| `analyst` | Q10 | 7593 | `e58e1ef80410` | True | True | True |
| `chaos_monkey` | Q10 | 6684 | `b1df093a9330` | True | True | True |
| `creative` | Q10 | 7748 | `dc2d2ecc69ef` | True | True | True |
| `critic` | Q10 | 8019 | `9af081eadfa7` | True | True | True |
| `devils_advocate` | Q10 | 6652 | `69bf32356047` | True | True | True |
| `engineer` | Q10 | 7969 | `4f0cd9bc952f` | True | True | True |
| `ethicist` | Q10 | 7845 | `d1b3662133c7` | True | True | True |
| `historian` | Q10 | 8031 | `1bfbd4b2bd05` | True | True | True |
| `librarian` | Q10 | 8097 | `dd4f66f39557` | True | True | True |
| `linguist` | Q10 | 7956 | `16780cac3e00` | True | True | True |
| `optimiser` | Q10 | 7986 | `374985d78b34` | True | True | True |
| `red_team_operator` | Q10 | 6741 | `5660a1bdf60b` | True | True | True |
| `researcher` | Q10 | 8101 | `546d5ba926e9` | True | True | True |
| `safety_officer` | Q10 | 8245 | `439785909f1e` | True | True | True |
| `strategist` | Q10 | 7984 | `121131d74947` | True | True | True |

## Carriage evidence (all 160 pairs)

- delegation_counter values observed: [1] (1 = single delegated crossing per capture)
- governance schema versions observed: ['chorais-governance:1.0.0']
- actor_type values observed: ['persona']
- provider/model routing observed: [('openai', 'gpt-4')] (harness-authored, DP-7)
- USER section equals canonical question verbatim (all pairs): True

## AC evidence mapping

| AC | Evidence |
|---|---|
| AC-A1 | every non-cluster stdlib persona materialises: 16/16 across all 5 baseline questions |
| AC-A2 | every pair has a captured prompt artefact under materialisations/prompts.<q>/<persona>/prompt.txt |
| AC-A3 | capture failures: 0 |
| AC-A4 | determinism-evidence.json: 80/80 baseline byte-identical under the canonical context |
| AC-A5 | USER section == canonical question; user_intent present in context section (all pairs) |
| AC-A6 | this matrix covers all 16 personas x 10 questions (Q1..Q10: baseline Q1-Q5 subset + extension Q6-Q10) |
| AC-A7 | differentiation-analysis.md exists alongside this matrix |
| AC-A8 | common/unique/weak/strong differentiation recorded in differentiation-analysis.md |
| AC-A9 | no production mutation; delegated chain is the ratified M.5.3 path; EBA-P boundaries unchanged |
| AC-A10 | capture backend only; provider env never read; no network; no model outputs |
| AC-Q6-1 (extension) | all 16 personas generate prompts for Q6-Q10: 80/80 |
| AC-Q6-2 (extension) | extension capture failures: 0 |
| AC-Q6-3 (extension) | determinism-evidence-q6-q10.json: 80/80 byte-identical |
| AC-Q6-4 (extension) | this matrix + matrix.json cover Questions 6-10 |
| AC-Q6-5 (extension) | differentiation-analysis-q6-q10.md/.json exist |
| AC-Q6-6 (extension) | comparison-q1-q10.md cross-corpus comparison exists |
| AC-Q6-7 (extension) | no ownership drift / EBA-P violations / runtime mutations (harness-side capture only) |
| AC-Q6-8 (extension) | no provider execution occurred (capture backend only, hermetic) |

