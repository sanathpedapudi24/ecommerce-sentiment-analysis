"""
Generates PROJECT_AI_AGENT_DUMP.md: an exhaustive, AI-agent-ready single-file
knowledge dump containing every configuration, specification, report, source file,
test, notebook cell, model metadata, and LaTeX report file in the repository.
"""

import json
from pathlib import Path

ROOT = Path(r"C:\Users\cherr\Downloads\ecommerce-sentiment-analysis")
OUT_FILE = ROOT / "PROJECT_AI_AGENT_DUMP.md"

LANG_MAP = {
    ".py": "python",
    ".sql": "sql",
    ".yaml": "yaml",
    ".yml": "yaml",
    ".toml": "toml",
    ".json": "json",
    ".html": "html",
    ".ps1": "powershell",
    ".tex": "latex",
    ".md": "markdown",
    ".sh": "bash",
}


def fence_for(content: str) -> str:
    """Return a backtick fence longer than any backtick run inside content."""
    longest = 3
    cur = 0
    for ch in content:
        if ch == "`":
            cur += 1
            if cur > longest:
                longest = cur
        else:
            cur = 0
    return "`" * (longest + 1)


def add_file(out: list[str], rel_path: str, lang: str | None = None):
    p = ROOT / rel_path
    if not p.exists():
        out.append(f"### `{rel_path}` (MISSING)\n")
        return
    content = p.read_text(encoding="utf-8", errors="replace")
    if lang is None:
        if p.name == "Makefile":
            lang = "makefile"
        else:
            lang = LANG_MAP.get(p.suffix.lower(), "text")
    f = fence_for(content)
    lines = content.count("\n") + (1 if content and not content.endswith("\n") else 0)
    out.append(f"### `{rel_path}` ({lines} lines, {p.stat().st_size:,} bytes)\n")
    out.append(f"{f}{lang}\n{content.rstrip()}\n{f}\n")


def add_notebook(out: list[str], rel_path: str):
    p = ROOT / rel_path
    if not p.exists():
        return
    nb = json.loads(p.read_text(encoding="utf-8"))
    cells = nb.get("cells", [])
    out.append(f"### `{rel_path}` ({len(cells)} cells, {p.stat().st_size:,} bytes)\n")
    for idx, cell in enumerate(cells, 1):
        ctype = cell.get("cell_type", "code")
        src = "".join(cell.get("source", [])).rstrip()
        if not src:
            continue
        if ctype == "markdown":
            out.append(f"#### Cell {idx} (Markdown)\n\n{src}\n")
        else:
            f = fence_for(src)
            out.append(f"#### Cell {idx} (Python)\n{f}python\n{src}\n{f}\n")


def main():
    out: list[str] = []

    # ------------------------------------------------------------------
    # HEADER & AI-AGENT EXECUTIVE BRIEFING
    # ------------------------------------------------------------------
    out.append("""# Complete Project Knowledge Dump (AI-Agent Context)

> **Purpose**: Exhaustive, zero-omission single-file reference of the **Customer Sentiment Analysis & Reporting for E-Commerce** repository—covering architecture, specifications, exact source code (line-for-line), database schema, REST API, tests, model metadata, notebooks, Power BI guide, and the B.Tech AI&DS Internship Report.

## 0. AI-Agent Quick-Reference Map

- **Repository Root**: `C:\\Users\\cherr\\Downloads\\ecommerce-sentiment-analysis`
- **Python Version**: `3.11` (managed via `uv` + `pyproject.toml` + `uv.lock`)
- **Active Model**: `v1.1.0` — Tuned `MultinomialNB(alpha=0.5, fit_prior=True)` with `CountVectorizer(ngram_range=(1, 2))` inside a single `sklearn.pipeline.Pipeline` (`models/v1.1.0/model.joblib`, `2,909,061` bytes / `2.77 MB`).
- **Dataset**: Women's E-Commerce Clothing Reviews (`data/raw/reviews.csv`): `23,486` raw rows → `22,640` clean rows (dropped `845` empty `Review Text` + `1` duplicate).
  - Class mapping: `1–2★ → negative` (`2,370`, `10.47%`), `3★ → neutral` (`2,823`, `12.47%`), `4–5★ → positive` (`17,447`, `77.06%`).
  - Stratified split (`SEED=42`): `70%` train (`15,848`), `15%` val (`3,396`), `15%` test (`3,396`).
- **Test Performance (`v1.1.0`)**: Test Macro-F1 `0.6602` (gate `>= 0.65`, beats untuned baseline `0.6537`), Test Accuracy `0.8289`, Weighted-F1 `0.8346`, Negative Recall `0.6039` (gate `>= 0.30`).
- **Database**: SQLite at `data/sentiment.db` (`src/db/schema.sql`), 4 tables (`reviews`, `predictions`, `model_runs`, `schema_migrations`) + 7 reporting views (`vw_sentiment_overview`, `vw_sentiment_by_department`, `vw_rating_vs_predicted`, `vw_top_terms`, `vw_negative_reviews`, `vw_model_performance`, `vw_api_usage`).
- **Serving**: Flask 3.0 REST API (`src/api/app.py`, port `5000`), single-page UI (`/`), 4-page live dashboard (`/dashboard`), JSON endpoints (`/health`, `/model/info`, `/predict`, `/predict/batch`, `/reviews`, `/stats`, `/dashboard/data`). Latency `p50 ~ 24 ms`, `p95 ~ 134 ms`. Logs never store review text (`ETH-02`).
- **Internship Report**: `AI&DS Internship Report Template/` (compiled to `main.pdf`, 56 pages, 0 Overfull warnings), authored for CSE (AI&DS) batch `238W1A5445` (Neeraja Ch), `238W1A5446` (Sanath P), `238W1A5447` (Charan Sai Ponnada).

---
""")

    # ------------------------------------------------------------------
    # SECTION 1: CONFIGURATION, BUILD & CI
    # ------------------------------------------------------------------
    out.append("## 1. Configuration, Environment & CI/CD Files\n")
    for rel in [
        ".python-version",
        "pyproject.toml",
        "config.yaml",
        "Makefile",
        "make.ps1",
        ".gitignore",
        ".github/workflows/ci.yml",
        ".claude/launch.json",
    ]:
        add_file(out, rel)

    # ------------------------------------------------------------------
    # SECTION 2: PROJECT SPECIFICATIONS & DOCUMENTATION
    # ------------------------------------------------------------------
    out.append("\n---\n\n## 2. Project Specifications & Documentation\n")
    for rel in [
        "README.md",
        "REQUIREMENTS.md",
        "DATA.md",
        "ML_PIPELINE.md",
        "DATABASE.md",
        "API.md",
        "DASHBOARD.md",
        "MLOPS.md",
        "ETHICS.md",
        "ARCHITECTURE.md",
        "TESTING.md",
        "ROADMAP.md",
        "DEMO.md",
    ]:
        add_file(out, rel)

    # ------------------------------------------------------------------
    # SECTION 3: GENERATED REPORTS, BI THEME & MODEL TELEMETRY
    # ------------------------------------------------------------------
    out.append("\n---\n\n## 3. Generated Reports, Power BI Guide & Model Telemetry\n")
    for rel in [
        "reports/data_quality.md",
        "reports/evaluation.md",
        "reports/themes.md",
        "reports/powerbi_guide.md",
        "reports/theme.json",
        "models/v1.0.0/metadata.json",
        "models/v1.0.0/metrics.json",
        "models/v1.1.0/metadata.json",
        "models/v1.1.0/metrics.json",
    ]:
        add_file(out, rel)

    # ------------------------------------------------------------------
    # SECTION 4: COMPLETE SOURCE CODE (src/)
    # ------------------------------------------------------------------
    out.append("\n---\n\n## 4. Complete Source Code (`src/`)\n")
    src_files = sorted(
        str(p.relative_to(ROOT)).replace("\\", "/")
        for p in (ROOT / "src").rglob("*")
        if p.is_file() and "__pycache__" not in p.parts
    )
    for rel in src_files:
        add_file(out, rel)

    # ------------------------------------------------------------------
    # SECTION 5: COMPLETE TEST SUITE (tests/)
    # ------------------------------------------------------------------
    out.append("\n---\n\n## 5. Complete Test Suite (`tests/`)\n")
    test_files = sorted(
        str(p.relative_to(ROOT)).replace("\\", "/")
        for p in (ROOT / "tests").rglob("*")
        if p.is_file() and "__pycache__" not in p.parts
    )
    for rel in test_files:
        add_file(out, rel)

    # ------------------------------------------------------------------
    # SECTION 6: JUPYTER NOTEBOOKS (notebooks/)
    # ------------------------------------------------------------------
    out.append("\n---\n\n## 6. Jupyter Notebooks (`notebooks/`)\n")
    for rel in [
        "notebooks/01_eda.ipynb",
        "notebooks/02_modeling.ipynb",
        "notebooks/00_complete_project.ipynb",
    ]:
        add_notebook(out, rel)

    # ------------------------------------------------------------------
    # SECTION 7: B.TECH AI&DS INTERNSHIP REPORT (LaTeX + README)
    # ------------------------------------------------------------------
    out.append("\n---\n\n## 7. B.Tech AI&DS Internship Report (`AI&DS Internship Report Template/`)\n")
    report_dir = ROOT / "AI&DS Internship Report Template"
    report_text_files = [
        "AI&DS Internship Report Template/README.md",
        "AI&DS Internship Report Template/main.tex",
        "AI&DS Internship Report Template/Header/titlepage.tex",
        "AI&DS Internship Report Template/Header/certificate.tex",
        "AI&DS Internship Report Template/Header/declaration.tex",
        "AI&DS Internship Report Template/Header/acknowledgement.tex",
        "AI&DS Internship Report Template/Header/intern_cert.tex",
        "AI&DS Internship Report Template/Header/company_profile.tex",
        "AI&DS Internship Report Template/Header/Abstract.tex",
        "AI&DS Internship Report Template/Header/symbol.tex",
        "AI&DS Internship Report Template/Chapters/cloudfoundations.tex",
        "AI&DS Internship Report Template/Chapters/Cloud Architecting.tex",
        "AI&DS Internship Report Template/Chapters/references.tex",
    ]
    for rel in report_text_files:
        add_file(out, rel)

    # ------------------------------------------------------------------
    # SECTION 8: VISUAL DIAGRAMS, SCREENSHOTS & DATA EXPORTS MANIFEST
    # ------------------------------------------------------------------
    out.append("\n---\n\n## 8. Diagrams, Screenshots, Data & Binary Assets Manifest\n")
    out.append("All non-text/large binary assets, tldraw sources, screenshots, and CSV exports in the repository:\n\n")
    out.append("| Path | Size (Bytes) | Category |\n|---|---:|---|\n")
    skip_dirs = {".venv", "__pycache__", ".ruff_cache", ".git", "scratch", "AI&ML Internship Report Template"}
    for p in sorted(ROOT.rglob("*")):
        if not p.is_file() or any(part in skip_dirs for part in p.parts):
            continue
        rel = str(p.relative_to(ROOT)).replace("\\", "/")
        ext = p.suffix.lower()
        if ext in {".png", ".jpg", ".jpeg", ".pdf", ".zip", ".db", ".joblib", ".pbix", ".xlsx", ".csv", ".tldr", ".drawio", ".lock"}:
            cat = {
                ".tldr": "tldraw editable diagram",
                ".drawio": "draw.io XML diagram",
                ".png": "figure / screenshot",
                ".jpg": "image asset",
                ".jpeg": "image asset",
                ".pdf": "compiled PDF / one-pager",
                ".zip": "report archive",
                ".db": "SQLite database",
                ".joblib": "serialized sklearn Pipeline",
                ".pbix": "Power BI layout scaffold",
                ".xlsx": "Power BI Excel bundle",
                ".csv": "data / SQL export CSV",
                ".lock": "uv dependency lockfile",
            }.get(ext, "asset")
            out.append(f"| `{rel}` | {p.stat().st_size:,} | {cat} |\n")

    final_text = "\n".join(out)
    OUT_FILE.write_text(final_text, encoding="utf-8")
    print(f"Wrote {OUT_FILE} ({len(final_text):,} chars, {final_text.count(chr(10)):,} lines)")


if __name__ == "__main__":
    main()
