from fastapi import APIRouter, HTTPException, Query
from typing import List, Optional
from app.schemas.train import Train, TrainCreate, TrainUpdate
from app.crud.train import (
    get_train_by_id,
    get_all_trains,
    create_train,
    update_train,
    delete_train,
    filter_trains
)

router = APIRouter(prefix="/trains", tags=["Trains"])

@router.get("/", response_model=List[Train])
def list_trains(destination: Optional[str] = None, departure_time: Optional[str] = None):
    return filter_trains(destination, departure_time)

@router.get("/{train_id}", response_model=Train)
def read_train(train_id: int):
    train = get_train_by_id(train_id)
    if not train:
        raise HTTPException(status_code=404, detail="Train not found")
    return train

@router.post("/", response_model=Train, status_code=201)
def create_new_train(train: TrainCreate):
    return create_train(train)

@router.put("/{train_id}", response_model=Train)
def update_existing_train(train_id: int, train: TrainUpdate):
    updated = update_train(train_id, train)
    if not updated:
        raise HTTPException(status_code=404, detail="Train not found")
    return updated

@router.delete("/{train_id}", status_code=204)
def delete_existing_train(train_id: int):
    if not delete_train(train_id):
        raise HTTPException(status_code=404, detail="Train not found")
