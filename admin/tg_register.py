from fastapi import APIRouter, HTTPException
from db.model import AdminCodeRequest
from db.shema import Users
from db.database import async_session
from admin.generate_code import generate_code
from sqlalchemy import select
from services.send_telegram_code import send_telegram_code
from auth.access_token import create_access_token
from admin.codes import admin_codes
from datetime import timedelta

router = APIRouter()

@router.post("/admin/send-code")
async def admin_register(data: AdminCodeRequest):
    async with async_session() as session:
        res = await session.execute(select(Users).where(Users.username == data.username))
        user = res.scalar_one_or_none()

    if not user:
        raise HTTPException(status_code=404,  detail = "Пользователь не найден!")
    if not user.is_admin:
        raise HTTPException(status_code=403, detail="У вас нет прав доступа")

    code = generate_code()
    admin_codes[user.telegram_id] = code
    await send_telegram_code(user.telegram_id, code)

    return {"message": "Код отправлен"}

@router.post("/admin/login")
async def login(data: AdminCodeRequest):
    async with async_session() as session:
        res = await session.execute(select(Users).where(Users.username == data.username))
        user = res.scalar_one_or_none()

    if not user:
        raise HTTPException(status_code=404,  detail = "Пользователь не найден!")

    saved_code = admin_codes.get(user.telegram_id)
    if saved_code != data.code:
        raise HTTPException(status_code=403, detail="Неверный код!")

    del admin_codes[user.telegram_id]

    token = create_access_token({"telegram_id": user.telegram_id, "is_admin": True}, timedelta(days=30))
    return {"access_token": token}

