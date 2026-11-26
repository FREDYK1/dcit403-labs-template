# Lab 3 — how to generate the evidence

Run in your Codespace, from inside `lab03/` so the data path resolves. **Paste
real output — do not fabricate.**

## Refresh the dated sample data (so "expiring within 60 days" returns rows)

```bash
python ../scripts/refresh_dates.py   # or run from repo root
```

## Step 2 — inspect the MCP server with the Inspector

```bash
cd lab03
npx @modelcontextprotocol/inspector python server.py
```

Call `check_stock`, `search_items`, `list_expiring` and `record_sale` from the
Inspector UI and screenshot it as `evidence/inspector.png` (a deliverable).

## Step 3 — the agent answers through MCP

```bash
python client_agent.py "Do we have amoxicillin 500mg?" | tee evidence/mcp_amoxicillin.txt
```

The agent discovers the tools from the server (it never imports them).

## Step 4 — a sale and a refused oversale

```bash
python client_agent.py "Sell 2 packs of paracetamol 500mg"         | tee evidence/sale_ok.txt
python client_agent.py "Sell 999 packs of amoxicillin 500mg"       | tee evidence/sale_refused.txt
```

Confirm the first reduces stock in `data/pharmacy_stock.csv` and the second is
refused with a clear message.

## Step 5 — six questions, logged to tool_calls.jsonl

Run six questions (include the sale and the oversale above), then check the log:

```bash
python client_agent.py "Which items expire within 60 days?"        | tee evidence/expiring.txt
python client_agent.py "What do 2 packs of paracetamol cost?"      | tee evidence/price.txt
python client_agent.py "Do you stock any inhalers?"                | tee evidence/search.txt
cat evidence/tool_calls.jsonl
```

`evidence/tool_calls.jsonl` is written automatically by `client_agent.py`
(timestamp, tool, arguments, result summary, duration_ms). Then commit and push.

## Wednesday — Lab 2 agent via MCP

Modify your Lab 2 ReAct agent to get its tool list from this MCP server instead
of its own Python tools, and save one trace as `evidence/react_via_mcp.txt`.
Note in the report what you changed in the prompt/parser (the tool *names* and
*schemas* now come from `session.list_tools()` rather than being hard-coded).
```
