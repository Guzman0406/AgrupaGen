"""Prueba simple: si el torneo incluye a toda la poblacion, debe ganar
siempre el de mejor aptitud."""

from app.modules.genetico import fitness
from app.modules.genetico.individuo import generar_individuo
from app.modules.genetico.seleccion import seleccionar_por_torneo
from app.modules.personas.service import generar_personas


def test_torneo_completo_elige_al_mejor():
    personas = generar_personas(semilla=5)
    personas_por_id = {}
    for persona in personas:
        personas_por_id[persona.id] = persona

    poblacion = []
    for _ in range(5):
        poblacion.append(generar_individuo(personas))

    # Torneo del tamaño de toda la poblacion: siempre debe ganar el mejor.
    ganador = seleccionar_por_torneo(poblacion, personas_por_id, tamano_torneo=len(poblacion))

    mejor_aptitud_real = None
    for individuo in poblacion:
        aptitud = fitness.evaluar(individuo, personas_por_id)["aptitud"]
        if mejor_aptitud_real is None or aptitud > mejor_aptitud_real:
            mejor_aptitud_real = aptitud

    aptitud_del_ganador = fitness.evaluar(ganador, personas_por_id)["aptitud"]
    assert aptitud_del_ganador == mejor_aptitud_real


if __name__ == "__main__":
    personas = generar_personas(semilla=5)
    personas_por_id = {}
    for persona in personas:
        personas_por_id[persona.id] = persona

    poblacion = []
    for _ in range(5):
        poblacion.append(generar_individuo(personas))

    ganador = seleccionar_por_torneo(poblacion, personas_por_id)
    print(fitness.evaluar(ganador, personas_por_id))