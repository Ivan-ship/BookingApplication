from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import BigInteger, String, Boolean, Date
from sqlalchemy.orm import DeclarativeBase
from datetime import date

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