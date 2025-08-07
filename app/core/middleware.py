import time
from fastapi import Request
from starlette.responses import Response

async def log_request_time(request: Request, call_next):
    start = time.perf_counter()
    response: Response = await call_next(request)
    duration = time.perf_counter() - start
    response.headers["X-Process-Time"] = f"{duration:.4f}"
    print(f"🟢 {request.method} {request.url.path} - {duration:.4f}s")
    return response
