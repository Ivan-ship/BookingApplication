from fastapi import APIRouter
from db.database import async_session
from db.model import TelegramAuth
from db.shema import Users
from sqlalchemy import select
from auth.access_token import create_access_token
from datetime import timedelta

router = APIRouter()

@router.post("/user/register")
async def register(user_data: TelegramAuth):
    async with async_session() as session:
        res = await session.execute(
            select(Users).where(
                Users.telegram_id == user_data.telegram_id
            )
        )
        user = res.scalar_one_or_none()

        if user is None:
            user = Users(
            telegram_id = user_data.telegram_id,
            first_name = user_data.first_name,
            username = user_data.username,
            is_admin = False
        )
        session.add(user)


        await session.commit()
        token = create_access_token({
            "telegram_id": user.telegram_id,
        },
        expires_delta=timedelta(days=7)
        )

        return{
            "status": "OK",
            "access_token": token,
            "token_type": "barer"
        }
