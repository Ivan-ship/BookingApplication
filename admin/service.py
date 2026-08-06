from fastapi import APIRouter, HTTPException
from db.shema import Service, Users, Appointments
from db.model import ServiceResponse, AppointmentsRequest
from depends.depend import Depends, get_current_user
from sqlalchemy import select, label, join
from db.database import async_session


router = APIRouter()


@router.get("/admin/services", response_model=list[ServiceResponse])
async def admin_services(users: Users = Depends(get_current_user)):
    async with async_session() as session:
        res = await session.execute(select(Service))
        return res.scalars().all()


@router.get("/admin/appointments", response_model=list[AppointmentsRequest])
async def admin_appointments(user: Users =  Depends(get_current_user)):
    async with async_session() as session:
        if user is None:
            raise HTTPException(status_code=403, detail="User not fond")
        stmp = (
            select(
                Appointments.app_id.label("id"),
                Users.first_name.label("client_name"),
                Service.name.label("service_name"),
                Service.price,
                Appointments.app_date,
                Appointments.app_time,
                Appointments.status
            )
            .join(Appointments, Appointments.user_id == Users.user_id)
            .join(Service, Service.service_id == Appointments.service_id)
        )
        res = await session.execute(stmp)
        return res.mappings().all()