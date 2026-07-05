import argparse
import orchestrator

def main():
    p = argparse.ArgumentParser(description="Autonomous Software Engineering Platform")
    p.add_argument("ticket", help='Jira ticket key, e.g. "PROJ-101"')
    p.add_argument("--repo", required=True, help="local path or git URL to clone")
    p.add_argument("--repo-slug", default="", help='"owner/repo" for opening a real PR (needs GITHUB_TOKEN)')
    args = p.parse_args()
    orchestrator.run(args.ticket, args.repo, args.repo_slug)

if __name__ == "__main__":
    main()
