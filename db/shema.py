from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import BigInteger, String, Boolean, Date, Integer, ForeignKey, Time, DateTime
from sqlalchemy.orm import DeclarativeBase
from datetime import date, time, datetime

class Base(DeclarativeBase):
    pass

class Users(Base):
    __tablename__ = "users"

    user_id: Mapped[int]=mapped_column(primary_key=True)
    telegram_id: Mapped[int]=mapped_column(BigInteger)
    first_name: Mapped[str]=mapped_column(String(50))
    username: Mapped[str | None]=mapped_column(String(50))
    is_admin: Mapped[bool]=mapped_column(Boolean, default=False)
    created_at: Mapped[date]=mapped_column(Date, default=date.today)

    services: Mapped[list['Service']] = relationship(back_populates="user")
    sheldules: Mapped[list['Sheldules']] = relationship(back_populates="user")
    appointments: Mapped[list['Appointments']] = relationship(back_populates="user")
    

class Service(Base):
    __tablename__ = "service"

    service_id: Mapped[int]=mapped_column(primary_key=True, autoincrement=True)
    name: Mapped[str]=mapped_column(String(30))
    price: Mapped[int]=mapped_column(Integer)
    duration: Mapped[int]=mapped_column(Integer, nullable=False)
    is_active: Mapped[bool]=mapped_column(Boolean, default=True)
    user_id: Mapped[int]=mapped_column(ForeignKey("users.user_id"), None)

    user: Mapped['Users'] = relationship(back_populates="services")
    appointments: Mapped[list['Appointments']] = relationship(back_populates="service")

class Appointments(Base):
    __tablename__ = "appointments"

    app_id: Mapped[int]=mapped_column(primary_key=True)
    app_date: Mapped[date]=mapped_column(Date)
    app_time: Mapped[time]=mapped_column(Time)
    status: Mapped[str]=mapped_column(String(50), default="active", nullable=False)
    created_at: Mapped[date]=mapped_column(Date, default=datetime.utcnow)
    user_id: Mapped[int]=mapped_column(ForeignKey("users.user_id"))
    service_id: Mapped[int]=mapped_column(ForeignKey("service.service_id"))
    completed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True),nullable=True)
    user: Mapped['Users'] = relationship(back_populates="appointments")
    service: Mapped['Service'] = relationship(back_populates="appointments")


class Sheldules(Base):
    __tablename__ = "sheldules"

    sheld_id: Mapped[int]=mapped_column(primary_key=True)
    weekday: Mapped[date]=mapped_column(Date)
    end_time: Mapped[time]=mapped_column(Time)
    slot_time: Mapped[time]=mapped_column(Time)
    user_id: Mapped[int]=mapped_column(ForeignKey("users.user_id"))

    user: Mapped['Users'] = relationship(back_populates="sheldules")    