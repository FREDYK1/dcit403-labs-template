"""Lab 3, Steps 2 & 4: an MCP server for a community pharmacy's stock.

Read tools (percepts): check_stock, search_items, list_expiring.
Write tool (actuator):  record_sale — it changes the world, so it validates its
input and refuses bad sales.

Run and inspect it with the MCP Inspector (from inside lab03/):
    npx @modelcontextprotocol/inspector python server.py
"""
import csv
import os
from datetime import date, datetime

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("pharmacy-stock")

# Resolve the data file relative to this script so it works whatever the cwd.
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "pharmacy_stock.csv")
FIELDS = ["item", "strength", "form", "quantity", "unit_price_ghs", "expiry_date"]


def load():
    with open(DATA, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def save(rows):
    with open(DATA, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)


@mcp.tool()
def check_stock(item: str, strength: str = "") -> list[dict]:
    """Return stock rows whose item name contains `item` (and `strength`, if given).

    Use this to answer "do we have X?" questions. Read-only.
    """
    rows = [r for r in load() if item.lower() in r["item"].lower()]
    if strength:
        rows = [r for r in rows if strength.lower() in r["strength"].lower()]
    return rows


@mcp.tool()
def search_items(query: str) -> list[dict]:
    """Search stock by a free-text query across item, strength and form. Read-only."""
    q = query.lower()
    return [
        r for r in load()
        if q in r["item"].lower() or q in r["strength"].lower() or q in r["form"].lower()
    ]


@mcp.tool()
def list_expiring(days: int) -> list[dict]:
    """List stock rows that expire within the next `days` days (from today). Read-only."""
    today = date.today()
    out = []
    for r in load():
        try:
            exp = datetime.strptime(r["expiry_date"], "%Y-%m-%d").date()
        except ValueError:
            continue
        delta = (exp - today).days
        if 0 <= delta <= days:
            out.append({**r, "days_to_expiry": delta})
    return sorted(out, key=lambda r: r["days_to_expiry"])


@mcp.tool()
def record_sale(item: str, strength: str, qty: int) -> dict:
    """Record a sale: reduce the quantity of one stock item by `qty`.

    This is a WRITE tool: it changes stored stock. It refuses the sale if `qty`
    is not a positive whole number, if the item/strength is not found, or if
    there is not enough stock, and returns a clear message in each case.
    """
    if qty <= 0:
        return {"ok": False, "message": f"Refused: qty must be positive, got {qty}."}

    rows = load()
    for r in rows:
        if item.lower() in r["item"].lower() and strength.lower() in r["strength"].lower():
            have = int(r["quantity"])
            if have < qty:
                return {
                    "ok": False,
                    "message": f"Refused: only {have} of {r['item']} {r['strength']} "
                               f"in stock, cannot sell {qty}.",
                }
            r["quantity"] = str(have - qty)
            save(rows)
            return {
                "ok": True,
                "message": f"Sold {qty} of {r['item']} {r['strength']}. "
                           f"Remaining: {r['quantity']}.",
                "item": r["item"],
                "strength": r["strength"],
                "remaining": int(r["quantity"]),
            }

    return {"ok": False, "message": f"Refused: '{item} {strength}' not found in stock."}


if __name__ == "__main__":
    mcp.run()
