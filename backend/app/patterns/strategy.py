"""No implementa el algoritmo de vision por computadora (fuera de alcance),
solo el contrato/interfaz que un motor de busqueda real reemplazaria.
"""
from ..interfaces import ISearchStrategy
from .. import storage


class AdoptionStrategy(ISearchStrategy):
    def search(self, metadata: dict) -> list[dict]:
        return [{"origen": "ONG Patitas Felices", "especie": metadata.get("species", "?"), "tipo": "adopcion"}]


class SaleStrategy(ISearchStrategy):
    def search(self, metadata: dict) -> list[dict]:
        return [{"origen": "Criadero Certificado RUC-00123", "especie": metadata.get("species", "?"), "tipo": "venta"}]


class LostVerificationStrategy(ISearchStrategy):
    def search(self, metadata: dict) -> list[dict]:
        return [
            {"origen": f"Alerta #{p.id} - {p.name}", "especie": p.species, "tipo": "verificar_perdida"}
            for p in storage.lost_pets
        ]


class SearchContext:
    def __init__(self, strategy: ISearchStrategy) -> None:
        self._strategy = strategy

    def execute(self, metadata: dict) -> list[dict]:
        return self._strategy.search(metadata)
