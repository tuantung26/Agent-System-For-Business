from typing import Annotated

from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials

from src.assistant.security.rbac import User
from src.assistant.services.conversation import owned_thread

from .middleware.auth import authenticated_user, bearer

CurrentUser = Annotated[User, Depends(authenticated_user)]
Credentials = Annotated[HTTPAuthorizationCredentials | None, Depends(bearer)]


def require_thread(user, thread_id):
    if owned_thread(user, thread_id) is None:
        raise HTTPException(404, "Không tìm thấy hội thoại.")
