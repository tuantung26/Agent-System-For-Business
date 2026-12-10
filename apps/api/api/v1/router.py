from fastapi import APIRouter

from . import admin, approvals, chat, conversations, documents, health, users

router = APIRouter(prefix="/api/v1")
for endpoint in (health, users, conversations, documents, chat, approvals, admin):
    router.include_router(endpoint.router)
