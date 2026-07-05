"""Coding Agent: implements the planned change. Mock mode pattern-matches a
few common request shapes (e.g. 'add a function X that does Y') against the
target file; real mode uses the LLM to write arbitrary changes."""
import re
from llm_client import USE_MOCK, call_json

def _heuristic_code(ticket, current_source):
    desc = ticket["description"].lower()
    m = re.search(r"(\w+)\(([\w,\s]*)\)\s*function that returns\s*([\w\s\-\+\*/]+)", desc)
    if m:
        func_name, params, expr = m.group(1), m.group(2).replace(" ", ""), m.group(3).strip()
        expr_code = expr.replace("a - b", "a - b").replace(" minus ", " - ")
        new_func = f"\n\ndef {func_name}({params}):\n    return {expr_code}\n"
        if f"def {func_name}(" in current_source:
            return current_source  # already implemented
        return current_source.rstrip() + new_func
    return current_source  # nothing confidently auto-generatable in mock mode

def _llm_code(ticket, current_source):
    system = ('You are a coding agent. Given a ticket description and the current file content, '
               'return the FULL updated file content implementing the change. Respond ONLY as JSON: '
               '{"updated_source": "..."}')
    user = f"Ticket: {ticket['description']}\n\nCurrent file:\n{current_source}"
    return call_json(system, user)["updated_source"]

def implement(ticket: dict, target_path: str) -> str:
    with open(target_path) as f:
        current_source = f.read()
    updated = _heuristic_code(ticket, current_source) if USE_MOCK else _llm_code(ticket, current_source)
    changed = updated != current_source
    with open(target_path, "w") as f:
        f.write(updated)
    print(f"[Coding Agent] {'updated' if changed else 'no confident change made to'} {target_path}")
    return updated
