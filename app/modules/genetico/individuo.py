import random
from typing import List

from app.core.config import NUM_TEMAS, TAMANO_POBLACION, TEMAS
from app.core.config import calcular_rango_foros
from app.modules.foros.models import Foro
from app.modules.personas.models import Persona

Individuo = List[Foro]

def elegir_temas(num_foros: int, personas: List[Persona]) -> List[str]:
    # Decide que temas usar para los foros
    if num_foros >= NUM_TEMAS:
        return list(TEMAS)

    # Contamos cuantas personas tienen cada tema como su favorito 
    veces_que_es_favorito = {}
    for tema in TEMAS:
         veces_que_es_favorito[tema] = 0
    
    for persona in personas:
        tema_favorito = persona.gusto_principal
        veces_que_es_favorito[tema_favorito] = veces_que_es_favorito[tema_favorito] + 1

    # Ordenar los temas del menos al mas elegido
    temas_ordenados = sorted(TEMAS, key=lambda tema:veces_que_es_favorito[tema])

    # Cuantos temas hay que quitar
    cuantos_quitar = NUM_TEMAS - num_foros
    temas_a_quitar = temas_ordenados[:cuantos_quitar]

    temas_finales = []
    for tema in TEMAS:
        if tema not in temas_a_quitar:
            temas_finales.append(tema)

    return temas_finales


def generar_individuo(personas: List[Persona]) -> Individuo:
    # Arma el reparto al azar

    # decidir cuantos foros habra segun la cantidad de personas
    min_foros, max_foros = calcular_rango_foros(len(personas))
    num_foros = random.randint(min_foros, max_foros)

    # decidir el tema de cada foro.
    temas = elegir_temas(num_foros, personas)
    foros = []
    for tema in temas:
        foros.append(Foro(tema=tema))

    # meter a cada persona en un foro al azar que tenga espacio.
    personas_en_orden_al_azar = personas[:]
    random.shuffle(personas_en_orden_al_azar)

    for persona in personas_en_orden_al_azar:
        foros_con_espacio = []
        for foro in foros:
            if foro.tiene_espacio:
                foros_con_espacio.append(foro)

        foro_elegido = random.choice(foros_con_espacio)
        foro_elegido.agregar(persona.id)

    return foros


def generar_poblacion_inicial(personas: List[Persona], tamano: int = TAMANO_POBLACION) -> List[Individuo]:
    # Genera el tamaño de repartos al azar
    poblacion = []
    for _ in range(tamano):
        poblacion.append(generar_individuo(personas))
    return poblacion