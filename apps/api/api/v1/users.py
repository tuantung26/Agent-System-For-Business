from fastapi import APIRouter, HTTPException, Request

from apps.api.dependencies import Credentials, CurrentUser
from apps.api.schemas.chat import Login
from src.assistant.services.user import demo_login

router = APIRouter(prefix="/users", tags=["users"])


@router.post("/login")
def login(body: Login, request: Request):
    result = demo_login(request.app.state.sessions, body.username, body.password)
    if result is None:
        raise HTTPException(401, "Tài khoản hoặc mật khẩu không đúng.")
    token, user = result
    return {"token": token, "user": user}


@router.get("/me")
def me(user: CurrentUser):
    return user


@router.post("/logout", status_code=204)
def logout(request: Request, credentials: Credentials):
    if credentials:
        request.app.state.sessions.pop(credentials.credentials, None)
