from pydantic import BaseModel

class RequestModel(BaseModel):
    method: str
    path: str
    host: str | None = None
    port: int | None = None
    body: dict | None = None