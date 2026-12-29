from datetime import datetime
import json
import os
import requests

MEMORY_FILE = "meko_shared_memory.json"

# --- REAL MEKO MCP CONFIG ---
MEKO_MCP_URL = "https://mcp.mekodata.ai/mcp"
MEKO_API_KEY = os.environ.get("MEKO_API_KEY", "").strip()


def _load_memory():
    if not os.path.exists(MEMORY_FILE):
        return {"scam_patterns": [], "decision_traces": []}
    try:
        with open(MEMORY_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            if not isinstance(data, dict):
                return {"scam_patterns": [], "decision_traces": []}
            data.setdefault("scam_patterns", [])
            data.setdefault("decision_traces", [])
            return data
    except (json.JSONDecodeError, OSError):
        return {"scam_patterns": [], "decision_traces": []}


def _save_memory(data):
    with open(MEMORY_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def _sync_to_meko(content, title="ScamShield Pattern"):
    """Meko MCP endpoint ki real-time ga memory push cheyadam."""
    if not MEKO_API_KEY or "PASTE_YOUR" in MEKO_API_KEY:
        return False, "API key not set (using local cache)"

    headers = {
        "Authorization": f"Bearer {MEKO_API_KEY}",
        "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream",
    }
    payload = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "tools/call",
        "params": {
            "name": "save_memory",
            "arguments": {
                "title": title,
                "content": content,
                "datapack": "scamshield",
            },
        },
    }
    try:
        res = requests.post(MEKO_MCP_URL, headers=headers, json=payload, timeout=10)
        if res.status_code == 200:
            return True, "Synced to Meko Cloud!"
        return False, f"Meko status {res.status_code}: {res.text[:120]}"
    except requests.exceptions.RequestException as e:
        return False, f"Meko sync error: {str(e)}"


def save_scam_pattern(user_name, message, keywords, tactic, risk_score):
    """Kotha scam pattern ni local cache + Real Meko Cloud lo save cheyadam."""
    data = _load_memory()
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    clean_keywords = [str(k).strip().lower() for k in (keywords or []) if str(k).strip()]

    entry = {
        "id": len(data["scam_patterns"]) + 1,
        "reported_by": user_name,
        "timestamp": ts,
        "sample_message": message,
        "keywords": clean_keywords,
        "tactic": tactic,
        "risk_score": risk_score,
    }
    data["scam_patterns"].append(entry)

    # Push to real Meko MCP Cloud
    summary = (
        f"Scam Tactic: {tactic}\n"
        f"Reported by: {user_name} at {ts}\n"
        f"Risk Score: {risk_score}/100\n"
        f"Keywords: {', '.join(clean_keywords)}\n"
        f"Sample Message: {message}"
    )
    _, sync_msg = _sync_to_meko(summary, title=f"ScamShield: {tactic}")

    data["decision_traces"].append({
        "time": ts,
        "agent": "Meko Memory Agent",
        "action": (
            f"Stored new scam pattern '{tactic}' reported by {user_name}. [{sync_msg}]"
        ),
    })
    _save_memory(data)
    return entry


def check_shared_memory(message):
    """Kotha message paatha scam pattern tho match avthundo check cheyadam."""
    data = _load_memory()
    msg_lower = (message or "").lower()

    for pattern in reversed(data["scam_patterns"]):
        matches = [kw for kw in pattern.get("keywords", []) if kw and kw in msg_lower]
        if len(matches) >= 2:
            return pattern, matches
    return None, []


def log_trace(agent_name, action):
    data = _load_memory()
    data["decision_traces"].append({
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "agent": agent_name,
        "action": action,
    })
    _save_memory(data)


def get_all_memory():
    return _load_memory()


def clear_memory():
    _save_memory({"scam_patterns": [], "decision_traces": []})