from .base import WeatherStrategy

class RainyWeatherStrategy(WeatherStrategy):
    def get_activities(self, preferences):
        activities = [
            {"name": "HouseWork", "type": "indoor", "priority": 1},
            {"name": "Studying", "type": "productive", "priority": 2},
            {"name": "Movie", "type": "relax", "priority": 3}
        ]
        avoids = set(preferences.get("avoid_types", []))
        activities = [a for a in activities if a["type"] not in avoids]
        return activities
