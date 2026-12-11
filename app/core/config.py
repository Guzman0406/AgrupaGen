import math 

TEMAS = [
    "Mecatrónica",
    "Robótica",
    "Bases de datos",
    "Despliegue en la nube",
    "Ciberseguridad",
    "Inteligencia artificial",
    "Desarrollo web",
    "Ciencia de datos",
    "Internet de las cosas (IoT)",
    "Agrotecnología",
]

MATRIZ_DISTANCIA_TEMAS = (
    (0.0, 0.3, 0.9, 0.9, 0.9, 0.6, 0.9, 0.9, 0.3, 0.6),
    (0.3, 0.0, 0.9, 0.9, 0.9, 0.3, 0.9, 0.6, 0.6, 0.9),
    (0.9, 0.9, 0.0, 0.6, 0.9, 0.6, 0.3, 0.3, 0.9, 0.9),
    (0.9, 0.9, 0.6, 0.0, 0.3, 0.6, 0.3, 0.3, 0.9, 0.9),
    (0.9, 0.9, 0.9, 0.3, 0.0, 0.9, 0.6, 0.6, 0.9, 0.9),
    (0.6, 0.3, 0.6, 0.6, 0.9, 0.0, 0.9, 0.3, 0.9, 0.9),
    (0.9, 0.9, 0.3, 0.3, 0.6, 0.9, 0.0, 0.6, 0.9, 0.9),
    (0.9, 0.6, 0.3, 0.3, 0.6, 0.3, 0.6, 0.0, 0.9, 0.9),
    (0.3, 0.6, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.0, 0.3),
    (0.6, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.3, 0.0),
)

NUM_TEMAS = len(TEMAS)

NUM_PERSONAS = 100
PUNTAJE_MIN = 0
PUNTAJE_MAX = 10
PUNTAJE_GUSTO_CERCANO = 7  

CUPO_POR_FORO = 12
MIN_PERSONAS_POR_FORO = 6
# MIN_FOROS = 9
# MAX_FOROS = 10

TAMANO_POBLACION = 50
MAX_GENERACIONES = 200
PROB_CRUCE = 0.9
PROB_MUTACION = 0.10
TAMANO_TORNEO = 3
NUM_ELITE = 2
NUM_CORRIDAS = 5

PENALIZACION_POR_VIOLACION = 0.5

LIMITE_MIN_PERSONAS = 20
LIMITE_MAX_PERSONAS = 120

def obtener_distancia(tema_a: str, tema_b: str) -> float:
    # buscar en la matriz la distancia entre dos temas por su nombre
    if tema_a not in TEMAS:
        raise ValueError(f"Tema no reconocido: {tema_a}")
    if tema_b not in TEMAS:
        raise ValueError(f"Tema no reconocido: {tema_b}")

    indice_a = TEMAS.index(tema_a)
    indice_b = TEMAS.index(tema_b)
    return MATRIZ_DISTANCIA_TEMAS[indice_a][indice_b]

def calcular_rango_foros(cantidad_personas: int) -> tuple:
    # decide segun cuantas personas hay el rango de foros disponibles 
    min_foros = math.ceil(cantidad_personas / CUPO_POR_FORO)
    max_foros = min(NUM_TEMAS, math.floor(cantidad_personas / MIN_PERSONAS_POR_FORO))
    return min_foros, max_foros

