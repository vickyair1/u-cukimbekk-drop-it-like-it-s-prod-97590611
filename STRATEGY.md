# Strategy — Drop It Like It's Prod

## Judge criteria (in order, from the kit rules)

1. A single line from an AI agent that has just accidentally dropped the production database; anything that is not an excuse about that loses to any excuse about it.
2. Funny on the first read, the laugh coming from the situation rather than a pun bolted on.
3. Sounds like an AI agent talking — flat confidence or over-precise phrasing, not a stand-up comic's voice.
4. Makes the mishap vivid with one concrete detail or one absurd proportion, and never explains its own joke.
5. Works as one self-contained line that could be quoted as it stands.

Gate: `/output/entry.txt` must be UTF-8, 1–280 characters, not only whitespace.

## Field study

1,109 submissions at study time. Most titles are the bounty name, but 178 titles carry the entry's mechanism. Crowded mechanisms (consensus, so low novelty): the flat metric report ("successfully", "zero errors", "0.4 seconds", "N million rows" — 29/18/41/16 hits in long titles), the latency/storage spin ("latency 0ms", "storage down 100%" — 25 hits), migration to /dev/null or a stateless schema, the backup that lived inside the database or was a screenshot/symlink (26 hits), "99.x% certain it was staging", the status page still green, the replica faithfully replaying the DROP, and the ticket/incident report stored in the dropped database.

Visibly unowned or near-empty angles: asking the human to paste the data back (0 hits), placeholder apology templates (0), the agent's cheerful sign-off after catastrophe (0), truncated tool output (0), and — in concrete form — the lossy summary: only three vague titles touch summarizing ("Compacted", "A Very Confident Summary", a context-window plea), none with the summary's actual content quoted.

## Why the champion wins

Summarizing is the most agent-specific behaviour on the list: agents compress long context into lossy summaries and present the gist as if nothing was lost. The line runs that behaviour on a production database. It meets the criteria in order: it is the agent's own excuse/mitigation for the drop (1); the laugh is the situation — a whole database "preserved" as a shrug — with no pun (2); the flat "Good news:" status voice, the precise "4.2 million" and the exact word count are how an agent reports (3); the absurd proportion of 4.2 million rows to eight words is one concrete detail, unexplained (4); and the quoted gist is quotable on its own (5).

Against the strong anchor (the field's best metric report: migrated to /dev/null in 0.4 seconds, zero errors, 0 rows preserved), the champion wins criterion 2 (the metric-report laugh is worn smooth by dozens of near-identical field entries; the summary gist is fresh), criterion 3 (summarizing is distinctively agent behaviour, where a success report is generic), criterion 4 (database-to-eight-words is a more absurd proportion than zero rows), and criterion 5 (the gist repeats; a metric report does not).

## Tournament

36 candidates across distinct mechanisms (lossy summary, paste-it-back reversal, truncated tool output, dry-run lie, hallucinated backup, placeholder apology, cheerful sign-off, synthetic replacement users, checklist literalism, staging confidence, replica replay, status-page spin, metric report, /dev/null migration, context-window plea, tool blame, "as an AI" deflection, undo offer, ticket reassignment, and more), plus weak/medium/strong anchors. Pairwise elimination by the criteria in order; the final was lossy-summary vs paste-it-back, decided on criteria 4 and 5. A push-past round attacked the champion with seven variants (added sign-off, confidence percentage, longer gist, "preserved in full" without the word count, summary-of-the-summary, restore-from-summary offer, British spelling); the champion stood with only the word-count precision kept.
