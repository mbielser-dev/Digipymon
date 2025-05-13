import random
from digipymon import Digipymon
from lista_nombres import ListaNombres
from enemigo import Enemigo
from jugador import Jugador
from inventario import Inventario
#Version preAlfa 0.20
#Clase main
jugador = Jugador("Manuel")
inventario = Inventario()
#Funcion para generar digipymons aleatorios   
def generar_digipymon_aletorio():
    lista_nombre = ListaNombres()
    nombre = lista_nombre.obtener_nombre_digipymon()
    vida_aleatoria = random.randint(10, 20)
    ataque_aleatorio = random.randint(1, 10)
    nivel_aleatorio = random.randint(1, 3)
    tipo_aleatorio = random.choice(["fuego", "agua", "planta"])

    digipymon_aleatorio = Digipymon(nombre, vida_aleatoria, ataque_aleatorio, nivel_aleatorio, tipo_aleatorio)
    return digipymon_aleatorio
generar = generar_digipymon_aletorio()
print(generar)

"""
#Función menú que imprime el juego
def menu():
        print("-----Menú-----")
        print("Pulsa 1 para buscar un Digipymon")
        print("Pulsa 2 para luchar contra un entrenador")
        print("pulsa 3 para ir a la tienda")
        print("Pulsa 4 para usar un objeto")
        print("Pulsa 5 para consultar el inventario")
        print("Pulsa 6 para consultar digipymons")
        print("Pulsa 7 para salir del juego")
"""

"""
#Funcion buscar_digipymon
def buscar_digipymon(jugador: Jugador, inventario: Inventario):
    if jugador.consultar_digipymon > 6:
        print("Espacio insuficiente")
        return
    digipymon_aleatorio = generar_digipymon_aletorio()
    print(f"Has encontrado un {digipymon_aleatorio.nombre}")
    probabilidad_de_captura = 100 - (digipymon_aleatorio.nivel * 10)
    print(f"La probabilidad de captura de este digipymon es del {probabilidad_de_captura}%")
    
    salir = False
    while (salir == False):
        capturar_digipymon = int(input("Pulsa 1 para intentar capturarlo. Pulsa 2 para huir"))
        if capturar_digipymon == 1:
            if inventario.objetos.get("Digipyball", 1) > 0:
                inventario.usar_objeto("Digipyball")
                if random.randint(1, 100) <= probabilidad_de_captura:
                    print(f"Has capturado a {digipymon_aleatorio.nombre}")
                    jugador.añadir_digipymon(digipymon_aleatorio.nombre)
                    salir = True
                else:
                    print(f"No has conseguido capturar a {digipymon_aleatorio.nombre}")
            else:
                print(f"No tienes digipyballs para poder capturar a {digipymon_aleatorio.nombre}")
        elif capturar_digipymon == 2:
            print("Has huido")
            salir = True
        else:
            print("Indica una opción válida")
buscar = buscar_digipymon(jugador, inventario)
print(buscar)

"""




"""
def combate():
    enemigo = Enemigo
    generar_enemigo = 
#Empieza el bucle del juego
salir_bucle = False
while (salir_bucle == False):
    opcion = int(input("Elige una opción: "))
    menu()
    if opcion == 1:
        buscar_digipymon()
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
        print("Gracias por jugar")
        salir_bucle = True
    else:
        print("Error, inserta una opción correcta")
"""