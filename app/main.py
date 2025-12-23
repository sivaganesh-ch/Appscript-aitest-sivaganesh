
from fastapi import FastAPI, Depends, HTTPException
from auth import get_current_user, create_token
from rate_limiter import rate_limit
from services.search import fetch_market_news
from services.ai_analysis import analyze_sector
from services.report import generate_markdown
from schemas import SectorInput

app = FastAPI(title="Trade Opportunities API")

@app.post("/login")
def login():
    token = create_token({"user": "guest"})
    return {"access_token": token, "token_type": "bearer"}

@app.get("/")
async def get_m():
  return "Welcome"

@app.get("/analyze/{sector}")
async def analyze_sector_api(
    sector: str,
    user: dict = Depends(get_current_user),
    _: None = Depends(rate_limit)
):
    news = await fetch_market_news(sector)
    analysis = await analyze_sector(sector, news)
    report = generate_markdown(sector, analysis)
    return {"report": report}
