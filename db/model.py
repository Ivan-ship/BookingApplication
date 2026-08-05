from pydantic import BaseModel
from datetime import date, time

class TelegramAuth(BaseModel):
    init_data: str


class CreateAppointment(BaseModel):
    service_id: int
    app_date: date
    app_time: time

class AppointmentResponse(BaseModel):
    service_id: int
    app_date: date
    app_time: time

class ServiceResponse(BaseModel):
    name: str
    price: str
    duration: time
    is_active:bool

class AdminCodeRequest(BaseModel):
    username: str
    code: str | None = None