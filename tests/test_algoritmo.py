"""Prueba simple: corre el genetico chico y revisa que la mejor aptitud
nunca baje de una generacion a otra (por el elitismo) y que el mejor
reparto final sea valido."""

from app.core.config import CUPO_POR_FORO, NUM_PERSONAS
from app.modules.genetico.algoritmo import ejecutar
from app.modules.personas.service import generar_personas


def test_mejor_aptitud_nunca_empeora():
    personas = generar_personas(semilla=11)

    resultado = ejecutar(
        personas,
        tamano_poblacion=10,
        max_generaciones=15,
        semilla=11,
    )

    historial = resultado["historial_mejor"]
    for i in range(1, len(historial)):
        assert historial[i] >= historial[i - 1] - 1e-9  # no debe empeorar


def test_mejor_individuo_final_es_valido():
    personas = generar_personas(semilla=11)

    resultado = ejecutar(
        personas,
        tamano_poblacion=10,
        max_generaciones=15,
        semilla=11,
    )

    mejor_individuo = resultado["mejor_individuo"]

    total_personas = 0
    for foro in mejor_individuo:
        assert foro.cantidad <= CUPO_POR_FORO
        total_personas += foro.cantidad

    assert total_personas == NUM_PERSONAS


if __name__ == "__main__":
    personas = generar_personas(semilla=11)
    resultado = ejecutar(personas, tamano_poblacion=10, max_generaciones=15, semilla=11)

    print("mejor aptitud encontrada:", resultado["mejor_aptitud"])
    print("historial (mejor por generacion):", resultado["historial_mejor"])