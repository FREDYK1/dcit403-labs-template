"""Lab 1, Wednesday diagnostic task.

Reads three questions from questions.txt, sends each to the model through
LiteLLM, and writes the answers plus the total tokens used to answers.md.
If LLM_MODEL is not set, it prints a clear message instead of crashing.

Run from inside lab01/diagnostic/:
    python diag.py
"""
import os
import sys

from dotenv import load_dotenv
from litellm import completion

load_dotenv()
MODEL = os.getenv("LLM_MODEL")


def main() -> None:
    if not MODEL:
        print("LLM_MODEL is not set. Copy .env.example to .env and set LLM_MODEL "
              "(Lab Manual Section 2.5), then run again.")
        sys.exit(1)

    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "questions.txt"), encoding="utf-8") as f:
        questions = [q.strip() for q in f if q.strip()]

    total_tokens = 0
    lines = ["# Diagnostic answers\n", f"Model: `{MODEL}`\n"]

    for i, q in enumerate(questions, 1):
        resp = completion(
            model=MODEL,
            messages=[
                {"role": "system", "content": "You are a concise teaching assistant."},
                {"role": "user", "content": q},
            ],
            temperature=0,
        )
        answer = resp.choices[0].message.content.strip()
        total_tokens += resp.usage.total_tokens
        lines.append(f"\n## Q{i}. {q}\n\n{answer}\n")

    lines.append(f"\n---\n\n**Total tokens used:** {total_tokens}\n")

    out = os.path.join(here, "answers.md")
    with open(out, "w", encoding="utf-8") as f:
        f.write("".join(lines))
    print(f"Wrote {out} (total tokens: {total_tokens})")


if __name__ == "__main__":
    main()
