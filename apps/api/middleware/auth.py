from fastapi import HTTPException, Request
from fastapi.security import HTTPBearer

from src.assistant.services.user import session_user

bearer = HTTPBearer(auto_error=False)


async def authenticated_user(request: Request):
    credentials = await bearer(request)
    user = session_user(request.app.state.sessions, credentials.credentials) if credentials else None
    if user is None:
        raise HTTPException(401, "Hãy đăng nhập lại.", headers={"WWW-Authenticate": "Bearer"})
    return user
