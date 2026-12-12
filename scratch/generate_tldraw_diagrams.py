"""
Generate valid .tldr (tldraw) diagram files AND razor-sharp tldraw-styled PNG exports
via Chrome headless (2x DPI) matching docs/architecture.png's visual design.
"""

import json
import subprocess
from pathlib import Path

PROJECT_ROOT = Path(r"C:\Users\cherr\Downloads\ecommerce-sentiment-analysis")
DOCS_DIR = PROJECT_ROOT / "docs"
CHAPTERS_DIR = PROJECT_ROOT / "AI&DS Internship Report Template" / "Chapters"
SCRATCH_DIR = PROJECT_ROOT / "scratch"
CHROME_PATH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"


def make_tldr_doc(title, subtitle, columns, footer_title, footer_text, stack_text):
    """Build a valid tldrawFileFormatVersion=1 JSON structure matching docs/architecture.tldr."""
    records = [
        {"x": 0, "y": 0, "lastActivityTimestamp": 0, "meta": {}, "id": "pointer:pointer", "typeName": "pointer"},
        {"meta": {}, "id": "page:page", "name": "Page 1", "index": "a1", "typeName": "page"},
        {"gridSize": 10, "name": "", "meta": {}, "id": "document:document", "typeName": "document"},
        {
            "followingUserId": None, "opacityForNextShape": 1, "stylesForNextShape": {},
            "brush": None, "scribbles": [], "cursor": {"type": "default", "rotation": 0},
            "isFocusMode": False, "exportBackground": True, "isDebugMode": False,
            "isToolLocked": False, "screenBounds": {"x": 0, "y": 0, "w": 1600, "h": 900},
            "insets": [False, False, False, False], "zoomBrush": None, "isGridMode": False,
            "isPenMode": False, "chatMessage": "", "isChatting": False,
            "highlightedUserIds": [], "isFocused": True, "devicePixelRatio": 1,
            "isCoarsePointer": False, "isHoveringCanvas": None, "openMenus": [],
            "isChangingStyle": False, "isReadonly": False, "meta": {},
            "duplicateProps": None, "id": "instance:instance",
            "currentPageId": "page:page", "typeName": "instance"
        },
        {
            "editingShapeId": None, "croppingShapeId": None, "selectedShapeIds": [],
            "hoveredShapeId": None, "erasingShapeIds": [], "hintingShapeIds": [],
            "focusedGroupId": None, "meta": {}, "id": "instance_page_state:page:page",
            "pageId": "page:page", "typeName": "instance_page_state"
        },
        {"x": 80, "y": 240, "z": 0.6, "meta": {}, "id": "camera:page:page", "typeName": "camera"},
        {
            "x": 0, "y": -140, "rotation": 0, "isLocked": False, "opacity": 1, "meta": {},
            "id": "shape:title", "type": "text", "parentId": "page:page", "index": "a1",
            "props": {
                "color": "black", "size": "xl", "w": 8, "font": "sans", "textAlign": "start",
                "autoSize": True, "scale": 1,
                "richText": {"type": "doc", "content": [{"type": "paragraph", "content": [{"type": "text", "text": title}]}]}
            }
        },
        {
            "x": 0, "y": -85, "rotation": 0, "isLocked": False, "opacity": 1, "meta": {},
            "id": "shape:subtitle", "type": "text", "parentId": "page:page", "index": "a2",
            "props": {
                "color": "grey", "size": "m", "w": 8, "font": "sans", "textAlign": "start",
                "autoSize": True, "scale": 1,
                "richText": {"type": "doc", "content": [{"type": "paragraph", "content": [{"type": "text", "text": subtitle}]}]}
            }
        }
    ]

    idx = 3
    for c_i, col in enumerate(columns):
        x_base = c_i * 440
        col_id = f"shape:col_{c_i}"
        records.append({
            "x": x_base, "y": 0, "rotation": 0, "isLocked": False, "opacity": 1, "meta": {},
            "id": col_id, "type": "geo", "parentId": "page:page", "index": f"b{idx:03d}",
            "props": {
                "w": 340, "h": 520, "geo": "rectangle", "dash": "solid", "growY": 0, "url": "",
                "scale": 1, "color": col["tldr_color"], "labelColor": "black", "fill": "semi",
                "size": "m", "font": "sans", "align": "middle", "verticalAlign": "start",
                "richText": {
                    "type": "doc",
                    "content": [
                        {"type": "paragraph", "content": [{"type": "text", "text": col["header"], "marks": [{"type": "bold"}]}]},
                        {"type": "paragraph", "content": [{"type": "text", "text": col["sub"]}]}
                    ]
                }
            }
        })
        idx += 1

        for b_i, box in enumerate(col["boxes"]):
            y_pos = 95 + b_i * 140
            content = [{"type": "paragraph", "content": [{"type": "text", "text": box["title"], "marks": [{"type": "bold"}]}]}]
            for line in box["lines"]:
                content.append({"type": "paragraph", "content": [{"type": "text", "text": line}]})
            records.append({
                "x": x_base + 20, "y": y_pos, "rotation": 0, "isLocked": False, "opacity": 1, "meta": {},
                "id": f"shape:box_{c_i}_{b_i}", "type": "geo", "parentId": "page:page", "index": f"b{idx:03d}",
                "props": {
                    "w": 300, "h": 110, "geo": "rectangle", "dash": "solid", "growY": 0, "url": "",
                    "scale": 1, "color": col["tldr_color"], "labelColor": "black", "fill": "solid",
                    "size": "s", "font": "sans", "align": "middle", "verticalAlign": "middle",
                    "richText": {"type": "doc", "content": content}
                }
            })
            idx += 1

    total_w = max(340, (len(columns) - 1) * 440 + 340)
    records.append({
        "x": 0, "y": 580, "rotation": 0, "isLocked": False, "opacity": 1, "meta": {},
        "id": "shape:footer", "type": "geo", "parentId": "page:page", "index": f"b{idx:03d}",
        "props": {
            "w": total_w, "h": 85, "geo": "rectangle", "dash": "dashed", "growY": 0, "url": "",
            "scale": 1, "color": "grey", "labelColor": "black", "fill": "solid",
            "size": "s", "font": "sans", "align": "middle", "verticalAlign": "middle",
            "richText": {
                "type": "doc",
                "content": [
                    {"type": "paragraph", "content": [{"type": "text", "text": footer_title, "marks": [{"type": "bold"}]}]},
                    {"type": "paragraph", "content": [{"type": "text", "text": footer_text}]}
                ]
            }
        }
    })
    idx += 1
    records.append({
        "x": 0, "y": 690, "rotation": 0, "isLocked": False, "opacity": 1, "meta": {},
        "id": "shape:stack", "type": "text", "parentId": "page:page", "index": f"b{idx:03d}",
        "props": {
            "color": "grey", "size": "s", "w": 8, "font": "sans", "textAlign": "start",
            "autoSize": True, "scale": 1,
            "richText": {"type": "doc", "content": [{"type": "paragraph", "content": [{"type": "text", "text": stack_text}]}]}
        }
    })

    return {
        "tldrawFileFormatVersion": 1,
        "schema": {
            "schemaVersion": 2,
            "sequences": {
                "com.tldraw.store": 4, "com.tldraw.asset": 1, "com.tldraw.camera": 1,
                "com.tldraw.document": 2, "com.tldraw.instance": 25,
                "com.tldraw.instance_page_state": 5, "com.tldraw.page": 1,
                "com.tldraw.instance_presence": 6, "com.tldraw.pointer": 1,
                "com.tldraw.shape": 4, "com.tldraw.shape.text": 3, "com.tldraw.shape.geo": 10,
                "com.tldraw.shape.arrow": 6, "com.tldraw.binding.arrow": 1
            }
        },
        "records": records
    }


COLOR_PALETTE = {
    "violet": {"border": "#ae3ec9", "bg": "#fdf6ff", "card": "#f3d9fa"},
    "light-blue": {"border": "#339af0", "bg": "#f4faff", "card": "#d0ebff"},
    "blue": {"border": "#4c6ef5", "bg": "#f5f7ff", "card": "#dbe4ff"},
    "green": {"border": "#12b886", "bg": "#f2fbf8", "card": "#c3fae8"},
    "orange": {"border": "#f76707", "bg": "#fff8f3", "card": "#ffe8cc"},
}


def render_tldraw_html_to_png(spec, png_path, width=1520, height=780):
    """Render a tldraw-authentic HTML/SVG canvas and screenshot via Chrome headless."""
    cols_html = []
    for i, col in enumerate(spec["columns"]):
        pal = COLOR_PALETTE[col["tldr_color"]]
        boxes_html = []
        for b_i, box in enumerate(col["boxes"]):
            lines_html = "".join(f"<div class='line'>{ln}</div>" for ln in box["lines"])
            arrow_down = "<div class='arrow-down'>↓</div>" if b_i < len(col["boxes"]) - 1 else ""
            boxes_html.append(f"""
                <div class="box" style="border-color:{pal['border']}; background:{pal['card']};">
                    <div class="box-title">{box['title']}</div>
                    {lines_html}
                </div>
                {arrow_down}
            """)
        arrow_right = ""
        if i < len(spec["columns"]) - 1:
            lbl = spec["flow_labels"][i] if i < len(spec.get("flow_labels", [])) else ""
            arrow_right = f"""
                <div class="flow-conn">
                    <div class="flow-label">{lbl}</div>
                    <div class="flow-arrow">──▶</div>
                </div>
            """
        cols_html.append(f"""
            <div class="col" style="border-color:{pal['border']}; background:{pal['bg']};">
                <div class="col-header">{col['header']}</div>
                <div class="col-sub">{col['sub']}</div>
                <div class="boxes">{''.join(boxes_html)}</div>
            </div>
            {arrow_right}
        """)

    html = f"""<!doctype html>
<html>
<head>
<meta charset="utf-8">
<style>
  * {{ box-sizing: border-box; }}
  body {{
    margin: 0; padding: 36px 44px;
    background: #f8f9fa;
    font-family: "Inter", "Segoe UI", system-ui, -apple-system, sans-serif;
    color: #1e293b;
  }}
  h1 {{ margin: 0 0 4px; font-size: 26px; font-weight: 700; color: #0f172a; letter-spacing: -0.02em; }}
  .subtitle {{ font-size: 14px; color: #64748b; margin-bottom: 26px; }}
  .pipeline {{
    display: flex; align-items: stretch; justify-content: space-between; gap: 6px;
  }}
  .col {{
    flex: 1; border: 2px solid; border-radius: 4px; padding: 14px 14px 18px;
    display: flex; flex-direction: column;
  }}
  .col-header {{ text-align: center; font-weight: 700; font-size: 15px; color: #0f172a; }}
  .col-sub {{ text-align: center; font-size: 13px; color: #475569; margin-bottom: 14px; }}
  .boxes {{ display: flex; flex-direction: column; align-items: stretch; flex: 1; justify-content: space-between; }}
  .box {{
    border: 1.8px solid; border-radius: 3px; padding: 14px 12px;
    text-align: center; min-height: 92px;
    display: flex; flex-direction: column; justify-content: center;
  }}
  .box-title {{ font-weight: 700; font-size: 13.5px; color: #0f172a; margin-bottom: 3px; }}
  .line {{ font-size: 12px; color: #334155; line-height: 1.38; }}
  .arrow-down {{ text-align: center; color: #94a3b8; font-size: 16px; line-height: 1.1; margin: 4px 0; }}
  .flow-conn {{
    display: flex; flex-direction: column; align-items: center; justify-content: center;
    padding: 0 2px; min-width: 68px;
  }}
  .flow-label {{ font-size: 11.5px; color: #475569; font-weight: 500; margin-bottom: 2px; text-align: center; }}
  .flow-arrow {{ font-size: 15px; color: #94a3b8; letter-spacing: -2px; }}
  .footer {{
    margin-top: 24px; border: 1.8px dashed #94a3b8; background: #f1f5f9;
    border-radius: 4px; padding: 14px 20px; text-align: center;
  }}
  .footer-title {{ font-weight: 700; font-size: 13.5px; color: #1e293b; margin-bottom: 4px; }}
  .footer-text {{ font-size: 12.5px; color: #475569; }}
  .stack {{ margin-top: 14px; font-size: 12px; color: #64748b; }}
</style>
</head>
<body>
  <h1>{spec['title']}</h1>
  <div class="subtitle">{spec['subtitle']}</div>
  <div class="pipeline">{''.join(cols_html)}</div>
  <div class="footer">
    <div class="footer-title">{spec['footer_title']}</div>
    <div class="footer-text">{spec['footer_text']}</div>
  </div>
  <div class="stack">{spec['stack_text']}</div>
</body>
</html>"""

    tmp_html = SCRATCH_DIR / f"{png_path.stem}.html"
    tmp_html.write_text(html, encoding="utf-8")

    cmd = [
        CHROME_PATH,
        "--headless=new",
        f"--screenshot={png_path}",
        f"--window-size={width},{height}",
        "--force-device-scale-factor=2",
        "--disable-gpu",
        "--no-first-run",
        tmp_html.as_uri(),
    ]
    subprocess.run(cmd, check=True, capture_output=True)


DIAGRAMS = [
    {
        "name": "ml_pipeline",
        "title": "NLP & Machine Learning Training Pipeline",
        "subtitle": "Deterministic training, negation-preserving preprocessing, stratified 5-fold CV, and model selection",
        "flow_labels": ["cleaned", "tokens", "features", "winner"],
        "footer_title": "Reproducibility & Acceptance Gates (Seed = 42)",
        "footer_text": "Test Macro-F1 >= 0.65 (Passed: 0.6602)  ·  Beats Baseline (+0.0065)  ·  Minority Recall >= 0.30 (Passed: 60.39%)  ·  Artifact < 100 MB (2.77 MB)",
        "stack_text": "Implemented in src/data/split.py · src/features/text.py · src/models/train.py · src/models/tune.py · src/models/evaluate.py",
        "columns": [
            {
                "header": "1 · Data & Split", "sub": "22,640 clean reviews", "tldr_color": "violet",
                "boxes": [
                    {"title": "Ingestion & Cleaning", "lines": ["23,486 raw -> 22,640 valid", "drop 845 empty + 1 duplicate"]},
                    {"title": "Label Derivation", "lines": ["1–2★ Negative (10.47%)", "3★ Neutral (12.47%)", "4–5★ Positive (77.06%)"]},
                    {"title": "Stratified 70/15/15 Split", "lines": ["Train: 15,848 · Val: 3,396", "Test: 3,396 (touched once)"]},
                ]
            },
            {
                "header": "2 · Text Preprocessing", "sub": "custom sklearn transformer", "tldr_color": "light-blue",
                "boxes": [
                    {"title": "Normalize & Clean", "lines": ["lowercase · strip URLs/HTML", "expand contractions (didn't)"]},
                    {"title": "Negation Retention", "lines": ["keep not, no, never, n't", "prevents polarity inversion"]},
                    {"title": "WordNet Lemmatization", "lines": ["NLTK punkt tokenization", "base dictionary lemmas"]},
                ]
            },
            {
                "header": "3 · Vectorization", "sub": "sparse matrix features", "tldr_color": "blue",
                "boxes": [
                    {"title": "Bag-of-Words (1–2 grams)", "lines": ["CountVectorizer (min_df=3)", "max 50,000 n-gram features"]},
                    {"title": "TF-IDF Vectorizer", "lines": ["sublinear TF scaling", "L2 norm regularization"]},
                    {"title": "TruncatedSVD (50)", "lines": ["dense LSA projection", "for HistGradientBoosting"]},
                ]
            },
            {
                "header": "4 · Tune & Select", "sub": "stratified 5-fold CV", "tldr_color": "green",
                "boxes": [
                    {"title": "Candidate Models", "lines": ["MultinomialNB · LogisticReg", "RandomForest · HistGradBoost"]},
                    {"title": "Hyperparameter Search", "lines": ["GridSearchCV / RandomSearch", "balanced class weights"]},
                    {"title": "Validation Gate", "lines": ["Tuned MNB (α=0.5, BoW)", "Val Macro-F1: 0.6595"]},
                ]
            },
            {
                "header": "5 · Evaluate & Export", "sub": "active v1.1.0 artifact", "tldr_color": "orange",
                "boxes": [
                    {"title": "Test Evaluation", "lines": ["Macro-F1: 0.6602 · Acc: 82.89%", "Neg Recall: 60.39%"]},
                    {"title": "Fairness & Themes", "lines": ["ETH-04 dept/age audit", "K-Means (k=5) negative themes"]},
                    {"title": "Single Pipeline Artifact", "lines": ["models/v1.1.0/model.joblib", "metadata.json + model_runs DB"]},
                ]
            }
        ]
    },
    {
        "name": "database_schema",
        "title": "Relational Database Schema & Reporting Views",
        "subtitle": "ANSI-compliant SQLite persistence layer decoupling raw reviews, model registry, and audit predictions",
        "flow_labels": ["foreign keys", "SQL views", "BI exports"],
        "footer_title": "Database Integrity & Automation",
        "footer_text": "Idempotent ingestion  ·  CHECK constraints on ratings (1–5) & labels  ·  Indexed on review_id, model_version, sentiment  ·  make export refreshes Power BI",
        "stack_text": "Implemented in src/db/schema.sql · src/db/repository.py · data/sentiment.db · reports/exports/*.csv",
        "columns": [
            {
                "header": "1 · Core Tables", "sub": "normalized entities", "tldr_color": "violet",
                "boxes": [
                    {"title": "TABLE: reviews", "lines": ["PK id · clothing_id · age", "review_text · rating (1–5)", "true_label · dept · class_name"]},
                    {"title": "TABLE: model_runs", "lines": ["PK model_version (v1.1.0)", "algorithm · parameters_json", "metrics_json · is_active"]},
                    {"title": "TABLE: predictions", "lines": ["PK id · FK review_id", "FK model_version · label", "probs (neg/neu/pos) · source"]},
                ]
            },
            {
                "header": "2 · Summary Views", "sub": "vw_* KPI aggregations", "tldr_color": "light-blue",
                "boxes": [
                    {"title": "vw_sentiment_summary", "lines": ["total reviews & label counts", "overall positive/negative %"]},
                    {"title": "vw_sentiment_by_department", "lines": ["department & class breakdown", "avg rating · % negative"]},
                    {"title": "vw_department_kpis", "lines": ["recommendation rate %", "department health metrics"]},
                ]
            },
            {
                "header": "3 · Audit & Telemetry Views", "sub": "quality & drift tracking", "tldr_color": "green",
                "boxes": [
                    {"title": "vw_rating_vs_predicted", "lines": ["1–5 star rating cross-tab", "vs predicted sentiment label"]},
                    {"title": "vw_low_confidence_reviews", "lines": ["confidence < 0.60 filter", "human review triage queue"]},
                    {"title": "vw_model_run_history & API", "lines": ["F1 history across versions", "daily API traffic & latency"]},
                ]
            },
            {
                "header": "4 · Analytics Outputs", "sub": "zero-driver BI & live web", "tldr_color": "orange",
                "boxes": [
                    {"title": "CSV Exports (7 files)", "lines": ["reports/exports/*.csv", "deterministic make export"]},
                    {"title": "Power BI Desktop", "lines": ["4-page .pbix executive suite", "DAX measures + custom theme"]},
                    {"title": "Live Web Dashboard", "lines": ["GET /dashboard/data", "reads SQL views in real time"]},
                ]
            }
        ]
    },
    {
        "name": "api_architecture",
        "title": "Flask REST API & Serving Architecture",
        "subtitle": "Low-latency production inference service with privacy-preserving logging and validation contracts",
        "flow_labels": ["HTTP JSON", "validated", "in-memory", "persisted"],
        "footer_title": "Operational SLAs & Ethical Safeguards (API.md & ETHICS.md)",
        "footer_text": "p50 Latency: ~24 ms · p95 Latency: ~134 ms (< 200 ms gate)  ·  ETH-02: Zero review text or PII in server logs  ·  73%+ pytest coverage",
        "stack_text": "Implemented in src/api/app.py · src/api/schemas.py · src/models/predict.py · src/api/static/",
        "columns": [
            {
                "header": "1 · Clients & UI", "sub": "consumers on port 5000", "tldr_color": "violet",
                "boxes": [
                    {"title": "Single-Page Web UI (/)", "lines": ["live review analyzer", "real test-set demo chips"]},
                    {"title": "Web Dashboard (/dashboard)", "lines": ["4 interactive analytics pages", "department filter & search"]},
                    {"title": "REST API Clients", "lines": ["curl / Python / services", "JSON over HTTP/WSGI"]},
                ]
            },
            {
                "header": "2 · Middleware & Validation", "sub": "schemas.py & hooks", "tldr_color": "light-blue",
                "boxes": [
                    {"title": "Request Profiler", "lines": ["before/after request timing", "injects X-Model-Version header"]},
                    {"title": "ETH-02 Privacy Logger", "lines": ["logs method, path, status, ms", "NEVER logs review text"]},
                    {"title": "Payload Validation", "lines": ["1 MB cap (HTTP 413)", "non-empty · batch ≤ 100 (422)"]},
                ]
            },
            {
                "header": "3 · Endpoints & Model", "sub": "ModelService singleton", "tldr_color": "blue",
                "boxes": [
                    {"title": "POST /predict & /batch", "lines": ["single & vectorized scoring", "returns label + 3 probs"]},
                    {"title": "GET /health & /model/info", "lines": ["DB connectivity check", "active v1.1.0 metrics"]},
                    {"title": "In-Memory Pipeline", "lines": ["loaded once at startup", "predict_proba() in ~24 ms"]},
                ]
            },
            {
                "header": "4 · Persistence", "sub": "audit & live stats", "tldr_color": "green",
                "boxes": [
                    {"title": "Prediction Audit Log", "lines": ["persists every inference", "tagged source='api'"]},
                    {"title": "GET /reviews & /stats", "lines": ["paginated DB inspection", "live SQL view summaries"]},
                    {"title": "Gunicorn WSGI Ready", "lines": ["get_wsgi_app() factory", "fail-fast startup checks"]},
                ]
            }
        ]
    }
]


def main():
    for d in DIAGRAMS:
        tldr_data = make_tldr_doc(
            d["title"], d["subtitle"], d["columns"],
            d["footer_title"], d["footer_text"], d["stack_text"]
        )
        tldr_json = json.dumps(tldr_data, separators=(",", ":"))
        for folder in (DOCS_DIR, CHAPTERS_DIR):
            (folder / f"{d['name']}.tldr").write_text(tldr_json, encoding="utf-8")

        png_docs = DOCS_DIR / f"{d['name']}.png"
        png_chap = CHAPTERS_DIR / f"{d['name']}.png"
        render_tldraw_html_to_png(d, png_docs)
        png_chap.write_bytes(png_docs.read_bytes())
        print(f"Generated {d['name']}.tldr and {d['name']}.png ({png_docs.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
