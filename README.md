# ForoGen

Proyecto de la materia Fundamentos de Inteligencia Artificial (FIA). Asigna 100 personas a foros de discusion tematicos usando un algoritmo genetico, y compara el resultado contra una heuristica codiciosa.

## Equipo

- Angel Eduardo Guzman Lopez (243715) - implementacion
- Ayelen Monserrath Rodriguez Flores (243681) - documentacion

## Problema

Hay 100 personas con puntajes de 0 a 10 para cada uno de 10 temas fijos. Hay que repartirlas en 9 o 10 foros (uno por tema, cupo maximo 12, minimo 6 por foro), buscando:

- Maximizar la satisfaccion de las personas con el tema de su foro.
- Minimizar que tan lejos quedo cada quien de su tema favorito.
- Mantener los foros parejos en tamano.

Estos tres objetivos se combinan en una sola funcion de aptitud (ver `app/modules/genetico/fitness.py`).

## Estructura del proyecto

```
app/
  core/config.py              Constantes del problema y del algoritmo
  modules/
    personas/                 Generacion de las 100 personas de ejemplo
    foros/                    Modelo de un foro (tema, cupo, miembros)
    genetico/                 Individuo, seleccion, cruce, mutacion, fitness y ciclo generacional
    comparacion/               Heuristica codiciosa (linea base)
    experimento/               Corridas comparativas, reportes y graficas
  gui/main_window.py          Interfaz grafica (CustomTkinter)
  main.py                     Punto de entrada de la aplicacion
tests/                        Pruebas por modulo
```

## Requisitos

- Python 3.11+
- Dependencias listadas en `requirements.txt` (matplotlib, customtkinter)

## Instalacion

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Ejecucion

Interfaz grafica:

```bash
python -m app.main
```

Pruebas individuales (cada archivo en `tests/` se corre como script):

```bash
python -m tests.test_algoritmo
```

## Parametros del algoritmo genetico

Definidos en `app/core/config.py` y ajustables desde la interfaz:

| Parametro | Valor por defecto |
|---|---|
| Tamano de poblacion | 50 |
| Generaciones | 200 |
| Probabilidad de cruce | 0.9 |
| Probabilidad de mutacion | 0.10 |
| Tamano de torneo | 3 |
| Elitismo | 2 |

## Documentacion adicional

`documentacion-tecnica-para-ia.md` contiene el detalle tecnico completo de cada funcion, la formula de aptitud y los puntos abiertos de diseno, usado para discutir el proyecto con otro modelo de IA.
