from typing import List
from app.core.logger import logger

class WeatherStation:
    def __init__(self):
        self.observers: List = []
        self.current_weather = None

    def add_observer(self, observer):
        self.observers.append(observer)
        logger.debug("Observer added.")

    def notify(self):
        logger.info(f"Notifying observers about: {self.current_weather}")
        for obs in self.observers:
            try:
                obs.update(self.current_weather)
            except Exception as e:
                logger.error(f"Observer update failed: {e}")

    def update_weather(self, new_weather):
        # compare main condition
        prev = self.current_weather["condition"] if self.current_weather else None
        new_cond = new_weather.get("condition")
        if prev != new_cond:
            logger.info(f"Weather changed: {prev} -> {new_cond}")
            self.current_weather = new_weather
            self.notify()
        else:
            self.current_weather = new_weather
            logger.debug("Weather updated, no change of condition.")
