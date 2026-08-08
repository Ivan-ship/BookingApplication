from fastapi import FastAPI
from auth.register import router as user_router
from services.create_appointments import router as app_router
from services.my_appointment import router as my_app_router
from admin.service import router as admin_service_router
from admin.tg_register import router as admin_register_router
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from tasks.task_24 import check_24_notofication

shelduler = AsyncIOScheduler()

@asynccontextmanager
async def lifespan(app: FastAPI):
    shelduler.add_job(
        check_24_notofication,
        "interval",
        hours=24,
        id="appointment_notifications",
        replace_existing=True
    )
    shelduler.start()
    print("Shelduler start")

    yield

    shelduler.shutdown()
    print("Shelduler stopped")

app = FastAPI(lifespan=lifespan)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(user_router)
app.include_router(app_router)
app.include_router(my_app_router)
app.include_router(admin_service_router)
app.include_router(admin_register_router)

@app.get("/")
def read_root():
    return {"Hello": "World"}