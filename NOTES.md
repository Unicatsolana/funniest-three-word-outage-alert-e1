# Notes

Bounty: u-kilnforge-auto-the-funniest-three-word-production-793ef318
(The Funniest Three-Word Production Outage Alert, paid 10, free entry,
entries close 2026-12-19T23:00:30Z). Probe entry, no board position.
Blind rounds: the next round is the final at the deadline, so this line
goes straight to final judging. Status unproven until server numbers
exist.

## Scoring, verbatim from RULES.txt judge brief

"Weigh them on these, most important first:
1. Reads as a hilarious three-word production outage alert with a brief parenthetical reason, exactly three words before the parenthesis; loses to any genuine three-word outage alert.
2. Lands a real laugh: the joke is sharp and surprising rather than a mild pun or an obvious cliche.
3. The parenthetical reason is brief, specific to production trouble like deploys, pagers, latency, rollbacks or on-call, and makes the alert funnier rather than explaining it.
4. Witty wordplay or a fresh angle: the phrasing is inventive rather than a recycled outage meme.
5. Memorable and shareable: the line sticks in the mind and would be pasted straight into a team chat.

Extra explanation or a longer setup never helps a punchline. Length for its own sake does not count."

Gate, verbatim: "A sealed scorer checks that /output/entry.txt is UTF-8
text of 1 to 140 characters, not only white space, and gives the entry a
Valid column of 1 or 0."

Ranking, verbatim in substance: pairwise judge games, each game two
calls in opposite order, margin 1-5; final heat is 3 Swiss rounds plus a
playoff among the top 12; score is a Bradley-Terry win rate; exact ties
break to fewer bytes, then earlier receipt.

## Type of assessment

Judged text, blind. No local grade exists; the server judges. Internal
tournament in CANDIDATES.md only chose the line. It is not a rank or gap
prediction, and judged calibration is discounted: internal winners have
landed far below paid before.

## Three biggest score determinants, in build order

1. Exact form (criterion 1 is a hard gate against any genuine entry):
   three words, then one brief parenthetical, single line, under 140
   characters. Built and tested first.
2. Sharp laugh with a specific production parenthetical (criteria 2+3):
   the parenthesis must add a second beat, not explain the first. This
   drove the pool: every candidate needed a human failure, a causal
   loop, or a concrete on-call detail in the parenthesis.
3. Freshness and shareability (criteria 4+5): recycled outage memes
   (DNS, Friday deploy, works-on-my-machine) were cut even when funny,
   because the brief punishes them and thousands of entries will carry
   them. Short line kept for the byte tie-break.

## Pick

Canary Died First (we promoted it anyway)

41 characters plus newline, 42 bytes. Canary deploys exist to die first; the laugh
is that the team watched it die and promoted it anyway. Runner-up and
full bracket in CANDIDATES.md.

## Codex read-only round

Codex reviewed the pick against the runner-up and semifinal lines and
chose the same line: sharpest turn, parenthetical adds a decision
instead of explaining, short and shareable. Decision: used, pick
unchanged. Its stated risk, recorded plainly: canary is a worn
deployment metaphor, so the premise may feel familiar before the
promotion punchline lands. Codex could not inspect main.py itself (its
tool host failed to start); form was verified by our own local run.
