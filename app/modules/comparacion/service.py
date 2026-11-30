# Reparto codicioso  cada persona, en orden de llegada, se anota
# en su foro favorito si hay cupo, o si no, en el mas cercano con cupo


from typing import List, Optional

from app.core.config import TEMAS
from app.modules.foros.models import Foro
from app.modules.genetico.individuo import Individuo
from app.modules.personas.models import Persona


def _buscar_foro_por_tema(foros: Individuo, tema: str) -> Optional[Foro]:
    for foro in foros:
        if foro.tema == tema:
            return foro
    return None


def reparto_codicioso(personas: List[Persona]) -> Individuo:
    # Arma un reparto usando los 10 temas, uno por foro, por orden de llegada

    foros = []
    for tema in TEMAS:
        foros.append(Foro(tema=tema))

    personas_en_orden_de_llegada = sorted(personas, key=lambda persona: int(persona.id[1:]))

    for persona in personas_en_orden_de_llegada:
        foro_favorito = _buscar_foro_por_tema(foros, persona.gusto_principal)

        if foro_favorito.tiene_espacio:
            foro_favorito.agregar(persona.id)
            continue

        # el favorito ya no tiene cupo: probar los demas temas, del que mas
        # le gusta al que menos, hasta encontrar uno con espacio
        temas_ordenados_por_gusto = sorted(
            TEMAS, key=lambda tema: persona.puntajes[tema], reverse=True
        )

        for tema in temas_ordenados_por_gusto:
            foro = _buscar_foro_por_tema(foros, tema)
            if foro.tiene_espacio:
                foro.agregar(persona.id)
                break

    return foros