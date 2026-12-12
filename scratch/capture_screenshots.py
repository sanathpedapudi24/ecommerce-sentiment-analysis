"""
Capture high-resolution screenshots for all application views:
1. app_ui_home.png
2. app_single_prediction.png
3. app_batch_prediction.png
4. dashboard_overview.png
5. dashboard_categories.png
6. dashboard_text_insights.png
7. dashboard_model_monitoring.png
"""

import subprocess
import time
from pathlib import Path

CHROME_PATH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
TARGET_DIR = Path(r"C:\Users\cherr\Downloads\ecommerce-sentiment-analysis\AI&DS Internship Report Template\Chapters")
DOCS_SCREENSHOTS = Path(r"C:\Users\cherr\Downloads\ecommerce-sentiment-analysis\docs\screenshots")
TARGET_DIR.mkdir(parents=True, exist_ok=True)
DOCS_SCREENSHOTS.mkdir(parents=True, exist_ok=True)

SCREENSHOTS = [
    {
        "name": "app_ui_home.png",
        "url": "http://127.0.0.1:5000/",
        "size": "1280,800",
        "budget": 2000
    },
    {
        "name": "app_single_prediction.png",
        "url": "http://127.0.0.1:5000/?example=positive",
        "size": "1280,920",
        "budget": 3000
    },
    {
        "name": "app_batch_prediction.png",
        "url": "http://127.0.0.1:5000/?example=batch",
        "size": "1280,1050",
        "budget": 3500
    },
    {
        "name": "dashboard_overview.png",
        "url": "http://127.0.0.1:5000/dashboard#overview",
        "size": "1360,950",
        "budget": 4000
    },
    {
        "name": "dashboard_categories.png",
        "url": "http://127.0.0.1:5000/dashboard#categories",
        "size": "1360,950",
        "budget": 4000
    },
    {
        "name": "dashboard_text_insights.png",
        "url": "http://127.0.0.1:5000/dashboard#text",
        "size": "1360,1050",
        "budget": 4000
    },
    {
        "name": "dashboard_model_monitoring.png",
        "url": "http://127.0.0.1:5000/dashboard#model",
        "size": "1360,950",
        "budget": 4000
    }
]

def capture():
    for item in SCREENSHOTS:
        out_file = TARGET_DIR / item["name"]
        docs_file = DOCS_SCREENSHOTS / item["name"]
        cmd = [
            CHROME_PATH,
            "--headless=new",
            f"--screenshot={out_file}",
            f"--window-size={item['size']}",
            f"--virtual-time-budget={item['budget']}",
            "--disable-gpu",
            "--no-first-run",
            item["url"]
        ]
        print(f"Capturing {item['name']} from {item['url']}...")
        res = subprocess.run(cmd, capture_output=True, text=True)
        if out_file.exists():
            docs_file.write_bytes(out_file.read_bytes())
            print(f"  Saved {item['name']} ({out_file.stat().st_size} bytes)")
        else:
            print(f"  Failed to capture {item['name']}")
    print("Done capturing all screenshots!")

if __name__ == "__main__":
    capture()
