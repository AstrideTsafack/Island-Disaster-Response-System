from pydantic import BaseModel, Field   # Pydantic models add validation, serialization and framework integration
from dataclasses import dataclass


@dataclass
class Request(BaseModel):
    method: str = Field(min_length=1, max_length=3)
    action: str | None = None
    resource: str = Field(min_length=3)
    params: dict | None = None
    body: str | None = None