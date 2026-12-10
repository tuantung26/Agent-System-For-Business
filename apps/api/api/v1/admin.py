from fastapi import APIRouter

from apps.api.dependencies import CurrentUser
from src.assistant.services.audit import recent_activity

router = APIRouter(prefix="/admin", tags=["admin"])


@router.get("/audit")
def audit(user: CurrentUser):
    return recent_activity(user)
