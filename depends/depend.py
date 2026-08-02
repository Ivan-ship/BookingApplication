from fastapi import Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from auth.validate_token import validate_token

security = HTTPBearer()

def get_current_user(
        credential: HTTPAuthorizationCredentials = Depends(security),
):
    token = credential.credentials
    telegram_id = validate_token(token)
    return telegram_id