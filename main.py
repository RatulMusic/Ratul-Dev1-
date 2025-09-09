from fastapi import FastAPI

from database import Base, engine
from models import user
from routers import donors, requests, auth

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Blood Bank Service")

# Routers
app.include_router(donors.router)
app.include_router(requests.router)
app.include_router(auth.router)

@app.get("/")
def root():
    return {"message": "Blood Bank Service is running."}
