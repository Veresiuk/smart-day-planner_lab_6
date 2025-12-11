from .base import Activity

class HouseWork(Activity):
    def __init__(self, priority: int = 1):
        super().__init__(name="HouseWork", type="indoor", priority=priority)
