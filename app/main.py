from fastapi import FastAPI
from app.api.routes import router

app = FastAPI(title="Leaderboard System Assessment API")

app.include_router(router)

@app.get("/")
def read_root():
    return {"message": "Welcome to the Leaderboard System Assessment API!"}