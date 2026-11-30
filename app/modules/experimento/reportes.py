from typing import Dict, List

from app.modules.genetico.individuo import Individuo
from app.modules.personas.models import Persona


def construir_detalle_por_foro(reparto: Individuo, personas_por_id: Dict[str, Persona]) -> List[dict]:
    # Devuelve una lista con un diccionario por foro: tema, cantidad de personas, sus ids en orden
    #  y cuantas de ellas quedaron satisfechas

    detalle = []

    for foro in reparto:
        miembros_ordenados = sorted(foro.miembros, key=lambda persona_id: int(persona_id[1:]))

        cantidad_satisfechas = 0
        for persona_id in miembros_ordenados:
            persona = personas_por_id[persona_id]
            if persona.le_gusta(foro.tema):
                cantidad_satisfechas += 1

        detalle.append(
            {
                "tema": foro.tema,
                "cantidad": foro.cantidad,
                "miembros": miembros_ordenados,
                "satisfechas": cantidad_satisfechas,
            }
        )

    return detalle


def imprimir_detalle_por_foro(detalle: List[dict]) -> None:
    # Imprime en consola la tabla resumen y, debajo, quien esta en cada foro

    encabezado = f"{'Tema':<30}{'Personas':>10}{'Satisfechas':>14}"
    print(encabezado)
    print("-" * len(encabezado))

    for fila in detalle:
        print(f"{fila['tema']:<30}{fila['cantidad']:>10}{fila['satisfechas']:>14}")

    print()
    print("Quien esta en cada foro:")
    for fila in detalle:
        nombres = ", ".join(fila["miembros"])
        print(fila["tema"] + ": " + nombres)


def imprimir_top_3(top_3: list) -> None:
    # Imprime la tabla de los 3 mejores repartos 

    encabezado = f"{'#':<4}{'Foros':>7}{'O1':>8}{'O2':>8}{'O3':>8}{'Aptitud':>10}"
    print(encabezado)
    print("-" * len(encabezado))

    posicion = 1
    for fila in top_3:
        print(
            f"{posicion:<4}{fila['num_foros']:>7}{fila['o1']:>8.3f}"
            f"{fila['o2']:>8.3f}{fila['o3']:>8.3f}{fila['aptitud']:>10.4f}"
        )
        print("     temas:", ", ".join(fila["temas"]))
        posicion += 1