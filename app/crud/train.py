from typing import List, Optional
from app.schemas.train import Train, TrainCreate, TrainUpdate

trains_db = []
current_id = 1

def get_all_trains() -> List[Train]:
    return trains_db

def get_train_by_id(train_id: int) -> Optional[Train]:
    return next((train for train in trains_db if train.id == train_id), None)

def create_train(train_data: TrainCreate) -> Train:
    global current_id
    new_train = Train(id=current_id, **train_data.model_dump())
    trains_db.append(new_train)
    current_id += 1
    return new_train

def update_train(train_id: int, train_data: TrainUpdate) -> Optional[Train]:
    train = get_train_by_id(train_id)
    if not train:
        return None
    train.name = train_data.name
    train.destination = train_data.destination
    train.departure_time = train_data.departure_time
    return train

def delete_train(train_id: int) -> bool:
    train = get_train_by_id(train_id)
    if train:
        trains_db.remove(train)
        return True
    return False

def filter_trains(destination: Optional[str], departure_time: Optional[str]) -> List[Train]:
    filtered = trains_db
    if destination:
        filtered = [t for t in filtered if t.destination.lower() == destination.lower()]
    if departure_time:
        filtered = [t for t in filtered if t.departure_time == departure_time]
    return filtered
