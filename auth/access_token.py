import jwt
import os
from dotenv import load_dotenv
from datetime import timedelta, datetime, timezone

load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY")
ALGORIGHTM = "HS256"


def create_access_token(data: dict, expires_delta: timedelta):
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(days=7)
    payload = data.copy()
    payload["exp"] = expire

    token = jwt.encode(
        payload, SECRET_KEY, algorithm=ALGORIGHTM
    )
    return token

res = create_access_token({"user": "us"}, timedelta(days=7))
print(res)