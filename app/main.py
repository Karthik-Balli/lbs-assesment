from fastapi import FastAPI

app = FastAPI(title="Leaderboard System Assessment API")

@app.get("/")
def read_root():
    return {"message": "Welcome to the Leaderboard System Assessment API!"}