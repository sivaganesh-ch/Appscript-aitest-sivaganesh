import time
from fastapi import HTTPException, Depends

RATE_LIMIT = 5
WINDOW = 60
requests = {}

def rate_limit(user=Depends(lambda: "guest")):
    now = time.time()
    user_requests = requests.get(user, [])
    user_requests = [r for r in user_requests if now - r < WINDOW]

    if len(user_requests) >= RATE_LIMIT:
        raise HTTPException(status_code=429, detail="Rate limit exceeded")

    user_requests.append(now)
    requests[user] = user_requests
