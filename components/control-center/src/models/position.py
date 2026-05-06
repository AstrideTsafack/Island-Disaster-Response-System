from pydantic import BaseModel
from dataclasses import dataclass


@dataclass
class Position(BaseModel):
    x: int
    y: int