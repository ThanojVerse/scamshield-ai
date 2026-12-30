# ScamShield AI

An AI-powered scam detection web app that analyzes suspicious SMS, WhatsApp, or Email messages and uses shared memory to instantly warn users about previously reported scam patterns.

## Features
- **Heuristic Scam Analysis:** Detects phishing links, urgency tactics, and suspicious keywords (OTP, KYC, blocked account, etc.) with a 0–100 risk score.
- **Shared Memory Match:** Remembers reported scam patterns in `meko_shared_memory.json` (with optional Meko MCP Cloud sync) so other users get instant warnings when the same scam appears again.
- **Agent Decision Traces:** Logs every step taken by the Scanner, Analyzer, and Meko Memory agents.
- **Reset Controls:** One-click **Clear Memory** button to wipe stored patterns, traces, and UI state.

## Project Structure
- `app.py` – Flask backend and web interface
- `agents.py` – Keyword extraction, heuristic scoring, and shared memory matching logic
- `memory_store.py` – Local JSON cache and Meko MCP Cloud sync integration

## How to Run Locally
1. Install required packages:
   `pip install flask requests`
2. Start the server:
   `python app.py`
3. Open your browser and go to:
   `http://127.0.0.1:5000`

## Sample Test Messages (Try These)
Copy and paste these into the app to see how **ScamShield AI** scores them:

- **KYC / Bank Scam (High Risk):**
  `Alert: Your SBI account is suspended due to pending PAN verification. Click http://sbi-pan-fix.xyz immediately to avoid penalty.`
- **Lottery / UPI Scam (High Risk):**
  `Congratulations! You won Rs 50,000 in lucky draw. Send your UPI PIN or OTP to claim your prize urgently.`
- **Safe Normal Message (Low Risk):**
  `Hey, we are meeting at the college canteen at 4 PM today. See you there!`

## Security Note
Sensitive token files (`meko-token-scamshield.txt`) and `__pycache__/` are excluded via `.gitignore`.