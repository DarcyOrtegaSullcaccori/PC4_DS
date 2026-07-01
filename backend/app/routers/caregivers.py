from fastapi import APIRouter, HTTPException
from .. import storage
from ..models import CaregiverIn
from ..patterns.state import Caregiver

router = APIRouter(prefix="/caregivers", tags=["cuidadores"])


def _public(c: Caregiver) -> dict:
    return {"id": c.id, "state": c.state.name(), **c.data.dict()}


@router.post("")
def register_caregiver(data: CaregiverIn):
    cid = storage.next_caregiver_id()
    caregiver = Caregiver(cid, data, storage.alert_publisher)
    storage.caregivers[cid] = caregiver
    return _public(caregiver)


@router.get("")
def list_caregivers():
    return [_public(c) for c in storage.caregivers.values()]


@router.post("/{caregiver_id}/toggle-alerts")
def toggle_alerts(caregiver_id: int):
    caregiver = storage.caregivers.get(caregiver_id)
    if not caregiver:
        raise HTTPException(404, "cuidador no encontrado")
    try:
        caregiver.toggle_alerts()
    except ValueError as e:
        raise HTTPException(400, str(e))
    return _public(caregiver)


@router.get("/{caregiver_id}/alerts")
def caregiver_alerts(caregiver_id: int):
    caregiver = storage.caregivers.get(caregiver_id)
    if not caregiver:
        raise HTTPException(404, "cuidador no encontrado")
    return caregiver.inbox
