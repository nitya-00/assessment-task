from collections import deque
from time import time

RATE_LIMIT = 10  
WINDOW_SIZE = 60  

user_requests: dict[str, deque[float]] = {}


def is_allowed(api_key: str) -> bool:
    now = time()

    if api_key not in user_requests:
        user_requests[api_key] = deque()

    dq = user_requests[api_key]
    while dq and now - dq[0] > WINDOW_SIZE:
        dq.popleft()

    if len(dq) >= RATE_LIMIT:
        return False

    dq.append(now)
    return True
