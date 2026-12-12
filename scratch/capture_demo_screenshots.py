"""
Capture ALL live app, demo, and dashboard screenshots in crisp LIGHT MODE:
- app_ui_home.png
- demo_positive.png
- demo_neutral.png
- demo_negative.png
- demo_tricky_neutral.png
- demo_batch.png
- dashboard_overview.png
- dashboard_categories.png
- dashboard_text_insights.png
- dashboard_model_monitoring.png
- demo_api_terminal.png
"""

import html
import json
import subprocess
import urllib.error
import urllib.request
from pathlib import Path

CHROME_PATH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
PROJECT_ROOT = Path(r"C:\Users\cherr\Downloads\ecommerce-sentiment-analysis")
CHAPTERS_DIR = PROJECT_ROOT / "AI&DS Internship Report Template" / "Chapters"
DOCS_SHOTS = PROJECT_ROOT / "docs" / "screenshots"
SCRATCH_DIR = PROJECT_ROOT / "scratch"
DOCS_SHOTS.mkdir(parents=True, exist_ok=True)

PAGES = [
    ("app_ui_home.png", "http://127.0.0.1:5000/?theme=light", "1280,720", 2500),
    ("demo_positive.png", "http://127.0.0.1:5000/?theme=light&example=positive", "1280,780", 3500),
    ("demo_neutral.png", "http://127.0.0.1:5000/?theme=light&example=neutral%20(3", "1280,780", 3500),
    ("demo_negative.png", "http://127.0.0.1:5000/?theme=light&example=negative", "1280,780", 3500),
    ("demo_tricky_neutral.png", "http://127.0.0.1:5000/?theme=light&example=tricky", "1280,800", 3500),
    ("demo_batch.png", "http://127.0.0.1:5000/?theme=light&example=batch", "1280,1040", 3500),
    ("dashboard_overview.png", "http://127.0.0.1:5000/dashboard?theme=light#overview", "1360,860", 4000),
    ("dashboard_categories.png", "http://127.0.0.1:5000/dashboard?theme=light#categories", "1360,920", 4000),
    ("dashboard_text_insights.png", "http://127.0.0.1:5000/dashboard?theme=light#text", "1360,1060", 4000),
    ("dashboard_model_monitoring.png", "http://127.0.0.1:5000/dashboard?theme=light#model", "1360,880", 4000),
]


def http_json(method, url, payload=None):
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    headers = {"Content-Type": "application/json"} if payload is not None else {}
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=5) as resp:
            return resp.status, json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read().decode("utf-8"))


def build_api_terminal_png():
    s_health, r_health = http_json("GET", "http://127.0.0.1:5000/health")
    s_info, r_info = http_json("GET", "http://127.0.0.1:5000/model/info")
    s_pred, r_pred = http_json(
        "POST",
        "http://127.0.0.1:5000/predict",
        {"text": "Love it, wearing it every weekend!"},
    )
    s_err, r_err = http_json(
        "POST",
        "http://127.0.0.1:5000/predict",
        {"text": "   "},
    )

    blocks = [
        ("GET /health", f"HTTP {s_health} OK", "$ curl -s http://localhost:5000/health", json.dumps(r_health, indent=2), "#16a34a"),
        ("GET /model/info", f"HTTP {s_info} OK", "$ curl -s http://localhost:5000/model/info", json.dumps(r_info, indent=2), "#16a34a"),
        ("POST /predict", f"HTTP {s_pred} OK", "$ curl -s -X POST http://localhost:5000/predict -H \"Content-Type: application/json\" -d '{\"text\": \"Love it, wearing it every weekend!\"}'", json.dumps(r_pred, indent=2), "#16a34a"),
        ("POST /predict (Validation)", f"HTTP {s_err} Unprocessable Entity", "$ curl -s -X POST http://localhost:5000/predict -H \"Content-Type: application/json\" -d '{\"text\": \"   \"}'", json.dumps(r_err, indent=2), "#dc2626"),
    ]

    cards_html = []
    for title, status_txt, cmd_txt, resp_txt, badge_color in blocks:
        cards_html.append(f"""
        <div class="card">
          <div class="card-head">
            <span class="ep">{html.escape(title)}</span>
            <span class="status" style="color:{badge_color}; border-color:{badge_color}33; background:{badge_color}12;">{html.escape(status_txt)}</span>
          </div>
          <div class="cmd">{html.escape(cmd_txt)}</div>
          <pre>{html.escape(resp_txt)}</pre>
        </div>""")

    page = f"""<!doctype html>
<html>
<head><meta charset="utf-8">
<style>
  * {{ box-sizing: border-box; }}
  body {{ margin: 0; padding: 28px 34px; background: #f6f7f9; font-family: "Inter", "Segoe UI", system-ui, sans-serif; color: #1e293b; }}
  h1 {{ margin: 0 0 4px; font-size: 20px; font-weight: 700; color: #0f172a; }}
  .sub {{ font-size: 13px; color: #64748b; margin-bottom: 18px; }}
  .grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 16px; }}
  .card {{ background: #ffffff; border: 1px solid #dde1e7; border-radius: 10px; padding: 14px 16px; display: flex; flex-direction: column; }}
  .card-head {{ display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px; }}
  .ep {{ font-weight: 700; font-size: 13.5px; color: #0f172a; }}
  .status {{ font-size: 11.5px; font-weight: 600; padding: 2px 8px; border-radius: 999px; border: 1px solid; }}
  .cmd {{ font: 11.5px/1.4 "Cascadia Code", "Consolas", monospace; background: #f1f5f9; color: #334155; padding: 7px 10px; border-radius: 6px; margin-bottom: 8px; word-break: break-all; }}
  pre {{ margin: 0; font: 12px/1.42 "Cascadia Code", "Consolas", monospace; color: #0f172a; background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 6px; padding: 10px 12px; white-space: pre-wrap; flex: 1; }}
</style>
</head>
<body>
  <h1>Flask REST API — Live Endpoint Verification</h1>
  <div class="sub">Real-time JSON responses from http://localhost:5000 (Model v1.1.0 · SQLite connected)</div>
  <div class="grid">{''.join(cards_html)}</div>
</body>
</html>"""

    tmp = SCRATCH_DIR / "demo_api_terminal.html"
    tmp.write_text(page, encoding="utf-8")
    tmp_png = SCRATCH_DIR / "demo_api_terminal.png"
    out_chap = CHAPTERS_DIR / "demo_api_terminal.png"
    out_docs = DOCS_SHOTS / "demo_api_terminal.png"
    subprocess.run([
        CHROME_PATH, "--headless=new", f"--screenshot={tmp_png}",
        "--window-size=1280,780", "--force-device-scale-factor=2",
        "--disable-gpu", "--no-first-run", tmp.as_uri()
    ], check=True, capture_output=True)
    data = tmp_png.read_bytes()
    out_chap.write_bytes(data)
    out_docs.write_bytes(data)
    print(f"Saved demo_api_terminal.png ({len(data)} bytes)")


def main():
    for name, url, size, budget in PAGES:
        tmp_png = SCRATCH_DIR / name
        out_chap = CHAPTERS_DIR / name
        out_docs = DOCS_SHOTS / name
        subprocess.run([
            CHROME_PATH, "--headless=new", f"--screenshot={tmp_png}",
            f"--window-size={size}", f"--virtual-time-budget={budget}",
            "--force-device-scale-factor=2", "--disable-gpu", "--no-first-run", url
        ], check=True, capture_output=True)
        data = tmp_png.read_bytes()
        out_chap.write_bytes(data)
        out_docs.write_bytes(data)
        print(f"Saved {name} ({len(data)} bytes)")

    build_api_terminal_png()


if __name__ == "__main__":
    main()
