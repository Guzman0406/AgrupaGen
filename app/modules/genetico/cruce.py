# Cruce entre dos papas para armar un reparto hijo

import random
from typing import Dict, Optional

from app.modules.foros.models import Foro
from app.modules.genetico.individuo import Individuo
from app.modules.personas.models import Persona


def construir_mapa_persona_tema(individuo: Individuo) -> Dict[str, str]:
    # Para un reparto, dice a que tema quedo cada persona
    mapa = {}
    for foro in individuo:
        for persona_id in foro.miembros:
            mapa[persona_id] = foro.tema
    return mapa


def buscar_foro_por_tema(foros: Individuo, tema: str) -> Optional[Foro]:
    for foro in foros:
        if foro.tema == tema:
            return foro
    return None


def elegir_foro_mas_cercano_con_espacio(foros: Individuo, persona: Persona) -> Foro:
    # De los foros con espacio, el que tenga el tema que mas le gusta a la persona
    foros_con_espacio = []
    for foro in foros:
        if foro.tiene_espacio:
            foros_con_espacio.append(foro)

    mejor_foro = foros_con_espacio[0]
    mejor_puntaje = persona.puntajes[mejor_foro.tema]

    for foro in foros_con_espacio[1:]:
        puntaje = persona.puntajes[foro.tema]
        if puntaje > mejor_puntaje:
            mejor_foro = foro
            mejor_puntaje = puntaje

    return mejor_foro


def cruzar(padre1: Individuo, padre2: Individuo, personas_por_id: Dict[str, Persona]) -> Individuo:
    # Mezcla dos papas en un hijo. La parte que toca de cada papa es al azar

    # El hijo usa la estructura de foros de uno de los dos papas, al azar.
    estructura_elegida = random.choice([padre1, padre2])
    foros_hijo = []
    for foro in estructura_elegida:
        foros_hijo.append(Foro(tema=foro.tema))

    mapa_tema_papa1 = construir_mapa_persona_tema(padre1)
    mapa_tema_papa2 = construir_mapa_persona_tema(padre2)

    ids_ordenados = sorted(personas_por_id.keys())
    punto_de_corte = random.randint(1, len(ids_ordenados) - 1)

    for indice, persona_id in enumerate(ids_ordenados):
        if indice < punto_de_corte:
            tema_deseado = mapa_tema_papa1[persona_id]
        else:
            tema_deseado = mapa_tema_papa2[persona_id]

        foro = buscar_foro_por_tema(foros_hijo, tema_deseado)

        if foro is not None and foro.tiene_espacio:
            foro.agregar(persona_id)
        else:
            persona = personas_por_id[persona_id]
            foro_elegido = elegir_foro_mas_cercano_con_espacio(foros_hijo, persona)
            foro_elegido.agregar(persona_id)

    return foros_hijo