from abc import ABC, abstractmethod
from typing import List, Dict

class WeatherStrategy(ABC):
    @abstractmethod
    def get_activities(self, preferences: Dict) -> List[Dict]:
        pass
