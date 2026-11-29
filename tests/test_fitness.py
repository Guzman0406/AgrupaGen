"""Prueba simple de la fórmula de aptitud con un caso armado a mano."""

from app.modules.foros.models import Foro
from app.modules.personas.models import Persona
from app.modules.genetico.fitness import evaluar


def _persona_contenta(id_):
    # Puntaje 10 en Robótica: si va a un foro de Robótica, queda satisfecha y sin desajuste.
    return Persona(id=id_, puntajes={"Robótica": 10, "Mecatrónica": 2})


def test_reparto_perfecto_da_aptitud_alta():
    personas = [_persona_contenta(f"P{i}") for i in range(6)]
    foro = Foro(tema="Robótica", cupo=12, miembros=[p.id for p in personas])
    resultado = evaluar([foro], {p.id: p for p in personas})

    assert resultado["o1"] == 1.0
    assert resultado["o2"] == 0.0
    assert resultado["penalizacion"] == 1.0
    assert round(resultado["aptitud"], 4) == round(1.0 * 1 * (1 / (1 + resultado["o3"])), 4)


def test_foro_bajo_el_minimo_se_castiga():
    personas = [_persona_contenta(f"P{i}") for i in range(3)]  # menos de 6, viola el minimo
    foro = Foro(tema="Robótica", cupo=12, miembros=[p.id for p in personas])
    resultado = evaluar([foro], {p.id: p for p in personas})

    assert resultado["penalizacion"] < 1.0


if __name__ == "__main__":
    personas = [_persona_contenta(f"P{i}") for i in range(6)]
    foro = Foro(tema="Robótica", cupo=12, miembros=[p.id for p in personas])
    print(evaluar([foro], {p.id: p for p in personas}))