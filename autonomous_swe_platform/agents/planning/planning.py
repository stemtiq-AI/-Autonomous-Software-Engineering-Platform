"""Planning Agent: turns a Jira ticket into a concrete implementation plan."""
from llm_client import USE_MOCK, call_json

def _heuristic_plan(ticket):
    return {
        "ticket": ticket["key"],
        "target_file": ticket.get("file_hint") or "calc.py",
        "approach": f"Implement the change described in {ticket['key']}: {ticket['summary']}",
        "steps": ["locate target file", "implement function per description",
                  "run existing tests", "review diff", "open PR"],
    }

def _llm_plan(ticket):
    system = ('Plan the code change for this ticket. Respond ONLY as JSON: '
               '{"ticket": "...", "target_file": "...", "approach": "...", "steps": ["..."]}')
    return call_json(system, str(ticket))

def plan(ticket: dict) -> dict:
    result = _heuristic_plan(ticket) if USE_MOCK else _llm_plan(ticket)
    print(f"[Planning Agent] target={result['target_file']} approach={result['approach']}")
    return result
