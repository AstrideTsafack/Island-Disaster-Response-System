from pydantic import BaseModel
from dataclasses import dataclass


@dataclass
class Incident(BaseModel):
    id: int
    name: str
    description: str
    position: Position
    status: str
    created_at: datetime
    updated_at: datetime
