from pydantic import BaseModel


class Response(BaseModel):
    status: int
    message: dict
