from jose import jwt
from datetime import datetime, timedelta

SECRET_KEY = "mysecretkey"

def create_access_token():

    payload = {
        "sub": "user",
        "exp": datetime.utcnow() + timedelta(hours=2)
    }

    token = jwt.encode(
        payload,
        SECRET_KEY,
        algorithm="HS256"
    )

    return token