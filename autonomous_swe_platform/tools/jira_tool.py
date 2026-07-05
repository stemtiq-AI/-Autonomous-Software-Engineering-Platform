"""Tool: Jira/Atlassian integration. Local mock ticket by default; uses the
real Jira REST API when JIRA_BASE_URL/JIRA_EMAIL/JIRA_TOKEN are all set."""
import os, json

MOCK_TICKETS = {
    "PROJ-101": {
        "key": "PROJ-101",
        "summary": "Add a subtract() function to calc.py",
        "description": "calc.py currently only has add(). We need a subtract(a, b) "
                        "function that returns a - b, matching the style of add(). "
                        "Tests already exist in test_calc.py expecting this function.",
        "file_hint": "calc.py",
    }
}

def fetch_ticket(ticket_key: str) -> dict:
    base, email, token = os.environ.get("JIRA_BASE_URL"), os.environ.get("JIRA_EMAIL"), os.environ.get("JIRA_TOKEN")
    if base and email and token:
        import urllib.request, base64
        auth = base64.b64encode(f"{email}:{token}".encode()).decode()
        req = urllib.request.Request(f"{base}/rest/api/3/issue/{ticket_key}",
                                      headers={"Authorization": f"Basic {auth}", "Accept": "application/json"})
        with urllib.request.urlopen(req) as resp:
            data = json.loads(resp.read())
        return {"key": ticket_key, "summary": data["fields"]["summary"],
                "description": str(data["fields"].get("description", "")), "file_hint": None}

    ticket = MOCK_TICKETS.get(ticket_key)
    if not ticket:
        raise ValueError(f"Unknown mock ticket '{ticket_key}'. Add it to MOCK_TICKETS or configure JIRA_* env vars.")
    return ticket
