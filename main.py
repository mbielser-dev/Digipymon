import random
from digipymon import Digipymon
from lista_nombres import ListaNombre
from enemigo import Enemigo
from jugador import Jugador
from inventario import Inventario
class Main:
    #Funcion para generar digipymons aleatorios
    def __init__(self):
        self.lista_nombres = ListaNombre()
        
    def generar_digipymon_aletorio(self):
        nombre = self.lista_nombres.obtener_nombre_digipymon()
        vida_aleatoria = random.randint(10, 20)
        ataque_aleatorio = random.randint(1, 10)
        nivel_aleatorio = random.randint(1, 3)
        tipo_aleatorio = random.choice(["fuego", "agua", "planta"])
        
        Digipymon_aleatorio = Digipymon(nombre, vida_aleatoria, ataque_aleatorio, nivel_aleatorio, tipo_aleatorio)
        return Digipymon_aleatorio
    
    salir_bucle = False
    while (salir_bucle = False):
        def menu(self):
            print("-----Menú-----")
            print("Pulsa 1 para buscar un Digipymon")
            print("Pulsa 2 para luchar contra un entrenador")
            print("pulsa 3 para ir a la tienda")
            print("Pulsa 4 para usar un objeto")
            print("Pulsa 5 para consultar el inventario")
            print("Pulsa 6 para consultar digipymons")
            print("Pulsa 7 para salir del juego")

        opcion = int(input("Elige una opción: "))
        if opcion == 1:
            #Funcion buscar_digipymon
            def buscar_digippymon(self, Jugador, Inventario):
                if Jugador.cantidad_digipymon >= 6:
                    print("Espacio insuficiente")
                    return
            digipymon_aleatorio = generar_digipymon_aletorio()
            print("Has encontrado un " (digipymon_aleatorio))
            probabilidad_de_captura = 100 - (digipymon_aleatorio.nivel * 10)
            print("La probabilidad de captura de este digipymon es del " (probabilidad_de_captura), "%")
            salir = False
            while (salir = False):
                capturar_digipymon = input("Pulsa 1 para intentar capturarlo", "Pulsa 2 para huir")
                if capturar_digipymon == "1":
                    if Inventario.c:

                        if random.randint(1, 100) <= probabilidad_de_captura:
    if opcion == 2:
        #Funcion combate
    if opcion == 3:
        #Funcion digishop
    if opcion == 4:
        #Funcion usar objeto
    if opcion == 5:
        #Funcion para consultar inventario
    if opcion == 6:
        #FUncion para consultar digipymon
    if opcion == 7:
        salir_bucle = True