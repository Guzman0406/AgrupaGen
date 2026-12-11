"""genera las 100 personas y revisa lo basico."""

from app.modules.personas.service import cantidad_es_valida, generar_personas


def test_genera_cien_personas():
    personas = generar_personas(semilla=42)
    assert len(personas) == 100


def test_gusto_principal_es_el_mas_alto():
    personas = generar_personas(semilla=42)
    for p in personas:
        assert p.puntajes[p.gusto_principal] == max(p.puntajes.values())


def test_cantidad_dentro_del_rango_es_valida():
    assert cantidad_es_valida(20) is True
    assert cantidad_es_valida(100) is True
    assert cantidad_es_valida(120) is True


def test_cantidad_fuera_del_rango_no_es_valida():
    assert cantidad_es_valida(19) is False
    assert cantidad_es_valida(121) is False


if __name__ == "__main__":
    personas = generar_personas(semilla=42)
    for p in personas[:5]:
        print(p.id, "->", p.gusto_principal, p.puntajes)