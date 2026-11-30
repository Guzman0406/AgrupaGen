"""Prueba simple: el codicioso debe acomodar a las 100 personas una sola
vez, sin pasarse del cupo."""

from app.core.config import CUPO_POR_FORO, NUM_PERSONAS
from app.modules.comparacion.service import reparto_codicioso
from app.modules.genetico import fitness
from app.modules.personas.service import generar_personas


def test_codicioso_acomoda_a_todos_sin_pasarse_del_cupo():
    personas = generar_personas(semilla=3)
    reparto = reparto_codicioso(personas)

    total_personas = 0
    for foro in reparto:
        assert foro.cantidad <= CUPO_POR_FORO
        total_personas += foro.cantidad

    assert total_personas == NUM_PERSONAS


if __name__ == "__main__":
    personas = generar_personas(semilla=3)
    personas_por_id = {}
    for persona in personas:
        personas_por_id[persona.id] = persona

    reparto = reparto_codicioso(personas)
    for foro in reparto:
        print(foro.tema, "->", foro.cantidad, "personas")

    print(fitness.evaluar(reparto, personas_por_id))