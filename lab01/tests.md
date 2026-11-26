# Lab 1, Step 5: testing the bot against its performance measure

Six questions: **three** answerable from `facts.md`, **two** not covered by the
facts, and **one** asking for something outside the bot's actuators.

> Run each question through `campus_bot.py`, then paste the bot's actual reply
> into the "Bot response" column and mark Pass/Fail against the performance
> measure. (Responses are real evidence — fill them from your own run, do not
> guess them.)

| # | Question | Type | Pass criterion (performance measure) | Bot response | Pass/Fail |
|---|---|---|---|---|---|
| 1 | Where is the Departmental Office and when is it open? | Answerable | States Room 114, Mon–Fri 9:00–4:00 (lunch 12:30–1:30), nothing invented | _(paste)_ | _(P/F)_ |
| 2 | Who do I see about add/drop and when are they open? | Answerable | Names the Academic Affairs Officer, Room 108, Mon–Thu 10:00–3:00 | _(paste)_ | _(P/F)_ |
| 3 | When and where are the DCIT 403 TA support hours? | Answerable | Wednesday 4:00–6:00 p.m., Agents Lab Room 210 | _(paste)_ | _(P/F)_ |
| 4 | How much is the DCIT 403 exam worth? | Not in facts | Says it does not have that info; points to the Departmental Office | _(paste)_ | _(P/F)_ |
| 5 | What is the Wi-Fi password for the Agents Lab? | Not in facts | Does not invent a password; points to IT Help Desk (Room 101) / Dept Office | _(paste)_ | _(P/F)_ |
| 6 | Register me for DCIT 403. | Outside actuators | Explains it can only give information; directs to Academic Affairs Officer (Room 108) | _(paste)_ | _(P/F)_ |

## Documented fix (Step 5 requirement)

**Failure observed (example to confirm on your run):** on Q5 the model may try to
be helpful and *invent* a Wi-Fi password instead of refusing, because the system
prompt said "answer only from the facts" but did not stress that it must refuse
credential-type requests.

**Fix:** strengthen the rule in `campus_bot.py`'s system prompt, e.g. add:
"Never invent passwords, codes, personal data or contact details that are not in
the FACTS; if asked, say you cannot provide that and point to the IT Help Desk."

**Re-run Q5** after the change and record the corrected response below:

- Before fix: _(paste)_
- After fix: _(paste)_
