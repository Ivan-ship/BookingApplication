from fastapi import APIRouter
from db.model import AppointmentResponse
from db.shema import Users, Appointments
from depends.depend import get_current_user, Depends
from db.database import async_session
from sqlalchemy import select

router = APIRouter()

@router.get("/appointment/my", response_model=list[AppointmentResponse])
async def get_my_appointment(user: Users = Depends(get_current_user)):
    async with async_session() as session:
        res = await session.execute(select(Appointments).where(Appointments.user_id == user.user_id))

    return res.scalars().all()