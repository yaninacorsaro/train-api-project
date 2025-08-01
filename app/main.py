from fastapi import FastAPI
from app.routers import trains

app = FastAPI(title="Train API")

app.include_router(trains.router)