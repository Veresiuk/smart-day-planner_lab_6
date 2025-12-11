import httpx
from app.core.logger import logger

class WeatherAPI:
    BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

    def __init__(self, api_key: str):
        self.api_key = api_key

    async def get_weather(self, city: str):
        if not self.api_key:
            logger.warning("OPENWEATHER_API_KEY not set. Returning 'unknown'.")
            return {"condition": "unknown", "temp": None}
        params = {"q": city, "appid": self.api_key, "units": "metric"}
        try:
            async with httpx.AsyncClient(timeout=10) as client:
                r = await client.get(self.BASE_URL, params=params)
                r.raise_for_status()
                data = r.json()
                condition = data["weather"][0]["main"].lower()
                temp = data["main"]["temp"]
                logger.info(f"Weather fetched: {condition}, {temp}C for {city}")
                return {"condition": condition, "temp": temp, "raw": data}
        except Exception as e:
            logger.error(f"Failed to fetch weather: {e}")
            return {"condition": "unknown", "temp": None}
