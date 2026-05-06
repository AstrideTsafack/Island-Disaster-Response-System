from pydantic import BaseModel
from dataclasses import dataclass

from models.position import Position

@dataclass
class Unit(BaseModel):
    id: int
    name: str
    type: str
    status: str
    position: Position