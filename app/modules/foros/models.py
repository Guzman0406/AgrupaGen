from dataclasses import dataclass, field
from typing import List

from app.core.config import CUPO_POR_FORO

@dataclass
class Foro:
    tema: str
    cupo: int = CUPO_POR_FORO
    miembros: list[str] = field(default_factory=list) #ids de las personas

    @property
    def cantidad(self) -> int:
        return len(self.miembros)

    @property
    def tiene_espacio(self) -> bool:
        return self.cantidad < self.cupo
    
    def agregar(self, persona_id: str) -> bool:
        # Intentamos agregar a la persona y regresa false si ya no hay cupo
        if not self.tiene_espacio:
            return False
        self.miembros.append(persona_id)
        return True