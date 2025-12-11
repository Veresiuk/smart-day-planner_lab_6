from .base import Activity

class Studying(Activity):
    def __init__(self, priority: int = 1):
        super().__init__(name="Studying", type="productive", priority=priority)
