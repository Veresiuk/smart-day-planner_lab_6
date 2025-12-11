from .base import Activity

class Hiking(Activity):
    def __init__(self, priority: int = 1):
        super().__init__(name="Hiking", type="outdoor", priority=priority)
