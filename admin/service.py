from fastapi import APIRouter
from db.shema import Service, Users
from db.model import ServiceResponse
from depends.depend import Depends, get_current_user
from sqlalchemy import select
from db.database import async_session


router = APIRouter()


@router.get("/admin/services", response_model=list[ServiceResponse])
async def admin_services(users: Users = Depends(get_current_user)):
    async with async_session() as session:
        res = await session.execute(select(Service))
        return res.scalars().all()


@router.get("/admin/appointments")
async def admin_appointments():
    pass