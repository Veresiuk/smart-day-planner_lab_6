from pydantic import BaseModel
from typing import List, Dict, Any

class Activity(BaseModel):
    name: str
    type: str
    priority: int = 1

class Plan(BaseModel):
    date: str
    location: str
    weather: Dict[str, Any]
    activities: List[Activity]
    user_id: str

class Preferences(BaseModel):
    preferred_types: List[str] = []
    avoid_types: List[str] = []
    working_hours: Dict[str, int] = {"start": 9, "end": 17}
    weekend_mode: bool = False
