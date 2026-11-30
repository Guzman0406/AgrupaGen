# Grafica la evolucion de la aptitud 
from typing import List

import matplotlib.pyplot as plt
from matplotlib.figure import Figure


def construir_figura_evolucion(historial_mejor: List[float], historial_promedio: List[float]) -> Figure:

    generaciones = range(1, len(historial_mejor) + 1)

    figura, ejes = plt.subplots()
    ejes.plot(generaciones, historial_mejor, label="Mejor aptitud")
    ejes.plot(generaciones, historial_promedio, label="Aptitud promedio")
    ejes.set_xlabel("Generación")
    ejes.set_ylabel("Aptitud (A)")
    ejes.set_title("Evolución de la aptitud por generación")
    ejes.legend()

    return figura


def mostrar_evolucion(historial_mejor: List[float], historial_promedio: List[float]) -> None:
    # Abre una ventana con la grafica
    construir_figura_evolucion(historial_mejor, historial_promedio)
    plt.show()


def guardar_evolucion(historial_mejor: List[float], historial_promedio: List[float], ruta: str) -> None:
    # Guarda la grafica como imagen en la ruta dada
    figura = construir_figura_evolucion(historial_mejor, historial_promedio)
    figura.savefig(ruta)
    plt.close(figura)