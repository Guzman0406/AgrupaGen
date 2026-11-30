"""Prueba simple: un reparto al azar debe respetar cupo y tener entre 9 y 10 foros."""

from app.core.config import CUPO_POR_FORO, MAX_FOROS, MIN_FOROS, NUM_PERSONAS
from app.modules.genetico.individuo import generar_individuo
from app.modules.personas.service import generar_personas


def test_individuo_respeta_cupo_y_numero_de_foros():
    personas = generar_personas(semilla=1)
    individuo = generar_individuo(personas)

    assert MIN_FOROS <= len(individuo) <= MAX_FOROS
    for foro in individuo:
        assert foro.cantidad <= CUPO_POR_FORO

    total_asignadas = sum(foro.cantidad for foro in individuo)
    assert total_asignadas == NUM_PERSONAS

    temas = [foro.tema for foro in individuo]
    assert len(temas) == len(set(temas))  # sin temas repetidos


if __name__ == "__main__":
    personas = generar_personas(semilla=1)
    individuo = generar_individuo(personas)
    for foro in individuo:
        print(foro.tema, "->", foro.cantidad, "personas")