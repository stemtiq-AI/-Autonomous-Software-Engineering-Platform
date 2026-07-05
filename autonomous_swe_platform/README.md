# Autonomous Software Engineering Platform

**Ecosystem this design pattern draws on:** Atlassian (Jira ticket source),
GitHub (pull requests), Microsoft (VS Code / Azure DevOps-style dev
workflows), Google (engineering-productivity tooling patterns). This
prototype implements the same shape with local tools so it's runnable with
zero external accounts.

AI that converts a Jira ticket into tested code and a pull request.

Pipeline: **Planning Agent → Coding Agent → Testing Agent → Code Review Agent**

## Quick start (zero setup, mock mode, sample repo + ticket included)
```bash
pip install -r requirements.txt
python cli.py PROJ-101 --repo sample_repo
```
The sample repo has a test expecting `subtract()`, which doesn't exist yet —
watch the agent implement it, pass the tests, get reviewed, and print a PR
draft (no `GITHUB_TOKEN` needed for the draft).

## Real Jira + GitHub
```bash
export JIRA_BASE_URL=https://yourcompany.atlassian.net
export JIRA_EMAIL=you@company.com
export JIRA_TOKEN=...
export GITHUB_TOKEN=ghp_...
python cli.py PROJ-101 --repo https://github.com/you/your-repo.git --repo-slug you/your-repo
```

## Real LLM reasoning (arbitrary tickets, not just the sample pattern)
```bash
export SWE_MOCK=0
export ANTHROPIC_API_KEY=sk-ant-...
```

## Agents
| Agent | Folder | Job |
|---|---|---|
| Planning | `agents/planning/` | turns the ticket into an implementation plan |
| Coding | `agents/coding/` | implements the change in the target file |
| Testing | `agents/testing/` | runs the test suite, reports pass/fail |
| Code Review | `agents/code_review/` | approve / request-changes gate before a PR is opened |

Each folder has its own `README.md` with exact input/output contracts.
Failing tests or an unapproved review **block PR creation** — this is
enforced in `orchestrator.py`, not just suggested.

## Files
```
autonomous_swe_platform/
├── cli.py / orchestrator.py / llm_client.py
├── agents/{planning,coding,testing,code_review}/*.py + README.md
├── tools/{jira_tool,github_tool}.py
└── sample_repo/            # add()-only repo + a test expecting subtract()
```
