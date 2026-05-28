from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from fastapi import Request, HTTPException
from jose import jwt, JWTError
import os
from dotenv import load_dotenv

load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY")

class JWTBearer(HTTPBearer):

    async def __call__(self, request: Request):

        credentials: HTTPAuthorizationCredentials = await super().__call__(request)

        if credentials:

            try:

                jwt.decode(
                    credentials.credentials,
                    SECRET_KEY,
                    algorithms=["HS256"]
                )

                return credentials.credentials

            except JWTError:

                raise HTTPException(
                    status_code=403,
                    detail="Invalid token"
                )