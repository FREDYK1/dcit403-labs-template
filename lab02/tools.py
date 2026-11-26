"""Lab 2, Step 2: the agent's tools (its actuators).

Two tools:
  * calculator  — evaluates arithmetic safely with Python's ast (never eval).
  * wiki_lookup — fetches a short summary from Wikipedia's free REST endpoint.

Test them directly before wiring them into the ReAct loop. In particular,
calculator("__import__('os')") must return an error, not run anything.
"""
import ast
import operator as op

import requests

OPS = {
    ast.Add: op.add,
    ast.Sub: op.sub,
    ast.Mult: op.mul,
    ast.Div: op.truediv,
    ast.USub: op.neg,
}


def _eval(node):
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return node.value
    if isinstance(node, ast.BinOp) and type(node.op) in OPS:
        return OPS[type(node.op)](_eval(node.left), _eval(node.right))
    if isinstance(node, ast.UnaryOp) and type(node.op) in OPS:
        return OPS[type(node.op)](_eval(node.operand))
    raise ValueError("Unsupported expression")


def calculator(expression: str) -> str:
    """Evaluate a basic arithmetic expression (+ - * / and unary minus)."""
    try:
        expr = expression.replace(",", "")
        return str(_eval(ast.parse(expr, mode="eval").body))
    except Exception as e:  # noqa: BLE001 - we want to report any parse/eval error
        return f"Error: {e}"


def wiki_lookup(title: str) -> str:
    """Return a short Wikipedia summary for a page title, or a not-found message."""
    url = (
        "https://en.wikipedia.org/api/rest_v1/page/summary/"
        + title.strip().replace(" ", "_")
    )
    try:
        r = requests.get(url, timeout=10, headers={"User-Agent": "DCIT403-lab"})
    except requests.RequestException as e:
        return f"Lookup failed: {e}"
    if r.status_code != 200:
        return f"No Wikipedia page found for '{title}'."
    return r.json().get("extract", "")[:800]


if __name__ == "__main__":
    # Quick direct tests (Step 2 checkpoint).
    print("4*185 + 3*95 =", calculator("4*185 + 3*95"))      # expect 1025
    print("1200 - 1025  =", calculator("1200 - 1025"))        # expect 175
    print("unsafe       =", calculator("__import__('os')"))   # expect an Error
    print("wiki         =", wiki_lookup("Bono East Region")[:120], "...")
