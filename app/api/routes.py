from fastapi import APIRouter

from app.services.leaderboard_service import LeaderboardService
from app.schemas.leaderboard_schema import ScoreUpdate

router = APIRouter()

leaderboard = LeaderboardService()


@router.post("/update-score")
def update_score(payload: ScoreUpdate):

    leaderboard.update_score(payload.user_id, payload.delta)

    return {"status": "updated"}


@router.get("/top-k/{k}")
def get_top_k(k: int):

    return leaderboard.get_top_k(k)


@router.get("/rank/{user_id}")
def get_rank(user_id: str):

    return {"rank": leaderboard.get_rank(user_id)}


@router.get("/range")
def get_range(start: int, end: int):

    return leaderboard.get_players_in_range(start, end)