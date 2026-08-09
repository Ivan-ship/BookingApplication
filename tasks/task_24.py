from datetime import datetime, timedelta
from db.database import async_session
from sqlalchemy import select
from db.shema import Appointments
from sqlalchemy.orm import selectinload
from sheldules.notifications import send_notificztion_by_24, send_notificztion_by_hour

async def check_notofication():
    now = datetime.now()

    async with async_session() as session:
        res = await session.execute(
            select(Appointments)
            .options(selectinload(Appointments.user))
            .where(
                Appointments.status == "active",
            )
        )
        appointments  = res.scalars().all()

        for appointment in appointments:
            appointment_datetime = datetime.combine(
                appointment.app_date,
                appointment.app_time
            )
            left_time = appointment_datetime - now

            if timedelta(hours=23) <= left_time <= timedelta(hours=25):
                
                try:
                    await send_notificztion_by_24(
                        telegram_id=appointment.user.telegram_id,
                        app_date=appointment.app_date,
                        app_time=appointment.app_time
                    )
                except Exception as ex:
                    print(f"Возникла ошибка! {ex}")
            elif timedelta(minutes=40) <= left_time <= timedelta(minutes=60):
                try:
                    await send_notificztion_by_hour(
                        telegram_id=appointment.user.telegram_id,
                        app_time=appointment.app_time
                    )
                except Exception as ex:
                    print(f"Возникла ошибка! {ex}")
        await session.commit()