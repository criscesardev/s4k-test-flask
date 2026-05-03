"""S4K Tools Flask test app — same visual as the Node.js test, served via Flask.

Run locally: gunicorn app:app -b 0.0.0.0:3000
Deploy via S4K Tools: domain + this repo + start_command 'gunicorn app:app -b 0.0.0.0:$PORT'.
"""
import os
import platform
import time
from flask import Flask

app = Flask(__name__)
STARTED_AT = time.time()

HTML = """<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>App Python de prueba — S4K Stream</title>
<style>
  :root {{
    --s4k-primary: #7C3AED;
    --s4k-primary-2: #a855f7;
    --bg: #0f0f23;
    --bg-elev: #1a1a3e;
    --text: #f3f4f6;
    --muted: #9ca3af;
  }}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{ height: 100%; }}
  body {{
    font-family: -apple-system, BlinkMacSystemFont, "Inter", "Segoe UI", sans-serif;
    background: radial-gradient(at 20% 0%, #2a1065 0%, transparent 50%),
                radial-gradient(at 80% 100%, #1e1b4b 0%, transparent 50%),
                var(--bg);
    color: var(--text);
    display: flex; align-items: center; justify-content: center;
    min-height: 100vh; padding: 24px;
  }}
  .card {{
    max-width: 540px; width: 100%;
    background: rgba(26, 26, 62, 0.7);
    backdrop-filter: blur(20px);
    border: 1px solid rgba(124, 58, 237, 0.3);
    border-radius: 24px; padding: 40px; text-align: center;
    box-shadow: 0 20px 60px rgba(0,0,0,0.5);
  }}
  .badge {{
    display: inline-flex; align-items: center; gap: 8px;
    background: rgba(16, 185, 129, 0.15); color: #10b981;
    padding: 6px 14px; border-radius: 999px;
    font-size: 13px; font-weight: 600; margin-bottom: 24px;
  }}
  .badge::before {{
    content: ""; width: 8px; height: 8px;
    background: #10b981; border-radius: 50%;
    animation: pulse 2s infinite;
  }}
  @keyframes pulse {{ 0%,100% {{ opacity: 1; }} 50% {{ opacity: 0.4; }} }}
  .logo {{
    font-size: 28px; font-weight: 800; letter-spacing: -0.02em;
    background: linear-gradient(135deg, var(--s4k-primary), var(--s4k-primary-2));
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    background-clip: text; margin-bottom: 12px;
  }}
  h1 {{ font-size: 30px; font-weight: 700; margin-bottom: 12px; line-height: 1.2; }}
  p.lead {{ color: var(--muted); font-size: 15px; line-height: 1.6; margin-bottom: 28px; }}
  .info-grid {{
    display: grid; grid-template-columns: 1fr 1fr; gap: 12px;
    text-align: left; margin-top: 24px;
  }}
  .info {{
    background: rgba(0,0,0,0.25);
    border: 1px solid rgba(255,255,255,0.05);
    padding: 12px 16px; border-radius: 12px;
  }}
  .info .k {{
    font-size: 11px; color: var(--muted);
    text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 4px;
  }}
  .info .v {{ font-size: 14px; font-weight: 600; color: var(--text); word-break: break-all; }}
  .footer {{
    margin-top: 32px; padding-top: 20px;
    border-top: 1px solid rgba(255,255,255,0.05);
    color: var(--muted); font-size: 12px;
  }}
  .footer a {{ color: var(--s4k-primary-2); text-decoration: none; }}
  .footer a:hover {{ text-decoration: underline; }}
  .icon {{
    font-size: 56px; margin-bottom: 16px;
    filter: drop-shadow(0 4px 24px rgba(124, 58, 237, 0.6));
  }}
</style>
</head>
<body>
  <main class="card">
    <div class="icon">🐍</div>
    <span class="badge">App Python online</span>
    <div class="logo">S4K Stream</div>
    <h1>App Python de prueba</h1>
    <p class="lead">
      Esta app <strong>Flask</strong> fue desplegada por <strong>S4K Tools</strong>
      directamente desde GitHub. Cloné el repo, instalé pyenv + Python {python_version},
      creé un venv, instalé requirements, lancé gunicorn con PM2 y configuré el
      reverse proxy de OpenLiteSpeed — todo automático.
    </p>
    <div class="info-grid">
      <div class="info">
        <div class="k">Framework</div>
        <div class="v">Flask {flask_version}</div>
      </div>
      <div class="info">
        <div class="k">Python</div>
        <div class="v">{python_version}</div>
      </div>
      <div class="info">
        <div class="k">Internal port</div>
        <div class="v">{port}</div>
      </div>
      <div class="info">
        <div class="k">Uptime</div>
        <div class="v">{uptime}</div>
      </div>
    </div>
    <div class="footer">
      Powered by <a href="https://s4kstream.com" target="_blank" rel="noopener">S4K Stream Hosting</a>
      · Deploy via S4K Tools
    </div>
  </main>
</body>
</html>"""


@app.route("/")
def index():
    import flask
    uptime_s = int(time.time() - STARTED_AT)
    m, s = divmod(uptime_s, 60)
    return HTML.format(
        python_version=platform.python_version(),
        flask_version=flask.__version__,
        port=os.environ.get("PORT", "?"),
        uptime=f"{m}m {s}s",
    )


@app.route("/health")
def health():
    return {"ok": True, "uptime_s": int(time.time() - STARTED_AT)}
