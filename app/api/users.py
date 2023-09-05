from fastapi import APIRouter

router = APIRouter()

@router.get('/users/me')
def get_profile():
    return {'username': 'zen_master', 'level': 42, 'total_xp': 9000}