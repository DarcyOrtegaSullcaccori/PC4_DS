"""Almacenamiento en memoria (sin BD, alcance de prototipo)."""
from .patterns.observer import AlertPublisher

lost_pets: list = []
caregivers: dict[int, object] = {}
alert_publisher = AlertPublisher()
_next_pet_id = 1
_next_caregiver_id = 1


def next_pet_id() -> int:
    global _next_pet_id
    v, _next_pet_id = _next_pet_id, _next_pet_id + 1
    return v


def next_caregiver_id() -> int:
    global _next_caregiver_id
    v, _next_caregiver_id = _next_caregiver_id, _next_caregiver_id + 1
    return v
