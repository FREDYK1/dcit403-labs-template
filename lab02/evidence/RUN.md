# Lab 2 — how to generate the evidence

Run in your Codespace and capture real output into this folder. **Do not
fabricate traces — paste real runs.**

## Step 1 — baseline (model alone, no tools) → `baseline.md`

Ask the model the budget question three times and two factual questions, with no
tools, and record each answer marked correct/incorrect. A starter template is in
`baseline.md` — fill the response cells from real runs. The budget question:

> I have GHS 1,200. I want 4 bags of rice at GHS 185 each and 3 gallons of oil at
> GHS 95 each. How much will I have left? (correct answer: GHS 175)

## Step 2 — test the tools directly

```bash
cd lab02
python tools.py | tee evidence/tools_selftest.txt
```

Confirms `calculator` gives 1025 and 175, rejects `__import__('os')`, and
`wiki_lookup` returns a summary.

## Step 4 — the budget question through the agent

```bash
python react_agent.py | tee evidence/trace_1_budget.txt
```

Compare the real trace with the by-hand trace from Part A.

## Step 5 — five more questions, saved as traces

Run at least six traces total. Suggested set (two need both tools, one is a
missing Wikipedia page, one needs no tool, one is deliberately badly worded):

```bash
python react_agent.py "What is the capital of the Bono East Region, and how far is 3*45 km plus 20 km?" | tee evidence/trace_2.txt
python react_agent.py "Who was Kwame Nkrumah, and what is 15*12?"                                      | tee evidence/trace_3.txt
python react_agent.py "Summarise the Wikipedia page Zzxqwplnonexistentpage12345"                       | tee evidence/trace_4_notfound.txt
python react_agent.py "Say hello."                                                                     | tee evidence/trace_5_notool.txt
python react_agent.py "rice oil budget money left how much 185 95 1200 maybe?"                          | tee evidence/trace_6_messy.txt
```

None should crash: unknown actions, unparseable replies and `max_steps` are all
handled. Then `git add lab02 && git commit && git push`.
