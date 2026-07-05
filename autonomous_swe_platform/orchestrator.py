"""orchestrator.py — Planning -> Coding -> Testing -> Code Review -> (PR if approved)"""
import os
from tools import jira_tool, github_tool
from agents.planning import planning
from agents.coding import coding
from agents.testing import testing
from agents.code_review import code_review


def run(ticket_key: str, repo_source: str, repo_slug: str = "", workdir="workspace/repo"):
    ticket = jira_tool.fetch_ticket(ticket_key)
    print(f"[Jira/Atlassian] fetched {ticket['key']}: {ticket['summary']}")

    plan = planning.plan(ticket)

    github_tool.clone_repo(repo_source, workdir)
    target_path = os.path.join(workdir, plan["target_file"])
    with open(target_path) as f:
        original_source = f.read()

    updated_source = coding.implement(ticket, target_path)
    test_result = testing.run_tests(workdir)
    verdict = code_review.review(original_source, updated_source, test_result)

    print("\n" + "=" * 60)
    print(f"RESULT: {ticket['key']} — {verdict['verdict'].upper()}")
    print("=" * 60)
    for c in verdict["comments"]:
        print(" -", c)

    if verdict["verdict"] != "approved":
        print("\nNot opening a PR — changes requested above.")
        return {"status": "changes_requested", "verdict": verdict}

    branch = f"agent/{ticket['key'].lower()}"
    github_tool.create_branch(workdir, branch)
    github_tool.commit_changes(workdir, f"{ticket['key']}: {ticket['summary']}")
    body = (f"## {ticket['key']}: {ticket['summary']}\n\n**Plan:** {plan['approach']}\n\n"
            f"**Tests:** {'passed' if test_result['passed'] else 'failed'}\n\n"
            f"**Review:** {verdict['verdict']}\n\n_Opened by the Autonomous Software Engineering Platform._")
    pr = github_tool.open_pr(repo_slug, branch, f"{ticket['key']}: {ticket['summary']}", body)
    return {"status": "pr_opened", "pr": pr}
