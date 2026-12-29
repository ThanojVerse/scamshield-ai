\# ScamShield AI



An AI-powered scam detection web app that analyzes suspicious SMS, WhatsApp, or Email messages and uses shared memory to instantly warn users about previously reported scam patterns.



\## Features

\- \*\*Heuristic Scam Analysis:\*\* Detects phishing links, urgency tactics, and suspicious keywords (OTP, KYC, blocked account, etc.) with a 0–100 risk score.

\- \*\*Shared Memory Match:\*\* Remembers reported scam patterns in `meko\_shared\_memory.json` (with optional Meko MCP Cloud sync) so other users get instant warnings when the same scam appears again.

\- \*\*Agent Decision Traces:\*\* Logs every step taken by the Scanner, Analyzer, and Meko Memory agents.

\- \*\*Reset Controls:\*\* One-click \*\*Clear Memory\*\* button to wipe stored patterns, traces, and UI state.



\## Project Structure

\- `app.py` – Flask backend and web interface

\- `agents.py` – Keyword extraction, heuristic scoring, and shared memory matching logic

\- `memory\_store.py` – Local JSON cache and Meko MCP Cloud sync integration



\## How to Run Locally

1\. Install required packages:

&#x20;  `pip install flask requests`

2\. Start the server:

&#x20;  `python app.py`

3\. Open your browser and go to:

&#x20;  `http://127.0.0.1:5000`



\## Security Note

Sensitive token files (`meko-token-scamshield.txt`) and `\_\_pycache\_\_/` are excluded via `.gitignore`.

