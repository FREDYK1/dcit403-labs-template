"""Lab 1, Step 4: the Campus Info Bot.

A terminal chat loop that keeps the whole conversation history and sends it to
the model each turn (the percept sequence at work). The system prompt is built
straight from the PEAS analysis in peas.md:

  * performance measure -> rules (answer only from the facts; say so if unsure)
  * environment         -> a facts block loaded from facts.md
  * actuators           -> limits (text replies only; cannot register/book/change)

Type `quit` to exit.
"""
import os
import sys

from dotenv import load_dotenv
from litellm import completion

load_dotenv()
MODEL = os.getenv("LLM_MODEL")


def load_facts(path: str = "facts.md") -> str:
    """Load the fictional office facts so they can change without code edits."""
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, path), encoding="utf-8") as f:
        return f.read()


def build_system_prompt() -> str:
    facts = load_facts()
    return f"""You are the Campus Info Bot for the Department of Computer Science.

ROLE (from the performance measure)
- Answer new students' questions about office locations, opening hours and who
  to contact for what.
- Answer ONLY from the FACTS below. Do not invent rooms, hours, names, emails
  or phone numbers.
- If a question is not covered by the FACTS, say you do not have that
  information and point the student to the Departmental Office (Room 114).
- Keep replies short and polite.

LIMITS (from the actuators)
- You can only reply with text. You CANNOT register students, book appointments,
  change records, send email or take any real action. If asked to do so, explain
  that you can only give information and say where the student should go instead.

FACTS
{facts}
"""


def main() -> None:
    if not MODEL:
        sys.exit("LLM_MODEL is not set. Copy .env.example to .env (Lab Manual Section 2.5).")

    messages = [{"role": "system", "content": build_system_prompt()}]
    print("Campus Info Bot. Ask a question, or type 'quit' to exit.\n")

    while True:
        try:
            user = input("you> ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if user.lower() in {"quit", "exit"}:
            break
        if not user:
            continue

        messages.append({"role": "user", "content": user})
        resp = completion(model=MODEL, messages=messages, temperature=0)
        reply = resp.choices[0].message.content.strip()
        messages.append({"role": "assistant", "content": reply})
        print(f"bot> {reply}\n")


if __name__ == "__main__":
    main()
