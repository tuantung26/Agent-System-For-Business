from fastapi import APIRouter

from apps.api.dependencies import CurrentUser
from apps.api.schemas.document import Upload
from src.assistant.services.document import create_document, documents_for

router = APIRouter(prefix="/documents", tags=["documents"])


@router.get("")
def documents(user: CurrentUser):
    return documents_for(user)


@router.post("", status_code=201)
def upload_document(body: Upload, user: CurrentUser):
    return create_document(user, body.title, body.text, body.visibility)
