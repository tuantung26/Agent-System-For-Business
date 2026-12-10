from time import monotonic

from fastapi.responses import JSONResponse


async def rate_limit(request, call_next):
    if request.url.path == "/api/v1/users/login":
        now = monotonic()
        start, count = request.app.state.login_window
        if now - start >= 60:
            start, count = now, 0
        if count >= 60:
            return JSONResponse({"detail": "Thử đăng nhập lại sau một phút."}, status_code=429)
        request.app.state.login_window = (start, count + 1)
    return await call_next(request)
