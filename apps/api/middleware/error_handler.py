from fastapi.responses import JSONResponse


async def permission_error(_request, error):
    return JSONResponse({"detail": str(error)}, status_code=403)
