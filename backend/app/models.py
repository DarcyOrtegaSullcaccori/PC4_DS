from enum import Enum
from pydantic import BaseModel


class LostPet(BaseModel):
    id: int | None = None
    name: str
    species: str
    breed: str
    photo_url: str
    description: str
    lat: float
    lon: float
    radius_km: float = 1.0


class SearchIntent(str, Enum):
    ADOPCION = "adopcion"
    VENTA = "venta"
    VERIFICAR_PERDIDA = "verificar_perdida"


class CaregiverRole(str, Enum):
    SOLIDARIO = "solidario"
    PROFESIONAL = "profesional"
    ESPECIALIZADO = "especializado"


class CaregiverIn(BaseModel):
    name: str
    role: CaregiverRole
    species_accepted: list[str] = []
    max_size: str = "cualquiera"
    gives_medication: bool = False
    lat: float
    lon: float
    has_id_document: bool = False
