# Code Review Agent

**Role:** Fourth and final stage. Reviews the Coding Agent's diff against
the Testing Agent's result and gives an approve / request-changes verdict
with comments — the gate before a PR is opened.

**Input:** `original` source, `updated` source, `test_result` (from Testing Agent)
**Output:** `{"verdict": "approved", "comments": ["..."]}`

**Hard rule (mock mode):** failing tests always block approval — the agent
cannot be talked into approving a change with failing tests. A no-op change
(identical source) is also never approved, since there's nothing to review.

**File:** `code_review.py` — mock mode is static-check based; real mode
(`SWE_MOCK=0`) delegates to the LLM for substantive code review.
