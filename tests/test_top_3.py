"""Prueba simple: el top 3 debe venir ordenado de mejor a peor aptitud."""

from app.modules.genetico.algoritmo import ejecutar
from app.modules.experimento.reportes import imprimir_top_3
from app.modules.personas.service import generar_personas


def test_top_3_viene_ordenado():
    personas = generar_personas(semilla=40)

    resultado = ejecutar(personas, tamano_poblacion=10, max_generaciones=10, semilla=40)
    top_3 = resultado["top_3"]

    assert len(top_3) == 3
    assert top_3[0]["aptitud"] >= top_3[1]["aptitud"] >= top_3[2]["aptitud"]


if __name__ == "__main__":
    personas = generar_personas(semilla=40)
    resultado = ejecutar(personas, tamano_poblacion=10, max_generaciones=10, semilla=40)
    imprimir_top_3(resultado["top_3"])