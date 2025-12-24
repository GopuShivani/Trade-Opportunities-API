import time
from fastapi import HTTPException

REQUEST_LIMIT = 5
TIME_WINDOW = 60

user_requests = {}

def rate_limit(user_id: str):
    now = time.time()

    if user_id not in user_requests:
        user_requests[user_id] = []

    user_requests[user_id] = [
        t for t in user_requests[user_id]
        if now - t < TIME_WINDOW
    ]

    if len(user_requests[user_id]) >= REQUEST_LIMIT:
        raise HTTPException(
            status_code=429,
            detail="Too many requests"
        )

    user_requests[user_id].append(now)
