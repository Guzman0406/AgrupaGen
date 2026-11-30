"""Prueba simple: el detalle por foro debe cuadrar con lo que hay en el reparto."""

from app.modules.comparacion.service import reparto_codicioso
from app.modules.experimento.reportes import construir_detalle_por_foro, imprimir_detalle_por_foro
from app.modules.personas.service import generar_personas


def test_detalle_cuadra_con_el_reparto():
    personas = generar_personas(semilla=30)
    personas_por_id = {}
    for persona in personas:
        personas_por_id[persona.id] = persona

    reparto = reparto_codicioso(personas)
    detalle = construir_detalle_por_foro(reparto, personas_por_id)

    assert len(detalle) == len(reparto)

    for fila, foro in zip(detalle, reparto):
        assert fila["tema"] == foro.tema
        assert fila["cantidad"] == foro.cantidad
        assert len(fila["miembros"]) == foro.cantidad
        assert fila["satisfechas"] <= fila["cantidad"]


if __name__ == "__main__":
    personas = generar_personas(semilla=30)
    personas_por_id = {}
    for persona in personas:
        personas_por_id[persona.id] = persona

    reparto = reparto_codicioso(personas)
    detalle = construir_detalle_por_foro(reparto, personas_por_id)
    imprimir_detalle_por_foro(detalle)