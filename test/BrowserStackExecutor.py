from robot.libraries.BuiltIn import BuiltIn
import json

def _execute(payload):
    browser = BuiltIn().get_library_instance('Browser')
    browser.evaluate_javascript(None, f"_ => {{}}", arg=f"browserstack_executor: {json.dumps(payload)}")


# ── Session helpers ────────────────────────────────────────────

def SetStatus(status, reason):
    if status == 'PASS':
        _execute({"action": "setSessionStatus", "arguments": {"status": "passed", "reason": "Passed"}})
    else:
        _execute({"action": "setSessionStatus", "arguments": {"status": "failed", "reason": reason}})

def SetSessionName(name):
    _execute({"action": "setSessionName", "arguments": {"name": name}})
