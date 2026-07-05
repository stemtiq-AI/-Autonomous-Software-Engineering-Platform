import os, re, json

USE_MOCK = os.environ.get("SWE_MOCK", "1") == "1"
MODEL = os.environ.get("ANTHROPIC_MODEL", "claude-sonnet-5")
_client = None

def _real():
    global _client
    if _client is None:
        from anthropic import Anthropic
        _client = Anthropic()
    return _client

def call_json(system, user):
    if USE_MOCK:
        raise RuntimeError("call_json used in mock mode; use heuristic path instead")
    resp = _real().messages.create(model=MODEL, max_tokens=2000, system=system,
                                    messages=[{"role": "user", "content": user}])
    text = "".join(b.text for b in resp.content if b.type == "text").strip()
    text = re.sub(r"^```(json)?|```$", "", text, flags=re.MULTILINE).strip()
    return json.loads(text)
