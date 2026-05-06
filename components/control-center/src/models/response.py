from datetime import datetime
from dataclasses import dataclass

from pydantic import BaseModel, field_validator, Field

@dataclass
class Response(BaseModel):
    status: int
    message: dict
