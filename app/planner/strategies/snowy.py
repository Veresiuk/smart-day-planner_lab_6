from .base import WeatherStrategy

class SnowyWeatherStrategy(WeatherStrategy):
    def get_activities(self, preferences):
        activities = [
            {"name": "Skiing", "type": "outdoor", "priority": 1},
            {"name": "Baking", "type": "indoor", "priority": 2},
            {"name": "BoardGames", "type": "social", "priority": 3}
        ]
        avoids = set(preferences.get("avoid_types", []))
        return [a for a in activities if a["type"] not in avoids]
