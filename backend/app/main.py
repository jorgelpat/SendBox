from fastapi import FastAPI

from app.routers import auth
from app.routers.users import router as users_router

app = FastAPI(
    title="SendBox API",
    description="API para la gestión de domicilios de SendBox",
    version="1.0.0"
)

# app = FastAPI()

app.include_router(auth.router)
app.include_router(users_router)

@app.get("/")
def root():
    return {"message": "Bienvenido a la API de SendBox"}
