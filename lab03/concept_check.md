# Lab 3: Percepts and Actions as Tools: Function Calling and MCP: Concept Check

Answer in your own words before the Wednesday session (independent work). Your answers feed Section 2 of your lab report (Concept and classical root).

## Q1. List one advantage and one disadvantage of native function calling compared with the Lab 2 text protocol.

_Your answer:_

- **Advantage:** the tool-call format is enforced by the API — the model returns a structured `tool_calls` field (name + JSON arguments), so the brittle regex parsing of Lab 2 (and most "could not parse" failures) disappears.
- **Disadvantage:** it is less transparent and less portable. You hand control of the format to the provider, you cannot read an explicit `Thought:` line, and behaviour can vary between models/providers that implement function calling differently (some even produce malformed `tool_use` calls).

## Q2. In MCP, what is the difference between a tool and a resource? Give a pharmacy example of each.

_Your answer:_

A **tool** is a function the model can *call* to do or fetch something (it takes arguments and returns a result) — e.g. `record_sale(item, strength, qty)` or `check_stock(...)`. A **resource** is a piece of *data the client can read* and attach as context, addressed by a URI rather than invoked with arguments — e.g. a `pharmacy://stock/summary` resource exposing today's stock summary, or a read-only copy of the price list the model can look at.

## Q3. Why should `record_sale` check the quantity even though the system prompt already says "never oversell"?

_Your answer:_

Because the system prompt is only guidance to the model, not a guarantee. The model can misread the stock, be confused by an odd request, or simply ignore the instruction — prompts are probabilistic, not enforced. `record_sale` is a **write tool** (an actuator) whose mistakes change real stored stock, so it must validate for itself: reject non-positive quantities and refuse to sell more than is in stock. The check is the actual safety guarantee; the prompt is just a hint.

## Q4. Which messages in the worked example are percepts?

_Your answer:_

The **`tool` message(s)** — the stock data returned to the model (message 3 in the worked example: `[{"item":"Amoxicillin","strength":"500mg",...}]`). That returned tool result is the new information the agent perceives. The user's question is also an input percept, while message 2 (the `tool_calls` decision) is an action and message 4 (the reply) is an action.
