from fastapi import FastAPI
from routes.places import router as place_router

app = FastAPI()

app.include_router(place_router)
