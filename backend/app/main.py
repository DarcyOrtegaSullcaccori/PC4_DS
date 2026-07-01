from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .routers import pets, search, caregivers

app = FastAPI(title="Reporte y Red de Mascotas Perdidas")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(pets.router)
app.include_router(search.router)
app.include_router(caregivers.router)
