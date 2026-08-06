from pydantic import BaseModel, ConfigDict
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
    model_config = ConfigDict(from_attributes=True)
    service_id: int
    name: str
    price: int
    duration: time
    is_active: bool


class AdminCodeRequest(BaseModel):
    username: str
    code: str | None = None

class AppointmentsRequest(BaseModel):
    id: int
    client_name: str
    service_name: str
    price: int
    app_date: date
    app_time: time
    status: bool

class ServiceCreate(BaseModel):
    name: str
    price: int
    duration: int