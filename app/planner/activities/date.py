from .base import Activity

class Date(Activity):
    def __init__(self, priority: int = 1):
        super().__init__(name="Date", type="social", priority=priority)
