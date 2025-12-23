
import os
import httpx

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

async def analyze_sector(sector, content):
    prompt = f"""
    Analyze the Indian {sector} sector and identify trade opportunities,
    risks, and outlook.
    Data:
    {content}
    """

    async with httpx.AsyncClient() as client:
        response = await client.post(
            "https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent",
            params={"key": GEMINI_API_KEY},
            json={"contents": [{"parts": [{"text": prompt}]}]}
        )
    return response.json()["candidates"][0]["content"]["parts"][0]["text"]
