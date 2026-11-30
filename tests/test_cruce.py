"""Prueba simple: el hijo debe tener a las 100 personas, cada una una sola
vez, y ningun foro debe pasarse del cupo."""

from app.core.config import CUPO_POR_FORO, NUM_PERSONAS
from app.modules.genetico.cruce import cruzar
from app.modules.genetico.individuo import generar_individuo
from app.modules.personas.service import generar_personas


def test_hijo_tiene_a_todas_las_personas_una_sola_vez():
    personas = generar_personas(semilla=7)
    personas_por_id = {}
    for persona in personas:
        personas_por_id[persona.id] = persona

    padre1 = generar_individuo(personas)
    padre2 = generar_individuo(personas)

    hijo = cruzar(padre1, padre2, personas_por_id)

    ids_en_el_hijo = []
    for foro in hijo:
        assert foro.cantidad <= CUPO_POR_FORO
        for persona_id in foro.miembros:
            ids_en_el_hijo.append(persona_id)

    assert len(ids_en_el_hijo) == NUM_PERSONAS
    assert len(set(ids_en_el_hijo)) == NUM_PERSONAS  # nadie repetido, nadie faltante


if __name__ == "__main__":
    personas = generar_personas(semilla=7)
    personas_por_id = {}
    for persona in personas:
        personas_por_id[persona.id] = persona

    padre1 = generar_individuo(personas)
    padre2 = generar_individuo(personas)
    hijo = cruzar(padre1, padre2, personas_por_id)

    for foro in hijo:
        print(foro.tema, "->", foro.cantidad, "personas")