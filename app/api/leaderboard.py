from fastapi import APIRouter

router = APIRouter()

@router.get('/leaderboard/global')
def get_global_leaders():
    return [{'rank': 1, 'user': 'alpha', 'xp': 150000}]