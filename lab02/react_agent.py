"""Lab 2, Steps 3-5: a ReAct agent from scratch (no framework).

The model writes:

    Thought: <reasoning>
    Action: calculator | wiki_lookup | finish
    Action Input: <input for the tool, or the final answer if finish>

Our code parses the reply, runs the named tool, appends `Observation: <result>`
to the conversation, and loops until the action is `finish` or max_steps is hit.
The model never runs a tool — it only names one; the code executes it.

Robustness (Step 5): unknown action names, unparseable replies and the step
limit are all handled without crashing.

Usage:
    python react_agent.py                         # runs the Part A budget question
    python react_agent.py "your question here"
"""
import os
import re
import sys

from dotenv import load_dotenv
from litellm import completion

from tools import calculator, wiki_lookup

load_dotenv()
MODEL = os.getenv("LLM_MODEL")

TOOLS = {"calculator": calculator, "wiki_lookup": wiki_lookup}

SYSTEM_PROMPT = """You are a ReAct agent helping a Makola Market trader with costing and quick facts.

You have these tools:
- calculator: evaluates arithmetic, e.g. 4*185 + 3*95
- wiki_lookup: returns a short Wikipedia summary for a page title
- finish: end and give the final answer

On EVERY step reply in EXACTLY this format, and nothing else:
Thought: <your reasoning>
Action: calculator | wiki_lookup | finish
Action Input: <input for the tool, or the final answer if the action is finish>

Rules:
- Use calculator for ALL arithmetic. Never compute in your head.
- Take one action per step. After an Action you will receive an Observation.
- When you have the answer, use Action: finish with the answer as Action Input.
"""

ACTION_RE = re.compile(r"Action:\s*(\w+)\s*\nAction Input:\s*(.*)", re.DOTALL)


def parse(text):
    """Extract (action, action_input) from a model reply, or (None, None)."""
    m = ACTION_RE.search(text)
    if not m:
        return None, None
    return m.group(1).strip(), m.group(2).strip()


def run_agent(question: str, max_steps: int = 6) -> str:
    """Run the Thought/Action/Observation loop and return the final answer.

    Prints the full trace as it goes so it can be saved to evidence/.
    """
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": f"Question: {question}"},
    ]
    trace = [f"Question: {question}"]

    for step in range(1, max_steps + 1):
        resp = completion(
            model=MODEL,
            messages=messages,
            temperature=0,
            stop=["Observation:"],  # the model must not invent its own observations
        )
        reply = resp.choices[0].message.content.strip()
        trace.append(reply)
        messages.append({"role": "assistant", "content": reply})

        action, action_input = parse(reply)

        # Reactive error handling: unparseable reply -> corrective Observation.
        if action is None:
            obs = ("Observation: I could not parse your reply. Reply using exactly:\n"
                   "Thought: ...\nAction: calculator | wiki_lookup | finish\n"
                   "Action Input: ...")
            trace.append(obs)
            messages.append({"role": "user", "content": obs})
            continue

        if action == "finish":
            trace.append(f"[final answer] {action_input}")
            _print_trace(trace)
            return action_input

        # Unknown tool name -> corrective Observation instead of crashing.
        if action not in TOOLS:
            obs = (f"Observation: Unknown action '{action}'. "
                   f"Valid actions: calculator, wiki_lookup, finish.")
            trace.append(obs)
            messages.append({"role": "user", "content": obs})
            continue

        result = TOOLS[action](action_input)
        obs = f"Observation: {result}"
        trace.append(obs)
        messages.append({"role": "user", "content": obs})

    # Reached the step limit without finishing.
    final = "Stopped: reached max_steps without a final answer."
    trace.append(f"[final answer] {final}")
    _print_trace(trace)
    return final


def _print_trace(trace) -> None:
    print("\n".join(trace))


if __name__ == "__main__":
    if not MODEL:
        sys.exit("LLM_MODEL is not set. Copy .env.example to .env (Lab Manual Section 2.5).")

    budget_q = ("I have GHS 1,200. I want 4 bags of rice at GHS 185 each and "
                "3 gallons of oil at GHS 95 each. How much will I have left?")
    question = sys.argv[1] if len(sys.argv) > 1 else budget_q
    run_agent(question)
