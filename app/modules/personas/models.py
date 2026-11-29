from dataclasses import dataclass
from typing import Dict

from app.core.config import PUNTAJE_GUSTO_CERCANO

@dataclass
class Persona:
    id: str # P01, P100
    puntajes: Dict[str, int] # tema y puntaje 

    @property
    def gusto_principal(self) -> str:
        # el tema con el puntaje mas alto
        return max(self.puntajes, key=self.puntajes.get)
    
    def le_gusta(self, tema:str) -> bool:
        # true si el tema es su gusto pincipal o uno cercano
        return self.puntajes[tema] >= PUNTAJE_GUSTO_CERCANO