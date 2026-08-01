from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import Integer, String, Boolean, Date
from sqlalchemy.orm import DeclarativeBase
from datetime import date

class Base(DeclarativeBase):
    pass

class Users(Base):
    __tablename__ = "users"

    user_id: Mapped[int]=mapped_column(primary_key=True)
    telegramId: Mapped[int]=mapped_column(Integer)
    first_name: Mapped[str]=mapped_column(String(50))
    username: Mapped[str]=mapped_column(String(50))
    is_admin: Mapped[bool]=mapped_column(Boolean, default=False)
    created_at: Mapped[date]=mapped_column(Date, default=date.today())