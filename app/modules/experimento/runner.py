import time
from typing import List

from app.core.config import NUM_CORRIDAS
from app.modules.comparacion.service import reparto_codicioso
from app.modules.genetico import fitness
from app.modules.genetico.algoritmo import ejecutar as ejecutar_genetico
from app.modules.personas.models import Persona


def ejecutar_experimento(personas: List[Persona], num_corridas: int = NUM_CORRIDAS, **parametros_genetico) -> dict:
    personas_por_id = {}
    for persona in personas:
        personas_por_id[persona.id] = persona

    resultados_genetico = []
    for numero_de_corrida in range(num_corridas):
        semilla = numero_de_corrida  

        momento_inicio = time.time()
        resultado = ejecutar_genetico(personas, semilla=semilla, **parametros_genetico)
        tiempo_tardado = time.time() - momento_inicio

        evaluacion = fitness.evaluar(resultado["mejor_individuo"], personas_por_id)

        resultados_genetico.append(
            {
                "semilla": semilla,
                "o1": evaluacion["o1"],
                "o2": evaluacion["o2"],
                "o3": evaluacion["o3"],
                "aptitud": evaluacion["aptitud"],
                "tiempo_segundos": tiempo_tardado,
            }
        )

    momento_inicio = time.time()
    reparto_base = reparto_codicioso(personas)
    tiempo_codicioso = time.time() - momento_inicio

    evaluacion_codicioso = fitness.evaluar(reparto_base, personas_por_id)

    resultado_codicioso = {
        "o1": evaluacion_codicioso["o1"],
        "o2": evaluacion_codicioso["o2"],
        "o3": evaluacion_codicioso["o3"],
        "aptitud": evaluacion_codicioso["aptitud"],
        "tiempo_segundos": tiempo_codicioso,
    }

    return {
        "corridas_genetico": resultados_genetico,
        "codicioso": resultado_codicioso,
    }


def imprimir_tabla_comparativa(resultado_experimento: dict) -> None:
    # Imprime una tabla comparativa 

    encabezado = f"{'Metodo':<22}{'O1':>8}{'O2':>8}{'O3':>8}{'Aptitud':>10}{'Tiempo(s)':>12}"
    print(encabezado)
    print("-" * len(encabezado))

    suma_o1 = 0.0
    suma_o2 = 0.0
    suma_o3 = 0.0
    suma_aptitud = 0.0
    suma_tiempo = 0.0

    for corrida in resultado_experimento["corridas_genetico"]:
        nombre = "Genetico (semilla " + str(corrida["semilla"]) + ")"
        print(
            f"{nombre:<22}{corrida['o1']:>8.3f}{corrida['o2']:>8.3f}"
            f"{corrida['o3']:>8.3f}{corrida['aptitud']:>10.4f}{corrida['tiempo_segundos']:>12.2f}"
        )
        suma_o1 += corrida["o1"]
        suma_o2 += corrida["o2"]
        suma_o3 += corrida["o3"]
        suma_aptitud += corrida["aptitud"]
        suma_tiempo += corrida["tiempo_segundos"]

    cantidad_corridas = len(resultado_experimento["corridas_genetico"])
    print(
        f"{'Genetico (promedio)':<22}{suma_o1 / cantidad_corridas:>8.3f}"
        f"{suma_o2 / cantidad_corridas:>8.3f}{suma_o3 / cantidad_corridas:>8.3f}"
        f"{suma_aptitud / cantidad_corridas:>10.4f}{suma_tiempo / cantidad_corridas:>12.2f}"
    )

    codicioso = resultado_experimento["codicioso"]
    print(
        f"{'Codicioso':<22}{codicioso['o1']:>8.3f}{codicioso['o2']:>8.3f}"
        f"{codicioso['o3']:>8.3f}{codicioso['aptitud']:>10.4f}{codicioso['tiempo_segundos']:>12.2f}"
    )