from pydantic import BaseModel
from datetime import date, time

class TelegramAuth(BaseModel):
    init_data: str


class CreateAppointment(BaseModel):
    service_id: int
    app_date: date
    app_time: time