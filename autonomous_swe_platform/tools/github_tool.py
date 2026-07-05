"""Tool: GitHub operations. `git` CLI for clone/branch/commit (real). PR
creation uses the GitHub REST API when GITHUB_TOKEN + repo slug are set;
otherwise prints a PR draft (safe zero-setup default)."""
import os, subprocess, json

def clone_repo(source: str, dest: str):
    if os.path.exists(dest):
        return dest
    if source.startswith("http") or source.endswith(".git"):
        subprocess.run(["git", "clone", source, dest], check=True)
    else:
        subprocess.run(["cp", "-r", source, dest], check=True)
    return dest

def create_branch(repo_path: str, branch: str):
    subprocess.run(["git", "-C", repo_path, "checkout", "-b", branch], check=False)

def commit_changes(repo_path: str, message: str):
    subprocess.run(["git", "-C", repo_path, "add", "-A"], check=False)
    subprocess.run(["git", "-C", repo_path, "commit", "-m", message], check=False)

def open_pr(repo_slug: str, branch: str, title: str, body: str):
    token = os.environ.get("GITHUB_TOKEN")
    if not token or not repo_slug:
        print(f"\n[GitHub Tool] No GITHUB_TOKEN/repo set — printing PR draft:\n\nTitle: {title}\n\n{body}\n")
        return {"status": "draft_only", "title": title, "body": body}
    import urllib.request
    url = f"https://api.github.com/repos/{repo_slug}/pulls"
    payload = json.dumps({"title": title, "head": branch, "base": "main", "body": body}).encode()
    req = urllib.request.Request(url, data=payload, method="POST", headers={
        "Authorization": f"token {token}", "Accept": "application/vnd.github+json"})
    with urllib.request.urlopen(req) as resp:
        return json.loads(resp.read())
