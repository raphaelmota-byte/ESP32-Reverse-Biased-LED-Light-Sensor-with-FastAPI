from fastapi import FastAPI
from app.routers import luminosity

app = FastAPI()
app.include_router(luminosity.router)

