from .base import WeatherStrategy

class CloudyWeatherStrategy(WeatherStrategy):
    def get_activities(self, preferences):
        activities = [
            {"name": "Museum", "type": "indoor", "priority": 2},
            {"name": "Cafe", "type": "social", "priority": 3},
            {"name": "Reading", "type": "productive", "priority": 1}
        ]
        avoids = set(preferences.get("avoid_types", []))
        return [a for a in activities if a["type"] not in avoids]
