import asyncio
from app.core.logger import logger

async def start_scheduler(weather_api, weather_station, city):
    while True:
        try:
            new_weather = await weather_api.get_weather(city)
            # attach city for record
            new_weather["city"] = city
            weather_station.update_weather(new_weather)
        except Exception as e:
            logger.error(f"Scheduler fetch error: {e}")
        await asyncio.sleep(1800)  # 30 minutes
