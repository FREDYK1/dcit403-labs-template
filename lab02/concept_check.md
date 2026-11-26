# Lab 2: Architectures: A ReAct Agent From Scratch: Concept Check

Answer in your own words before the Wednesday session (independent work). Your answers feed Section 2 of your lab report (Concept and classical root).

## Q1. Classify a thermostat, a chess engine and a ReAct agent as reactive, deliberative or hybrid, with one reason each.

_Your answer:_

- **Thermostat — reactive.** It maps the current percept straight to an action with a condition–action rule ("if temperature below target, turn on heat"); it keeps no world model and does not plan.
- **Chess engine — deliberative.** It keeps an internal model of the board and searches many moves ahead to build a plan before acting.
- **ReAct agent — hybrid.** Each step *reacts* to the latest Observation, but the Thoughts let it *plan* across steps, combining a reactive layer with deliberation.

## Q2. In the trace above, which lines are percepts, and which are actions?

_Your answer:_

- **Percepts (what the agent receives):** the original question, and every `Observation:` line (the tool results — e.g. `Observation: 1025`, `Observation: 175`).
- **Actions (what the agent decides/does):** every `Action:` line together with its `Action Input:` (the tool calls `calculator` / `wiki_lookup`, and the final `finish`). The `Thought:` lines are internal reasoning (deliberation), not percepts or actions.

## Q3. Why do we pass `stop=["Observation:"]` when calling the model?

_Your answer:_

So the model stops generating as soon as it would start writing an `Observation:` line. Observations are percepts that must come from running a real tool, not from the model's imagination. Without the stop sequence the model would happily hallucinate its own tool result, and the loop would reason over made-up data. The stop sequence hands control back to our code, which runs the tool and supplies the true Observation.

## Q4. Map the trace above to the BDI terms belief, desire and intention.

_Your answer:_

- **Beliefs:** what the agent currently holds true — the conversation so far, including all Observations (e.g. "the goods cost 1025", "1200 − 1025 = 175").
- **Desire:** the goal it wants to achieve — answer how much money is left after the purchases.
- **Intention:** the committed plan stated in its Thoughts and acted on step by step — "first compute the total cost, then subtract it from the budget, then report the result." Each tool call is one execution step of that intention.
