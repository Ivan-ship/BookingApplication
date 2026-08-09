from fastapi import APIRouter, HTTPException
from db.model import CreateAppointment
from db.shema import Users, Appointments, Service
from depends.depend import Depends, get_current_user
from services.send_user_notification import send_to_user
from db.database import async_session
from sqlalchemy import select

router = APIRouter()

@router.post("/appointment")
async def create_appointment(
    data: CreateAppointment,
    user: Users = Depends(get_current_user)
):
    async with async_session() as session:
        res = await session.execute(
            select(Appointments)
            .where(
                Appointments.app_date == data.app_date,
                Appointments.app_time == data.app_time
                )
        )

        busy_slot = res.scalar_one_or_none()

        if busy_slot:
            raise HTTPException(status_code=409, detail="Это время уже занято!")

        service_res = await session.execute(
            select(Service).where(Service.service_id == data.service_id)
        )
        service = service_res.scalar_one_or_none()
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
        await send_to_user(
            user.telegram_id,
            service.name,
            appointment.app_date,
            appointment.app_time
        )
    
    return{
        "status": "success",
        "appointment": appointment.app_id
    }
    