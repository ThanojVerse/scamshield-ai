import os
from flask import Flask, request, jsonify, render_template_string
from agents import analyze_message
from memory_store import get_all_memory, clear_memory

app = Flask(__name__)

HTML_PAGE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="google-site-verification" content="on-NL2aEG8ruQ7eHEK6vMy3WILhm1_j9UQvbZLhvEOM" />
    <meta name="description" content="ScamShield AI - Analyze suspicious SMS, WhatsApp, or Email messages instantly with shared memory scam detection.">
    <title>ScamShield AI</title>
    <style>
        body { font-family: Arial, sans-serif; background: #0f172a; color: #f8fafc; max-width: 750px; margin: 40px auto; padding: 20px; }
        h1 { color: #38bdf8; }
        input, textarea { width: 100%; padding: 10px; margin: 8px 0 16px; border-radius: 6px; border: 1px solid #334155; background: #1e293b; color: #fff; box-sizing: border-box; }
        button { padding: 10px 18px; border: none; border-radius: 6px; cursor: pointer; font-weight: bold; }
        .btn-scan { background: #38bdf8; color: #0f172a; }
        .btn-clear { background: #ef4444; color: #fff; margin-left: 10px; }
        .card { background: #1e293b; padding: 16px; border-radius: 8px; margin-top: 20px; border: 1px solid #334155; }
        .danger { color: #f87171; }
        .warn { color: #facc15; }
        .safe { color: #4ade80; }
        pre { white-space: pre-wrap; font-size: 13px; color: #cbd5e1; }
    </style>
</head>
<body>
    <h1>ScamShield AI</h1>
    <p>Check suspicious SMS, WhatsApp, or Email messages instantly.</p>

    <div class="card">
        <label>Your Name</label>
        <input id="user_name" placeholder="e.g. Thanoj" value="Anonymous">
        <label>Suspicious Message</label>
        <textarea id="message" rows="4" placeholder="Paste the message here..."></textarea>
        <button class="btn-scan" onclick="scanMessage()">Analyze Message</button>
        <button class="btn-clear" onclick="resetMemory()">Clear Memory</button>
    </div>

    <div id="result" class="card" style="display:none;"></div>
    <div id="memory" class="card">
        <h3>Shared Memory & Agent Traces</h3>
        <pre id="memoryData">Loading...</pre>
    </div>

    <script>
        async function loadMemory() {
            const res = await fetch('/memory');
            const data = await res.json();
            document.getElementById('memoryData').textContent = JSON.stringify(data, null, 2);
        }

        async function scanMessage() {
            const user_name = document.getElementById('user_name').value || 'Anonymous';
            const message = document.getElementById('message').value;
            const res = await fetch('/analyze', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ user_name, message })
            });
            const data = await res.json();
            const box = document.getElementById('result');
            box.style.display = 'block';

            let cls = data.status === 'scam_detected' ? 'danger' : (data.status === 'suspicious' ? 'warn' : 'safe');
            box.innerHTML = `
                <h3 class="${cls}">Status: ${data.status.toUpperCase()}</h3>
                <p><strong>Risk Score:</strong> ${data.risk_score ?? '-'} / 100</p>
                <p><strong>Tactic:</strong> ${data.tactic ?? '-'}</p>
                <p><strong>Source:</strong> ${data.source ?? '-'}</p>
                <p><strong>Keywords:</strong> ${(data.keywords || []).join(', ') || 'None'}</p>
                <p><strong>Advice:</strong> ${data.advice || data.message || ''}</p>
            `;
            loadMemory();
        }

        async function resetMemory() {
            await fetch('/clear', { method: 'POST' });
            document.getElementById('result').style.display = 'none';
            document.getElementById('message').value = '';
            loadMemory();
        }

        loadMemory();
    </script>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML_PAGE)

@app.route("/analyze", methods=["POST"])
def analyze():
    body = request.get_json(silent=True) or {}
    user_name = body.get("user_name", "Anonymous")
    message = body.get("message", "")
    result = analyze_message(user_name, message)
    return jsonify(result)

@app.route("/memory", methods=["GET"])
def memory():
    return jsonify(get_all_memory())

@app.route("/clear", methods=["POST"])
def clear():
    clear_memory()
    return jsonify({"status": "cleared"})

@app.route("/googlefcd393dc446a70fc.html")
def google_verify():
    return "google-site-verification: googlefcd393dc446a70fc.html"

@app.route("/robots.txt")
def robots_txt():
    return "User-agent: *\nAllow: /\n", 200, {"Content-Type": "text/plain"}

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)