from fastapi import APIRouter
from db.model import CreateAppointment
from db.shema import Users, Appointments
from depends.depend import Depends, get_current_user
from db.database import async_session

router = APIRouter()

@router.post("/appointment")
async def create_appointment(
    data: CreateAppointment,
    user: Users = Depends(get_current_user)
):
    async with async_session() as session:
        appointment = Appointments(
            user_id = user.user_id,
            service_id = data.service_id,
            app_date = data.app_date,
            app_time = data.app_time,
            status ="active"
        )
        session.add(appointment)
        await session.commit()
        await session.refresh(appointment)
    
    return{
        "status": "success",
        "appointment": "appointment_id"
    }
    