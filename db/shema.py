from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import BigInteger, String, Boolean, Date, Integer, ForeignKey, Time
from sqlalchemy.orm import DeclarativeBase
from datetime import date, time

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

class Service(Base):
    __tablename__ = "service"

    service_id: Mapped[int]=mapped_column(primary_key=True)
    name: Mapped[str]=mapped_column(String(30))
    description: Mapped[str]=mapped_column(String(100))
    price: Mapped[int]=mapped_column(Integer)
    duration: Mapped[time]=mapped_column(Time)
    is_active: Mapped[bool]=mapped_column(Boolean, default=False)
    user_id: Mapped[int]=mapped_column(ForeignKey("users.user_id"))

    users: Mapped['Users'] = relationship(back_populates="services")