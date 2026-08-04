from fastapi import FastAPI
from auth.register import router as user_router
from services.create_appointments import router as app_router
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://booking-app-2026-e6f6a.web.app",
        "http://localhost:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(user_router)
app.include_router(app_router)

@app.get("/")
def read_root():
    return {"Hello": "World"}