from pydantic import BaseModel, Field
from dataclasses import dataclass

class Vehicle(BaseModel):
    id: int = Field(ge=1, alias="_id")
    name: str = Field(min_length, alias="name")
    type: str = Field(min_length=1, alias="type")
    battery:int = Field(ge=0, le=100, alias="battery")