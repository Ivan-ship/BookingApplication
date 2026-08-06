from fastapi import APIRouter
from db.database import async_session
from db.model import TelegramAuth, ServiceResponse
from depends.depend import Depends, get_current_user
from db.shema import Users, Service
from sqlalchemy import select
from auth.access_token import create_access_token
from auth.verify_telegram import check_webapp_signature
from datetime import timedelta

router = APIRouter()

@router.post("/user/register")
async def register(user_data: TelegramAuth):

    tg_user = check_webapp_signature(user_data.init_data)

    telegram_id = tg_user["id"]
    first_name = tg_user["first_name"]
    username = tg_user.get("username")

    async with async_session() as session:
        res = await session.execute(
            select(Users).where(
                Users.telegram_id == telegram_id
            )
        )
        user = res.scalar_one_or_none()

        if user is None:
            user = Users(
            telegram_id=telegram_id,
            first_name=first_name,
            username=username,
            is_admin=False
        )
        session.add(user)


        await session.commit()
        token = create_access_token({
            "telegram_id": user.telegram_id,
            "is_admin": user.is_admin,
        },
        expires_delta=timedelta(days=7)
        )

        return{
            "status": "OK",
            "access_token": token,
            "token_type": "bearer"
        }

@router.get("/services", response_model=list[ServiceResponse])
async def admin_services(users: Users = Depends(get_current_user)):
    async with async_session() as session:
        res = await session.execute(select(Service))
        return res.scalars().all()