"""Fictional, offline access-policy simulation. No real authentication or enforcement."""
import json

def evaluate_access(*, active, mfa, role, app):
    # Example allowlist, not an enterprise authorization engine.
    allowed = {"employee": {"wiki"}, "admin": {"wiki", "admin-console"}}
    if active is not True:
        return {"decision": "deny", "reason": "inactive_or_unknown_identity"}
    if mfa is not True:
        return {"decision": "deny", "reason": "mfa_not_verified"}
    if not isinstance(role, str) or not isinstance(app, str):
        return {"decision": "deny", "reason": "invalid_request"}
    if app not in allowed.get(role, set()):
        return {"decision": "deny", "reason": "role_or_application_not_allowed"}
    return {"decision": "allow", "reason": "demo_policy_matched"}

if __name__ == "__main__":
    cases = [
        {"active": True, "mfa": True, "role": "employee", "app": "wiki"},
        {"active": True, "mfa": False, "role": "employee", "app": "wiki"},
        {"active": True, "mfa": True, "role": "employee", "app": "admin-console"},
    ]
    print(json.dumps({"notice": "Synthetic simulation only; no real authentication or enforcement.",
                      "results": [{"request": case, **evaluate_access(**case)} for case in cases]}, indent=2))
