# Planning Agent

**Role:** First stage. Converts a Jira ticket (fetched via the Atlassian
integration) into a concrete implementation plan.

**Input:** ticket dict `{"key","summary","description","file_hint"}`
**Output:**
```json
{"ticket": "PROJ-101", "target_file": "calc.py", "approach": "...",
 "steps": ["locate target file","implement function per description","run existing tests","review diff","open PR"]}
```

**Modes**
- `SWE_MOCK=1` (default): fixed plan shape — this workflow has one repeatable
  shape (locate → implement → test → review → PR).
- `SWE_MOCK=0`: LLM call, useful once tickets vary in scope/complexity.

**File:** `planning.py`
