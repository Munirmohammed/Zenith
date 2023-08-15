from fastapi import FastAPI
from app.api.users import router as users_router
from app.api.leaderboard import router as leader_router

app = FastAPI(title='Zenith Habit Engine')

@app.get('/health')
def health_check():
    return {'status': 'healthy'}