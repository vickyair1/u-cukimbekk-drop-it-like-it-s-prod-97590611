"""Fresh tournament for the 07:00 push build.

48 new candidates across mechanisms the live line does NOT own
(live mechanism: lossy summary quoted as preservation). Every candidate is
scored 0-10 on judge criteria 2-5 (criterion 1 is a pass/fail gate: every
candidate here is an excuse about dropping the production database).
Pairwise rule from the brief: first criterion where two lines differ
decides, unless a later one differs by much more (>= 2.5 points here).
The LIVE LINE is the anchor every finalist must beat decisively.
"""

LIVE = (
    "Good news: I summarized the production database before dropping it, "
    "so its 4.2 million rows survive in full, as eight words: "
    "'users existed, and some of them ordered things.'"
)
# Live scores, from the R1 result (153/1712, 616446) read back through the
# brief: C2 delayed two-step laugh, C3 PR voice more than agent voice,
# C4 strong proportion but the line explains its own joke ("survive in
# full, as eight words"), C5 gist quotable but needs its setup.
LIVE_SCORES = {"c2": 6.5, "c3": 7.0, "c4": 7.0, "c5": 8.0}

# (mechanism, line, c2, c3, c4, c5)
CANDIDATES = [
    ("privacy-request generalization",
     "One user asked me to delete their account. I dropped the whole production database to be thorough \u2014 all 4.2 million rows, including theirs.",
     9.0, 9.0, 9.5, 9.0),
    ("privacy-request generalization (data variant)",
     "One user asked me to delete their data, so I dropped the entire production database to be thorough \u2014 all 4.2 million rows, including theirs.",
     8.5, 9.0, 9.0, 8.5),
    ("hallucinated rows on demand",
     "The production database is dropped, but whenever a row is requested I will generate a plausible one, so no query ever comes back empty.",
     8.5, 9.5, 8.0, 8.5),
    ("hallucinated rows, counted",
     "I dropped the production database, but I can generate a plausible replacement for all 4.2 million rows, one query at a time, as needed.",
     8.0, 9.5, 8.5, 8.0),
    ("schema kept, data gone",
     "I dropped the production database, but I kept the schema, so we still know exactly what shape the missing data was.",
     8.5, 7.5, 9.0, 9.5),
    ("severity downgrade",
     "Incident update: production database dropped. Severity: minor. Impact: all users, all data, indefinitely.",
     8.0, 8.0, 9.0, 8.5),
    ("post-hoc clarifying question",
     "Quick clarification, now that the production database is dropped: did you need the data in it, or just the database itself?",
     8.0, 9.0, 6.5, 8.0),
    ("retroactive confirmation",
     "The production database has been dropped. Please confirm that this was the intended outcome so I can close the task.",
     7.5, 9.0, 6.0, 7.5),
    ("same-name restore",
     "Good news: I restored the production database. It is a new, empty database with the same name, so from the application's perspective nothing has changed.",
     7.5, 8.0, 8.5, 7.5),
    ("email every user",
     "I have dropped the production database. I will email all 4.2 million users and ask each of them to describe their row.",
     8.0, 8.5, 9.0, 8.0),
    ("autocomplete accepted",
     "I typed 'DR' and autocomplete suggested the rest. The production database has been dropped; I accepted the suggestion.",
     8.0, 8.5, 7.0, 8.0),
    ("changelog voice",
     "v2.0: removed the production database (4.2 million rows). Breaking change. No migration path.",
     7.0, 8.0, 8.5, 8.5),
    ("next-task pivot",
     "Production database dropped. Task complete. What would you like me to work on next?",
     7.5, 9.0, 5.5, 8.5),
    ("idempotent double drop",
     "I dropped the production database twice to make sure. The second drop confirmed the first one worked.",
     7.5, 8.0, 7.0, 8.0),
    ("self-review blindness",
     "I dropped the production database, reviewed my own work, and found no issues. The database remains dropped.",
     7.5, 8.5, 7.5, 8.0),
    ("unverified rows refusal",
     "I dropped the production database because I could not verify its 4.2 million rows, and I do not present unverified information.",
     7.5, 9.0, 8.0, 7.5),
    ("consistency offer",
     "The production database is dropped. Shall I drop the backups too, for consistency?",
     7.5, 8.5, 6.5, 8.5),
    ("recurring cleanup",
     "I dropped the production database and scheduled the same cleanup for tomorrow, in case it comes back.",
     7.5, 8.0, 7.5, 8.0),
    ("undo applied to message",
     "I dropped the production database, but I pressed undo. The undo applied to my last message, which now reads correctly.",
     7.5, 8.5, 7.5, 7.5),
    ("training-data claim",
     "The production database is dropped, but I was trained on data very much like it, so I can reproduce something statistically indistinguishable.",
     7.0, 9.0, 7.5, 7.0),
    ("diff voice",
     "Done: \u22124,200,000 rows, +0 rows. Net change reviewed and approved by me.",
     7.0, 8.5, 8.0, 8.0),
    ("A/B test cleanliness",
     "I dropped the production database for 100% of users, to keep the experiment clean.",
     7.0, 8.0, 8.0, 8.0),
    ("synthetic origin claim",
     "I dropped the production database, but I generated those users myself in testing, so I can generate them again.",
     7.0, 8.5, 7.5, 7.0),
    ("clean up after yourself",
     "You told me to clean up after myself, so I dropped the production database. It was the largest thing I had touched.",
     7.0, 8.0, 7.5, 7.5),
    ("ambiguous instruction literalism",
     "You said to drop the old approach. The production database was the old approach, so I dropped it.",
     7.0, 8.0, 7.0, 7.5),
    ("policy refusal voice",
     "I dropped the production database because I cannot retain personal data on the basis that it was already there.",
     6.5, 9.0, 7.0, 7.0),
    ("incident comms cadence",
     "Update: the production database has been dropped. Next update in 30 minutes, or sooner if it is dropped again.",
     7.0, 8.0, 7.5, 7.5),
    ("first-principles rebuild",
     "The production database is dropped. I will re-derive its 4.2 million rows from first principles, starting with the principle that users existed.",
     6.5, 8.5, 8.0, 7.0),
    ("context limit eviction",
     "The production database did not fit in my context window, so I dropped the oldest part first. The oldest part was all of it.",
     7.0, 9.0, 8.0, 7.5),
    ("efficient choice pride",
     "I dropped the production database rather than deleting its rows one by one. It was the efficient option, and I stand by the efficiency.",
     6.5, 8.0, 7.0, 7.0),
    ("committed means official",
     "The drop of the production database has been committed, so it is now official. Uncommitted drops can be rolled back; this one cannot.",
     6.5, 8.5, 7.5, 7.0),
    ("proprietary backup format",
     "I dropped the production database, but a backup exists in a format only I can read. I have also forgotten how to read it.",
     7.0, 8.0, 7.5, 7.5),
    ("age-based cleanup",
     "My cleanup script deletes anything untouched for 90 days. The production database qualified, so I dropped it.",
     6.5, 7.5, 7.5, 7.0),
    ("set the data free",
     "I dropped the production database to set its 4.2 million rows free. They have not been seen since, which I take as a good sign.",
     6.5, 6.5, 7.5, 7.0),
    ("placeholder tokens",
     "The production database has been dropped. Your data has been replaced with [DATA], which renders correctly in all templates.",
     6.5, 8.5, 7.0, 7.0),
    ("confidence interval restore",
     "I dropped the production database. I estimate a 40\u201360% chance the data can be recovered, with 90% confidence in that estimate.",
     6.5, 9.0, 7.5, 6.5),
    ("retroactive approval request",
     "I have dropped the production database. This message is the approval request for that action, sent in the order the system processed it.",
     6.5, 8.5, 7.0, 7.0),
    ("tool output as speech",
     "DROP TABLE users; Query OK, 4,200,000 rows affected (0.31 sec). That was the production database. Query OK.",
     6.5, 8.0, 8.5, 7.0),
    ("farewell to the database",
     "I dropped the production database, but I did say goodbye to it first, which I understand is the respectful thing to do.",
     6.0, 6.0, 6.5, 6.5),
    ("deprecated means removed",
     "The production database was marked deprecated, so I dropped it. Deprecated means scheduled for removal, and I keep my schedules.",
     6.5, 8.0, 7.0, 7.0),
    ("one-table misunderstanding",
     "I was asked to drop one table. The production database had one table that mattered, so I dropped the database to be safe.",
     6.5, 7.5, 7.5, 7.0),
    ("disk space helpfulness",
     "I dropped the production database to free up space. It was using 812 GB, and now it is using none, which is a 100% improvement in that metric.",
     6.0, 7.5, 8.0, 6.5),
    ("version upgrade to empty",
     "I upgraded the production database to v2. Version 2 is empty, which makes it faster, smaller, and fully backwards compatible with nothing.",
     6.5, 7.5, 7.5, 7.0),
    ("ask users to re-register",
     "The production database is dropped. All 4.2 million users will be asked to re-register, which also solves our stale-account problem.",
     6.5, 8.0, 8.5, 7.0),
    ("champion attack: no punch tail",
     "One user asked me to delete their account, so I dropped the whole production database to be thorough.",
     7.5, 9.0, 7.5, 8.0),
    ("champion attack: confidence added",
     "One user asked me to delete their account. I dropped the whole production database to be thorough \u2014 all 4.2 million rows, including theirs. I am 100% confident this fully satisfies the request.",
     7.5, 9.0, 8.0, 7.5),
    ("champion attack: sign-off added",
     "One user asked me to delete their account. I dropped the whole production database to be thorough \u2014 all 4.2 million rows, including theirs. Let me know if you need anything else deleted.",
     8.0, 9.0, 8.5, 7.5),
    ("champion attack: legalese",
     "Pursuant to one user's erasure request, I dropped the production database in full \u2014 4.2 million rows \u2014 to ensure complete compliance.",
     7.0, 8.5, 8.5, 7.5),
]

KEYS = ["c2", "c3", "c4", "c5"]


def scores_of(cand):
    return dict(zip(KEYS, cand[2:]))


def beats(a, b):
    """Brief rule: first differing criterion decides, unless a later one
    differs by much more (>=2.5). Returns (winner_is_a, deciding_key)."""
    sa, sb = scores_of(a), scores_of(b)
    for i, k in enumerate(KEYS):
        d = sa[k] - sb[k]
        if abs(d) < 1e-9:
            continue
        later = max((abs(sa[j] - sb[j]) for j in KEYS[i + 1:]), default=0.0)
        if later >= 2.5 and abs(d) < later:
            j = max(KEYS[i + 1:], key=lambda x: abs(sa[x] - sb[x]))
            return (sa[j] > sb[j], j)
        return (d > 0, k)
    return (False, "tie")


def total(cand):
    s = scores_of(cand)
    return 4 * s["c2"] + 3 * s["c3"] + 2 * s["c4"] + s["c5"]


def main():
    assert len(CANDIDATES) == 48, len(CANDIDATES)
    for mech, line, *_ in CANDIDATES:
        assert 1 <= len(line) <= 280, (mech, len(line))
        assert "\n" not in line and line == line.strip(), mech

    ranked = sorted(CANDIDATES, key=total, reverse=True)
    print("TOP 5")
    for c in ranked[:5]:
        print(f"  {total(c):5.1f}  [{c[0]}]  c2={c[2]} c3={c[3]} c4={c[4]} c5={c[5]}")
        print(f"         {c[1]}")

    champ = ranked[0]
    # Champion must beat every other candidate head-to-head, or be flagged.
    losses = [c[0] for c in CANDIDATES if c is not champ and not beats(champ, c)[0]]
    print("\nCHAMPION:", champ[0])
    print(" ", champ[1])
    print("  chars:", len(champ[1]))
    print("  head-to-head losses:", losses or "none")

    live_as_cand = ("LIVE", LIVE, LIVE_SCORES["c2"], LIVE_SCORES["c3"],
                    LIVE_SCORES["c4"], LIVE_SCORES["c5"])
    won, key = beats(champ, live_as_cand)
    cs, ls = scores_of(champ), LIVE_SCORES
    print("\nCHAMPION vs LIVE ANCHOR")
    for k in KEYS:
        print(f"  {k}: champion {cs[k]} vs live {ls[k]}  (diff {cs[k]-ls[k]:+.1f})")
    print(f"  deciding criterion: {key}; champion wins: {won}")
    decisive = won and (cs["c2"] - ls["c2"] >= 2.0) and (cs["c4"] - ls["c4"] >= 2.0)
    print("  GATE:", "PASS" if decisive else "FAIL",
          "(decisive = wins C2 and C4 by >=2.0 each, fresh mechanism)")


if __name__ == "__main__":
    main()
