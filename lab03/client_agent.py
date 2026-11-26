"""Lab 3, Steps 3 & 5: an agent that discovers and calls the MCP server's tools.

The agent never imports the tool functions. It starts server.py over stdio,
discovers the tools at run time, converts them to function-calling schemas, and
lets the model choose which to call. Every tool call is logged to
evidence/tool_calls.jsonl (timestamp, tool, arguments, result summary, ms).

Run from inside lab03/:
    python client_agent.py                     # runs a default question
    python client_agent.py "Do we have amoxicillin 500mg?"
"""
import asyncio
import json
import os
import sys
import time
from datetime import datetime, timezone

from dotenv import load_dotenv
from litellm import acompletion
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

load_dotenv()
MODEL = os.getenv("LLM_MODEL")

HERE = os.path.dirname(os.path.abspath(__file__))
LOG = os.path.join(HERE, "evidence", "tool_calls.jsonl")
MAX_STEPS = 6

# Start the server as a subprocess over stdio.
params = StdioServerParameters(command="python", args=["server.py"], cwd=HERE)

SYSTEM = (
    "You are a community pharmacy assistant. Answer stock questions and record "
    "sales using ONLY the provided tools. Never oversell. When a tool refuses, "
    "relay its message to the user. Be concise."
)


def log_call(tool_name: str, args: dict, result_text: str, ms: float) -> None:
    os.makedirs(os.path.dirname(LOG), exist_ok=True)
    summary = result_text.replace("\n", " ")
    if len(summary) > 200:
        summary = summary[:200] + "…"
    entry = {
        "ts": datetime.now(timezone.utc).isoformat(),
        "tool": tool_name,
        "arguments": args,
        "result_summary": summary,
        "duration_ms": round(ms, 1),
    }
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(json.dumps(entry) + "\n")


async def run(question: str) -> str:
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            tools = (await session.list_tools()).tools
            schemas = [
                {
                    "type": "function",
                    "function": {
                        "name": t.name,
                        "description": t.description,
                        "parameters": t.inputSchema,
                    },
                }
                for t in tools
            ]

            messages = [
                {"role": "system", "content": SYSTEM},
                {"role": "user", "content": question},
            ]

            for _ in range(MAX_STEPS):
                resp = await acompletion(
                    model=MODEL, messages=messages, tools=schemas, temperature=0
                )
                msg = resp.choices[0].message
                messages.append(msg.model_dump())

                if not msg.tool_calls:
                    return msg.content or ""

                for tc in msg.tool_calls:
                    args = json.loads(tc.function.arguments or "{}")
                    start = time.perf_counter()
                    result = await session.call_tool(tc.function.name, args)
                    ms = (time.perf_counter() - start) * 1000
                    # MCP returns content blocks; join their text.
                    text = "".join(getattr(c, "text", "") for c in result.content)
                    log_call(tc.function.name, args, text, ms)
                    messages.append({
                        "role": "tool",
                        "tool_call_id": tc.id,
                        "content": text,
                    })

            return "Stopped: reached MAX_STEPS without a final answer."


async def main() -> None:
    if not MODEL:
        sys.exit("LLM_MODEL is not set. Copy .env.example to .env (Lab Manual Section 2.5).")
    question = sys.argv[1] if len(sys.argv) > 1 else "Do we have amoxicillin 500mg?"
    answer = await run(question)
    print(f"Q: {question}\nA: {answer}")


if __name__ == "__main__":
    asyncio.run(main())
