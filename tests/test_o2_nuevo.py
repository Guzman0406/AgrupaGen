"""Prueba de calcular_o2 con un ejemplo chiquito, verificable a mano."""

from app.modules.foros.models import Foro
from app.modules.genetico.fitness import calcular_o2
from app.modules.personas.models import Persona


def test_o2_con_ejemplo_chico():
    # P1: gusto principal Robotica, queda en el foro de Mecatronica -> distancia 0.3
    # P2: gusto principal Ciberseguridad, queda en el foro de Agrotecnologia -> distancia 0.9
    p1 = Persona(
        id="P1",
        puntajes={
            "Mecatrónica": 5, "Robótica": 10, "Bases de datos": 0,
            "Despliegue en la nube": 0, "Ciberseguridad": 0,
            "Inteligencia artificial": 0, "Desarrollo web": 0,
            "Ciencia de datos": 0, "Internet de las cosas (IoT)": 0,
            "Agrotecnología": 0,
        },
    )
    p2 = Persona(
        id="P2",
        puntajes={
            "Mecatrónica": 0, "Robótica": 0, "Bases de datos": 0,
            "Despliegue en la nube": 0, "Ciberseguridad": 10,
            "Inteligencia artificial": 0, "Desarrollo web": 0,
            "Ciencia de datos": 0, "Internet de las cosas (IoT)": 0,
            "Agrotecnología": 0,
        },
    )

    foro_mecatronica = Foro(tema="Mecatrónica", miembros=["P1"])
    foro_agrotecnologia = Foro(tema="Agrotecnología", miembros=["P2"])

    personas_por_id = {"P1": p1, "P2": p2}

    o2 = calcular_o2([foro_mecatronica, foro_agrotecnologia], personas_por_id)

    # (0.3 + 0.9) / 2 personas = 0.6
    assert o2 == 0.6


if __name__ == "__main__":
    test_o2_con_ejemplo_chico()
    print("Prueba de O2 nuevo paso.")