"""Mutacion de un hijo: mover a una persona o cambiar el tema de un foro
(seccion 6, paso 5)."""

import random
from typing import Dict

from app.core.config import PROB_MUTACION, TEMAS
from app.modules.genetico.individuo import Individuo
from app.modules.personas.models import Persona


def mutar_moviendo_persona(individuo: Individuo, personas_por_id: Dict[str, Persona]) -> None:
    """Mueve a una sola persona a otro foro, solo si tiene cupo libre y el
    tema es un gusto cercano para ella."""

    foro_origen = random.choice(individuo)
    persona_id = random.choice(foro_origen.miembros)
    persona = personas_por_id[persona_id]

    foros_candidatos = []
    for foro in individuo:
        if foro is foro_origen:
            continue
        if foro.tiene_espacio and persona.le_gusta(foro.tema):
            foros_candidatos.append(foro)

    if len(foros_candidatos) == 0:
        return  # no hay a donde moverla, no se hace nada

    foro_destino = random.choice(foros_candidatos)
    foro_origen.miembros.remove(persona_id)
    foro_destino.agregar(persona_id)


def mutar_cambiando_tema(individuo: Individuo) -> None:
    # Cambia el tema de un foro al azar, por uno que ningun otro foro este usando

    temas_usados = []
    for foro in individuo:
        temas_usados.append(foro.tema)

    temas_disponibles = []
    for tema in TEMAS:
        if tema not in temas_usados:
            temas_disponibles.append(tema)

    if len(temas_disponibles) == 0:
        return  # ya se estan usando los 10 temas, no hay con que cambiar

    foro_a_cambiar = random.choice(individuo)
    foro_a_cambiar.tema = random.choice(temas_disponibles)


def mutar(
    individuo: Individuo,
    personas_por_id: Dict[str, Persona],
    probabilidad: float = PROB_MUTACION,
) -> Individuo:
    # Con la probabilidad dada, aplica una de las dos mutaciones al hijo

    if random.random() > probabilidad:
        return individuo  # no le toco mutar

    tipo_de_mutacion = random.choice(["mover_persona", "cambiar_tema"])

    if tipo_de_mutacion == "mover_persona":
        mutar_moviendo_persona(individuo, personas_por_id)
    else:
        mutar_cambiando_tema(individuo)

    return individuo