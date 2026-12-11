"""Pruebas de la matriz de afinidad entre temas: debe ser simetrica,
con diagonal 0.0, y obtener_distancia debe fallar con un tema invalido."""

from app.core.config import MATRIZ_DISTANCIA_TEMAS, TEMAS, obtener_distancia


def test_matriz_es_simetrica():
    cantidad_temas = len(TEMAS)
    for i in range(cantidad_temas):
        for j in range(cantidad_temas):
            assert MATRIZ_DISTANCIA_TEMAS[i][j] == MATRIZ_DISTANCIA_TEMAS[j][i]


def test_diagonal_es_cero():
    for i in range(len(TEMAS)):
        assert MATRIZ_DISTANCIA_TEMAS[i][i] == 0.0


def test_obtener_distancia_mismo_tema_es_cero():
    assert obtener_distancia("Mecatrónica", "Mecatrónica") == 0.0


def test_obtener_distancia_con_tema_invalido_falla():
    fallo = False
    try:
        obtener_distancia("Tema que no existe", "Mecatrónica")
    except ValueError:
        fallo = True
    assert fallo


if __name__ == "__main__":
    test_matriz_es_simetrica()
    test_diagonal_es_cero()
    test_obtener_distancia_mismo_tema_es_cero()
    test_obtener_distancia_con_tema_invalido_falla()
    print("Todas las pruebas de config pasaron.")