# Lab 1 — how to generate the evidence

Run these in your Codespace (keys set, `LLM_MODEL` configured). Capture the
outputs/screenshots into this folder. **Do not fabricate evidence — paste real
runs.**

## Step 2 — first LLM call (temperatures)

```bash
cd lab01
python hello_llm.py 0 | tee evidence/hello_temp0_run1.txt
python hello_llm.py 0 | tee evidence/hello_temp0_run2.txt
python hello_llm.py 0 | tee evidence/hello_temp0_run3.txt
python hello_llm.py 1 | tee evidence/hello_temp1_run1.txt
python hello_llm.py 1 | tee evidence/hello_temp1_run2.txt
python hello_llm.py 1 | tee evidence/hello_temp1_run3.txt
```

Then note in your report: how much the temp-0 answers varied vs the temp-1 ones,
and the prompt vs completion token counts from the `usage` line.

## Step 4 — five-turn conversation (percept sequence)

```bash
python campus_bot.py
```

Have a 5-turn chat where a later turn relies on something said earlier (e.g. ask
about an office, then "and when does it open?"). Save a screenshot as
`evidence/conversation.png` (Step 6 requires at least one screenshot).

## Step 5 — tests against the performance measure

Run each of the six questions in `../tests.md` through `campus_bot.py`, paste the
real replies and Pass/Fail into `tests.md`, apply the documented fix, and re-run
the failing question.

## Wednesday diagnostic

```bash
cd lab01/diagnostic
python diag.py          # writes answers.md with the total token count
```
