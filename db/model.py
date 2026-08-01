from pydantic import BaseModel
from datetime import date

class UserCreate(BaseModel):
    user_id: int
    telegram_id: int
    first_name: str
    username: str
    is_admin: bool
    created_at: date