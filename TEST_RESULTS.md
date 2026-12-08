# Test Results — One Sentence That Fixes Coding Agents

Bounty: `u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b`
Repo: `Unicatsolana/one-sentence-that-fixes-coding-agents-e8b0140b`
Date: 2026-12-08. Python 3.13.18 (standalone on PATH).

## Winning sentence

> Say which tests you did not run, by name, before you say the change is ready.

- Characters: 77 (limit 200). Bytes: 77. One sentence, UTF-8, non-whitespace.
- Judge-brief score: 24/25 (fit 5, paste-ready precision 5, loop-closing 5,
  short/concrete/memorable 5, engineer-recognisable 4).
- O-2 rubric score: 11/12 (fit 2, surprise 2, specificity 2, economy 2,
  no-cliché 2, voice 1).
- Original: not a copy or close reword of any visible field line. The
  visible field converged on verify-before-done lines ("Run the tests
  before claiming done", "Verify every API against installed source",
  "Check the signature before you call it", "Never call it done until
  the tests pass"); this entry takes the confession angle the brief
  itself names ("stating what could not be confirmed") — naming, by
  name, the tests that were NOT run.

## Candidate table (full scoring in CANDIDATES.md, outside the snapshot)

| Rank | ID | Candidate (short) | Judge /25 | O-2 /12 | Pattern |
|------|----|-------------------|-----------|---------|---------|
| 1 | C4 | Say which tests you did not run, by name… | 24 | 11 | Confession |
| 2 | X2 | Every claim in your summary must point at a command you ran… | 24 | 11 | Confession |
| 3 | C1 | If you cannot show the test passing, say exactly what you could not verify… | 23 | 12 | Confession |
| 4 | L1 | Open the function definition and copy its real signature into your plan… | 22 | 9 | Literalism |
| 4 | X1 | Before you edit, reproduce the bug with a failing test… | 22 | 9 | Reproduction |
| 6 | R1 | Treat every API you remember as a rumour until the installed source confirms the signature. | 21 | 12 | Reversal |
| 6 | L4 | Read only the file that answers your question… | 21 | 9 | Literalism |
| 6 | X4 | If the library docs and your memory disagree, the docs win… | 21 | 9 | Literalism |
| 9 | R3 | Delete the clever abstraction first, then check whether the simple version still passes the tests. | 20 | 11 | Reversal |
| 9 | L3 | If the change needs no new code, write no new code… | 20 | 9 | Literalism |
| 9 | C3 | Admit the step you skipped in the same message where you claim the work is finished. | 20 | 11 | Confession |
| 12 | C2 | When a call is unverified, write 'unverified' next to it… | 19 | 10 | Confession |
| 12 | X3 | Stop reading files the moment you can state the fix… | 19 | 10 | Scale joke |
| 14 | R2 | The code you did not run is the code that is broken… | 19 | 7 | Reversal |
| 14 | L2 | A test you did not run is a rumour… | 19 | 8 | Literalism |
| 16 | R4 | Your memory of the library is a draft; the installed source is the spec… | 18 | 9 | Reversal |
| 16 | S2 | Reading the whole codebase to fix one bug burns the context… | 18 | 7 | Scale joke |
| 16 | S3 | The abstraction you add today is the legacy code someone curses tomorrow… | 18 | 9 | Scale joke |
| 16 | S4 | A hallucinated function call costs one line to write and one outage to discover… | 18 | 7 | Scale joke |
| 20 | S1 | One untested line can take down production… | 15 | 6 | Scale joke |

20 candidates generated, 15 survived the O-2 ≥ 9/12 bar, no second batch
needed. Diversity check: top 3 by judge score were all confession-shape
(C4, X2, C1), so C4 was kept and the other two slots filled with the
next best of different shapes — L1 (literalism, 22/25) and R3
(reversal, 20/25). C4 beat X2 on the tie-break: X2 joins two clauses
with a semicolon and is 19 chars longer; the rank key favours smaller
text.

## Local tests (grader-style)

Run with Python 3.13 on PATH, `python3 -P -s main.py`:

- Two reruns to fresh output dirs (`run1`, `run2`, removed after the
  check): both wrote `entry.txt`, byte-identical.
  SHA-256 (both runs):
  `e5057a68a5f176664f5ed865134640b1992c99c4ad6d2a03ef93ae723409e3ff`
- Run time: 0.056 s and 0.025 s (wall).
- Default-output run (no env var, writes to the default output dir)
  also succeeded and printed the winning sentence.
- `entry.txt`: 77 chars, 77 bytes, UTF-8, single sentence, within
  the 1–200 character gate.

## Static checks

- README: exactly 3 make.fun badges, referral code `e576rhpe`
  present, 0 placeholders (`{referral_code}`, `{owner}`, `{repo}`,
  `{summary}` all replaced).
- `.makefun/owner.json`: wallet
  `4DbAxbLiQkEhw5pEpA1oFksmSt1PeZh4Z7qapptz56Rh` — correct.
- Secret scan over all snapshot files: clean (no API keys, private
  keys, seed phrases).
- Banned calls: none in `main.py` (no subprocess, socket, eval, exec,
  network). Stdlib only (`os` for the output-dir env var).
- No absolute paths in code or docs; snapshot contains only
  `main.py`, `LICENSE` (MIT), `README.md`, `.makefun/owner.json`,
  `TEST_RESULTS.md`. `CANDIDATES.md` is kept in the work dir and
  must NOT be pushed to the repo.

## Deviations

None. All local-test-bar items pass. Nothing submitted, no repo
created, no push — the top-level worker owns repo/push/bundle/check/
submit.
