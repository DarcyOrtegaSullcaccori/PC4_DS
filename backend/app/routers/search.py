from fastapi import APIRouter, UploadFile, Form
from ..models import SearchIntent
from ..patterns.strategy import SearchContext, AdoptionStrategy, SaleStrategy, LostVerificationStrategy

router = APIRouter(prefix="/search", tags=["buscador por imagen"])

_STRATEGIES = {
    SearchIntent.ADOPCION: AdoptionStrategy(),
    SearchIntent.VENTA: SaleStrategy(),
    SearchIntent.VERIFICAR_PERDIDA: LostVerificationStrategy(),
}


@router.post("")
async def search_by_image(intent: SearchIntent = Form(...), image: UploadFile = None, species: str = Form("")):
    metadata = {"filename": image.filename if image else None, "species": species}
    context = SearchContext(_STRATEGIES[intent])
    return {"intent": intent, "results": context.execute(metadata)}
