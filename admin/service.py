from fastapi import APIRouter, HTTPException
from db.shema import Service, Users, Appointments
from db.model import ServiceResponse, AppointmentsRequest, ServiceCreate
from depends.depend import Depends, get_current_user
from sqlalchemy import select, label, join, delete, exists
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

@router.delete("/admin/services/{service_id}")
async def del_service(service_id: int):
    async with async_session() as session:
        res = await session.execute(select(Service).filter(Service.service_id == service_id))

        service = res.scalar_one_or_none()

        appointments = await session.execute(select(exists().where(Appointments.service_id == service_id)))

        if appointments.scalar_one_or_none():
            raise HTTPException(status_code=409, detail="Нельзя удалить услугу, так как есть записи на неё")

        await session.delete(service)
        await session.commit()
        return {"message": "Service deleted"}

@router.post("/admin/services")
async def add_service(data: ServiceCreate, user: Users = Depends(get_current_user)):
    async with async_session() as session:
        new_service = Service(
            name = data.name,
            price = data.price,
            duration = data.duration
        )
        session.add(new_service)
        await session.commit()
        await session.refresh(new_service)

    return {
        "status": "success",
        "service": {
            "service_id": new_service.service_id,
            "name": new_service.name,
            "price": new_service.price,
            "duration_minutes": new_service.duration
        }
    }