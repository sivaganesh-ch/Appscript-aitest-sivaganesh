import httpx

async def fetch_market_news(sector: str):
    query = f"India {sector} market news"
    async with httpx.AsyncClient() as client:
        response = await client.get(
            "https://duckduckgo.com/?q=" + query + "&format=json"
        )
    return response.text[:2000]
