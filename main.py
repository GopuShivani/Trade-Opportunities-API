from fastapi import FastAPI, Depends, HTTPException
from fastapi.responses import PlainTextResponse
import os

from auth import authenticate
from rate_limiter import rate_limit
from market_data import fetch_market_data
from ai_analysis import analyze_with_ai
from report_generator import generate_markdown

app = FastAPI()

@app.get("/analyze/{sector}", response_class=PlainTextResponse)
async def analyze_sector(
    sector: str,
    api_key: str = Depends(authenticate)
):
    try:
        rate_limit(api_key)

        data = fetch_market_data(sector)
        analysis = analyze_with_ai(sector, data)
        report_content = generate_markdown(sector, analysis)

        # --- SAFE DIRECTORY HANDLING ---
        base_dir = os.path.dirname(os.path.abspath(__file__))
        reports_dir = os.path.join(base_dir, "reports")

        if not os.path.exists(reports_dir):
            os.makedirs(reports_dir)

        file_path = os.path.join(
            reports_dir,
            f"{sector}_report.md"
        )

        with open(file_path, "w", encoding="utf-8") as f:
            f.write(report_content)

        return report_content

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )



