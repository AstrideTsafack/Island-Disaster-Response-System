from pydantic import BaseModel
from models.position import Position

class Unit(BaseModel):
    id: int
    name: str
    type: str
    status: str
    battery_level: int
    position: Position