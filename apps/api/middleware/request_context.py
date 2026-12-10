from uuid import uuid4


async def request_context(request, call_next):
    request.state.id = str(uuid4())
    response = await call_next(request)
    response.headers["X-Request-ID"] = request.state.id
    return response
