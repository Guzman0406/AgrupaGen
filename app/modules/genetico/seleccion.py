"""Selección por torneo"""

import random
from typing import Dict, List

from app.core.config import TAMANO_TORNEO
from app.modules.genetico import fitness
from app.modules.genetico.individuo import Individuo
from app.modules.personas.models import Persona


def seleccionar_por_torneo(
    poblacion: List[Individuo],
    personas_por_id: Dict[str, Persona],
    tamano_torneo: int = TAMANO_TORNEO,
) -> Individuo: 

    participantes = random.sample(poblacion, tamano_torneo)

    mejor_individuo = participantes[0]
    mejor_aptitud = fitness.evaluar(mejor_individuo, personas_por_id)["aptitud"]

    for individuo in participantes[1:]:
        aptitud = fitness.evaluar(individuo, personas_por_id)["aptitud"]
        if aptitud > mejor_aptitud:
            mejor_individuo = individuo
            mejor_aptitud = aptitud

    return mejor_individuo