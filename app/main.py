from fastapi import FastAPI, Request, BackgroundTasks
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import asyncio
from app.core.config import settings
from app.core.logger import logger
from app.db.mongodb import db
from app.weather.weather_api import WeatherAPI
from app.weather.weather_station import WeatherStation
from app.tasks.scheduler import start_scheduler
from app.api.routes import router as api_router
from app.planner.day_planner import DayPlanner

app = FastAPI(title="Smart Day Planner")

app.include_router(api_router, prefix="/api")

templates = Jinja2Templates(directory="app/frontend/templates")
app.mount("/static", StaticFiles(directory="app/frontend/static"), name="static")

# singletons
weather_api = WeatherAPI(api_key=settings.OPENWEATHER_API_KEY)
weather_station = WeatherStation()
planners = {}  # user_id -> DayPlanner

@app.on_event("startup")
async def startup_event():
    logger.info("Starting up service...")
    # create a default planner for a demo user
    default_user = "demo_user"
    planners[default_user] = DayPlanner(db, default_user, weather_station)
    weather_station.add_observer(planners[default_user])
    # start background scheduler
    asyncio.create_task(start_scheduler(weather_api, weather_station, settings.CITY))
    logger.info("Scheduler started")

@app.get("/")
async def index(request: Request):
    user_id = request.query_params.get("user_id", "demo_user")
    plan = await db.plans.find_one({"user_id": user_id}, sort=[("date", -1)])
    weather = weather_station.current_weather or {"condition": "unknown"}
    return templates.TemplateResponse("index.html", {"request": request, "plan": plan, "weather": weather, "user_id": user_id})
