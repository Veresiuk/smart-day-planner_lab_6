from fastapi import APIRouter, HTTPException, BackgroundTasks
from fastapi import Body
from typing import Dict
from app.db.mongodb import db
from app.core.logger import logger
from app.weather.weather_api import WeatherAPI
from app.core.config import settings
from app.weather.weather_station import WeatherStation
from app.planner.day_planner import DayPlanner

router = APIRouter()
# lightweight singletons — in real app inject them
weather_api = WeatherAPI(api_key=settings.OPENWEATHER_API_KEY)
weather_station = WeatherStation()
planners = {}

@router.get("/plan/{user_id}")
async def get_plan(user_id: str):
    doc = await db.plans.find_one({"user_id": user_id}, sort=[("date", -1)])
    if not doc:
        raise HTTPException(status_code=404, detail="Plan not found")
    return doc

@router.get("/plans")
async def list_plans(limit: int = 20):
    cursor = db.plans.find().sort("date", -1).limit(limit)
    return [p async for p in cursor]

@router.post("/preferences/{user_id}")
async def set_preferences(user_id: str, preferences: Dict = Body(...)):
    doc = {"user_id": user_id, "preferences": preferences}
    await db.preferences.update_one({"user_id": user_id}, {"$set": doc}, upsert=True)
    # create planner and attach observer if not exists
    if user_id not in planners:
        planners[user_id] = DayPlanner(db, user_id, weather_station)
        weather_station.add_observer(planners[user_id])
    return {"status": "ok"}

@router.post("/force_update")
async def force_update(background_tasks: BackgroundTasks, city: str = settings.CITY):
    # immediate fetch and notify
    async def do_fetch():
        new_weather = await weather_api.get_weather(city)
        new_weather["city"] = city
        weather_station.update_weather(new_weather)
    background_tasks.add_task(do_fetch)
    logger.info("Force update triggered")
    return {"status": "update_started"}
