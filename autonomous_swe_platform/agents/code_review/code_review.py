"""Code Review Agent: checks the diff against basic quality heuristics and
gives an approve/request-changes verdict. Mock mode uses simple static
checks; real mode uses the LLM for genuine code review."""
from llm_client import USE_MOCK, call_json

def _heuristic_review(original, updated, test_result):
    comments = []
    if not test_result["passed"]:
        comments.append("Tests are failing — cannot approve until they pass.")
    if updated == original:
        comments.append("No code change was detected — nothing to review.")
    if "def " in updated and '"""' not in updated.split("def ")[-1][:80] and updated != original:
        comments.append("New function has no docstring — consider adding one (non-blocking).")
    verdict = "approved" if test_result["passed"] and updated != original and not any(
        "cannot approve" in c for c in comments) else "changes_requested"
    print(f"[Code Review Agent] verdict={verdict}, {len(comments)} comment(s)")
    return {"verdict": verdict, "comments": comments}

def _llm_review(original, updated, test_result):
    system = ('Review this code diff. Respond ONLY as JSON: '
               '{"verdict": "approved|changes_requested", "comments": ["..."]}')
    user = f"Original:\n{original}\n\nUpdated:\n{updated}\n\nTest result: {test_result}"
    return call_json(system, user)

def review(original: str, updated: str, test_result: dict) -> dict:
    return _heuristic_review(original, updated, test_result) if USE_MOCK else _llm_review(original, updated, test_result)
