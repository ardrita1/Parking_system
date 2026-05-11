from pydantic import BaseModel

class KameraRequest(BaseModel):
    targa: str
    camera_id: int
    lokacioni: str