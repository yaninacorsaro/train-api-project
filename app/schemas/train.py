from pydantic import BaseModel

class TrainBase(BaseModel):
    name: str
    destination: str
    departure_time: str

class TrainCreate(TrainBase):
    pass

class TrainUpdate(TrainBase):
    pass

class Train(TrainBase):
    id: int
