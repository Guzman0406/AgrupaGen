"""Generación de las 100 personas de ejemplo, con puntajes correlacionados
entre temas cercanos"""
import random
from typing import Dict, List

from app.core.config import LIMITE_MAX_PERSONAS, LIMITE_MIN_PERSONAS, NUM_PERSONAS, TEMAS
from app.modules.personas.models import Persona

TEMAS_CERCANOS = {
    "Mecatrónica": ["Robótica", "Internet de las cosas (IoT)"],
    "Robótica": ["Mecatrónica", "Inteligencia artificial"],
    "Bases de datos": ["Ciencia de datos", "Desarrollo web"],
    "Despliegue en la nube": ["Ciberseguridad", "Desarrollo web", "Ciencia de datos"],
    "Ciberseguridad": ["Despliegue en la nube"],
    "Inteligencia artificial": ["Robótica", "Ciencia de datos"],
    "Desarrollo web": ["Bases de datos", "Despliegue en la nube"],
    "Ciencia de datos": ["Bases de datos", "Inteligencia artificial"],
    "Internet de las cosas (IoT)": ["Mecatrónica", "Agrotecnología"],
    "Agrotecnología": ["Internet de las cosas (IoT)"],
}


def _generar_puntajes(tema_principal: str) -> Dict[str, int]:
    puntajes = {}
    cercanos = TEMAS_CERCANOS[tema_principal]
    for tema in TEMAS:
        if tema == tema_principal:
            puntajes[tema] = random.randint(9, 10)
        elif tema in cercanos:
            puntajes[tema] = random.randint(4, 8)
        else:
            puntajes[tema] = random.randint(0, 3)
    return puntajes


def generar_personas(cantidad: int = NUM_PERSONAS, semilla: int = None) -> List[Persona]:
    """Genera `cantidad` personas con id P01..P100 y puntajes correlacionados."""
    if semilla is not None:
        random.seed(semilla)

    personas = []
    for i in range(1, cantidad + 1):
        tema_principal = random.choice(TEMAS)
        puntajes = _generar_puntajes(tema_principal)
        personas.append(Persona(id=f"P{i:02d}", puntajes=puntajes))
    return personas

def cantidad_es_valida(cantidad: int) -> bool:
    # La cantidad de personas debe estar entre el minimo y el maximo
    return LIMITE_MIN_PERSONAS <= cantidad <= LIMITE_MAX_PERSONAS