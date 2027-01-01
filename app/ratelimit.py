import time
from collections import deque

from fastapi import HTTPException

LIMIT=10  
WINDOW=60 
mark: deque[float] = deque()

def rate_limit() -> None:
    now = time.monotonic()
    while mark and now - mark[0] > WINDOW:
        mark.popleft()  # drop old entries
    if len(mark) >= LIMIT:
        raise HTTPException(status_code=429, detail="Too many requests, try again after 1 minute")
    mark.append(now)
