"""Prueba simple: la grafica debe poder guardarse como archivo de imagen."""

import os
import tempfile

from app.modules.experimento.graficas import guardar_evolucion
from app.modules.genetico.algoritmo import ejecutar
from app.modules.personas.service import generar_personas


def test_se_puede_guardar_la_grafica():
    personas = generar_personas(semilla=50)
    resultado = ejecutar(personas, tamano_poblacion=10, max_generaciones=10, semilla=50)

    carpeta_temporal = tempfile.gettempdir()
    ruta_imagen = os.path.join(carpeta_temporal, "evolucion_prueba.png")

    guardar_evolucion(resultado["historial_mejor"], resultado["historial_promedio"], ruta_imagen)

    assert os.path.exists(ruta_imagen)
    assert os.path.getsize(ruta_imagen) > 0

    os.remove(ruta_imagen)


if __name__ == "__main__":
    personas = generar_personas(semilla=50)
    resultado = ejecutar(personas, tamano_poblacion=10, max_generaciones=10, semilla=50)
    guardar_evolucion(resultado["historial_mejor"], resultado["historial_promedio"], "evolucion.png")
    print("Grafica guardada en evolucion.png")