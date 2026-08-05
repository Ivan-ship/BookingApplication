from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from auth.validate_token import validate_token
from db.database import async_session
from sqlalchemy import select
from db.shema import Users

security = HTTPBearer()

async def get_current_user(
        credential: HTTPAuthorizationCredentials = Depends(security),):
    token = credential.credentials
    payload = validate_token(token)


    telegram_id = payload["telegram_id"]

    async with async_session() as session:
        result = await session.execute(
              select(Users).where(Users.telegram_id == telegram_id)  
        )
        user = result.scalar_one_or_none()

    if user is None:
        raise HTTPException("User not found!") 
    return user