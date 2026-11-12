from fastapi import FastAPI

app = FastAPI(
    title="SendBox API",
    description="API para la gestión de domicilios de SendBox",
    version="1.0.0"
)

# app = FastAPI()

@app.get("/")
def root():
    return {"message": "Bienvenido a la API de SendBox"}
