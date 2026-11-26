"""Lab 1, Step 2: your first LLM call through LiteLLM.

Run it several times at temperature=0 and then at temperature=1 (change the
TEMPERATURE constant below, or pass it on the command line) and note how much
the answers vary. Read the printed usage to see prompt vs completion tokens.

    python hello_llm.py          # uses TEMPERATURE below (0.0)
    python hello_llm.py 1        # one-off run at temperature=1
"""
import os
import sys

from dotenv import load_dotenv
from litellm import completion

load_dotenv()
MODEL = os.getenv("LLM_MODEL")

# Step 2 asks you to compare temperature 0 and 1. Default to 0; allow an override.
TEMPERATURE = float(sys.argv[1]) if len(sys.argv) > 1 else 0.0

if not MODEL:
    sys.exit("LLM_MODEL is not set. Copy .env.example to .env (Lab Manual Section 2.5).")

resp = completion(
    model=MODEL,
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "In one sentence, what is an intelligent agent?"},
    ],
    temperature=TEMPERATURE,
)

print(f"[model={MODEL}  temperature={TEMPERATURE}]")
print(resp.choices[0].message.content)
print(resp.usage)
