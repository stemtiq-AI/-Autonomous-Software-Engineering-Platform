# Coding Agent

**Role:** Second stage. Implements the change described in the ticket
against the target file identified by the Planning Agent.

**Input:** `ticket` dict, `target_path` (file to modify)
**Output:** the file's updated source (also written to disk)

**Modes**
- `SWE_MOCK=1` (default): pattern-matches simple "function X that returns Y"
  style descriptions (matches the included sample ticket) and appends the
  function in the existing file's style. Honestly returns the file
  unchanged if it can't confidently parse the request — it does not guess.
- `SWE_MOCK=0`: LLM writes the full updated file for arbitrary tickets.

**File:** `coding.py`
