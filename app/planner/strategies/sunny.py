from .base import WeatherStrategy

class SunnyWeatherStrategy(WeatherStrategy):
    def get_activities(self, preferences):
        activities = [
            {"name": "Hiking", "type": "outdoor", "priority": 1},
            {"name": "Picnic", "type": "outdoor", "priority": 2},
            {"name": "Jogging", "type": "sport", "priority": 3}
        ]
        # filter by avoids
        avoids = set(preferences.get("avoid_types", []))
        activities = [a for a in activities if a["type"] not in avoids]
        return activities
