"""Prueba simple: con probabilidad 0 nunca cambia nada, con probabilidad 1
en algun momento si cambia algo."""

import copy

from app.modules.genetico.individuo import generar_individuo
from app.modules.genetico.mutacion import mutar
from app.modules.personas.service import generar_personas


def _foto(individuo):
    """Representa el reparto como texto, para poder comparar antes/despues."""
    partes = []
    for foro in individuo:
        partes.append(foro.tema + ":" + ",".join(sorted(foro.miembros)))
    return "|".join(sorted(partes))


def test_probabilidad_cero_no_cambia_nada():
    personas = generar_personas(semilla=9)
    personas_por_id = {}
    for persona in personas:
        personas_por_id[persona.id] = persona

    individuo = generar_individuo(personas)
    foto_antes = _foto(individuo)

    mutar(individuo, personas_por_id, probabilidad=0.0)

    assert _foto(individuo) == foto_antes


def test_probabilidad_uno_tarde_o_temprano_cambia_algo():
    personas = generar_personas(semilla=9)
    personas_por_id = {}
    for persona in personas:
        personas_por_id[persona.id] = persona

    hubo_algun_cambio = False
    for _ in range(20):
        individuo = generar_individuo(personas)
        foto_antes = _foto(individuo)

        mutar(individuo, personas_por_id, probabilidad=1.0)

        if _foto(individuo) != foto_antes:
            hubo_algun_cambio = True
            break

    assert hubo_algun_cambio


if __name__ == "__main__":
    personas = generar_personas(semilla=9)
    personas_por_id = {}
    for persona in personas:
        personas_por_id[persona.id] = persona

    individuo = generar_individuo(personas)
    print("antes: ", _foto(individuo))
    mutar(individuo, personas_por_id, probabilidad=1.0)
    print("despues:", _foto(individuo))