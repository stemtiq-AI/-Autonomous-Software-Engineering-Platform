"""Testing Agent: runs the repo's test suite after the Coding Agent's
change and reports pass/fail with captured output."""
import subprocess

def run_tests(repo_path: str) -> dict:
    result = subprocess.run(["python3", "-m", "pytest", "-q"], cwd=repo_path, capture_output=True, text=True)
    passed = result.returncode == 0
    print(f"[Testing Agent] tests {'PASSED' if passed else 'FAILED'}")
    return {"passed": passed, "stdout": result.stdout, "stderr": result.stderr}
