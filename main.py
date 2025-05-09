import random
from lista_nombres import ListaNombres
class Main:
    def generar_digipymon_aletorio():
        nombres = ListaNombres()
        vida_aleatoria = random.randint(10, 20)
        ataque_aleatorio = random.randint(1, 10)
        nivel_aleatorio = random.randint(1, 3)
        tipo_aleatorio = random.choice("fuego", "agua", "planta")
        nombre_aleatorio = nombres.obtener_nombre_digipymon()
        print("Nombre aleatorio obtenido:", nombre_aleatorio)