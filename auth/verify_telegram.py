import hashlib
import hmac
import os
import json
from urllib.parse import parse_qsl
from dotenv import load_dotenv
from fastapi import HTTPException

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")

def check_webapp_signature(init_data: str) -> dict:
    try:
        parsed_data = dict(parse_qsl(init_data))
    except ValueError:
        return False

    unhashed = parsed_data.pop('hash', None)

    if unhashed is None:
        raise HTTPException(
            status_code=401,
            detail="Hash not found"
        )

    data_check_string = "\n".join(
        f"{key}={value}" for key, value in sorted(parsed_data.items())
    )

    #Get secret Key
    secret_key = hmac.new(
        key=b"WebAppData",
        msg=BOT_TOKEN.encode(),
        digestmod=hashlib.sha256
    )

    calculate_hash = hmac.new(
        key=secret_key.digest(),
        msg=data_check_string.encode(),
        digestmod=hashlib.sha256
    ).hexdigest()

    if not hmac.compare_digest(calculate_hash, unhashed):
        raise HTTPException(
            status_code=401,
            detail="Invalid signature"
        )

    user = json.loads(parsed_data["user"])
    return user