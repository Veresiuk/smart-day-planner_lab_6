from datetime import datetime
from app.core.logger import logger
from app.planner.strategies.sunny import SunnyWeatherStrategy
from app.planner.strategies.rainy import RainyWeatherStrategy
from app.planner.strategies.cloudy import CloudyWeatherStrategy
from app.planner.strategies.snowy import SnowyWeatherStrategy
from app.db.mongodb import db
import asyncio

class DayPlanner:
    def __init__(self, db_client, user_id, weather_station):
        self.db = db_client
        self.user_id = user_id
        self.weather_station = weather_station
        self.strategy = None

    def choose_strategy(self, condition: str):
        if condition is None:
            return CloudyWeatherStrategy()
        cond = condition.lower()
        if "sun" in cond or "clear" in cond:
            return SunnyWeatherStrategy()
        if "rain" in cond or "drizzle" in cond:
            return RainyWeatherStrategy()
        if "snow" in cond:
            return SnowyWeatherStrategy()
        return CloudyWeatherStrategy()

    def get_preferences(self):
        return asyncio.get_event_loop().run_until_complete(self._get_prefs())

    async def _get_prefs(self):
        prefs = await self.db.preferences.find_one({"user_id": self.user_id})
        if not prefs:
            return {}
        return prefs.get("preferences", {})

    def update(self, weather):
        logger.info(f"DayPlanner updating for user {self.user_id} with weather {weather}")
        try:
            strategy = self.choose_strategy(weather.get("condition") if weather else None)
            self.strategy = strategy
            # async call to build and save plan
            asyncio.create_task(self._build_and_save_plan(weather))
        except Exception as e:
            logger.error(f"Failed to update plan: {e}")

    async def _build_and_save_plan(self, weather):
        prefs = await self._get_prefs()
        activities = self.strategy.get_activities(prefs)
        plan = {
            "date": datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ"),
            "location": weather.get("city", "unknown") if weather else "unknown",
            "weather": weather,
            "activities": activities,
            "user_id": self.user_id
        }
        result = await self.db.plans.insert_one(plan)
        logger.info(f"Plan saved for {self.user_id}: {result.inserted_id}")
