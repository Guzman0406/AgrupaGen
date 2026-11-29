"""genera las 100 personas y revisa lo basico."""

from app.modules.personas.service import generar_personas


def test_genera_cien_personas():
    personas = generar_personas(semilla=42)
    assert len(personas) == 100


def test_gusto_principal_es_el_mas_alto():
    personas = generar_personas(semilla=42)
    for p in personas:
        assert p.puntajes[p.gusto_principal] == max(p.puntajes.values())


if __name__ == "__main__":
    personas = generar_personas(semilla=42)
    for p in personas[:5]:
        print(p.id, "->", p.gusto_principal, p.puntajes)