from fastapi import APIRouter
from db.database import async_session
from db.model import UserCreate
from db.shema import Users

router = APIRouter()

@router.post("/user/register")
async def register(user_data: UserCreate):
    async with async_session() as session:
        user = Users(
            telegram_id = user_data.telegram_id,
            first_name = user_data.first_name,
            username = user_data.username,
            is_admin = False
        )
        session.add(user)
        print("Перед комитом")

        await session.commit()
        print("После комита")
        return{
            "status": "OK"
        }

