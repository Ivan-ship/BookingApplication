from fastapi import FastAPI
from auth.register import router as user_router
from services.create_appointments import router as app_router
from services.my_appointment import router as my_app_router
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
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

@app.get("/")
def read_root():
    return {"Hello": "World"}