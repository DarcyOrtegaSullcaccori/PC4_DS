from fastapi import APIRouter
from .. import storage
from ..models import LostPet

router = APIRouter(prefix="/pets", tags=["mascotas perdidas"])


@router.post("/lost", response_model=LostPet)
def register_lost_pet(pet: LostPet):
    pet.id = storage.next_pet_id()
    storage.lost_pets.append(pet)
    storage.alert_publisher.notify({
        "tipo": "mascota_perdida",
        "pet_id": pet.id,
        "name": pet.name,
        "species": pet.species,
        "lat": pet.lat,
        "lon": pet.lon,
        "radius_km": pet.radius_km,
    })
    return pet


@router.get("/lost", response_model=list[LostPet])
def list_lost_pets():
    return storage.lost_pets
