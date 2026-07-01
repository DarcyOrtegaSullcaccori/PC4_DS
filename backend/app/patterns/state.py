"""El Caregiver tambien es el IObserver concreto que recibe las alertas."""
from math import radians, sin, cos, asin, sqrt
from ..interfaces import ICaregiverState, IObserver


def _km_between(lat1, lon1, lat2, lon2) -> float:
    r = 6371
    dlat, dlon = radians(lat2 - lat1), radians(lon2 - lon1)
    a = sin(dlat / 2) ** 2 + cos(radians(lat1)) * cos(radians(lat2)) * sin(dlon / 2) ** 2
    return 2 * r * asin(sqrt(a))


class Caregiver(IObserver):
    def __init__(self, id: int, data, publisher) -> None:
        self.id = id
        self.data = data
        self.publisher = publisher
        self.inbox: list[dict] = []
        self.state: ICaregiverState = (
            VerifiedInactiveState() if data.has_id_document else PendingVerificationState()
        )

    def update(self, event: dict) -> None:
        dist = _km_between(self.data.lat, self.data.lon, event["lat"], event["lon"])
        if dist <= event["radius_km"]:
            self.inbox.append({**event, "distance_km": round(dist, 2)})

    def toggle_alerts(self) -> None:
        self.state.toggle_alerts(self)


class PendingVerificationState(ICaregiverState):
    def name(self) -> str:
        return "pendiente_verificacion"

    def toggle_alerts(self, caregiver: Caregiver) -> None:
        raise ValueError("Debes validar tu documento de identidad antes de activar las alertas")


class VerifiedActiveState(ICaregiverState):
    def name(self) -> str:
        return "activo"

    def toggle_alerts(self, caregiver: Caregiver) -> None:
        caregiver.publisher.detach(caregiver)
        caregiver.state = VerifiedInactiveState()


class VerifiedInactiveState(ICaregiverState):
    def name(self) -> str:
        return "inactivo"

    def toggle_alerts(self, caregiver: Caregiver) -> None:
        caregiver.publisher.attach(caregiver)
        caregiver.state = VerifiedActiveState()
