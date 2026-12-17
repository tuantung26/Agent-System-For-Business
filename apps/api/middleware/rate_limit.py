from time import monotonic

from fastapi.responses import JSONResponse

from src.assistant.config.settings import LOGIN_LIMIT, LOGIN_WINDOW_SECONDS


async def rate_limit(request, call_next):
    if request.url.path == "/api/v1/users/login":
        now = monotonic()
        start, count = request.app.state.login_window
        if now - start >= LOGIN_WINDOW_SECONDS:
            start, count = now, 0
        if count >= LOGIN_LIMIT:
            return JSONResponse({"detail": "Thử đăng nhập lại sau một phút."}, status_code=429)
        request.app.state.login_window = (start, count + 1)
    return await call_next(request)
