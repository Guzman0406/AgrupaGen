# Cada persona en orden de llegada se anota
# en su foro favorito y si hay cupo, sino en el mas cercano con cupo
from typing import List, Optional

from app.core.config import calcular_rango_foros
from app.modules.foros.models import Foro
from app.modules.genetico.individuo import Individuo, elegir_temas
from app.modules.personas.models import Persona


def _buscar_foro_por_tema(foros: Individuo, tema: str) -> Optional[Foro]:
    for foro in foros:
        if foro.tema == tema:
            return foro
    return None


def reparto_codicioso(personas: List[Persona]) -> Individuo:
    min_foros, _ = calcular_rango_foros(len(personas))
    temas_elegidos = elegir_temas(min_foros, personas)

    foros = []
    for tema in temas_elegidos:
        foros.append(Foro(tema=tema))

    personas_en_orden_de_llegada = sorted(personas, key=lambda persona: int(persona.id[1:]))

    for persona in personas_en_orden_de_llegada:
        foro_favorito = _buscar_foro_por_tema(foros, persona.gusto_principal)

        if foro_favorito is not None and foro_favorito.tiene_espacio:
            foro_favorito.agregar(persona.id)
            continue

        # el favorito ya no tiene cupo (o no esta entre los foros elegidos)
        # probar los demas temas elegidos, del que mas le gusta al que menos
        temas_ordenados_por_gusto = sorted(
            temas_elegidos, key=lambda tema: persona.puntajes[tema], reverse=True
        )

        for tema in temas_ordenados_por_gusto:
            foro = _buscar_foro_por_tema(foros, tema)
            if foro is not None and foro.tiene_espacio:
                foro.agregar(persona.id)
                break

    return foros