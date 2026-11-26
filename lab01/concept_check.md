# Lab 1: Agents Then and Now: PEAS and Your First LLM Call: Concept Check

Answer in your own words before the Wednesday session (independent work). Your answers feed Section 2 of your lab report (Concept and classical root).

## Q1. Give the PEAS description of a self-checkout machine at a supermarket.

_Your answer:_

- **Performance measure:** every scanned item charged correctly; no item leaves unpaid; fast checkout with few staff interventions; minimal false "unexpected item in bagging area" alarms.
- **Environment:** a customer, the items and their barcodes, the scale/bagging area, the payment terminal, the store's price/product database, and a nearby staff member for approvals.
- **Actuators:** scanner beam/light, the touchscreen display and prompts, the receipt printer, the cash/card payment interface, and the alert light that calls staff.
- **Sensors:** the barcode scanner, the weight sensor in the bagging area, the touchscreen input, and the card/cash reader.

## Q2. Is the Campus Info Bot's environment episodic or sequential? Justify your answer using what the bot needs to remember.

_Your answer:_

It is **sequential**. Each reply depends on earlier turns in the same chat, not just the current message. For example, if a student first asks "Where is the Academic Affairs Officer?" and then asks "And when are they open?", the bot can only answer the second question by remembering the office named in the first. Because what it should do now depends on the percept sequence so far, the environment is sequential, not episodic (an episodic environment would treat each question as independent).

## Q3. Which part of an LLM agent plays the role of the percept sequence?

_Your answer:_

The **`messages` list** sent to the model each turn — the running conversation history (system prompt, all previous user and assistant messages, and any tool results). That list is everything the agent has "perceived" so far, so it is the modern form of the classical percept sequence.

## Q4. An agent gives a wrong office location because its facts block was out of date. Was it irrational? Explain.

_Your answer:_

No, not necessarily. Rationality means choosing the action expected to maximise the performance measure **given what the agent knows**. The agent acted correctly on the facts it was given; it was simply working from stale built-in knowledge. A rational agent can still be wrong when it lacks correct information. The failure is in the facts block (its knowledge), not in the agent's reasoning, so it is a case of being rational but mistaken — not irrational.
