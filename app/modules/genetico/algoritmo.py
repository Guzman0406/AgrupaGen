# Ciclo generacional completo del algoritmo genetico 

import copy
import random
from typing import List

from app.core.config import (
    MAX_GENERACIONES,
    NUM_ELITE,
    PROB_CRUCE,
    PROB_MUTACION,
    TAMANO_POBLACION,
    TAMANO_TORNEO,
)
from app.modules.genetico import fitness
from app.modules.genetico.cruce import cruzar
from app.modules.genetico.individuo import generar_poblacion_inicial
from app.modules.genetico.mutacion import mutar
from app.modules.genetico.seleccion import seleccionar_por_torneo
from app.modules.personas.models import Persona


def ejecutar(
    personas: List[Persona],
    tamano_poblacion: int = TAMANO_POBLACION,
    max_generaciones: int = MAX_GENERACIONES,
    prob_cruce: float = PROB_CRUCE,
    prob_mutacion: float = PROB_MUTACION,
    tamano_torneo: int = TAMANO_TORNEO,
    num_elite: int = NUM_ELITE,
    semilla: int = None,
) -> dict:
    # Corre el algoritmo genetico completo y devuelve el mejor reparto
    if semilla is not None:
        random.seed(semilla)

    # diccionario para busqueda rapida
    personas_por_id = {}
    for persona in personas:
        personas_por_id[persona.id] = persona

    # crea los primeros 50 repartos al azar
    poblacion = generar_poblacion_inicial(personas, tamano_poblacion)

    historial_mejor = []
    historial_promedio = []

    mejor_individuo_de_todos = None
    mejor_aptitud_de_todos = -1.0

    for generacion in range(max_generaciones):
        # Evaluar a toda la poblacion.
        evaluaciones = []
        for individuo in poblacion:
            resultado = fitness.evaluar(individuo, personas_por_id)
            evaluaciones.append((individuo, resultado))

        # Ordenar de mejor a peor aptitud.
        evaluaciones_ordenadas = sorted(
            evaluaciones, key=lambda par: par[1]["aptitud"], reverse=True
        )

        mejor_individuo_actual, mejor_resultado_actual = evaluaciones_ordenadas[0]

        # del mejor individuo suma las aptitudes y la divide para sacar el promedio
        suma_aptitudes = 0.0
        for _, resultado in evaluaciones:
            suma_aptitudes += resultado["aptitud"]
        promedio_aptitud = suma_aptitudes / len(evaluaciones)

        historial_mejor.append(mejor_resultado_actual["aptitud"])
        historial_promedio.append(promedio_aptitud)

        if mejor_resultado_actual["aptitud"] > mejor_aptitud_de_todos:
            mejor_aptitud_de_todos = mejor_resultado_actual["aptitud"]
            mejor_individuo_de_todos = copy.deepcopy(mejor_individuo_actual)

        if mejor_resultado_actual["o1"] >= 1.0:
            break  # ya se encontro un reparto donde todos quedaron contentos

        # Elitismo: los mejores pasan sin tocarlos.
        nueva_poblacion = []
        for i in range(num_elite):
            individuo_elite = evaluaciones_ordenadas[i][0]
            nueva_poblacion.append(copy.deepcopy(individuo_elite))

        # El resto de la poblacion se llena con hijos nuevos.
        while len(nueva_poblacion) < tamano_poblacion:
            padre1 = seleccionar_por_torneo(poblacion, personas_por_id, tamano_torneo)
            padre2 = seleccionar_por_torneo(poblacion, personas_por_id, tamano_torneo)

            if random.random() <= prob_cruce:
                hijo = cruzar(padre1, padre2, personas_por_id)
            else:
                papa_elegido = random.choice([padre1, padre2])
                hijo = copy.deepcopy(papa_elegido)

            hijo = mutar(hijo, personas_por_id, prob_mutacion)
            nueva_poblacion.append(hijo)

        poblacion = nueva_poblacion

    top_3 = []
    for individuo, resultado in evaluaciones_ordenadas[:3]:
        top_3.append(
            {
                "individuo": individuo,
                "num_foros": len(individuo),
                "temas": [foro.tema for foro in individuo],
                "o1": resultado["o1"],
                "o2": resultado["o2"],
                "o3": resultado["o3"],
                "aptitud": resultado["aptitud"],
            }
        )

    return {
        "mejor_individuo": mejor_individuo_de_todos,
        "mejor_aptitud": mejor_aptitud_de_todos,
        "historial_mejor": historial_mejor,
        "historial_promedio": historial_promedio,
        "top_3": top_3,
    }