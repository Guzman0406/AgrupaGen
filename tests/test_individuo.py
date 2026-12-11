"""Prueba simple: un reparto al azar debe respetar cupo y el rango de
foros que le corresponde segun cuantas personas haya."""

from app.core.config import CUPO_POR_FORO, calcular_rango_foros
from app.modules.genetico.individuo import generar_individuo
from app.modules.personas.service import generar_personas


def test_individuo_respeta_cupo_y_numero_de_foros():
    personas = generar_personas(semilla=1)
    individuo = generar_individuo(personas)

    min_foros, max_foros = calcular_rango_foros(len(personas))
    assert min_foros <= len(individuo) <= max_foros

    for foro in individuo:
        assert foro.cantidad <= CUPO_POR_FORO

    total_asignadas = sum(foro.cantidad for foro in individuo)
    assert total_asignadas == len(personas)

    temas = [foro.tema for foro in individuo]
    assert len(temas) == len(set(temas))  # sin temas repetidos


def test_rango_de_foros_segun_cantidad_de_personas():
    # Valores que deben cumplirse segun el Cambio 3 del prompt
    assert calcular_rango_foros(20) == (2, 3)
    assert calcular_rango_foros(50) == (5, 8)
    assert calcular_rango_foros(70) == (6, 10)
    assert calcular_rango_foros(100) == (9, 10)
    assert calcular_rango_foros(120) == (10, 10)


def test_individuo_respeta_el_rango_para_distintas_cantidades():
    for cantidad in (20, 50, 70, 100, 120):
        personas = generar_personas(cantidad=cantidad, semilla=1)
        individuo = generar_individuo(personas)

        min_foros, max_foros = calcular_rango_foros(cantidad)
        assert min_foros <= len(individuo) <= max_foros

        total_asignadas = sum(foro.cantidad for foro in individuo)
        assert total_asignadas == cantidad


if __name__ == "__main__":
    personas = generar_personas(semilla=1)
    individuo = generar_individuo(personas)
    for foro in individuo:
        print(foro.tema, "->", foro.cantidad, "personas")