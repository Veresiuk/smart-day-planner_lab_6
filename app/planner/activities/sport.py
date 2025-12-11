from .base import Activity

class Sport(Activity):
    def __init__(self, name: str = "Sport", priority: int = 1):
        super().__init__(name=name, type="sport", priority=priority)
