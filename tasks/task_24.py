from datetime import datetime, timedelta
from db.database import async_session
from sqlalchemy import select
from db.shema import Appointments
from sqlalchemy.orm import selectinload
from sheldules.notifications import send_notificztion_by_24

async def check_24_notofication():
    now = datetime.now()

    from_time = now + timedelta(hours=23)
    to_time = now + timedelta(hours=25)

    async with async_session() as session:
        res = await session.execute(
            select(Appointments)
            .options(selectinload(Appointments.user))
            .where(
                Appointments.status == "active",
                Appointments.app_date >= from_time.date(),
                Appointments.app_date <= to_time.date(),
            )
        )
        appointments  = res.scalars().all()
        print("FOUND APPOINTMENTS:", len(appointments), flush=True)

        for appointment in appointments:
            appointment_datetime = datetime.combine(
                appointment.app_date,
                appointment.app_time
            )

            if not(
                from_time <= appointment_datetime <= to_time
            ):
                continue
            try:
                await send_notificztion_by_24(
                    telegram_id=appointment.user.telegram_id,
                    app_date=appointment.app_date,
                    app_time=appointment.app_time
                )
                print("Notification sent")
            except Exception as ex:
                print(f"Error send {ex}")

        await session.commit()