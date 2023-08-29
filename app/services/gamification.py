def calculate_xp(streak: int, difficulty: str) -> int:
    base_xp = {'easy': 10, 'medium': 25, 'hard': 50}.get(difficulty, 10)
    multiplier = 1.0 + (streak * 0.1)
    return int(base_xp * multiplier)