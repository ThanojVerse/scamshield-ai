import re
from memory_store import check_shared_memory, save_scam_pattern, log_trace

SCAM_KEYWORDS = [
    "otp", "kyc", "blocked", "suspended", "urgent", "verify", "link",
    "click", "winner", "lottery", "prize", "bank", "pan", "aadhaar",
    "refund", "upi", "pin", "password", "account", "expire", "immediately",
    "free", "offer", "claim", "police", "customs", "parcel", "arrest"
]

def extract_keywords(message):
    msg_lower = (message or "").lower()
    words = re.findall(r"[a-zA-Z0-9]+", msg_lower)
    found = [kw for kw in SCAM_KEYWORDS if kw in msg_lower]
    return list(dict.fromkeys(found))

def analyze_message(user_name, message):
    msg = (message or "").strip()
    if not msg:
        return {
            "status": "error",
            "message": "Please enter a message to analyze."
        }

    log_trace("Scanner Agent", f"Scanning message submitted by {user_name}.")

    # 1. Check Shared Memory (Meko pattern match)
    matched_pattern, matched_kws = check_shared_memory(msg)
    if matched_pattern:
        log_trace(
            "Memory Match Agent",
            f"Matched previous scam pattern #{matched_pattern['id']} ({matched_pattern['tactic']})."
        )
        return {
            "status": "scam_detected",
            "source": "Shared Memory Match",
            "tactic": matched_pattern["tactic"],
            "risk_score": max(85, matched_pattern.get("risk_score", 85)),
            "keywords": matched_kws,
            "advice": "Do NOT click any links or share OTP/PIN. Block and report the sender immediately."
        }

    # 2. Rule-based Keyword Analysis
    found_keywords = extract_keywords(msg)
    has_url = bool(re.search(r"(http[s]?://|www\.|bit\.ly|tinyurl)", msg.lower()))

    score = len(found_keywords) * 18
    if has_url:
        score += 25
    score = min(score, 98)

    if score >= 50:
        tactic = "Suspicious Link / Phishing" if has_url else "Urgency / Credential Scam"
        log_trace("Analyzer Agent", f"High risk detected ({score}/100). Tactic: {tactic}.")
        save_scam_pattern(user_name, msg, found_keywords, tactic, score)
        return {
            "status": "scam_detected",
            "source": "AI Heuristic Analyzer",
            "tactic": tactic,
            "risk_score": score,
            "keywords": found_keywords,
            "advice": "High risk scam detected. Saved to shared memory to protect others."
        }

    elif score >= 20:
        log_trace("Analyzer Agent", f"Moderate risk detected ({score}/100).")
        return {
            "status": "suspicious",
            "source": "AI Heuristic Analyzer",
            "tactic": "Potential Social Engineering",
            "risk_score": score,
            "keywords": found_keywords,
            "advice": "Be cautious. Verify the sender through official channels before acting."
        }

    else:
        log_trace("Analyzer Agent", f"Low risk ({score}/100). Message appears safe.")
        return {
            "status": "safe",
            "source": "AI Heuristic Analyzer",
            "tactic": "None Detected",
            "risk_score": score,
            "keywords": found_keywords,
            "advice": "This message looks safe, but always stay alert."
        }