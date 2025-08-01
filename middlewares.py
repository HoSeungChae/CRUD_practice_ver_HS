# middlewares.py
from fastapi import FastAPI, Request
from context_vars import user_context
from common.logger import logger
from common.auth import CurrentUser, decode_access_token

def create_middlewares(app: FastAPI):
    @app.middleware("http")
    async def get_current_user_middleware(request: Request, call_next):
        authorization = request.headers.get("Authorization")
        if authorization:
            splits = authorization.split(" ")
            if len(splits) == 2 and splits[0] == "Bearer":
                token = splits[1]
                payload = decode_access_token(token)
                user_id = payload.get("user_id")
                user_role = payload.get("role")
                user_context.set(CurrentUser(user_id, user_role))

        logger.info(request.url)
        response = await call_next(request)
        return response
