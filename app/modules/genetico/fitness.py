import statistics
from typing import Dict, List

from app.core.config import CUPO_POR_FORO, MIN_PERSONAS_POR_FORO, PENALIZACION_POR_VIOLACION, obtener_distancia
from app.modules.foros.models import Foro
from app.modules.personas.models import Persona

def calcular_o1(foros: List[Foro], personas_por_id: Dict[str, Persona]) -> float:
    # Fraccion de personas satisfechas (gusto principal o cercano en su foro)
    total = sum(len(f.miembros) for f in foros)
    if total == 0:
        return 0.0
    satisfechas = sum(
        1
        for foro in foros
        for pid in foro.miembros
        if personas_por_id[pid].le_gusta(foro.tema)
    )
    return satisfechas / total 


def calcular_o2(foros: List[Foro], personas_por_id: Dict[str, Persona]) -> float:
    # Que tan lejos quedo cada persona del tema de su foro
    total = sum(len(f.miembros) for f in foros)
    if total == 0:
        return 0.0

    suma_desajuste = sum(
        obtener_distancia(personas_por_id[pid].gusto_principal, foro.tema)
        for foro in foros
        for pid in foro.miembros
    )
    return suma_desajuste / total 


def calcular_o3(foros: List[Foro]) -> float:
    # Que tan disparejos quedaron los foros en tamañao (desviacion estandar / cupo)
    tamanos  = [f.cantidad for f in foros]
    if len(tamanos) < 2:
        return 0.0
    return statistics.pstdev(tamanos) / CUPO_POR_FORO


def calcular_penalizacion(foros: List[Foro]) -> float:
    # Por si un foro rompe el cupo o el minimo de personas
    violaciones = sum(
        1
        for f in foros
        if f.cantidad > f.cupo or f.cantidad < MIN_PERSONAS_POR_FORO
    )
    return PENALIZACION_POR_VIOLACION ** violaciones


def calcular_aptitud(o1: float, o2: float, o3: float, penalizacion: float = 1.0) -> float:
    # A = O1 * 1/(1+O2) * 1/(1+O3), castigada si rompe las reglas
    return o1 * (1 / (1 + o2)) * (1 / (1 + o3)) * penalizacion


def evaluar(foros: List[Foro], personas_por_id: Dict[str, Persona]) -> dict: 
    o1 = calcular_o1(foros,personas_por_id)
    o2 = calcular_o2(foros, personas_por_id)
    o3 = calcular_o3(foros)
    penalizacion = calcular_penalizacion(foros)
    a = calcular_aptitud(o1, o2, o3, penalizacion)
    
    return {"o1": o1, "o2": o2, "o3": o3, "penalizacion": penalizacion, "aptitud": a}
