from pydantic import BaseModel

class Activity(BaseModel):
    name: str
    type: str
    priority: int = 1

    def to_dict(self):
        return {
            "name": self.name,
            "type": self.type,
            "priority": self.priority
        }
