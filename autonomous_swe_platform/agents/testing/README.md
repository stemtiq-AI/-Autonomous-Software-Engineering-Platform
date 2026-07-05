# Testing Agent

**Role:** Third stage. Runs the repo's test suite against the Coding
Agent's change and reports pass/fail with captured output.

**Input:** `repo_path`
**Output:** `{"passed": true, "stdout": "...", "stderr": "..."}`

**File:** `testing.py` — direct `pytest` subprocess call, no LLM involved.
Deliberately simple and faithful: it reports what actually happened, it
doesn't interpret or soften a failure.
