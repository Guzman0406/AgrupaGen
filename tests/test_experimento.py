"""Prueba simple: el experimento debe devolver tantas corridas como se
pidan, mas el resultado del codicioso."""

from app.modules.experimento.runner import ejecutar_experimento, imprimir_tabla_comparativa
from app.modules.personas.service import generar_personas


def test_experimento_devuelve_las_corridas_pedidas():
    personas = generar_personas(semilla=20)

    resultado = ejecutar_experimento(
        personas,
        num_corridas=2,
        tamano_poblacion=10,
        max_generaciones=10,
    )

    assert len(resultado["corridas_genetico"]) == 2
    assert "aptitud" in resultado["codicioso"]


if __name__ == "__main__":
    personas = generar_personas(semilla=20)

    resultado = ejecutar_experimento(
        personas,
        num_corridas=2,
        tamano_poblacion=10,
        max_generaciones=10,
    )

    imprimir_tabla_comparativa(resultado)